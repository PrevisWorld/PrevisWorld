"""Read-only visual operations; no scoring, image synthesis or necessity judge."""
from common import *
import numpy as np

def pixel_change_summary(ims, groups):
 # Diagnostic only: never convert this low-level statistic into a quality score.
 result=[];offset=0
 for gi, ns in enumerate(groups):
  xs=[np.asarray(im.resize((160,90)),dtype=np.float32) for im in ims[offset:offset+len(ns)]];offset+=len(ns)
  ds=[float(np.abs(b-a).mean()) for a,b in zip(xs,xs[1:])]
  if not ds:continue
  result.append({'group':gi+1,'source_frame_start':ns[0],'source_frame_end':ns[-1],
   'adjacent_mean_absolute_pixel_change_0_255':{'min':round(min(ds),4),'median':round(float(np.median(ds)),4),'max':round(max(ds),4)},
   'note':'RGB downsampled to 160x90; no motion alignment. Diagnostic for whole-frame similarity only. Not a freeze detector or a quality score; inspect actual frames.'})
 return result

class EvidenceSession:
 def __init__(self,sample,tag):
  self.sample=sample;self.sid=sample['id'];self.tag=tag;self.b=base(sample)
  self.path=OUT/f'loops/{self.sid}/{tag}';self.path.mkdir(parents=True,exist_ok=True)
  self.metas={r:source_meta(OUT/sample['media'][r]) for r in ['REF','OUTPUT']}
  self.frames={f['frame_id']:copy.deepcopy(f) for f in self.b['payload']['frame_table']}
  self.images=copy.deepcopy(self.b['images']);self.operations=[];self.batches=[];self.checkpoint_passed=False
 def groups(self,q,t):
  m=self.metas[t['role']];times=t['times_s']
  if q['kind'] in ['window','sequence','temporal_sweep']:
   return [[n for n,v in enumerate(m['times']) if center-t['span_s']/2-1e-8<=v<=center+t['span_s']/2+1e-8] for center in times]
  if q['kind']=='boundaries':return [list(range(max(0,nearest(m,v)-2),min(len(m['times']),nearest(m,v)+3))) for v in times]
  return [list(dict.fromkeys(nearest(m,v) for v in times))]
 def validate(self,q):
  assert q['kind'] in ['window','sequence','region','frames','boundaries','temporal_sweep']
  assert q['question'].strip() and q['dimensions'] and set(q['dimensions'])<=set(FIELDS)
  assert q['alignment'] in ['clock','state','independent']
  assert set(q.get('follow_up_to',[]))<={o['operation_id'] for o in self.operations},'Follow-up link must refer to an actual earlier operation'
  assert 1<=len(q['targets'])<=2 and len({t['role'] for t in q['targets']})==len(q['targets'])
  for t in q['targets']:
   assert t['role'] in self.metas
   times=t['times_s'];kind=q['kind'];m=self.metas[t['role']]
   assert isinstance(times,list) and 1<=len(times)<={'window':1,'sequence':1,'region':1,'frames':12,'boundaries':20,'temporal_sweep':6}[kind]
   assert all(isinstance(v,(int,float)) and math.isfinite(v) and 0<=v<=m['duration_s']+.06 for v in times),'Time outside this source; do not extend last frame'
   if kind in ['window','sequence','temporal_sweep']:
    assert isinstance(t['span_s'],(int,float)) and .25<=t['span_s']<=(1.25 if kind in ['sequence','temporal_sweep'] else 3)
    if kind=='sequence':assert 3<=len(self.groups(q,t)[0])<=32,'Sequence must contain 3–32 consecutive source frames; shorten the temporal span without skipping frames'
   else:assert t['span_s'] is None
   if kind=='region':
    b=t['roi'];assert isinstance(b,list) and len(b)==4 and all(isinstance(v,(int,float)) and math.isfinite(v) for v in b)
    x1,y1,x2,y2=b;assert 0<=x1<x2<=1 and 0<=y1<y2<=1
    cw=(x2-x1)*m['width'];ch=(y2-y1)*m['height'];area=(x2-x1)*(y2-y1)
    gain=max(m['width'],m['height'])/max(cw,ch)
    assert .01-1e-8<=area<=.5+1e-8 and min(cw,ch)>=24,'ROI area must be 1–50%, both source sides >=24px'
    assert gain>=1.5-1e-8,f'Actual equal-panel display gain {gain:.2f}x <1.5x; tighten ROI to the object/contact region'
   else:assert t['roi'] is None
  if q['alignment']=='clock' and len(q['targets'])==2:assert q['targets'][0]['times_s']==q['targets'][1]['times_s'],'CLOCK requires identical query seconds'
 def estimate(self,q):
  images=0;native=0
  for t in q['targets']:
   if q['kind']=='region':images+=1;continue
   m=self.metas[t['role']];per=12 if m['height']>m['width'] else 20
   groups=self.groups(q,t)
   # A sheet may contain separated boundary groups; each group stays labelled.
   images+=sum(len(g) for g in groups) if q['kind']=='sequence' else math.ceil(sum(len(g) for g in groups)/per)
   if q['kind'] in ['window','sequence','boundaries','temporal_sweep']:native+=sum(len(g) for g in groups)
  return images,native
 def build(self,q,eid):
  dest=self.path/'evidence'/eid;frames=[];images=[];roles={};segments=[]
  for t in q['targets']:
   r=t['role'];m=self.metas[r];kind=q['kind'];groups=self.groups(q,t)
   if kind=='region':
    n=groups[0][0];im=open_frames(m,[n])[0];box=t['roi']
    xy=tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(box));crop=im.crop(xy)
    fid=f'{eid}_{r}_F{n:05d}';cid=f'{eid}_{r}_C{n:05d}'
    for fi,ki in [(fid,'ROI_CONTEXT'),(cid,'CROP')]:frames.append({'frame_id':fi,'role':r,'source_frame':n,'time_s':m['times'][n],'source_sha256':m['sha256'],'kind':ki,'operation_id':eid,'bbox_xyxy':box})
    canvas=Image.new('RGB',(1280,668),'#142c40');canvas.paste(tile(im,f'{fid} {m["times"][n]:.4f}s',(640,640),box,True),(0,0));canvas.paste(tile(crop,f'{cid} SAME FRAME',(640,640),upscale=True),(640,0))
    page=save(canvas,dest/f'{r}_region.jpg',[fid,cid]);images.append(page)
    gain=max(im.size)/max(crop.size)
    roles[r]={'frame_ids':[fid,cid],'time_s':m['times'][n],'source_size':list(im.size),'crop_size':list(crop.size),'area_fraction':crop.width*crop.height/(im.width*im.height),'display_gain':gain,'pages':[page]}
   else:
    flat=[]
    for gi,ns in enumerate(groups):
     ids=[]
     for n in ns:
      fi=f'{eid}_{r}_{"N" if kind in ["window","sequence","boundaries","temporal_sweep"] else "S"}{n:05d}';ids.append(fi)
      if not any(f['frame_id']==fi for f in frames):frames.append({'frame_id':fi,'role':r,'source_frame':n,'time_s':m['times'][n],'source_sha256':m['sha256'],'kind':'NATIVE' if kind in ['window','sequence','boundaries','temporal_sweep'] else 'STATE','operation_id':eid})
      flat.append((n,fi,gi))
     if kind in ['window','sequence','boundaries','temporal_sweep']:segments.append({'segment_id':f'{eid}_{r}_g{gi+1}','role':r,'frame_ids':ids,'consecutive_source_frames':True,'query_time_s':t['times_s'][gi if kind in ['boundaries','temporal_sweep'] else 0]})
    ns=[n for n,_,_ in flat];ims=open_frames(m,ns);pages=[]
    portrait=m['height']>m['width'];cell=(216,384) if portrait else (320,180);cols=3 if portrait else 4;per=12 if portrait else 20
    if kind=='sequence':cell=(432,768) if portrait else (768,432);cols=1;per=1
    for off in range(0,len(flat),per):
     chunk=flat[off:off+per];can=Image.new('RGB',(cell[0]*cols,(cell[1]+28)*math.ceil(len(chunk)/cols)),'#142c40')
     for k,(n,fi,gi) in enumerate(chunk):
      label=f'{fi} {m["times"][n]:.3f}s'+(f' g{gi+1}' if kind in ['boundaries','temporal_sweep'] else '')
      can.paste(tile(ims[off+k],label,cell),(k%cols*cell[0],k//cols*(cell[1]+28)))
     pages.append(save(can,dest/f'{r}_{kind}_{off}.jpg',[fi for _,fi,_ in chunk]))
    images+=pages;roles[r]={'frame_ids':list(dict.fromkeys(fi for _,fi,_ in flat)),'pages':pages,'query_times_s':t['times_s']}
    if kind in ['window','sequence','boundaries','temporal_sweep']:roles[r]['pixel_change_summary']=pixel_change_summary(ims,groups)
  return {'operation_id':eid,'request':copy.deepcopy(q),'roles':roles,'images':images,'frame_table':frames,'native_segments':segments,'scope':'Separate groups/pages/roles are not time-adjacent. Native segment IDs identify actual consecutive frames. ROI pair is one source time. Display interpolation adds no source detail.'}
 def budget(self):
  return {'operations_used':len(self.operations),'operations_remaining':LIMITS['max_operations']-len(self.operations),'image_count':len(self.images),'image_slots_remaining':LIMITS['max_images']-len(self.images),'batches_used':len(self.batches),'batches_remaining':LIMITS['max_tool_batches']-len(self.batches),'native_frames_used':sum(len(s['frame_ids']) for op in self.operations for s in op['native_segments']), 'pre_checkpoint_reserve_active':not self.checkpoint_passed, 'reserved_images':0 if self.checkpoint_passed else LIMITS['reserve_images'], 'reserved_operations':0 if self.checkpoint_passed else LIMITS['reserve_operations']}
 def collect(self,args,call_id):
  assert len(self.batches)<LIMITS['max_tool_batches']
  output=[];images=[];errors=[]
  for q in args['operations']:
   try:
    self.validate(q)
    key=lambda x:{k:v for k,v in x.items() if k not in ['question','dimensions','follow_up_to']}
    old=next((o for o in self.operations if key(o['request'])==key(q)),None)
    if old:output.append({'reused_operation_id':old['operation_id'],'note':'Use existing IDs and pixels; duplicate request not rendered again.'});continue
    ni,nn=self.estimate(q);b=self.budget()
    reserve=not self.checkpoint_passed
    assert b['operations_remaining']>(LIMITS['reserve_operations'] if reserve else 0),'Retain operations for post-checkpoint follow-up; call review_dimensions'
    assert ni<=b['image_slots_remaining']-(LIMITS['reserve_images'] if reserve else 0),'Retain image slots for post-checkpoint follow-up; shorten window or call review_dimensions'
    assert nn+b['native_frames_used']<=LIMITS['max_native_frames']-(LIMITS['reserve_native_frames'] if reserve else 0),'Retain native frames for post-checkpoint follow-up'
    assert ni<=b['image_slots_remaining'],'Image budget: shorten windows or reuse existing frames'
    assert nn+b['native_frames_used']<=LIMITS['max_native_frames'],'Native-frame budget exhausted'
    op=self.build(q,f'T{len(self.operations)+1:02d}');self.operations.append(op)
    self.frames.update({f['frame_id']:f for f in op['frame_table']});self.images+=op['images'];images+=op['images'];output.append(op)
   except (AssertionError,KeyError,ValueError,TypeError) as e:errors.append({'request':q,'error':str(e)})
  packet={'batch_number':len(self.batches)+1,'call_id':call_id,'global_observation':args['global_observation'],'open_questions':args['open_questions'],'evidence_updates':args.get('evidence_updates',[]),'evidence':output,'errors':errors}
  self.batches.append(packet);packet['budget']=self.budget();
  from temporal_policy import temporal_summary
  packet['temporal_coverage']=temporal_summary(self);
  dump(self.path/f'batch_{len(self.batches)}.json',packet);self.persist();return packet,images
 def persist(self):
  dump(self.path/'state.json',{'sample_id':self.sid,'tag':self.tag,'operations':self.operations,'batches':self.batches,'frame_table':list(self.frames.values()),'images':self.images,'budget':self.budget()})
