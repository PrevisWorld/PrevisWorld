import base64,bisect,concurrent.futures,json,math,os,shutil,subprocess,time
from fractions import Fraction
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from .api import API
from .common import *
from .validate import validate_observer_report, validate_base_score

def prepare_contracts(items,base,run,api):
    """Compile all roles from text alone, before any video observation or rating."""
    contracts={};shared={}
    for c in items:
        check_stop(run);prompt=c['prompt'];key=digest_text(prompt);folder=Path(run)/'contract_compilation'/key
        if c.get('contract_path'):
            original=read(resolve(c['contract_path'],base,Path(run)/'source_cache'))
            validate_contract(original,prompt)
            con={k:original[k] for k in ('core_groups','support_policy','outside_scope')}
            con['source']='supplied_contract'
        elif key in shared:con=shared[key]
        else:
            cache=folder/'contract.json'
            if cache.exists():con=read(cache)
            else:
                policy=(PACKAGE/'protocols/base/contract_compiler.txt').read_text(encoding='utf-8')
                inp={'prompt':prompt,'task':'t2v','scope':'Only independently stated video content and specifications; unprovided reference matching and editable project delivery outside scope'}
                sig={'model':scorer_model(),'reasoning_effort':'xhigh','instructions':policy,'inputs':inp,'prompt_sha256':key,'stage':'source_only_contract_compilation'}
                body={'model':scorer_model(),'instructions':policy,'input':[{'role':'user','content':[{'type':'input_text','text':'Return the required JSON object.\n'+json.dumps(inp,ensure_ascii=False)}]}],'reasoning':{'effort':'xhigh'},'max_output_tokens':8000,'store':False,'stream':True,'text':{'format':{'type':'json_object'}}}
                con=api.call(folder,sig,body,'scorer');validate_contract(con,prompt)
                con={k:con[k] for k in ('core_groups','support_policy','outside_scope')}
                con['source']='compiled_from_text'
                freeze(cache,con)
        validate_contract(con,prompt)
        role_signature=canonical({k:con[k] for k in ('core_groups','support_policy','outside_scope')})
        if key in shared and canonical({k:shared[key][k] for k in ('core_groups','support_policy','outside_scope')})!=role_signature:
            raise ValueError('Same Prompt has conflicting supplied contracts; resolve before scoring')
        shared[key]=con;contracts[c['id']]=con
        freeze(Path(run)/'source_contracts'/f"{c['id']}.json",{'prompt':prompt,'prompt_sha256':key,**con})
    return contracts

def sample_indices(times):
    if not times or not all(math.isfinite(x) for x in times) or times[-1]<times[0]:raise ValueError('Invalid video timestamps')
    n=len(times);overview=set()
    for i in range(int(times[-1]*2)+1):
        t=i*.5;j=bisect.bisect_left(times,t)
        candidates={min(j,n-1),max(j-1,0)}
        overview.add(min(candidates,key=lambda k:(abs(times[k]-t),k)))
    overview.add(n-1)
    return sorted(overview),sorted({round(j*(n-1)/7) for j in range(8)})

def probe_video(path):
    exe=os.environ.get('FFPROBE_BIN','ffprobe')
    probe=json.loads(subprocess.check_output([exe,'-v','error','-show_streams','-show_format','-of','json',str(path)]))
    videos=[s for s in probe['streams'] if s['codec_type']=='video'];assert videos,'No video stream'
    if len(videos)!=1:raise ValueError('Exactly one video stream is required')
    v=videos[0];audio=sum(s['codec_type']=='audio' for s in probe['streams'])
    pts=json.loads(subprocess.check_output([exe,'-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(path)]))
    times=[float(f['best_effort_timestamp_time']) for f in pts['frames']]
    fps=float(Fraction(v['avg_frame_rate']))
    if not math.isfinite(fps) or fps<=0:raise ValueError('Invalid FPS')
    meta={'duration_seconds':float(v.get('duration') or probe['format']['duration']),'fps':fps,'frame_count':len(times),'width':v['width'],'height':v['height'],'codec':v['codec_name'],'audio_tracks':audio,'container_format_name':probe['format']['format_name'],'container_major_brand':probe['format'].get('tags',{}).get('major_brand'),'file_extension':Path(path).suffix.lower()}
    return probe,times,meta

def prepare(c,source_con,base,run):
    run=Path(run);cid=c['id'];alias='clip_'+digest_text('base/'+cid)[:16];check_stop(run)
    source=resolve(c['video_path'],base,run/'source_cache')
    ext=Path(c['video_path']).suffix.lower() or '.mp4';video=run/'media'/(cid+ext);video.parent.mkdir(exist_ok=True)
    if video.exists():assert sha(video)==sha(source),'Frozen video differs'
    else:shutil.copy2(source,video)
    identity={'video_sha256':sha(video),'prompt_sha256':c['prompt_sha256'],'source_contract_sha256':digest_text(canonical(source_con)),'protocols':policy_hashes()}
    freeze(run/'prepared'/f'{cid}.identity.json',identity)
    pp=run/'prepared'/f'{cid}.json'
    if pp.exists():
        prepared=read(pp)
        assert prepared['alias']==alias,'Cached anonymous ID changed'
        for v in prepared['views']:assert sha(run/v['path'])==v['sha256'],'Cached image changed'
        assert sha(run/prepared['observer_video'])==prepared['observer_video_sha256']
        return prepared
    probe,times,meta=probe_video(video);overview,detail=sample_indices(times)
    dump(run/'probes'/f'{cid}.json',{'probe':probe,'frame_timestamps':times})
    folder=run/'evidence'/cid;native=folder/'frames';native.mkdir(parents=True,exist_ok=True)
    wanted=sorted(set(overview+detail));filter_path=folder/'select_filter.txt'
    filter_path.write_text('select='+"'"+'+'.join(f'eq(n,{f})' for f in wanted)+"'")
    ffmpeg=os.environ.get('FFMPEG_BIN','ffmpeg')
    # -vsync 2 is the VFR mode supported by FFmpeg 4.4 as well as newer releases.
    subprocess.run([ffmpeg,'-v','error','-threads','2','-i',str(video),'-filter_script:v',str(filter_path),'-vsync','2','-q:v','2','-y',str(native/'selected_%05d.jpg')],check=True)
    frames={}
    for i,f in enumerate(wanted,1):
        p=native/f'f{f:05d}.jpg';(native/f'selected_{i:05d}.jpg').replace(p);frames[f]=p
    font=ImageFont.truetype(os.environ['T2V_FONT'],18) if os.environ.get('T2V_FONT') else ImageFont.load_default(size=18)
    views=[]
    for page,start in enumerate(range(0,len(overview),16),1):
        indices=overview[start:start+16];canvas=Image.new('RGB',(1536,((len(indices)+3)//4)*242),'#17202b');draw=ImageDraw.Draw(canvas)
        for j,f in enumerate(indices):
            im=Image.open(frames[f]).convert('RGB');im.thumbnail((384,216));x=(j%4)*384;y=(j//4)*242
            draw.text((x+5,y+3),f'{alias} f{f:05d}  t={times[f]:.3f}s',fill='white',font=font)
            canvas.paste(im,(x+(384-im.width)//2,y+26+(216-im.height)//2))
        p=folder/f'overview_{page:02d}.jpg';canvas.save(p,quality=95,subsampling=0)
        views.append({'id':f'O{page:02d}','path':str(p.relative_to(run)),'sha256':sha(p),'kind':'uniform_2fps_contact_sheet','frame_indices':indices,'timestamps':[times[f] for f in indices]})
    for j,f in enumerate(detail,1):
        p=frames[f];views.append({'id':f'D{j:02d}','path':str(p.relative_to(run)),'sha256':sha(p),'kind':'full_resolution_single_frame','frame_indices':[f],'timestamps':[times[f]]})
    observer_video=run/'observer_inputs'/f'{cid}.mp4';observer_video.parent.mkdir(exist_ok=True)
    subprocess.run([ffmpeg,'-v','error','-threads','2','-i',str(video),'-an','-vf','scale=960:-2','-vsync','0','-c:v','libx264','-preset','fast','-crf','23','-threads','2','-y',str(observer_video)],check=True)
    converted=json.loads(subprocess.check_output([os.environ.get('FFPROBE_BIN','ffprobe'),'-v','error','-select_streams','v:0','-show_entries','frame=best_effort_timestamp_time','-of','json',str(observer_video)]))
    ct=[float(f['best_effort_timestamp_time']) for f in converted['frames']]
    assert len(ct)==len(times) and max(abs(a-b) for a,b in zip(ct,times))<.00001,'Transport timing changed'
    facts={k:meta[k] for k in ('duration_seconds','fps','frame_count','width','height','codec')}
    con={'case_id':alias,'task':'t2v','prompt':c['prompt'],'scope_authorization':'Text-verifiable video output only; reference alignment and editable project delivery are outside this scope.',**source_con,'audio_tracks':meta['audio_tracks'],'media_facts':facts}
    freeze(run/'contracts'/f'{cid}.json',con)
    prepared={'id':cid,'alias':alias,'name':c.get('name',cid),'labels':c.get('labels',{}),'video_path':str(video.relative_to(run)),'video_sha256':sha(video),'prompt_sha256':c['prompt_sha256'],'contract':str((run/'contracts'/f'{cid}.json').relative_to(run)),'metadata':meta,'views':views,'observer_video':str(observer_video.relative_to(run)),'observer_video_sha256':sha(observer_video),'transport_max_pts_difference_s':max(abs(a-b) for a,b in zip(ct,times))}
    dump(pp,prepared);return prepared

def observer_request(p,run):
    run=Path(run);cid=p['alias'];con=read(run/p['contract']);policy=(PACKAGE/'protocols/base/observer.txt').read_text(encoding='utf-8')
    inp={'case_id':cid,'source_prompt':con['prompt'],'outside_scope':con['outside_scope'],'media_facts':p['metadata'],'input_description':'960px video re-encode; original PTS and frame count retained; internal API sampling unknown'}
    sig={'model':observer_model(),'reasoning_effort':'high','max_tokens':16000,'instructions':policy,'inputs':inp,'video_path':p['observer_video'],'video_sha256':p['observer_video_sha256'],'source_video_sha256':p['video_sha256'],'video_fps_requested':p['metadata']['fps']}
    body={'model':observer_model(),'reasoning_effort':'high','max_tokens':16000,'stream':False,'messages':[{'role':'user','content':[{'type':'text','text':policy+'\n'+json.dumps(inp,ensure_ascii=False)},{'type':'video_url','video_url':{'url':'data:video/mp4;base64,'+base64.b64encode((run/p['observer_video']).read_bytes()).decode(),'fps':p['metadata']['fps']}}]}]}
    return sig,body

def scorer_request(p,observer,run):
    run=Path(run);policy=(PACKAGE/'protocols/base/scorer.txt').read_text(encoding='utf-8')+'\n\n'+(PACKAGE/'protocols/base/rubric.md').read_text(encoding='utf-8')
    inp={'case_id':p['alias'],'source_contract':read(run/p['contract']),'metadata':p['metadata'],'report':observer,'static_view_manifest':[{k:v for k,v in x.items() if k not in ('path','sha256')} for x in p['views']],'audio_scope':'Score video V1–V7 only; audio and silence requirements excluded.'}
    sig={'model':scorer_model(),'reasoning_effort':'xhigh','max_output_tokens':20000,'instructions':policy,'inputs':inp,'static_images':p['views'],'report_sha256':digest_text(canonical(observer))}
    content=[{'type':'input_text','text':'Return the required JSON object.\n'+json.dumps(inp,ensure_ascii=False)}]
    for v in p['views']:
        path=run/v['path'];assert sha(path)==v['sha256']
        content.extend([{'type':'input_text','text':f"Static reference image {v['id']}；PTS {v['timestamps']}"},{'type':'input_image','image_url':'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode(),'detail':'high'}])
    body={'model':scorer_model(),'instructions':policy,'input':[{'role':'user','content':content}],'reasoning':{'effort':'xhigh'},'max_output_tokens':20000,'store':False,'stream':True,'text':{'format':{'type':'json_object'}}}
    return sig,body

def evaluate_prepared(p,run,api):
    cid=p['id'];alias=p['alias'];run=Path(run);op=run/'observer'/cid/'result.json';sp=run/'scorer'/cid/'result.json'
    observer=read(op) if op.exists() else None
    osig,obody=observer_request(p,run)
    if observer is not None:freeze(op.parent/'request_signature.json',{**osig,'endpoint':api.endpoint})
    if observer is None:
        observer=validate_observer_report(api.call(op.parent,osig,obody,'observer'),alias,read(run/p['contract'])['prompt'],p['metadata']['duration_seconds']);dump(op,observer)
    else:validate_observer_report(observer,alias,read(run/p['contract'])['prompt'],p['metadata']['duration_seconds'])
    sig,body=scorer_request(p,observer,run)
    if sp.exists():
        # Confirm cached rating was made with the identical inputs and policy.
        freeze(sp.parent/'request_signature.json',{**sig,'endpoint':api.endpoint});r=read(sp)
    else:r=api.call(sp.parent,sig,body,'scorer')
    validate_base_score(r,alias,observer,p['views'],p['metadata'],read(run/p['contract']))
    if not sp.exists():dump(sp,r)
    return r

def execute(items,base,run,concurrency=6,prepare_only=False):
    api=API(run)
    if not prepare_only and not api.endpoint:
        raise ValueError('Set EVAL_API_BASE_URL before video observer/scorer calls')
    contracts=prepare_contracts(items,base,run,api);errors={};started=time.time()
    def one(c):
        p=prepare(c,contracts[c['id']],base,run)
        if not prepare_only:evaluate_prepared(p,run,api)
        print('PREPARED' if prepare_only else 'DONE',c['id'],flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
        fs={pool.submit(one,c):c['id'] for c in items}
        for f in concurrent.futures.as_completed(fs):
            try:f.result()
            except Exception as e:errors[fs[f]]=str(e);print('ERROR',fs[f],str(e),flush=True)
    dump(Path(run)/'STATUS.json',{'requested':[c['id'] for c in items],'prepare_only':prepare_only,'errors':errors,'elapsed_s':round(time.time()-started,2)})
    return errors
