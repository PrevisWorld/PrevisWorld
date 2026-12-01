from common import *
from protocol import SYSTEM,TOOLS,COLLECT,SUBMIT,RUBRIC
from evidence import EvidenceSession
from workflow import Workflow
from audit import audit,resolve_source_aliases,normalize_derived_metadata
from api import api
from codec import wire_text
import argparse,traceback,fcntl

def image_content(images):return [{'type':'local_image','path':x['path'],'sha256':x['sha256']} for x in images]
def compact_packet(packet):
 p=copy.deepcopy(packet)
 p['frame_table']=[]
 for op in p['evidence']:
  if 'images' in op:op.pop('images')
  p['frame_table'].extend(op.pop('frame_table',[]))
  for r in op.get('roles',{}).values():r.pop('pages',None)
 return p
def run(sample,tag='main1'):
 assert tag=='main1','Only one complete assessment session is supported'
 # Prevent two new processes from charging for the same sample/tag at once.
 p=OUT/'.locks'/f'{sample["id"]}_{tag}.lock';p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('a+') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  return _run(sample,tag)
def _run(sample,tag='main1'):
 sid=sample['id'];dest=OUT/f'runs/{sid}_{tag}.json'
 if dest.exists() and read(dest).get('status')=='complete':return read(dest)
 started=time.time();record={'sample_id':sid,'tag':tag,'status':'running','started_at':started,'model_calls':[]}
 dump(dest,record)
 try:
  session=EvidenceSession(sample,tag);session.persist();workflow=Workflow(session)
  record['contract_sha256']=sha(OUT/sample['contract_path']);record['acceptance_contract_sha256']=digest(session.b['payload']['acceptance_contract'])
  messages=[{'role':'user','content':[{'type':'input_text','text':wire_text({**session.b['payload'],'phase':'One complete 11-dimension assessment. First select actual tools from the overview; do not score yet.','budget':session.budget()})}]+image_content(session.b['images'])}]
  submitted=None;repair_used=False
  for turn in range(LIMITS['max_model_responses']):
   allowed=workflow.policy(turn,repair_used)
   defs=[workflow.checkpoint_tool(turn) if t['name']=='review_dimensions' else t for t in TOOLS if t['name'] in allowed]
   choice={'type':'function','name':allowed[0]} if len(allowed)==1 else 'required'
   response=api(f'{sid}_{tag}_turn{turn+1}',SYSTEM,messages,defs,choice,max_tokens=49152)
   record['model_calls'].append(response['_run']);messages.extend(response['output'])
   calls=[x for x in response['output'] if x['type']=='function_call'];assert len(calls)==1,'Expected exactly one tool function per response'
   call=calls[0];args=json.loads(call['arguments'])
   assert call['name'] in allowed,'Unexpected workflow transition'
   if call['name']=='collect_evidence':
    update_errors=workflow.record_updates(args['evidence_updates'],'tool_readout')
    packet,imgs=session.collect(args,call['call_id'])
    packet['readout_errors']=update_errors
    workflow.events.append({'type':'collect','after_batch':len(session.batches),'operation_ids':[o.get('operation_id',o.get('reused_operation_id')) for o in packet['evidence']],'questions':args['open_questions']});workflow.persist()
    messages.append({'type':'function_call_output','call_id':call['call_id'],'output':wire_text(compact_packet(packet))})
    messages.append({'role':'user','content':[{'type':'input_text','text':'The above is actual evidence returned by the tools. Record observed facts first. Continue evidence collection for specific questions or review each dimension with review_dimensions. After additional evidence, update the review before scoring all 11 dimensions together. Do not treat operation errors or unsampled moments as video defects, and do not invent problems for normal evidence.'}]+image_content(imgs)})
   elif call['name']=='review_dimensions':
    feedback=workflow.checkpoint(args)
    messages.append({'type':'function_call_output','call_id':call['call_id'],'output':json.dumps(feedback,ensure_ascii=False)})
   else:
    assert call['name']=='submit_assessment' and workflow.can_submit();raw_args=copy.deepcopy(args);args,aliases=resolve_source_aliases(args,session);args,derived=normalize_derived_metadata(args)
    from provenance_normalize import normalize_quotes,partition_reference_projection_errors
    args,quote_normalizations=normalize_quotes(args,session.b['payload']);check=audit(args,session)
    from checks import assessment_errors
    check['errors']+=assessment_errors(args,session)
    check['strict_errors']=list(check['errors'])
    check['errors'],check['shared_reference_context_notes']=partition_reference_projection_errors(check['errors'],args,session.frames)
    dump(OUT/f'assessments/{sid}_{tag}_turn{turn+1}.json',{'judgment':args,'raw_judgment':raw_args,'source_aliases':aliases,'derived_metadata_repairs':derived,'quote_span_normalizations':quote_normalizations,'audit':check})
    if aliases:record.setdefault('source_aliases',[]).extend(aliases)
    if derived:record.setdefault('derived_metadata_repairs',[]).extend(derived)
    if check['errors']:
     assert not repair_used and turn<LIMITS['max_model_responses']-1,check['errors']
     repair_used=True
     messages.append({'type':'function_call_output','call_id':call['call_id'],'output':json.dumps({'accepted':False,'errors':check['errors'],'instruction':'Repair citations, structure, or statements about missing evidence. No new pixels have been supplied; do not mechanically change scores to pass checks. Cite complete, actual native-frame IDs and do not invent evidence.'},ensure_ascii=False)})
    else:submitted=args;record['audit']=check;break
   dump(dest,record);dump(OUT/f'transcripts/{sid}_{tag}.json',messages)
  assert submitted is not None,'No accepted full assessment'
  record.update(status='complete',judgment=submitted,budget=session.budget(),loop_path=str(session.path.relative_to(OUT)),workflow_path=str((session.path/'workflow.json').relative_to(OUT)),accepted_checkpoint_id=workflow.checkpoints[-1]['checkpoint_id'],elapsed_s=round(time.time()-started,2),completed_at=time.time(),format_repair=repair_used)
  dump(dest,record);dump(OUT/f'transcripts/{sid}_{tag}.json',messages)
  print('COMPLETE',sid,tag,{d:v['score'] for d,v in submitted['dimensions'].items()},flush=True)
 except Exception as e:
  record.update(status='error',error=repr(e),elapsed_s=round(time.time()-started,2));dump(dest,record);traceback.print_exc()
 return record
def freeze():
 for n,v in [('judge.txt',SYSTEM),('rubric.txt',RUBRIC)]:
  p=OUT/'protocols'/n;p.parent.mkdir(parents=True,exist_ok=True)
  if p.exists():assert p.read_text()==v,'Frozen protocol changed; choose a new run directory'
  else:p.write_text(v)
 p=OUT/'protocols/tools.json'
 if p.exists():assert read(p)==TOOLS
 else:dump(p,TOOLS)
 dump(OUT/'config.json',{'sessions_per_video':1,'model':MODEL,'effort':EFFORT,'rubric_sha256':hashlib.sha256(RUBRIC.encode()).hexdigest(),'score_free_checkpoint_required':True,'limits':LIMITS})
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--samples',nargs='*');ap.add_argument('--tag',default='main1');ap.add_argument('--workers',type=int,default=4);a=ap.parse_args();samples=setup();freeze();samples=[s for s in samples if not a.samples or s['id'] in a.samples]
 with concurrent.futures.ThreadPoolExecutor(max_workers=a.workers) as pool:list(pool.map(lambda s:run(s,a.tag),samples))
 from export_scores import export_scores
 export_scores()
