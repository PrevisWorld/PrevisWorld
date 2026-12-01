"""Source-backed task materiality and temporally distributed observations.

No score transformation is performed here.
"""

L1_GUIDE = '\nL1 assesses source-prompt task intent and valid constraints. Principal subjects, complete actions, necessary causal and participant relations, and functional outcomes are essential. Local shape, cropping, small background objects, and micro-actions are usually supporting. A completed principal task with supporting deviations can score 4; below 4 requires an actual core functional loss. Unknowns are neither automatically penalized nor counted as passes.\n'

Q2_GUIDE = '\nKeep all four Q2 checks and one score, using OUTPUT only. To reduce location bias, locate the principal activity stages from the whole-clip overview, then inspect consecutive native frames with window at separated representative stages. Long clips should cover different activities rather than repeatedly enlarging one motion. One temporal_sweep can return several short native-frame windows, continuous within each and separated by explicit gaps. It helps localization and coverage; it is neither playback nor automatic grading.\n\nRetain representative normal windows as well as suspected abnormal ones. For a concern, use sequence or a wider window to inspect before, during, and after the change, and check explanations such as a normal start, stop, held pose, camera motion, edit, or exposure adaptation. Ordinary walking may vary in speed; action-phase changes are not technical stalls. Identical source frames may reflect a reasonable held pose, while changing source frames alone do not prove smooth motion. Do not misread overview sampling intervals, pages, or switching images as video frame skips.\n\nIn temporal_review, record the actual continuous windows, the most informative observation, plausible normal explanations, and the range to which the finding can be generalized. Consistent evidence across stages can support a stable conclusion; one window supports only its own range. Coverage does not automatically lower or cap a score. Gather missing evidence when possible; retain limitations if the budget prevents it. Grade anomalies by strength and sustained effect on ordinary viewing, not anomaly count, statistical peaks, or number of sampled windows. A high score requires affirmative stability and progression evidence.\n'

def revise(policy):
    p = policy['L1']
    p['boundary'] = L1_GUIDE.strip()
    p['anchors'][3] = 'The principal task remains recognizable and some main actions are completed, but a decisive objective is confirmed unmet, or an important process/relation has a conspicuous gap affecting acceptance.'
    p['anchors'][4] = 'Principal task identity, actions, participant relations, and required outcomes hold, with no conspicuous nontrivial main-task error; limited supporting requirements remain unmet.'
    p['half_example'] = '3.5: principal task relations remain, but an explicit requirement has a conspicuous, nontrivial, limited gap. 4.5: the core is complete, with only negligible supporting-detail deviations. Partial failure of a parent goal does not automatically impose a ceiling.'
    policy['Q2']['boundary'] += '\n' + Q2_GUIDE.strip()
    return policy
def temporal_summary(session):
    spans=[]
    for op in session.operations:
        for seg in op['native_segments']:
            if seg['role']!='OUTPUT' or len(seg['frame_ids'])<3:continue
            ts=[session.frames[x]['time_s'] for x in seg['frame_ids']]
            spans.append({'operation_id':op['operation_id'],'start_s':min(ts),'end_s':max(ts),
                          'frames':len(ts),'kind':op['request']['kind']})
    # Union duration describes observations, never a proxy for quality.
    merged=[]
    for s in sorted(spans,key=lambda x:x['start_s']):
        if merged and s['start_s']<=merged[-1][1]:merged[-1][1]=max(merged[-1][1],s['end_s'])
        else:merged.append([s['start_s'],s['end_s']])
    return {'output_native_windows':spans,'distinct_time_intervals':merged,
            'observed_native_duration_s':sum(b-a for a,b in merged),
            'note':'Observed coverage only; not a quality score, frame-skipping detector or full-video playback.'}

def q2_errors(v, session):
    errors=[];t=v['temporal_review'];ops={o['operation_id']:o for o in session.operations}
    for k in ['representative_operation_ids','suspect_operation_ids']:
        for oid in t[k]:
            if oid not in ops or not any(s['role']=='OUTPUT' and len(s['frame_ids'])>=3 for s in ops[oid]['native_segments']):
                errors.append('Q2: temporal review must cite an actual OUTPUT native chain operation')
    for k in ['phase_selection','progression_vs_pose','normal_alternatives','generalization_limit']:
        if not t[k].strip():errors.append('Q2: missing '+k)
    return errors
