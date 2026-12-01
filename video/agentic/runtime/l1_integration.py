"""Task-consequence checks for the shared-fact schema.

No score computation or transformation. Contradictions return to the same judge.
"""
GUIDE="\nScore L1 only against the LG/E goals in acceptance_contract. G/I/P in shared_contract index the source and do not determine essential status for L1. Provide exactly one goal_coverage record per LG and use E-type unmet_requirement_ids to identify actual gaps; do not score each atom. score_driver_requirement_ids includes the positive requirements and confirmed gaps that actually determine the anchor. L1 facts use the shared facts structure and cite LG/E in contract_ids; Q facts and other dimension rules are unchanged.\nIn goal_coverage, record achieved, actual_gap, task_consequence, and impact=none/supporting/important/core_failure/unresolved. Only important/core_failure fills consequence_test with core_requirement_ids, failed_function, counterfactual_if_detail_changed, and not_just_wording; for other impacts use empty arrays/strings. Below 4 requires an actual core functional consequence. Do not invent consequences to satisfy format validation.\nA complete principal task with conspicuous supporting deviations can score 4; only negligible deviations support 4.5; full execution of the task and meaningful supporting requirements supports 5. Do not automatically increase scores. Unknowns are neither failures nor passes. Prioritize evidence for key questions; supporting deviations need not all be investigated individually. This does not alter temporal/spatial evidence requirements in other dimensions.\nRecord equivalent realizations in L1.equivalent_realizations and diagnostic_only differences in L1.diagnostic_differences; do not include diagnostic differences as L1 penalties. Keep the four subdimensions as nonnumeric observations in subdimension_checks. importance cannot override a frozen requirement's task_role. Poor geometry or image quality does not automatically constitute instruction failure.\n"

def install_schema(dim,obj,arr,T,SS):
    goal=obj({'goal_id':T,'status':{'type':'string','enum':['fulfilled','partial','fail','unobserved']},
        'achieved':T,'actual_gap':T,'unmet_requirement_ids':SS,'evidence_ids':SS,'task_consequence':T,
        'impact':{'type':'string','enum':['none','supporting','important','core_failure','unresolved']},
        'consequence_test':obj({'core_requirement_ids':SS,'failed_function':T,'counterfactual_if_detail_changed':T,'not_just_wording':T})})
    dim['properties']['goal_coverage']=arr(goal)
    extra={'score_driver_requirement_ids':SS,
        'equivalent_realizations':arr(obj({'requirement_id':T,'observation':T,'why_equivalent':T,'evidence_ids':SS})),
        'diagnostic_differences':arr(obj({'requirement_id':T,'observation':T,'why_not_scored':T,'evidence_ids':SS}))}
    dim['properties'].update(extra);dim['required'].extend(extra)
    return dim

def l1_errors(v,payload,table):
    errors=[];co=payload['acceptance_contract'];goals={g['goal_id']:g for g in co['goals']}
    reqs={r['requirement_id']:{**r,'goal_id':g['goal_id']} for g in co['goals'] for r in g['requirements']}
    def refs(ids,need_output=False):
        if set(ids)-set(table):errors.append('L1: unknown source frames')
        if need_output and not any(f in table and table[f]['role']=='OUTPUT' for f in ids):errors.append('L1: confirmed task judgment needs OUTPUT evidence')
    records=v['goal_coverage'];important=[]
    if len(records)!=len(goals) or {g['goal_id'] for g in records}!=set(goals):errors.append('L1: cover every frozen LG goal exactly once')
    for g in records:
        refs(g['evidence_ids'],g['status']!='unobserved');ids=g['unmet_requirement_ids']
        if any(i not in reqs or reqs[i]['goal_id']!=g['goal_id'] for i in ids):errors.append('L1: unmet E requirements must belong to frozen goal')
        if any(reqs.get(i,{}).get('mode')=='diagnostic_only' for i in ids):errors.append('L1: diagnostic-only detail cannot be an acceptance gap')
        if g['impact'] in ['supporting','important','core_failure']:
            if not ids or not g['actual_gap'].strip() or not g['task_consequence'].strip() or g['status'] not in ['partial','fail']:errors.append('L1: confirmed gap needs actual requirements, failure and consequence')
        if g['impact'] in ['important','core_failure']:
            ct=g['consequence_test'];core=ct['core_requirement_ids']
            if not core or any(k not in reqs or reqs[k]['task_role']!='essential' for k in core):errors.append('L1: important impact needs frozen purpose-level core requirement; support details cannot be promoted')
            if not set(core).issubset(ids):errors.append('L1: consequence core IDs must be actually unmet requirements')
            if any(not ct[k].strip() for k in ['failed_function','counterfactual_if_detail_changed','not_just_wording']):errors.append('L1: explain actual failed function and counterfactual, not only textual mismatch')
            important.append(g)
    if v['score'] is not None:
        refs(v['evidence_ids'],True)
        if not v['score_driver_requirement_ids'] or set(v['score_driver_requirement_ids'])-set(reqs):errors.append('L1: score drivers need frozen E requirements')
        if any(reqs.get(i,{}).get('mode')=='diagnostic_only' for i in v['score_driver_requirement_ids']):errors.append('L1: diagnostic-only requirement cannot drive score')
        if v['score']<4 and not important:errors.append('L1: Below4 requires confirmed important core task consequence, not support quantity')
        if v['score']>=4 and important:errors.append('L1: reconcile confirmed important core gap with score4 or above; no automatic score change')
    for x in v['equivalent_realizations']:
        refs(x['evidence_ids'],True)
        if reqs.get(x['requirement_id'],{}).get('mode') not in ['binding','supporting','flexible_realization'] or not reqs.get(x['requirement_id'],{}).get('allowed_variations'):errors.append('L1: equivalence needs pre-authorized variation')
    for x in v['diagnostic_differences']:
        refs(x['evidence_ids'])
        if reqs.get(x['requirement_id'],{}).get('mode')!='diagnostic_only':errors.append('L1: diagnostic difference needs a diagnostic-only requirement')
    return list(dict.fromkeys(errors))
