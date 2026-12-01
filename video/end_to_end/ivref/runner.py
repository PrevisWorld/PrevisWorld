'Audit, source-contract compilation, and scoring for original references.'
import argparse
import base64
import json
import re
from pathlib import Path
from runtime.api import API
from runtime.common import check_stop, observer_model, resolve, run_lock, scorer_model
from .core import (DIMS, ROOT, contract_key, digest, dump, freeze, protocols, read, require,
                   sha, source_input, validate_contract, validate_pair, validate_score, validate_source)
from .media import prepare


def policy(name):
    return (ROOT/'protocols/reference'/name).read_text()


def media_parts(prepared, run, role, scorer=False):
    parts = []
    if not scorer and prepared.get('transport'):
        parts.append({'type': 'text', 'text': role+': native-speed video, with frame 0 as the time origin'})
        parts.append({'type': 'video_url', 'video_url': {
            'url': 'data:video/mp4;base64,'+base64.b64encode((run/prepared['transport']).read_bytes()).decode(),
            'fps': prepared['metadata']['fps']}})
        # Video establishes full-video identity; provide decoded frame 0 separately, without substituting approximate API start sampling.
        if role == 'OUTPUT':
            for view in prepared['views']:
                if view['id'].startswith('D') and view['timestamps'] == [0]:
                    path = run/view['path']
                    require(sha(path) == view['sha256'], 'Decoded frame-0 evidence has changed')
                    url = 'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()
                    parts.extend([{'type': 'text', 'text': role+'_'+view['id']+': decoded frame 0, t=0'},
                                  {'type': 'image_url', 'image_url': {'url': url}}])
                    break
    else:
        for view in prepared['views']:
            path = run/view['path']
            require(sha(path) == view['sha256'], 'Static evidence has changed')
            label = f"{role}_{view['id']}; actual seconds {view['timestamps']}"
            url = 'data:image/jpeg;base64,'+base64.b64encode(path.read_bytes()).decode()
            if scorer:
                parts.extend([{'type': 'input_text', 'text': label},
                              {'type': 'input_image', 'image_url': url, 'detail': 'high'}])
            else:
                parts.extend([{'type': 'text', 'text': label},
                              {'type': 'image_url', 'image_url': {'url': url}}])
    return parts


def request(api, folder, instructions, inputs, media=None, scorer=False):
    media = media or []
    # Request signatures include media hashes; group labels remain in local manifests only.
    signature = {'protocols': protocols(), 'instructions': instructions, 'inputs': inputs,
                 'model': scorer_model() if scorer else observer_model(),
                 'reasoning_effort': 'xhigh' if scorer else 'high',
                 'media': [{'role': role, 'source_sha256': p['source_sha256'],
                            'transport_sha256': p.get('transport_sha256'),
                            'views': [{k: v for k, v in x.items() if k != 'path'} for x in p['views']]}
                           for role, p, _ in media]}
    contents = [{'type': 'input_text' if scorer else 'text',
                 'text': ('Return the required JSON object.\n' if scorer else '') +
                         json.dumps(inputs, ensure_ascii=False)}]
    if scorer:
        signature['json_mode_user_prefix'] = 'Return the required JSON object.'
    for role, prepared, run in media:
        contents.extend(media_parts(prepared, run, role, scorer))
    if scorer:
        body = {'model': scorer_model(), 'instructions': instructions,
                'input': [{'role': 'user', 'content': contents}], 'reasoning': {'effort': 'xhigh'},
                'max_output_tokens': 18000, 'store': False, 'stream': True,
                'text': {'format': {'type': 'json_object'}}}
    else:
        contents.insert(0, {'type': 'text', 'text': instructions})
        body = {'model': observer_model(), 'reasoning_effort': 'high', 'max_tokens': 16000,
                'stream': False, 'messages': [{'role': 'user', 'content': contents}]}
    rp = folder/'result.json'
    if rp.exists():
        freeze(folder/'request_signature.json', {**signature, 'endpoint': api.endpoint})
        return read(rp)
    return api.call(folder, signature, body, 'scorer' if scorer else 'observer')


def source_media(case, base, run):
    path = resolve(case['reference_path'], base, run/'source_cache')
    return prepare(path, run, image=case['modality'] == 'I2C')


def compile_case(case, base, run, api):
    check_stop(run)
    key = contract_key(case)
    folder = run/'contracts'/key
    folder.mkdir(parents=True, exist_ok=True)
    freeze(folder/'source_identity.json', {'key': key, 'source': source_input(case), 'protocols': protocols()})
    sm = source_media(case, base, run)
    inp = {**source_input(case), 'source_metadata': sm['metadata']}
    report = request(api, folder/'source_observer', policy('source_observer.txt'), inp,
                     [('SOURCE', sm, run)])
    validate_source(report, case, sm['metadata']['duration_seconds'])
    freeze(folder/'source_observer/result.json', report)
    contract = request(api, folder/'compiler', policy('contract_compiler.txt')+'\n'+policy('rubric.md'),
                       {**inp, 'source_report': report}, scorer=True)
    validate_contract(contract, case, report)
    freeze(folder/'compiler/result.json', contract)
    frozen = {'source_identity': key, 'protocols': protocols(), 'contract': contract,
              'source_report': report, 'source_media': sm}
    freeze(folder/'frozen.json', frozen)
    return frozen


def frozen_contract(case, run):
    key = contract_key(case)
    p = run/'contracts'/key/'frozen.json'
    require(p.is_file(), 'Source contract is not frozen; prepare does not automatically call the compilation API')
    frozen = read(p)
    require(frozen['source_identity'] == key and frozen['protocols'] == protocols(), 'Frozen contract signature mismatch')
    validate_source(frozen['source_report'], case, frozen['source_media']['metadata']['duration_seconds'])
    validate_contract(frozen['contract'], case, frozen['source_report'])
    return frozen


def prepare_evaluation(row, case, base, run):
    check_stop(run)
    require(row['source_status'] == 'available', 'Output unavailable; do not record a low score')
    f = frozen_contract(case, run)
    # Verify original references before parsing candidates; outputs do not influence the contract.
    sm = source_media(case, base, run)
    out = resolve(row['generated_video_path'], base, run/'source_cache')
    om = prepare(out, run)
    alias = 'ref_'+digest({'source': f['source_identity'], 'output_sha256': om['source_sha256'],
                           'slot': row['id']})[:16]
    identity = {'id': row['id'], 'alias': alias, 'source_case': row['source_case'], 'code_agent': row['code_agent'],
                'level': row['level'], 'video_model': row['video_model'],
                'source_identity': f['source_identity'], 'reference_sha256': case['reference_sha256'],
                'generated_video_sha256': om['source_sha256'],
                'prompt_sha256': case['delivery_prompt_sha256'],
                'protocols': protocols()}
    freeze(run/'prepared'/f"{row['id']}.identity.json", identity)
    return f, sm, om, identity


def evaluate_row(row, case, base, run, api):
    f, sm, om, identity = prepare_evaluation(row, case, base, run)
    contract = f['contract']
    inp = {'case_id': identity['alias'], 'contract': contract,
           'source_metadata': sm['metadata'], 'output_metadata': om['metadata']}
    folder = run/'evaluations'/row['id']
    pair = request(api, folder/'pair_observer', policy('pair_observer.txt'), inp,
                   [('SOURCE', sm, run), ('OUTPUT', om, run)])
    validate_pair(pair, contract, sm['metadata']['duration_seconds'], om['metadata']['duration_seconds'])
    freeze(folder/'pair_observer/result.json', pair)
    sfps, ofps = sm['metadata']['fps'], om['metadata']['fps']
    meta = {'source_duration_seconds': sm['metadata']['duration_seconds'],
            'output_duration_seconds': om['metadata']['duration_seconds'], 'source_fps': sfps,
            'output_fps': ofps, 'duration_delta_seconds': om['metadata']['duration_seconds']-sm['metadata']['duration_seconds'],
            'timing_tolerance_seconds': max(.1, 1/sfps if sfps else 0, 1/ofps if ofps else 0)}
    views = [{**{k: v for k, v in x.items() if k not in ('path', 'sha256')}, 'id': role+'_'+x['id']}
             for role, p in [('SOURCE', sm), ('OUTPUT', om)] for x in p['views']]
    result = request(api, folder/'scorer', policy('scorer.txt')+'\n'+policy('rubric.md'),
                     {**inp, 'metadata': meta, 'source_report': f['source_report'], 'pair_report': pair,
                      'view_manifest': views}, [('SOURCE', sm, run), ('OUTPUT', om, run)], scorer=True)
    validate_score(result, identity['alias'], contract, pair, f['source_report'], views, meta)
    freeze(folder/'scorer/result.json', result)
    record = {**identity, 'schema': 'reference_record', 'modality': case['modality'], 'result': result,
              'result_sha256': sha(folder/'scorer/result.json'), 'pair_report': pair,
              'contract': contract, 'source_report': f['source_report'], 'views': views, 'metadata': meta}
    freeze(folder/'record.json', record)
    return record


def audit(manifest, base):
    protocols()
    cases = manifest['cases']
    require(len({c['source_case'] for c in cases}) == len(cases), 'Duplicate source case')
    by = {c['source_case']: c for c in cases}
    for c in cases:
        require(bool(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,95}', c['source_case'])), 'Invalid source case ID')
        require(c['modality'] in ('T2C', 'I2C', 'V2C'), 'Unknown modality')
        c['delivery_prompt_sha256'] = digest_text(c['delivery_prompt'])
        if c['modality'] == 'T2C':
            continue
        p = Path(c['reference_path'])
        p = p if p.is_absolute() else base/p
        require(p.is_file(), 'Original reference file missing')
        c['reference_sha256'] = sha(p)
        if c['modality'] == 'I2C':
            require(c['reference_role'] == {'type': 'first_frame', 'in_output': True, 't_output': 0.0},
                    'Unsupported I2C temporal role; cannot default to first frame')
    rows = manifest['evaluations']
    require(len({r['id'] for r in rows}) == len(rows), 'Duplicate evaluation ID')
    require(all(bool(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,95}', r['id'])) for r in rows),
            'Invalid evaluation ID')
    axes = ['source_case', 'code_agent', 'level', 'video_model']
    require(len({tuple(r[a] for a in axes) for r in rows}) == len(rows), 'Duplicate paired slot')
    require(all(r['source_case'] in by and all(str(r[a]).strip() for a in axes[1:]) for r in rows), 'Invalid labels')
    from collections import Counter
    return {'api_calls': 0, 'source_cases': dict(Counter(c['modality'] for c in cases)),
            'grid_slots': len(rows), 'iv_slots': sum(by[r['source_case']]['modality'] != 'T2C' for r in rows),
            'iv_available': sum(by[r['source_case']]['modality'] != 'T2C' and r['source_status'] == 'available' for r in rows),
            'protocols': protocols(), 'human_validated': False,
            'media_note': 'This checks only original reference bytes and the manifest; it has not read all candidate outputs or performed API scoring'}


def digest_text(text):
    import hashlib
    return hashlib.sha256(text.encode()).hexdigest()


def main():
    p = argparse.ArgumentParser(description='Original I/V Reference-Fidelity Evaluation')
    p.add_argument('mode', choices=['audit', 'compile', 'prepare', 'evaluate'])
    p.add_argument('--data-dir', type=Path, default=Path.cwd(), help='Directory containing manifest.json and media')
    p.add_argument('--manifest', type=Path, help='Manifest filename within the data directory')
    p.add_argument('--run-dir', type=Path, required=True)
    p.add_argument('--case', action='append', help='Source case; may be repeated')
    p.add_argument('--id', action='append', help='Anonymous evaluation ID; may be repeated')
    p.add_argument('--limit', type=int)
    args = p.parse_args()
    require(args.limit is None or args.limit > 0, 'limit must be a positive integer')
    manifest_path = args.manifest or Path('manifest.json')
    if not manifest_path.is_absolute():
        manifest_path = args.data_dir/manifest_path
    manifest = read(manifest_path)
    base = manifest_path.resolve().parent
    report = audit(manifest, base)
    by = {c['source_case']: c for c in manifest['cases']}
    with run_lock(args.run_dir) as run:
        freeze(run/'MANIFEST_IDENTITY.json', {'manifest_sha256': sha(manifest_path), 'protocols': protocols()})
        if args.mode == 'audit':
            dump(run/'AUDIT.json', report)
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return
        selected = [c for c in by.values() if c['modality'] != 'T2C'
                    and (not args.case or c['source_case'] in args.case)]
        require(selected, 'Empty selection')
        api = API(run) if args.mode in ('compile', 'evaluate') else None
        errors, completed = {}, []
        if args.mode == 'compile':
            for case in selected[:args.limit]:
                try:
                    compile_case(case, base, run, api)
                    completed.append(case['source_case'])
                except Exception as exc:
                    errors[case['source_case']] = str(exc)
        else:
            chosen = {c['source_case'] for c in selected}
            rows = [r for r in manifest['evaluations'] if r['source_case'] in chosen
                    and r['source_status'] == 'available' and (not args.id or r['id'] in args.id)]
            require(rows, 'No usable outputs after filtering')
            for row in rows[:args.limit]:
                try:
                    if args.mode == 'prepare':
                        prepare_evaluation(row, by[row['source_case']], base, run)
                    else:
                        evaluate_row(row, by[row['source_case']], base, run, api)
                    completed.append(row['id'])
                except Exception as exc:
                    errors[row['id']] = str(exc)
        dump(run/f'STATUS_{args.mode}.json', {'mode': args.mode, 'completed': completed, 'errors': errors,
                                           'api_calls_allowed': api is not None, 'human_validated': False})
        print(json.dumps({'mode': args.mode, 'completed': len(completed), 'errors': errors}, ensure_ascii=False))
        if errors:
            raise SystemExit(1)


if __name__ == '__main__':
    main()
