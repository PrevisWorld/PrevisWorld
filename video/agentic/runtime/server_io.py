"""Resolve local evaluation inputs."""
from common import *

def checked_relative(value):
 p=Path(value)
 assert not p.is_absolute() and '..' not in p.parts,'Expected a safe relative path'
 return p

def local_path(value,data_dir):
 assert isinstance(value,str) and value and '://' not in value,'Expected a local file path'
 path=Path(value).expanduser()
 return (path if path.is_absolute() else data_dir/path).resolve()

def resolve_media(spec,data_dir):
 assert isinstance(spec,dict) and isinstance(spec.get('path'),str)
 source=local_path(spec['path'],data_dir)
 assert source.is_file(),str(source)
 return source

def attach(source,relative):
 dest=OUT/checked_relative(relative);dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.is_symlink():assert dest.resolve()==source.resolve(),'Media link target changed';return
 assert not dest.exists(),'Media destination already exists: '+str(dest)
 dest.symlink_to(source)

def fps_step(path):
 from platform_config import FFPROBE
 p=subprocess.run([FFPROBE,'-v','error','-select_streams','v:0','-show_entries','stream=avg_frame_rate','-of','json',str(path)],capture_output=True,text=True,check=True)
 a,b=json.loads(p.stdout)['streams'][0]['avg_frame_rate'].split('/')
 return float(b)/float(a)

def generate_contract(prompt,duration,frame_step):
 """Compile a shared contract from the source prompt before scoring."""
 from prepare_contracts import INSTRUCTION,TOOL,validate
 from api import api
 key=digest({'prompt':prompt,'duration':duration,'frame_step':frame_step,'instructions':INSTRUCTION,'tool':TOOL})
 cache=OUT/'contract_preparation'/f'{key}.json'
 with LOCKS['contract:'+key]:
  if cache.exists():parsed=read(cache)['contract']
  else:
   messages=[{'role':'user','content':[{'type':'input_text','text':json.dumps({'user_prompt':prompt,'source_duration_s':duration},ensure_ascii=False)}]}]
   for turn in range(2):
    response=api('contract_'+key[:20]+('_repair' if turn else ''),INSTRUCTION,messages,[TOOL],{'type':'function','name':'submit_contract'},max_tokens=49152)
    call=next(x for x in response['output'] if x['type']=='function_call');parsed=json.loads(call['arguments'])
    try:validate(parsed,prompt,duration)
    except (AssertionError,KeyError,ValueError):
     if turn:raise
     dump(cache.with_name(key+'_invalid.json'),parsed);messages.extend(response['output']);messages.append({'type':'function_call_output','call_id':call['call_id'],'output':'Repair verbatim quotations, unique IDs, valid times, and fields. Preserve task semantics without adding or deleting requirements.'});continue
    dump(cache,{'contract':parsed,'source_duration_s':duration,'prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest(),'no_output_pixels_or_scores_supplied':True});break
   else:raise RuntimeError('Contract preparation failed')
  validate(parsed,prompt,duration)
 items=[]
 for g in parsed['goals']:
  for p in g['parents']:
   for a in p['atoms']:items.append({**a,'goal_id':g['goal_id'],'source_id':p['parent_id'],'source_quote':p['source_quote'],'core':g['core'],'split_fraction':1/len(p['atoms'])})
 timing=parsed['timing']
 tc={'mode':timing['mode'],'source_quotes':timing['source_quotes'],'target_cuts_s':sorted(set(c['time_s'] for c in timing['cuts'])),'target_cut_quotes':timing['cuts'],'target_duration_s':duration,'frame_step_s':frame_step,'frame_precision_basis':'native frame interval of the shared reference video; no output pixels or scores used','explicit_tolerance_s':timing['explicit_tolerance_s'],'staged_tolerance_policy':'max(2*frame_step, min(0.5, 0.1*shorter_adjacent_target_shot))','user_prompt_sha256':hashlib.sha256(prompt.encode()).hexdigest()}
 return {'user_prompt':prompt,'brief':parsed['brief'],'legitimate_effects':parsed['legitimate_effects'],'entity_legend':parsed['entity_legend'],'shared_contract':items,'action_units':parsed['action_units'],'source_duration_s':duration,'temporal_contract':tc,'excluded_requirements':parsed['excluded_requirements'],'acceptance_contract':parsed['acceptance_contract'],'task_roles_frozen':True,'contract_interpretation':{'version':'task-intent','source':'complete original V2V Prompt','L1_scope':'acceptance_contract freezes purpose-level roles; shared_contract is source indexing, not L1 grading weights','no_original_human_intent_claim':True}}

def prepare_case(originals,samples,data_dir,args):
 assert len(originals)==len(samples) and originals
 assert not (OUT/'STOP_REQUESTS').exists(),'Stopped before input preparation'
 assert all(o['media']['REF']==originals[0]['media']['REF'] for o in originals),'Case reference differs across outputs'
 assert all(o['media'].get('images',[])==originals[0]['media'].get('images',[]) for o in originals),'Case reference images differ across outputs'
 for original,sample in zip(originals,samples):
  for role in ['REF','OUTPUT']:
   src=resolve_media(original['media'][role],data_dir);attach(src,sample['media'][role])
  for spec,relative in zip(original['media'].get('images',[]),sample['media']['images']):
   attach(resolve_media(spec,data_dir),relative)
 has_contract=[bool(s.get('contract_path')) for s in originals]
 assert all(has_contract) or not any(has_contract),'Supply a shared contract for every output in a case, or generate it once'
 if all(has_contract):
  cos=[]
  for orig in originals:
   cp=local_path(orig['contract_path'],data_dir);co=read(cp)
   from l1_contracts import validate_acceptance
   validate_acceptance(co['acceptance_contract'],co['user_prompt']);cos.append(co)
  assert all(co==cos[0] for co in cos),'Outputs in one case must share one source contract'
  contract=cos[0]
  assert all(o.get('prompt',contract['user_prompt'])==contract['user_prompt'] for o in originals),'Frozen contract Prompt differs from manifest'
 else:
  assert args.generate_contracts,'Missing frozen contract; use --generate-contracts for new source-only preparation'
  assert originals[0].get('prompt') and all(o.get('prompt')==originals[0]['prompt'] for o in originals),'Case Prompt mismatch'
  duration=source_meta(OUT/samples[0]['media']['REF'])['duration_s']
  step=fps_step(OUT/samples[0]['media']['REF'])
  contract=generate_contract(originals[0]['prompt'],duration,step)
 for s in samples:
  dest=OUT/s['contract_path']
  if dest.exists():assert read(dest)==contract,'Frozen run contract changed'
  else:dump(dest,contract)
 return samples
