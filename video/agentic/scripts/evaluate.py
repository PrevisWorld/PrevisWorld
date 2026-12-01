#!/usr/bin/env python3
"""Prepare and score white-model-conditioned videos."""
from pathlib import Path
import sys,os,argparse,json,concurrent.futures,collections,traceback,time,shutil,fcntl
ROOT=Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('command',choices=['doctor','run','prepare','status','verify'])
 p.add_argument('--manifest',type=Path,help='Input manifest')
 p.add_argument('--data-dir',type=Path,help='Directory for relative media and contract paths; defaults to the manifest directory')
 p.add_argument('--run-dir',type=Path,required=True)
 p.add_argument('--workers',type=int,default=32)
 p.add_argument('--prepare-workers',type=int,default=4)
 p.add_argument('--case-limit',type=int)
 p.add_argument('--shard-index',type=int,default=0)
 p.add_argument('--num-shards',type=int,default=1)
 p.add_argument('--generate-contracts',action='store_true')
 p.add_argument('--retry-errors',action='store_true')
 a=p.parse_args();a.run_dir=a.run_dir.expanduser().resolve()
 if a.command in ['run','prepare'] and a.manifest is None:p.error('--manifest is required for run/prepare')
 if a.manifest is not None:a.manifest=a.manifest.expanduser().resolve()
 if a.data_dir is not None:a.data_dir=a.data_dir.expanduser().resolve()
 elif a.manifest is not None:a.data_dir=a.manifest.parent
 assert a.workers>0 and a.prepare_workers>0 and a.num_shards>0 and 0<=a.shard_index<a.num_shards
 os.environ['V2V_RUN_DIR']=str(a.run_dir);sys.path.insert(0,str(ROOT/'runtime'))
 from common import read,dump,digest,OUT,MODEL,EFFORT
 from platform_config import FFMPEG,FFPROBE,FONT
 from export_scores import export_scores,verify_scores
 if a.command=='doctor':
  from PIL import ImageFont
  ImageFont.truetype(FONT,14)
  report={'python':sys.version.split()[0],'ffmpeg':shutil.which(FFMPEG),'ffprobe':shutil.which(FFPROBE),'curl':shutil.which('curl'),'font':FONT,'judge_configured':all(os.environ.get(x) for x in ('JUDGE_BASE_URL','JUDGE_API_KEY','JUDGE_MODEL')),'model':MODEL,'effort':EFFORT}
  print(json.dumps(report,indent=2,ensure_ascii=False));assert all(report[x] for x in ['ffmpeg','ffprobe','curl']);return
 if a.command=='status':
  report=export_scores();report['stop_requested']=(OUT/'STOP_REQUESTS').exists()
  print(json.dumps(report,ensure_ascii=False));return
 if a.command=='verify':
  print(json.dumps(verify_scores(),ensure_ascii=False));return
 OUT.mkdir(parents=True,exist_ok=True)
 with (OUT/'.batch.lock').open('a+') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:raise SystemExit('Another scheduler owns this run directory; use a distinct --run-dir for each shard')
  assert not (OUT/'STOP_REQUESTS').exists(),'STOP_REQUESTS exists; remove it explicitly when ready to resume'
  if a.command=='run' or a.generate_contracts:
   assert all(os.environ.get(x) for x in ('JUDGE_BASE_URL','JUDGE_API_KEY','JUDGE_MODEL')),'Set JUDGE_BASE_URL, JUDGE_API_KEY and JUDGE_MODEL'
  source=read(a.manifest);assert source.get('format')=='v2v-samples'
  cases=collections.OrderedDict()
  seen=set()
  for s in source['samples']:
   assert s['id'] not in seen and all(c.isalnum() or c in '_-.' for c in s['id']);seen.add(s['id'])
   cases.setdefault(s['source_case'],[]).append(s)
  labels=source.get('model_order',[])
  assert len(labels)==len(set(labels)),'Duplicate model labels in model_order'
  items=list(cases.items())
  if a.case_limit is not None:assert a.case_limit>0;items=items[:a.case_limit]
  items=[v for i,v in enumerate(items) if i%a.num_shards==a.shard_index];assert items,'Empty shard'
  samples=[];case_work=[]
  for cid,rs in items:
   assert len({s['model_label'] for s in rs})==len(rs),'Duplicate model output in case '+cid
   if labels:
    assert {s['model_label'] for s in rs}<=set(labels),'Case has undeclared model label'
    rs=sorted(rs,key=lambda s:labels.index(s['model_label']))
   assert all(s['media']['REF']==rs[0]['media']['REF'] for s in rs),'Case REF identity mismatch'
   prepared=[]
   for s in rs:
    t={k:v for k,v in s.items() if k not in ['media','contract_path','contract_sha256','prompt']}
    for k,default in [('category','unspecified'),('level','unspecified'),('source','unspecified'),('scene',cid),('title',cid),('pipeline_mode','native_full_clip'),('seam_times_s',[])]:t.setdefault(k,default)
    t['contract_path']='contracts/'+s['id']+'.json'
    t['media']={r:'media/'+s['id']+'/'+r+Path(s['media'][r]['path']).suffix for r in ['REF','OUTPUT']}
    t['media']['images']=['media/'+s['id']+'/image_'+str(i).zfill(3)+Path(x['path']).suffix for i,x in enumerate(s['media'].get('images',[]))]
    samples.append(t);prepared.append(t)
   case_work.append((cid,rs,prepared))
  manifest={'samples':samples,'selection':source.get('selection',{'missing_cells':[]}), 'input_manifest_sha256':digest(source),'shard_index':a.shard_index,'num_shards':a.num_shards}
  if (OUT/'manifest.json').exists():assert read(OUT/'manifest.json')==manifest,'Run inputs changed; choose a new --run-dir'
  else:dump(OUT/'manifest.json',manifest)
  shutil.copy2(ROOT/'docs/RUBRIC.md',OUT/'rubric.md')
  from run import run,freeze
  if a.command=='run':freeze()
  from server_io import prepare_case
  failures=[];evalfs={};prepared=0
  def save_status():
   status=export_scores()
   status.update({'prepared_cases':prepared,'preparation_errors':failures,'updated_at':time.time()})
   dump(OUT/'status.json',status);print(json.dumps(status,ensure_ascii=False),flush=True)
  def enqueue(ss,pool):
   for s in ss:
    record=OUT/f'runs/{s["id"]}_main1.json'
    if record.exists() and read(record).get('status')=='complete':continue
    if record.exists() and read(record).get('status')=='error' and not a.retry_errors:continue
    if not (OUT/'STOP_REQUESTS').exists():evalfs[pool.submit(run,s,'main1')]=s['id']
  with concurrent.futures.ThreadPoolExecutor(max_workers=a.prepare_workers) as prep, concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as ev:
   pfs={prep.submit(prepare_case,originals,prepared_samples,a.data_dir,a):cid for cid,originals,prepared_samples in case_work}
   while pfs or evalfs:
    done,_=concurrent.futures.wait([*pfs,*evalfs],timeout=10,return_when=concurrent.futures.FIRST_COMPLETED)
    for f in done:
     if f in pfs:
      cid=pfs.pop(f)
      try:
       ss=f.result();prepared+=1
       if a.command=='run':enqueue(ss,ev)
      except Exception as e:failures.append({'case':cid,'error':repr(e)});traceback.print_exc()
     else:
      sid=evalfs.pop(f)
      try:f.result()
      except Exception as e:failures.append({'sample_id':sid,'error':repr(e)});traceback.print_exc()
      export_scores()
    if done:save_status()
  export_scores()
  save_status()
  if failures:raise SystemExit(2)
  if a.command=='run' and any(not (OUT/f'runs/{s["id"]}_main1.json').exists() or read(OUT/f'runs/{s["id"]}_main1.json').get('status')!='complete' for s in samples):raise SystemExit(2)
if __name__=='__main__':main()
