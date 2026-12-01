from pathlib import Path
import base64,collections,concurrent.futures,hashlib,io,json,math,os,re,shutil,subprocess,tempfile,threading,time,tomllib,copy
from PIL import Image,ImageDraw,ImageFont

WORK=Path(__file__).resolve().parent
ROOT=WORK.parent
OUT=Path(os.environ.get('V2V_RUN_DIR',str(ROOT/'runs/default'))).expanduser().resolve()
TASK=OUT
NATIVE_CACHE=Path(os.environ.get('V2V_NATIVE_CACHE',str(OUT/'cache/native'))).expanduser().resolve()
DATASET=os.environ.get('V2V_DATASET','v2v_evaluation')
MODEL=os.environ.get('JUDGE_MODEL','')
EFFORT=os.environ.get('JUDGE_EFFORT','xhigh')
FIELDS=['R1','R2','R3','R4','R5','R6','R7','L1','Q1','Q2','Q3']
NAMES=dict(zip(FIELDS,['Spatial Layout Fidelity','Camera Motion Fidelity','Shot Structure Fidelity','Motion Trajectory Fidelity','Event Fidelity','Subject and State Consistency','3D Consistency','Instruction Following','Physical Plausibility','Visual and Temporal Quality','Perceptual Realism']))
from platform_config import FONT, FFMPEG, FFPROBE
LOCKS=collections.defaultdict(threading.Lock)
DECODER_SLOTS=threading.Semaphore(6)
LIMITS={'max_operations':14,'max_tool_batches':3,'max_images':48,'max_model_responses':10,'max_review_checkpoints':3,'reserve_images':8,'reserve_operations':3,'reserve_native_frames':160,'max_native_frames':1400,'window_range_s':[.25,3.0], 'roi_area_range':[.01,.50],'min_display_gain':1.5}

def read(p):return json.loads(Path(p).read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def dump(p,obj):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);t=p.with_name(p.name+f'.{os.getpid()}.{threading.get_ident()}.tmp');t.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');t.replace(p)
def link(src,dst):
 dst=Path(dst);dst.parent.mkdir(parents=True,exist_ok=True)
 if not dst.exists():
  try:os.link(src,dst)
  except FileExistsError:pass
  except OSError:shutil.copy2(src,dst)
def save(im,p,ids):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True);b=io.BytesIO();im.save(b,format='JPEG',quality=91,subsampling=0);raw=b.getvalue()
 if p.exists():assert hashlib.sha256(raw).hexdigest()==sha(p),'Immutable image changed'
 else:p.write_bytes(raw)
 return {'path':str(p.relative_to(OUT)),'sha256':sha(p),'frame_ids':ids}
def tile(im,label,size=(384,216),box=None,upscale=False):
 im=im.copy()
 if box:
  xy=tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(box));ImageDraw.Draw(im).rectangle(xy,outline='#ffcf40',width=max(3,im.width//220))
 ratio=min(size[0]/im.width,size[1]/im.height)
 if not upscale:ratio=min(1,ratio)
 im=im.resize((max(1,round(im.width*ratio)),max(1,round(im.height*ratio))),Image.Resampling.LANCZOS)
 can=Image.new('RGB',(size[0],size[1]+28),'#142c40');can.paste(im,((size[0]-im.width)//2,28+(size[1]-im.height)//2));font=ImageFont.truetype(FONT,14)
 while font.getlength(label)>size[0]-8 and font.size>8:font=ImageFont.truetype(FONT,font.size-1)
 ImageDraw.Draw(can).text((4,5),label,font=font,fill='white');return can
def source_meta(path):
 path=Path(path);key=sha(path);dest=NATIVE_CACHE/key/'metadata.json'
 if dest.exists():return read(dest)
 with LOCKS[key]:
  if dest.exists():return read(dest)
  proc=subprocess.run([FFPROBE,'-v','error','-select_streams','v:0','-show_frames','-show_entries','frame=best_effort_timestamp_time,width,height','-of','json',str(path)],capture_output=True,text=True,check=True)
  fs=json.loads(proc.stdout)['frames'];first=float(fs[0]['best_effort_timestamp_time']);ts=[float(x['best_effort_timestamp_time'])-first for x in fs]
  m={'path':str(path),'key':key,'sha256':key,'width':fs[0]['width'],'height':fs[0]['height'],'times':ts,'duration_s':ts[-1]};dump(dest,m);return m
def nearest(m,t):return min(range(len(m['times'])),key=lambda n:abs(m['times'][n]-t))
def cache_frames(m,ns):
 dest=NATIVE_CACHE/m['key'];dest.mkdir(parents=True,exist_ok=True)
 with LOCKS[m['key']]:
  missing=sorted({n for n in ns if not (dest/f'{n:05d}.jpg').exists()})
  if missing:
   ranges=[]
   for n in missing:
    if ranges and n==ranges[-1][1]+1:ranges[-1][1]=n
    else:ranges.append([n,n])
   terms=[f'between(n\\,{a}\\,{b})' if a!=b else f'eq(n\\,{a})' for a,b in ranges]
   def balanced(xs):
    if len(xs)==1:return xs[0]
    mid=len(xs)//2;return '('+balanced(xs[:mid])+'+'+balanced(xs[mid:])+')'
   with tempfile.TemporaryDirectory(dir=dest) as td:
    with DECODER_SLOTS:subprocess.run([FFMPEG,'-v','error','-threads','2','-i',m['path'],'-vf','select='+balanced(terms),'-vsync','0','-q:v','2',str(Path(td)/'%05d.jpg')],check=True)
    files=sorted(Path(td).glob('*.jpg'));assert len(files)==len(missing)
    for n,p in zip(missing,files):p.replace(dest/f'{n:05d}.jpg')
 return dest

def open_frames(m,ns):
 dest=cache_frames(m,ns)
 return [Image.open(dest/f'{n:05d}.jpg').convert('RGB') for n in ns]

def setup():
 return read(OUT/'manifest.json')['samples']

def base(sample):
 sid=sample['id'];p=OUT/f'prepared/{sid}/base.json'
 if p.exists():return read(p)
 frames=[];images=[];metas={r:source_meta(OUT/sample['media'][r]) for r in ['REF','OUTPUT']};task=read(OUT/sample['contract_path'])
 for role,m in metas.items():
  # Dense enough for localization; continuity is always verified by native tools.
  ns=sorted({nearest(m,min(i/3,m['duration_s'])) for i in range(math.ceil(m['duration_s']*3)+1)}|{len(m['times'])-1})
  cache_frames(m,ns)
  for n in ns:frames.append({'frame_id':f'{role}O{n:05d}','role':role,'source_frame':n,'time_s':m['times'][n],'source_sha256':m['sha256'],'kind':'OVERVIEW'})
  for off in range(0,len(ns),24):
   chunk=ns[off:off+24];ims=open_frames(m,chunk);cell=(216,384) if m['height']>m['width'] else (384,216);can=Image.new('RGB',(cell[0]*3,(cell[1]+28)*math.ceil(len(chunk)/3)),'#142c40')
   for k,n in enumerate(chunk):can.paste(tile(ims[k],f'{role}O{n:05d} {m["times"][n]:.3f}s',cell),(k%3*cell[0],k//3*(cell[1]+28)))
   images.append(save(can,OUT/f'evidence/{sid}/overview_{role}_{off}.jpg',[f'{role}O{n:05d}' for n in chunk]))
 for i,rel in enumerate(sample['media']['images']):
  fid=f'IMAGE{i+1}';images.append(save(tile(Image.open(OUT/rel).convert('RGB'),fid,(768,768)),OUT/f'evidence/{sid}/{fid}.jpg',[fid]));frames.append({'frame_id':fid,'role':'IMAGE','source_frame':i,'time_s':None,'kind':'REFERENCE_IMAGE'})
 # Explicit inputs only; no previous scores or other generated videos.
 task=copy.deepcopy(task)
 for g in task['acceptance_contract']['goals']:
  for r in g['requirements']:
   for field in ['source_quotes','reason']:r.pop(field,None)
 payload={**task,'duration_s':{r:m['duration_s'] for r,m in metas.items()},'frame_table':frames,'input_mode':'JPEG overview ~3fps, not native video playback; real PTS and unobserved gaps retained','rubric_dimensions':FIELDS}
 result={'payload':payload,'images':images};dump(p,result);return result
