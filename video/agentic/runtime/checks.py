"""Validate stated evidence/score consistency; never infer pixels or change scores."""
def output_ids_errors(ids,table,label):
 errors=[]
 if not ids:errors.append(label+': cite observed OUTPUT evidence')
 for fi in ids:
  if fi not in table:errors.append(label+': unknown frame '+fi)
  elif table[fi]['role']!='OUTPUT':errors.append(label+': source must be OUTPUT')
 return errors

def geometry_errors(checks,table,final=True):
 errors=[]
 if final and not checks:return ['R7: record an actual object/feature check, including an explicit unresolved scope if necessary']
 for g in checks:
  if not g['object'].strip() or not g['features'] or not g['visibility_and_correspondence'].strip():errors.append('R7: identify object, structural features and actual correspondence')
  if g['verdict']!='unresolved':
   errors+=output_ids_errors(g['view_a_ids'],table,'R7 view A')
   errors+=output_ids_errors(g['view_b_ids'],table,'R7 view B')
   a={table[x]['time_s'] for x in g['view_a_ids'] if x in table};b={table[x]['time_s'] for x in g['view_b_ids'] if x in table}
   if len(a|b)<2:errors.append('R7: same-frame context/ROI is not a second state')
  else:
   for fi in g['view_a_ids']+g['view_b_ids']:
    if fi not in table or table[fi]['role']!='OUTPUT':errors.append('R7 unresolved: cite only actual OUTPUT observations')
  if not g['relation'].strip() or not g['alternative_explanation'].strip():errors.append('R7: state observed relation and alternative explanation')
 return errors

def assessment_errors(j,session):
 table=session.frames;errors=[];facts={f['id']:f for f in j['facts']}
 for d,v in j['dimensions'].items():
  cited=[facts[x] for x in set(v['fact_ids']+v['counter_fact_ids']) if x in facts]
  allowed={x for f in cited for ids in f['evidence'].values() for x in ids}
  # Explicit per-dimension citations also directly support its written basis.
  # A source citation need not be duplicated in the shared fact registry.
  if set(v['evidence_ids'])-set(table):errors.append(d+': direct evidence references unseen source frames')
  if v['score'] is not None and not v['evidence_ids']:errors.append(d+': direct evidence projection is empty')
  if d.startswith('R') and v['score'] is not None:
   roles={table[x]['role'] for x in v['evidence_ids'] if x in table}
   if not {'REF','OUTPUT'}<=roles:errors.append(d+': direct reference evidence needs REF and OUTPUT')
  if d.startswith('Q'):
   if v['score'] is not None:errors+=output_ids_errors(v['evidence_ids'],table,d)
   for f in cited:
    if f['constraint_source']!='output_quality' or f['evidence']['REF'] or f['evidence']['IMAGE']:errors.append(d+': '+f['id']+' mixes reference/task compliance into quality facts; separate the OUTPUT quality observation using existing pixels')
   if d in ['Q1','Q2'] and v['score'] is not None:
    segs=[s for o in session.operations for s in o['native_segments']]
    if not any(s['role']=='OUTPUT' and len(s['frame_ids'])>=3 and len(set(s['frame_ids'])&set(v['evidence_ids']))>=2 for s in segs):errors.append(d+': direct quality evidence needs endpoints from an actual native chain')
 from preservation_checks import preservation_errors
 for pd in ['R6','R7']:errors+=preservation_errors(pd,j['dimensions'][pd],table)
 errors+=geometry_errors(j['geometry_checks'],table)
 r7=j['dimensions']['R7']['score'];gs=j['geometry_checks']
 if r7==5 and any(g['verdict']=='contradiction' for g in gs):errors.append('R7: cannot acknowledge a confirmed structural contradiction and score 5; reconcile interpretation, do not mechanically change score')
 if r7==5 and not any(g['verdict']=='consistent' for g in gs):errors.append('R7: 5 needs actual positive structural correspondence, not only unresolved geometry')
 profile=j['q3_profile'];q3=j['dimensions']['Q3'];projected=set(q3['evidence_ids'])
 for name in ['whole_frame_impression','salient_subject_quality','target_medium_basis','style_realization']:
  if not profile[name].strip():errors.append('Q3: missing perceptual readout '+name)
 errors+=output_ids_errors(profile['whole_frame_evidence_ids'],table,'Q3 whole frame')
 if not any(x in table and table[x]['role']=='OUTPUT' and table[x]['kind']!='CROP' for x in profile['whole_frame_evidence_ids']):errors.append('Q3: overall appearance must cite actual whole-frame OUTPUT, not only crop')
 from q3_calibration import calibration_errors,high_band_consistency_errors
 errors+=calibration_errors(profile,table,session.b['payload'])
 errors+=high_band_consistency_errors(q3['score'],profile)

 for item in profile['materials']+profile['boundaries']:
  errors+=output_ids_errors(item['evidence_ids'],table,'Q3 profile')
  # The Q3-specific profile is itself explicit judge-authored evidence.
  # Validate its source rather than require duplicate identifiers in two lists.
 if q3['score'] is not None and q3['score']>=4:
  errors+=output_ids_errors(profile['integration_evidence_ids'],table,'Q3 integration')
  if not profile['materials'] or not profile['integration_relation'].strip():errors.append('Q3 high band needs explicit positive materials and integration')
 # Occurrence/extent is not perceptual severity. No ceiling derived from extent alone.
 from dimension_policy import POLICY
 for d,v in j['dimensions'].items():
  if d not in POLICY:continue
  expected={x[0] for x in POLICY[d]['subdimensions']};cs=v.get('subdimension_checks',[])
  if {c['subdimension_id'] for c in cs}!=expected or len(cs)!=len(expected):errors.append(d+': preserve every defined subdimension observation exactly once')
  for c in cs:
   fs=[table[x] for x in c['evidence_ids'] if x in table]
   if set(c['evidence_ids'])-set(table):errors.append(d+': subdimension cites unseen evidence')
   if c['status'] not in ['unknown','not_applicable']:
    if d.startswith('R') and not {'REF','OUTPUT'}<={f['role'] for f in fs}:errors.append(d+': subdimension finding requires REF + OUTPUT')
    if d.startswith('Q') and (not fs or any(f['role']!='OUTPUT' for f in fs)):errors.append(d+': subdimension must use OUTPUT evidence')
   if c['status'] in ['minor_deviation','major_deviation','critical_failure'] and v['score']==5:errors.append(d+': confirmed subdimension deviation conflicts with 5; reconcile its attribution and impact')
   if d=='R6' and c['importance']=='core' and c['status'] in ['major_deviation','critical_failure'] and (v['score'] or 0)>3.5:errors.append(d+': confirmed decisive core failure cannot be diluted above 3.5')
 from temporal_policy import q2_errors
 from l1_integration import l1_errors
 errors+=l1_errors(j['dimensions']['L1'],session.b['payload'],table)
 errors+=q2_errors(j['dimensions']['Q2'],session)
 return errors
