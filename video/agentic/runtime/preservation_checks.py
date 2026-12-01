"""Check a judge's explicit preservation claims; do not infer pixels or scores."""
from r67_policy import DEGREES

def preservation_errors(d,v,table):
    errors=[];checks=v.get('preservation_checks',[]);score=v['score']
    if score is None:return errors
    if not checks or not v.get('target_selection_basis','').strip():
        errors.append(d+': identify actual reference/task-driven preservation targets and selection basis')
    confirmed=[];positive=[]
    for c in checks:
        for k in ['target','feature_relation','selection_basis','observation','alternatives']:
            if not c[k].strip():errors.append(d+': missing preservation '+k)
        fs=[table[x] for x in c['evidence_ids'] if x in table]
        if len(fs)!=len(c['evidence_ids']):errors.append(d+': preservation cites unseen frame')
        if c['outcome'] in ['preserved','deviation']:
            if not {'REF','OUTPUT'}<={f['role'] for f in fs}:errors.append(d+': preservation finding requires actual REF + OUTPUT')
            if len({f['time_s'] for f in fs if f['role']=='OUTPUT'})<2:errors.append(d+': persistence requires distinct observed OUTPUT states, not same-frame crop')
        if c['outcome']=='deviation':
            confirmed.append(c)
            if c['degree']=='none':errors.append(d+': confirmed deviation needs explicit perceptual/relational degree')
        elif c['degree']!='none':errors.append(d+': unknown or preserved target cannot be assigned defect degree')
        if c['outcome']=='preserved':positive.append(c)
    degrees=[DEGREES.index(c['degree']) for c in confirmed]
    stated=DEGREES.index(v['deviation_level'])
    maximum=max(degrees,default=0)
    if stated!=maximum:errors.append(d+': reconcile overall deviation degree with confirmed target observations; no automatic score edit')
    # Meaning is supplied by the judge, not inferred from subcheck counts.
    if score>=4 and maximum>=DEGREES.index('noticeable'):
        errors.append(d+': 4+ conflicts with confirmed obvious/hard-to-ignore deviation; resolve interpretation and impact')
    if score>=4.5 and maximum>=DEGREES.index('slight'):
        errors.append(d+': 4.5 permits only negligible harmless deviation; resolve interpretation and impact')
    if score==5 and confirmed:errors.append(d+': 5 conflicts with confirmed relevant deviation')
    if score==5 and not positive:errors.append(d+': 5 needs actual positive preservation, not only unknown targets')
    if score<5 and not confirmed:
        errors.append(d+': deduction needs an observed relevant deviation, not unobservability alone')
    return errors
