'Identity, contract, and result validation for original-reference scoring.'
import hashlib
import json
from pathlib import Path
from runtime.common import canonical, dump, freeze, read, sha

ROOT = Path(__file__).resolve().parents[1]
DIMS = [f'R{i}' for i in range(1, 6)]
POLICIES = ['rubric.md', 'source_observer.txt', 'contract_compiler.txt',
            'pair_observer.txt', 'scorer.txt']
DEFAULT_RELEASES = {'microscopic_texture', 'irrelevant_watermark', 'planning_marks'}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def protocols():
    return {n: sha(ROOT/'protocols/reference'/n) for n in POLICIES}


def source_input(case):
    # Do not send case names, paths, agents, levels, models, or existing scores to judges.
    return {k: case[k] for k in ('modality', 'source_task_text', 'delivery_prompt',
                                 'reference_sha256', 'reference_role', 'inheritance_policy')}


def contract_key(case):
    return digest({'source': source_input(case), 'protocols': protocols()})


def time_range(value, duration):
    # Model reports commonly round a media endpoint to two decimals. Accept
    # only that exact rounded endpoint within half a centisecond of the probed
    # duration; preserve the original claim and exact metadata in the record.
    def within_duration(v):
        return v <= duration + .001 or (
            abs(v - round(duration, 2)) < 1e-9 and 0 <= v-duration <= .005)
    require(isinstance(value, list) and len(value) == 2 and
            all(type(v) in (int, float) and 0 <= v and within_duration(v) for v in value)
            and value[0] <= value[1], 'Invalid evidence time range')


def validate_source(report, case, duration):
    require(report.get('modality') == case['modality'] and report.get('human_validated') is False,
            'Invalid source-report modality/human-validation status')
    claims = report.get('claims', [])
    require(claims and len({x['id'] for x in claims}) == len(claims), 'Missing or duplicate source claim ID')
    for c in claims:
        require(c.get('dimension') in DIMS and c.get('observation') and 'score' not in c,
                'Invalid source-observation claim')
        require(c.get('confidence') in ('high', 'medium', 'low'), 'Invalid confidence')
        time_range(c['time_range_s'], duration)
        if case['modality'] == 'I2C':
            require(c['dimension'] in DIMS[:3] and c['time_range_s'] == [0, 0]
                    and c['kind'] == 'image', 'A still image cannot establish subsequent dynamics')
        else:
            require(c['kind'] == 'video', 'V2C source report must come from video')
    return report


def validate_contract(contract, case, source_report):
    require(contract.get('modality') == case['modality'] and
            contract.get('human_validated') is False, 'Invalid contract modality/human-validation status')
    applicable = contract.get('applicable', {})
    require(set(applicable) == set(DIMS) and all(type(v) is bool for v in applicable.values()),
            'Contract must freeze applicability for all five dimensions')
    if case['modality'] == 'I2C':
        require(all(applicable[d] for d in DIMS[:3]) and
                not any(applicable[d] for d in DIMS[3:]), 'Only R1–R3 apply to I2C')
    refs = {c['id']: c for c in source_report['claims']}
    edits = contract.get('allowed_edits')
    require(isinstance(edits, list), 'Contract must freeze allowed_edits in advance; use an empty list when no edits are authorized')
    require(len({e['id'] for e in edits}) == len(edits), 'Duplicate edit ID')
    edit_by_id = {e['id']: e for e in edits}
    for edit in edits:
        require(edit.get('dimension') in DIMS and edit.get('source_quote')
                and edit['source_quote'] in case['delivery_prompt']
                and edit.get('before') and edit.get('after'), 'Edit needs verbatim delivery-prompt authorization and a target')
    releases = contract.get('released')
    require(isinstance(releases, list), 'Contract must list structured default releases')
    for release in releases:
        require(isinstance(release, dict) and release.get('aspect') in DEFAULT_RELEASES
                and release.get('basis') == 'protocol_default' and release.get('description'),
                'Nondefault releases require delivery-prompt authorization and must be included in allowed_edits')
    requirements = contract.get('requirements', [])
    require(requirements and len({c['id'] for c in requirements}) == len(requirements),
            'Missing or duplicate contract requirement ID')
    for c in requirements:
        require(c['dimension'] in DIMS and applicable[c['dimension']] and c.get('description')
                and c.get('importance') in ('core', 'support'), 'Invalid contract requirement')
        quote = c.get('source_quote', '')
        ids = c.get('source_claim_ids', [])
        require(bool(quote) or bool(ids), 'Contract requirement lacks source evidence')
        require(not quote or quote in case['source_task_text'] or quote in case['delivery_prompt'],
                'Contract quotation is not verbatim input text')
        require(set(ids) <= set(refs) and all(refs[i]['dimension'] == c['dimension'] for i in ids),
                'Contract cites a nonexistent or dimension-mismatched source claim')
        mode, edit_ids = c.get('mode'), c.get('edit_ids')
        require(mode in ('preserve', 'transform') and isinstance(edit_ids, list), 'Contract must freeze preservation or transformation mode')
        require(set(edit_ids) <= set(edit_by_id) and
                all(edit_by_id[e]['dimension'] == c['dimension'] for e in edit_ids), 'Requirement cites an invalid edit')
        require(bool(edit_ids) == (mode == 'transform'), 'Transformation requirements must cite authorized edits; preservation requirements cannot cite edits')
        scope = c.get('time_scope')
        if case['modality'] == 'I2C':
            require(scope in ('t0', 'full_video') and
                    (c['dimension'] == 'R1' or scope == 't0'), 'Only I2C R1 may extend to full-video identity checks')
            if scope == 'full_video':
                traits = c.get('identity_traits')
                require(c.get('subject_id') and isinstance(traits, list) and traits
                        and all(isinstance(t, str) and t.strip() for t in traits)
                        and c.get('visibility_policy') == 'when_visible', 'Full-video identity requirements need subject anchors and a visibility policy')
        else:
            require(scope == 'full_video', 'Invalid V2C contract time scope')
    require({c['dimension'] for c in requirements} == {d for d in DIMS if applicable[d]},
            'Applicable dimension has no requirements')
    require(all(any(c['dimension'] == d and c['importance'] == 'core' for c in requirements)
                for d in DIMS if applicable[d]), 'Every applicable dimension needs core requirements')
    if case['modality'] == 'I2C':
        require({c['time_scope'] for c in requirements if c['dimension'] == 'R1'
                 and c['importance'] == 'core'} == {'t0', 'full_video'},
                'I2C R1 must freeze both first-frame and full-video identity core requirements')
    require(isinstance(contract.get('conflicts'), list), 'Contract must list source-requirement conflicts')
    return contract


def validate_pair(report, contract, source_duration, output_duration):
    require(report.get('human_validated') is False, 'Do not claim human validation')
    expected_media = {'source_image' if contract['modality'] == 'I2C' else 'source_video', 'output_video'}
    observed_media = report.get('observed_media', [])
    require(len(observed_media) == 2 and set(observed_media) == expected_media, 'Paired observation must include the complete candidate video')
    observed_range = report.get('output_observed_range_s')
    time_range(observed_range, output_duration)
    require(abs(observed_range[0]) <= .001 and abs(observed_range[1]-output_duration) <= .001,
            'Full-candidate observation range not declared')
    claims = report.get('claims', [])
    require(claims and len({x['id'] for x in claims}) == len(claims), 'Missing or duplicate paired claim ID')
    reqs = {x['id']: x for x in contract['requirements']}
    covered = set()
    for c in claims:
        require(c.get('dimension') in DIMS and contract['applicable'][c['dimension']]
                and c.get('observation') and 'score' not in c, 'Invalid paired claim')
        ids = c.get('requirement_ids', [])
        require(ids and set(ids) <= set(reqs) and
                all(reqs[i]['dimension'] == c['dimension'] for i in ids), 'Paired claim cites an invalid requirement')
        covered.update(ids)
        require(c.get('confidence') in ('high', 'medium', 'low') and
                c.get('outcome') in ('preserved', 'partial', 'violated', 'uncertain'), 'Invalid observation status')
        time_range(c['source_time_range_s'], source_duration)
        time_range(c['output_time_range_s'], output_duration)
        if contract['modality'] == 'I2C':
            require(c['source_time_range_s'] == [0, 0], 'I2C source-image facts apply only at t=0')
            scopes = {reqs[i]['time_scope'] for i in ids}
            require(len(scopes) == 1, 'Report first-frame and full-video identity evidence separately')
            if scopes == {'t0'}:
                require(c['kind'] in ('image', 'image_video') and c['output_time_range_s'] == [0, 0],
                        'I2C first-frame layout/cinematography evidence cannot come from later frames')
            else:
                require(c['dimension'] == 'R1' and c['kind'] == 'image_video'
                        and c['output_time_range_s'][1] > 0, 'Full-video identity fidelity requires image-to-later-video evidence')
        else:
            require(c['kind'] == 'video', 'V2C requires paired video evidence')
    require({x['id'] for x in reqs.values() if x['importance'] == 'core'} <= covered,
            'Not all core requirements were observed')
    require({x['dimension'] for x in claims} == {d for d in DIMS if contract['applicable'][d]},
            'Not all applicable dimensions were observed')
    return report


def validate_score(result, cid, contract, pair, source, views, metadata):
    ratings = result.get('ratings', [])
    require(result.get('case_id') == cid and result.get('human_validated') is False,
            'Invalid score ID/human-validation status')
    require(len(ratings) == 5 and {r['dimension'] for r in ratings} == set(DIMS), 'Score exactly R1–R5')
    pc = {c['id']: c for c in pair['claims']}
    sc = {c['id']: c for c in source['claims']}
    allowed = {'pair_report': set(pc), 'source_report': set(sc),
               'images': {v['id'] for v in views}, 'metadata': set(metadata)}
    for r in ratings:
        dim, status = r['dimension'], r.get('status')
        require(status in ('scored', 'not_applicable', 'not_evaluable') and r.get('reason')
                and r.get('confidence') in ('high', 'medium', 'low'), 'Invalid scoring status')
        require((status == 'not_applicable') == (not contract['applicable'][dim]),
                'NA is inconsistent with the pre-frozen contract')
        pair_ids = []
        for evidence in r.get('evidence', []):
            kind, ids = evidence.get('source'), evidence.get('ids', [])
            require(kind in allowed and ids and set(ids) <= allowed[kind], 'Score cites nonexistent or empty evidence')
            if kind in ('pair_report', 'source_report'):
                claims = pc if kind == 'pair_report' else sc
                require(all(claims[i]['dimension'] == dim for i in ids), 'Score cites evidence from the wrong dimension')
            if kind == 'pair_report':
                pair_ids.extend(ids)
        if status == 'scored':
            require(type(r.get('score')) is int and 1 <= r['score'] <= 5
                    and r['score'] in r.get('plausible_scores', []) and pair_ids, 'Score lacks valid paired evidence')
            if contract['modality'] == 'V2C' and dim in ('R4', 'R5'):
                require(any(pc[i]['kind'] == 'video' for i in pair_ids), 'Dynamic score lacks video evidence')
            if contract['modality'] == 'I2C' and dim == 'R1':
                requirements = {c['id']: c for c in contract['requirements']}
                scopes = {requirements[rid]['time_scope'] for i in pair_ids for rid in pc[i]['requirement_ids']}
                require(scopes == {'t0', 'full_video'} and
                        any(pc[i]['kind'] == 'image_video' and pc[i]['output_time_range_s'][1] > 0
                            for i in pair_ids), 'R1 score must cite both first-frame and full-video identity video evidence')
        else:
            require(r.get('score') is None and not r.get('plausible_scores'), 'NA/NE scores must be null')
            if status == 'not_evaluable':
                require(r.get('ne_reason'), 'NE requires an explanation')
    active = [r for r in ratings if contract['applicable'][r['dimension']]]
    result['reference_mean'] = (sum(r['score'] for r in active)/len(active)
                                if active and all(r['status'] == 'scored' for r in active) else None)
    return result


def validate_record(record, case):
    """Validate a stored reference score and its source identity."""
    require(record.get('schema') == 'reference_record'
            and record.get('protocols') == protocols(), 'Reference-record protocol validation failed')
    require(record.get('source_case') == case['source_case'] and record.get('modality') == case['modality']
            and record.get('reference_sha256') == case['reference_sha256']
            and record.get('source_identity') == contract_key(case), 'Reference-record identity does not match source contract')
    meta = record['metadata']
    source = validate_source(record['source_report'], case, meta['source_duration_seconds'])
    contract = validate_contract(record['contract'], case, source)
    pair = validate_pair(record['pair_report'], contract, meta['source_duration_seconds'], meta['output_duration_seconds'])
    previous_mean = record['result'].get('reference_mean')
    result = validate_score(record['result'], record['alias'], contract, pair, source, record['views'], meta)
    require(result['reference_mean'] == previous_mean, 'Reference mean is inconsistent with applicable dimensions')
    return record
