"""Deterministic evidence and checkpoint routing; never changes quality scores."""
from common import *
from protocol import REVIEW
from audit import schema_check

class Workflow:
 def __init__(self,session):
  self.session=session;self.events=[];self.read_operations=set();self.checkpoints=[]
 def persist(self):
  dump(self.session.path/'workflow.json',{'events':self.events,'read_operations':sorted(self.read_operations),'checkpoints':self.checkpoints})
 def _updates(self,updates):
  errors=[];accepted=[];ops={o['operation_id']:o for o in self.session.operations}
  for u in updates:
   local=[]
   if not u['finding'].strip() or not u['operation_ids']:local.append('Evidence update requires an observed finding and operation IDs')
   for fi in u['evidence_ids']:
    if fi not in self.session.frames:local.append('Unknown observed frame '+fi)
   for oid in u['operation_ids']:
    if oid not in ops:local.append('Unknown operation '+oid)
    elif not set(u['evidence_ids']) & {f['frame_id'] for f in ops[oid]['frame_table']}:local.append(oid+': update must cite an actually returned frame from this operation')
   if local:errors+=local
   else:accepted.append(u)
  return accepted,errors
 def record_updates(self,updates,event_type):
  accepted,errors=self._updates(updates)
  for u in accepted:self.read_operations.update(u['operation_ids'])
  self.events.append({'type':event_type,'after_batch':len(self.session.batches),'updates':accepted,'errors':errors})
  self.persist();return errors
 def checkpoint(self,args):
  errors=[]
  try:schema_check(args,REVIEW['parameters'])
  except AssertionError as e:errors.append(str(e))
  if not errors:
   errors+=self.record_updates(args['evidence_updates'],'checkpoint_readout')
   unread={o['operation_id'] for o in self.session.operations}-self.read_operations
   if unread:errors.append('Summarize actual findings for returned operations: '+', '.join(sorted(unread)))
   for d,c in args['dimension_checks'].items():
    ids=c['evidence_ids'];frames=[self.session.frames[f] for f in ids if f in self.session.frames]
    if len(frames)!=len(ids):errors.append(d+': checkpoint contains unknown frame IDs')
    if not c['observation'].strip():errors.append(d+': missing observed summary')
    if c['status']!='not_applicable':
     if not any(f['role']=='OUTPUT' for f in frames):errors.append(d+': needs actual OUTPUT evidence')
     if d.startswith('R') and not any(f['role']=='REF' for f in frames):errors.append(d+': needs REF and OUTPUT evidence')
     if d.startswith('Q') and any(f['role']!='OUTPUT' for f in frames):errors.append(d+': quality checks must use OUTPUT evidence only')
    if c['status'] in ['needs_followup','limited'] and not c['open_question'].strip():errors.append(d+': state the concrete open question/limit')
   for a in args['attribution_checks']:
    if set(a['applies_to']) & set(a['excluded_from']):errors.append('Attribution applies/excludes overlap')
    if any(fi not in self.session.frames for fi in a['evidence_ids']):errors.append('Attribution contains unknown frame IDs')
   from checks import geometry_errors
   errors+=geometry_errors(args['geometry_checks'],self.session.frames,final=False)
   needs=[d for d,c in args['dimension_checks'].items() if c['status']=='needs_followup']
   if needs and args['next_action']!='collect_more':errors.append('Resolve follow-up state or explicitly mark its actual limit before submitting: '+', '.join(needs))
  if not errors:self.session.checkpoint_passed=True
  cp={'checkpoint_id':f'C{len(self.checkpoints)+1:02d}','after_batch':len(self.session.batches),'accepted':not errors,'checks':args,'errors':errors}
  self.checkpoints.append(cp);self.events.append({'type':'checkpoint','checkpoint_id':cp['checkpoint_id'],'after_batch':cp['after_batch'],'accepted':cp['accepted']});self.persist()
  return {'checkpoint_id':cp['checkpoint_id'],'accepted':cp['accepted'],'errors':errors,'can_submit':self.can_submit(),'budget':self.session.budget(),'instruction':'This is a provenance/coverage check, not a grade. Follow concrete remaining questions or submit independent dimension scores; never invent defects or lower scores to satisfy checks.'}
 def can_submit(self):
  if not self.checkpoints:return False
  c=self.checkpoints[-1]
  return c['accepted'] and c['after_batch']==len(self.session.batches) and c['checks']['next_action'] in ['ready_to_score','score_with_limits']
 def can_collect(self,turn):
  b=self.session.budget()
  accepted_batches={c['after_batch'] for c in self.checkpoints if c['accepted']}
  return (b['batches_remaining']>0 and b['operations_remaining']>0 and b['image_slots_remaining']>0
          and turn<LIMITS['max_model_responses']-3
          and len(accepted_batches)<LIMITS['max_review_checkpoints'])
 def checkpoint_tool(self,turn):
  tool=copy.deepcopy(REVIEW)
  if not self.can_collect(turn):
   p=tool['parameters']['properties']
   p['next_action']['enum']=['ready_to_score','score_with_limits']
   for d in p['dimension_checks']['properties'].values():
    d['properties']['status']['enum']=['ready','limited','not_applicable']
   tool['description']+=' This session has no remaining evidence-collection budget. Mark unresolved issues limited and retain actual limitations; choose ready_to_score or score_with_limits. Do not treat unobserved content as a defect or falsely claim resolution. This review does not output scores.'
  return tool
 def policy(self,turn,repair=False):
  if repair:return ['submit_assessment']
  can_collect=self.can_collect(turn)
  if not self.session.operations and can_collect:return ['collect_evidence']
  if not self.checkpoints and len(self.session.batches)>=2:return ['review_dimensions']
  if self.checkpoints and not self.checkpoints[-1]['accepted']:return ['review_dimensions']
  if self.checkpoints:
   c=self.checkpoints[-1]
   if c['after_batch']==len(self.session.batches) and c['checks']['next_action']=='collect_more':
    # A valid request for more pixels transitions to pixels, not another review
    # of the identical evidence. Closing schemas retain unresolved limitations.
    return ['collect_evidence'] if can_collect else ['review_dimensions']
  if not self.can_submit():
   options=['review_dimensions']
   if can_collect:options.insert(0,'collect_evidence')
   return options
  return (['collect_evidence'] if can_collect else [])+['submit_assessment']
