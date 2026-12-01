"""Structural provenance checks, not automated proof of visual correctness."""
from common import *
from protocol import SUBMIT
from q3_policy import band as q3_band
def normalize_derived_metadata(j):
 result=copy.deepcopy(j);changes=[];v=result.get('dimensions',{}).get('Q3',{});s=v.get('score')
 if isinstance(s,(int,float)) and not isinstance(s,bool) and 1<=s<=5:
  band=q3_band(s)
  if v.get('q3_band')!=band:
   changes.append({'field':'Q3.q3_band','from':v.get('q3_band'),'to':band,'reason':'Derived display label from the unchanged numeric score; no score, fact, rationale or evidence changed.'});v['q3_band']=band
 return result,changes

def resolve_source_aliases(j,session):
 """Only repair an invalid carrier ID when that exact source frame was shown.
 The resulting citation retains the real carrier kind (never pretends native).
 """
 result=copy.deepcopy(j);changes=[]
 for f in result.get('facts',[]):
  for role,ids in f.get('evidence',{}).items():
   for i,fi in enumerate(ids):
    if fi in session.frames:continue
    m=re.fullmatch(r'T\d+_(REF|OUTPUT)_[NSF](\d+)',fi)
    if not m or m[1]!=role:continue
    choices=[x for x in session.frames.values() if x['role']==role and x.get('source_frame')==int(m[2]) and x.get('kind') in ['NATIVE','STATE','OVERVIEW','ROI_CONTEXT']]
    if not choices:continue
    choices.sort(key=lambda x:({'NATIVE':0,'STATE':1,'ROI_CONTEXT':2,'OVERVIEW':3}[x['kind']],x['frame_id']))
    new=choices[0];ids[i]=new['frame_id'];changes.append({'fact_id':f['id'],'invalid_carrier':fi,'actual_shown_carrier':new['frame_id'],'actual_kind':new['kind'],'source_frame':new['source_frame'],'time_s':new['time_s'],'reason':'Exact source frame already displayed; only carrier identifier changed, no new pixels or score edits.'})
 # Propagate the same documented exact-source carrier correction to the new
 # evidence projections. This never creates a crop or changes source pixels.
 aliases={x['invalid_carrier']:x['actual_shown_carrier'] for x in changes}
 def carry(value):
  if isinstance(value,list):return [aliases.get(x,x) if isinstance(x,str) else carry(x) for x in value]
  if isinstance(value,dict):return {k:carry(v) for k,v in value.items()}
  return value
 result=carry(result)
 return result,changes
def schema_check(x,s,path='$'):
 types=s.get('type');types=types if isinstance(types,list) else [types]
 match={'object':isinstance(x,dict),'array':isinstance(x,list),'string':isinstance(x,str),'number':isinstance(x,(int,float)) and not isinstance(x,bool),'null':x is None}
 assert any(match[t] for t in types),path+': wrong type'
 if 'enum' in s:assert x in s['enum'],path+': invalid enum'
 if isinstance(x,dict):
  assert set(x)==set(s['properties']),path+': unexpected/missing fields'
  for k,v in x.items():schema_check(v,s['properties'][k],path+'.'+k)
 if isinstance(x,list):
  for i,v in enumerate(x):schema_check(v,s['items'],path+f'[{i}]')

def audit(j,session):
 errors=[];notes=[]
 try:schema_check(j,SUBMIT['parameters'])
 except AssertionError as e:return {'errors':['schema: '+str(e)[:350]],'notes':[]}
 facts={f['id']:f for f in j['facts']};table=session.frames
 if len(facts)!=len(j['facts']):errors.append('Duplicate fact IDs')
 contract=session.b['payload']['shared_contract'];cids={x['item_id'] for x in contract};goals={x['goal_id'] for x in contract}
 # Action-unit IDs are also real, frozen input references. They are not
 # invented contract items and should not trigger a paid scoring repair.
 cids.update(x['unit_id'] for x in session.b['payload'].get('action_units',[]) if 'unit_id' in x)
 cids.update(goals)
 l1goals=session.b['payload']['acceptance_contract']['goals']
 cids.update(g['goal_id'] for g in l1goals)
 cids.update(r['requirement_id'] for g in l1goals for r in g['requirements'])
 cids.update(x['source_id'] for x in contract if 'source_id' in x)
 for f in facts.values():
  if not f['claim'].strip():errors.append(f['id']+': empty fact')
  for role,ids in f['evidence'].items():
   for fi in ids:
    if fi not in table:errors.append(f'{f["id"]}: unknown frame {fi}')
    elif table[fi]['role']!=role:errors.append(f'{f["id"]}: wrong source role {fi}')
  if set(f['contract_ids'])-cids:errors.append(f'{f["id"]}: invalid contract_ids {sorted(set(f["contract_ids"])-cids)}')
  if f['kind']=='uncertain' and f['severity']!='none':errors.append(f'{f["id"]}: uncertainty cannot be assigned defect severity')
 segments=[s for o in session.operations for s in o['native_segments']]
 usage=collections.Counter()
 for d,v in j['dimensions'].items():
  refs=set(v['fact_ids']+v['counter_fact_ids']);missing=refs-set(facts)
  if missing:errors.append(d+': unknown facts '+str(sorted(missing)))
  ff=[facts[k] for k in refs if k in facts]
  fids={fi for f in ff for ids in f['evidence'].values() for fi in ids};fs=[table[fi] for fi in fids if fi in table]
  if v['score'] is not None:
   if not ff or not any(f['role']=='OUTPUT' for f in fs):errors.append(d+': scored without OUTPUT facts')
   if d.startswith('R') and not any(f['role']=='REF' for f in fs):errors.append(d+': requires REF + OUTPUT evidence')
  for f in ff:
   if d not in f['dimensions']:notes.append(f'{d}: fact {f["id"]} is explicitly cited here; display metadata derives this membership from the actual citation.')
   usage[f['id']]+=1
  if d in ['Q1','Q2'] and v['score'] is not None:
   if not any(s['role']=='OUTPUT' and len(s['frame_ids'])>=3 and len(set(s['frame_ids'])&fids)>=2 for s in segments):errors.append(d+': cite endpoints within one actual OUTPUT native segment of >=3 viewed frames for dynamic assessment')
  if d=='R7' and v['score'] is not None:
   ts={f['time_s'] for f in fs if f['role']=='OUTPUT'}
   if len(ts)<2:errors.append('R7: needs two source times; same-frame crop is not another view')
   if v['score']<5 and not any(f['kind'] in ['defect','boundary'] and f['severity'] in ['minor','major','critical'] for f in ff):errors.append('R7: below 5 needs a confirmed dimension-specific deviation, including mild boundary; unknown is not a defect')
   notes.append('R7 view-information increment and geometry contradictions require semantic review; timestamps alone do not prove them.')
  if d=='L1':
   # L1 materiality validation uses exact goal-level source, observation and consequence.
   if {g['goal_id'] for g in v['goal_coverage']}-{g['goal_id'] for g in l1goals}:errors.append('L1: unknown goal IDs')
  if d=='Q3' and v['score'] is not None:
   s=v['score'];expected=q3_band(s)
   if v['q3_band']!=expected:errors.append('Q3: band does not match new anchors')
   if not v['target_style'].strip() or not v['quality_boundary'].strip():errors.append('Q3: needs target style and visible quality boundary')
   if s>=4:
    if len({f['time_s'] for f in fs if f['role']=='OUTPUT'})<2:errors.append('Q3: high band needs different times')
    if not any(f['kind']=='CROP' and f['role']=='OUTPUT' for f in fs):errors.append('Q3: high band needs actual crop cited with full-scene context')
  elif d!='Q3' and v['q3_band'] is not None:errors.append(d+': q3_band must be null')
 for fi,f in table.items():
  if f['role'] in session.metas:
   m=session.metas[f['role']]
   if f['source_sha256']!=m['sha256'] or abs(m['times'][f['source_frame']]-f['time_s'])>1e-7:errors.append('Invalid source metadata '+fi)
 return {'errors':errors,'notes':list(dict.fromkeys(notes)),'facts':len(facts),'facts_shared_across_dimensions':sum(v>1 for v in usage.values()),'fact_references':sum(usage.values()),'scored_dimensions':sum(v['score'] is not None for v in j['dimensions'].values())}
