#!/usr/bin/env python3
"""Prepare grouped video evidence, judge checkpoints, and score rubrics.

All dataset paths are caller supplied. Use --tasks for JSONL batches or provide
--request-manifest, --video, and --model for a single task. Query defaults to
query.md beside the request manifest.
"""
import argparse
import asyncio
import json
import os
import shutil
import statistics
import time
import traceback
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

import judge_client as client
from monitor_progress import start_monitor
from sampling import continuous_frame_ranges, decode_source_frames, frame_indices, probe_video


HERE = Path(__file__).resolve().parent
STATUSES = {'pass', 'fail', 'unresolved'}
REQUEST_EVIDENCE_POLICY = (
    '本请求中的每个 checkpoint 均可观察并引用本请求全部已提供帧。'
    '评分对象、必需条件、逻辑关系和时间范围仍由当前 checkpoint 的 criterion 与 time_scope 决定；'
    '共享图片及其他 checkpoint 的要求不扩展当前评分要求。'
    '时段外帧仅可辅助识别对象、解释前后关系及核验必要边界邻态，'
    '不能以时段外后态替代规定时段内的必要呈现，或证明动作在截止时间前完成。'
    '必须按源帧号、真实时间和 interval_index 分析证据，'
    '不得跨不连续时段推断未提供的连续动作。'
)


def load(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def path_from(base, value):
    path = Path(value)
    return (path if path.is_absolute() else base / path).resolve()


def file_info(path):
    path = Path(path)
    stat = path.stat()
    return {'path': str(path.resolve()), 'size': stat.st_size, 'mtime_ns': stat.st_mtime_ns}


def named(items, label):
    mapped = {item['id']: item for item in items}
    if len(mapped) != len(items):
        raise ValueError(f'Duplicate IDs in {label}')
    return mapped


def resolve_definition(manifest_path, manifest, task, field):
    if task.get(field):
        return Path(task[field])
    reference = Path(manifest[field + '_path'])
    if reference.is_absolute():
        return reference
    if task.get('definitions_root'):
        return Path(task['definitions_root']) / reference
    # Official manifests refer to ROOT/category/level/definitions/cases/case/.
    for root in manifest_path.parents:
        candidate = root / reference
        if candidate.is_file():
            return candidate
    sibling = manifest_path.parent / reference.name
    if sibling.is_file():
        return sibling
    raise FileNotFoundError(f'{reference}: provide definitions_root or {field}')


def read_tasks(args):
    if args.tasks:
        base = args.tasks.resolve().parent
        tasks = [json.loads(line) for line in args.tasks.read_text(encoding='utf-8').splitlines()
                 if line.strip()]
    else:
        base = Path.cwd()
        tasks = [{key: getattr(args, key) for key in
                  ('request_manifest', 'query', 'video', 'model', 'category',
                   'level', 'case_id', 'definitions_root', 'checkpoints', 'rubrics')
                  if getattr(args, key) is not None}]
    seen = set()
    for task in tasks:
        for key in ('request_manifest', 'query', 'video', 'definitions_root',
                    'checkpoints', 'rubrics'):
            if task.get(key):
                task[key] = str(path_from(base, task[key]))
        if not task.get('model') or not task.get('request_manifest'):
            raise ValueError('Each task requires model and request_manifest')
        if not task.get('query'):
            task['query'] = str(Path(task['request_manifest']).parent / 'query.md')
        if not task.get('video'):
            raise ValueError('Each task requires video')
        manifest = load(task['request_manifest'])
        if manifest.get('schema_version') != 2 or manifest.get('manifest_kind') != 'case_level':
            raise ValueError('Expected a schema_version=2 case_level request manifest')
        category, level, case_id = manifest['case_key'].split('/')
        for key, value in (('category', category), ('level', level), ('case_id', case_id)):
            if task.get(key, value) != value:
                raise ValueError(f'{key} differs from request manifest case_key')
            task[key] = value
        key = (category, level, task['model'], case_id)
        if key in seen:
            raise ValueError(f'Duplicate output task: {key}')
        seen.add(key)
        task['video_key'] = task.get('video_key') or '/'.join((category, level, case_id, task['model']))
        task['output'] = str(args.work.resolve() / category / level / 'results' /
                             task['model'] / 'cases' / case_id)
    return tasks


def definitions(task):
    mp = Path(task['request_manifest'])
    manifest = load(mp)
    cp_path = resolve_definition(mp, manifest, task, 'checkpoints').resolve()
    rb_path = resolve_definition(mp, manifest, task, 'rubrics').resolve()
    cps, rbs = named(load(cp_path), 'checkpoints'), named(load(rb_path), 'rubrics')
    members = [cid for group in manifest['groups'] for cid in group['checkpoint_ids']]
    if Counter(members) != Counter({cid: 1 for cid in cps}):
        raise ValueError('Every checkpoint must occur in exactly one request group')
    rb_members = [cid for rb in rbs.values() for cid in rb['checkpoint_ids']]
    if Counter(rb_members) != Counter({cid: 1 for cid in cps}):
        raise ValueError('Every checkpoint must belong to exactly one rubric')
    for rb in rbs.values():
        for cid in rb['checkpoint_ids']:
            if cps[cid].get('rubric_id', rb['id']) != rb['id']:
                raise ValueError(f'{cid}: rubric_id differs from rubric membership')
    groups = manifest['groups']
    if len({g['group_id'] for g in groups}) != len(groups):
        raise ValueError('Duplicate group_id')
    if len({g['request_group_id'] for g in groups}) != len(groups):
        raise ValueError('Duplicate request_group_id')
    return manifest, cps, rbs, cp_path, rb_path


def input_identity(task, args, cp_path, rb_path, video, standard):
    return {'files': [file_info(p) for p in
                      (task['query'], task['request_manifest'], cp_path, rb_path,
                       args.system_prompt, video)],
            'video_key': task['video_key'], 'base_url': args.base_url,
            'buckets': args.buckets, 'fallback': args.fallback,
            'montage': client.CONTACT_SHEET, 'standards_metadata': standard}


def same_inputs(saved, current):
    """Compare source inputs independently of judge and montage configuration."""
    return (saved is not None
            and saved['files'][:4] == current['files'][:4]
            and saved['files'][-1] == current['files'][-1]
            and all(saved[key] == current[key] for key in
                    ('video_key', 'standards_metadata')))


def standards_metadata(task, cp_path):
    metadata = {}
    if cp_path.parent.parent.name == 'cases':
        path = cp_path.parent.parent.parent / 'manifest.json'
        if path.is_file():
            source = load(path)
            metadata = {key: source[key] for key in ('dataset_id', 'standards_version') if key in source}
            metadata['standards_manifest_path'] = str(path.resolve())
    if task.get('standards_version'):
        metadata['standards_version'] = task['standards_version']
    return metadata


def build_montages(images, folder, frame_ranges):
    """Paginate continuous intervals into filled sheets of at most 4x4 frames."""
    montages = []
    position = 0
    for interval_index, (first, last) in enumerate(frame_ranges):
        end = position
        while end < len(images) and images[end]['source_frame_index'] <= last:
            end += 1
        while position < end:
            columns, rows = client.contact_sheet_grid(end - position)
            cells = images[position:position + columns * rows]
            page = len(montages)
            for index, frame in enumerate(cells):
                frame.update(montage_index=page, cell_index=index,
                             row=index // columns, column=index % columns,
                             interval_index=interval_index)
            path = client.compose_contact_sheet(folder / f'contact_sheet_native_q{client.CONTACT_SHEET["jpeg_quality"]}_{page:04d}.jpg',
                                                cells, columns, rows)
            with Image.open(path) as sheet:
                pixel_width, pixel_height = sheet.size
            montages.append({'montage_index': page, 'image_path': str(path),
                             'grid_rows': rows, 'grid_columns': columns,
                             'pixel_width': pixel_width, 'pixel_height': pixel_height,
                             'cell_width': pixel_width // columns,
                             'cell_height': pixel_height // rows,
                             'header_height': client.CONTACT_SHEET['header_height'],
                             'interval_index': interval_index, 'source_frame_range': [first, last],
                             'image_indices': [frame['image_index'] for frame in cells]})
            position += len(cells)
    if position != len(images):
        raise ValueError('Contact sheet intervals do not cover all selected source frames')
    return montages


def refresh_montages(requests, manifest):
    """Refresh evidence policy and native sheets for pending request groups."""
    groups = {group['group_id']: group for group in manifest['groups']}
    for folder, payload in requests:
        if (folder / 'result.json').is_file():
            continue
        changed = ('checkpoint_image_indices' in payload
                   or payload.get('evidence_policy') != REQUEST_EVIDENCE_POLICY)
        payload.pop('checkpoint_image_indices', None)
        payload['evidence_policy'] = REQUEST_EVIDENCE_POLICY
        if payload.get('contact_sheet') != client.CONTACT_SHEET:
            payload['montages'] = build_montages(
                payload['images'], folder,
                continuous_frame_ranges(groups[payload['group_id']]['shared_sampling'], payload['video_metadata']))
            payload['contact_sheet'] = dict(client.CONTACT_SHEET)
            changed = True
        if changed:
            client.write_json(folder / 'request.json', payload)


def prepare(task, args):
    output = Path(task['output'])
    manifest, cps, rbs, cp_path, rb_path = definitions(task)
    standard = standards_metadata(task, cp_path)
    video = Path(task['video'])
    identity = input_identity(task, args, cp_path, rb_path, video, standard)
    record = output / 'inputs.json'
    old = load(record) if record.is_file() else None
    reuse = same_inputs(old, identity) and not args.overwrite
    if reuse:
        requests = []
        for group in manifest['groups']:
            folder = output / 'requests' / group['group_id']
            requests.append((folder, load(folder / 'request.json')))
        refresh_montages(requests, manifest)
        return requests, cps, rbs, cp_path, rb_path, str(video.resolve())
    query = Path(task['query']).read_text(encoding='utf-8')
    metadata = probe_video(video)
    if metadata['availability'] != 'available':
        raise FileNotFoundError(f'Cannot read video {video}: {metadata.get("error", "")}')
    if old is not None and not reuse:
        # Keep previous evidence and results together as one run.
        archive = output.parent / (output.name + '.history') / str(time.time_ns())
        archive.mkdir(parents=True)
        for name in ('requests', 'frames', 'calls', 'evaluation.json', 'inputs.json', 'task_status.json'):
            path = output / name
            if path.exists():
                shutil.move(str(path), str(archive / name))
    output.mkdir(parents=True, exist_ok=True)
    union, plans = set(), []
    for group in manifest['groups']:
        indices = frame_indices(group['shared_sampling'], metadata)
        selected = set(indices)
        for cid in group['checkpoint_ids']:
            member = frame_indices(cps[cid]['sampling'], metadata)
            missing = set(member) - selected
            if missing:
                raise ValueError(f'{group["group_id"]}/{cid}: shared sampling misses frames {sorted(missing)}')
        union.update(indices)
        plans.append((group, indices))
    frames = output / 'frames'
    missing = [index for index in sorted(union)
               if not (frames / f'frame_{index:09d}.png').is_file()]
    if missing:
        decode_source_frames(video, missing, frames)
    requests = []
    for group, indices in plans:
        folder = output / 'requests' / group['group_id']
        folder.mkdir(parents=True, exist_ok=True)
        images = [{'image_index': i, 'image_id': f'frame_{index:09d}',
                   'source_frame_index': index, 'timestamp_seconds': index / metadata['source_fps'],
                   'image_path': str(frames / f'frame_{index:09d}.png')}
                  for i, index in enumerate(indices)]
        montages = build_montages(images, folder,
                                  continuous_frame_ranges(group['shared_sampling'], metadata))
        payload = {
            'execution_request_id': f'{task["video_key"]}::{group["request_group_id"]}',
            'request_group_id': group['request_group_id'], 'group_id': group['group_id'],
            'video_key': task['video_key'], 'case_key': manifest['case_key'],
            'category': task['category'], 'level': task['level'], 'case_id': task['case_id'],
            'model_id': task['model'], 'query_path': task['query'], 'video_path': str(video.resolve()),
            'checkpoints_path': str(cp_path), 'rubrics_path': str(rb_path),
            'video_metadata': metadata, 'query': query, 'standards_metadata': standard,
            'contact_sheet': dict(client.CONTACT_SHEET),
            'checkpoints': [dict(cps[cid], checkpoint_id=cid) for cid in group['checkpoint_ids']],
            'images': images, 'montages': montages,
            'evidence_policy': REQUEST_EVIDENCE_POLICY,
        }
        client.write_json(folder / 'request.json', payload)
        requests.append((folder, payload))
    client.write_json(record, identity)
    return requests, cps, rbs, cp_path, rb_path, str(video.resolve())


def prepared_requests(task):
    """Load prepared evidence for a retry without decoding or rebuilding sheets."""
    output = Path(task['output'])
    manifest, cps, rbs, cp_path, rb_path = definitions(task)
    identity = load(output / 'inputs.json')
    saved_files = {row['path']: row for row in identity['files']}
    for path in (task['query'], task['request_manifest'], cp_path, rb_path, task['video']):
        current = file_info(path)
        if saved_files.get(current['path']) != current:
            raise ValueError(f'Prepared input changed: {path}; use judge to prepare the new input')
    if identity['video_key'] != task['video_key']:
        raise ValueError('Prepared video_key differs from task; use judge to prepare the new input')
    requests = []
    for group in manifest['groups']:
        folder = output / 'requests' / group['group_id']
        requests.append((folder, load(folder / 'request.json')))
    refresh_montages(requests, manifest)
    return requests, cps, rbs, cp_path, rb_path, str(Path(task['video']).resolve())


def messages(payload, system_prompt):
    request_payload = {key: value for key, value in payload.items()
                       if key != 'checkpoint_image_indices'}
    request_payload['evidence_policy'] = REQUEST_EVIDENCE_POLICY
    parts = [{'type': 'text', 'text': json.dumps(request_payload, ensure_ascii=False)}]
    for montage in payload['montages']:
        labels = [payload['images'][i] for i in montage['image_indices']]
        parts.append({'type': 'text', 'text': json.dumps({'montage_index': montage['montage_index'],
                                                        'frames': labels}, ensure_ascii=False)})
        parts.append(client.image_part(montage['image_path']))
    return [{'role': 'system', 'content': system_prompt}, {'role': 'user', 'content': parts}]


def normalize_unresolved(results):
    """Use one undecided status in saved checkpoints and subconditions."""
    for row in results:
        for item in [row, *row.get('subconditions', [])]:
            if item.get('status') in ('unknown', 'unknown/unresolved'):
                item['status'] = 'unresolved'


def checked_results(payload, response):
    for key in ('execution_request_id', 'request_group_id'):
        if response.get(key) != payload[key]:
            raise ValueError(f'{key} differs from request: expected {payload[key]!r}, received {response.get(key)!r}')
    results = response['results']
    returned = [result['checkpoint_id'] for result in results]
    expected = [cp['checkpoint_id'] for cp in payload['checkpoints']]
    if len(returned) != len(set(returned)) or set(returned) != set(expected):
        raise ValueError('Returned checkpoint IDs differ from request')
    for result in results:
        cid = result['checkpoint_id']
        status = result.get('status')
        if status not in STATUSES:
            raise ValueError(f'{cid}: invalid status')
        if 'passed' not in result or result['passed'] is not {'pass': True, 'fail': False}.get(status):
            raise ValueError(f'{cid}: passed must be true/false/null consistently with status')
        for field in ('reason', 'required_visible_content', 'exception_analysis'):
            if not isinstance(result.get(field), str) or not result[field].strip():
                raise ValueError(f'{cid}: missing {field}')
        for field in ('inspected_time_ranges', 'evidence', 'subconditions'):
            if not isinstance(result.get(field), list):
                raise ValueError(f'{cid}: {field} must be a list')
        if not result['subconditions']:
            raise ValueError(f'{cid}: list the required subconditions')
        for sub in result['subconditions']:
            if sub.get('status') not in STATUSES or not sub.get('criterion') or not sub.get('reason'):
                raise ValueError(f'{cid}: invalid subcondition')
        sub_statuses = [sub['status'] for sub in result['subconditions']]
        expected_status = ('fail' if 'fail' in sub_statuses else
                           'pass' if all(s == 'pass' for s in sub_statuses) else 'unresolved')
        if status != expected_status:
            raise ValueError(f'{cid}: checkpoint status differs from required subconditions')
        # A decided result needs actual frame evidence; missing evidence stays unresolved.
        if status in ('pass', 'fail') and (not result['evidence'] or not result['inspected_time_ranges']):
            raise ValueError(f'{cid}: pass/fail requires inspected ranges and frame evidence')
        for evidence in result['evidence']:
            position = evidence.get('image_index')
            if (type(position) is not int or not 0 <= position < len(payload['images'])
                    or not evidence.get('observation')):
                raise ValueError(f'{cid}: evidence must name a request image_index and observation')
            frame = payload['images'][position]
            evidence.update(time=frame['timestamp_seconds'], image_path=frame['image_path'],
                            source_frame_index=frame['source_frame_index'],
                            montage_path=payload['montages'][frame['montage_index']]['image_path'])
    return {result['checkpoint_id']: result for result in results}


def aggregate_rubrics(rbs, results):
    rubrics = {}
    for rid, rb in rbs.items():
        statuses = [results[cid]['status'] for cid in rb['checkpoint_ids'] if cid in results]
        if 'fail' in statuses:
            status = 'fail'
        elif len(statuses) != len(rb['checkpoint_ids']):
            continue
        else:
            status = 'pass' if all(s == 'pass' for s in statuses) else 'unresolved'
        rubrics[rid] = {'status': status, 'checkpoint_ids': rb['checkpoint_ids']}
    return rubrics


def accuracy(items, total):
    counts = Counter(item['status'] for item in items.values())
    passed, failed = counts['pass'], counts['fail']
    undecided = counts['unresolved']
    reviewed = len(items)
    return {'total': total, 'reviewed': reviewed, 'pass': passed, 'fail': failed,
            'unresolved': undecided, 'unreviewed': total - reviewed,
            'accuracy': passed / reviewed if reviewed else None,
            'lower_bound': passed / reviewed if reviewed else None,
            'upper_bound': (passed + undecided) / reviewed if reviewed else None}


def prepare_group_request(folder, payload, prompt, attempts):
    result_file = folder / 'result.json'
    if result_file.is_file():
        response = load(result_file)
        normalize_unresolved(response['results'])
        results = checked_results(payload, response)
        if response.get('system_prompt_path'):
            for row in results.values():
                row['system_prompt_path'] = response['system_prompt_path']
        client.write_json(result_file, response)
        return results, None, None
    repair_error = None
    error_path = folder / 'request_errors.jsonl'
    if attempts == 1 and error_path.is_file():
        last_error = json.loads(error_path.read_text(encoding='utf-8').splitlines()[-1])
        if last_error.get('stage') == 'validate_response':
            repair_error = last_error['error']
    previous = [folder / name for name in ('calls', 'request_errors.jsonl', 'system_prompt.md')]
    if any(path.exists() for path in previous):
        archive = folder / 'history' / str(time.time_ns())
        archive.mkdir(parents=True)
        for path in previous:
            if path.exists():
                shutil.move(str(path), str(archive / path.name))
    prompt_path = folder / 'system_prompt.md'
    prompt_path.write_text(prompt, encoding='utf-8')
    msgs = messages(payload, prompt)
    if repair_error:
        msgs[-1]['content'].append({'type': 'text', 'text':
                                   '返回结果未满足数据契约，请返回本组完整 JSON。错误：' + repair_error})
    return None, msgs, prompt_path


async def judge_group(judge, folder, payload, prompt, sem, fallback=None, attempts=2):
    saved, msgs, prompt_path = await asyncio.to_thread(
        prepare_group_request, folder, payload, prompt, attempts)
    if saved is not None:
        return saved
    result_file = folder / 'result.json'
    errors = []
    async with sem:
        for runner in [judge] + ([fallback] if fallback else []):
            for attempt in range(attempts):
                stage = 'model_call'
                try:
                    text = await runner.generate(msgs, folder / 'calls' / f'call-{len(errors)}.json')
                    stage = 'validate_response'
                    response = client.parse_json(text)
                    results = checked_results(payload, response)
                    response['system_prompt_path'] = str(prompt_path.resolve())
                    if hasattr(runner, 'buckets') and len(runner.buckets) == 1:
                        response['judge_model'] = runner.buckets[0].model
                    for row in results.values():
                        row['system_prompt_path'] = str(prompt_path.resolve())
                    client.write_json(result_file, response)
                    return results
                except Exception as error:
                    error_message = runner.scrub(str(error)) if hasattr(runner, 'scrub') else str(error)
                    errors.append(f'{type(error).__name__}: {error_message}')
                    category = (error.category if isinstance(error, client.APIError) else
                                'invalid_output' if stage == 'validate_response' else 'internal_error')
                    next_action = (error.action if isinstance(error, client.APIError) else
                                   'repair_response' if stage == 'validate_response' else 'stop_check_error')
                    if stage == 'validate_response':
                        detail = {'time': time.strftime('%F %T'),
                                  'execution_request_id': payload['execution_request_id'],
                                  'request_group_id': payload['request_group_id'],
                                  'case_key': payload['case_key'], 'model_id': payload['model_id'],
                                  'phase': stage, 'category': category, 'error': error_message,
                                  'next_action': next_action, 'attempt': attempt + 1,
                                  'response_body': text, 'exception_repr': repr(error),
                                  'traceback': ''.join(traceback.format_exception(error)),
                                  'call_record': str((folder / 'calls' / f'call-{len(errors) - 1}.json').resolve())}
                        key = getattr(runner, 'key', '')
                        if hasattr(runner, 'scrub'):
                            detail = json.loads(runner.scrub(json.dumps(detail, ensure_ascii=False)))
                        elif key:
                            detail = json.loads(json.dumps(detail, ensure_ascii=False).replace(key, '[REDACTED]'))
                        client.append_event(getattr(runner, 'error_log', None)
                                            or folder / 'request_errors_full.jsonl', detail)
                    client.append_event(folder / 'request_errors.jsonl', {
                        'time': time.strftime('%F %T'), 'execution_request_id': payload['execution_request_id'],
                        'request_group_id': payload['request_group_id'], 'stage': stage,
                        'category': category, 'error': error_message, 'next_action': next_action,
                        'attempt': attempt + 1})
                    print(f'[error] {payload["execution_request_id"]}: {category}; '
                          f'{error_message[:300]}; {next_action}', flush=True)
                    if next_action.startswith('stop'):
                        raise
                    if isinstance(error, client.APIError) and not error.retryable:
                        break
                    msgs = messages(payload, prompt)
                    if stage == 'validate_response':
                        msgs[-1]['content'].append({'type': 'text', 'text':
                                                   '返回结果未满足数据契约，请返回本组完整 JSON。错误：' + errors[-1]})
    raise client.APIError('; '.join(errors), 'request_failed', 'stop_check_errors', False)


def save_evaluation(task, args, cps, rbs, results, cp_path, rb_path, video, errors, standard):
    """Apply the result format and rubric policy after collecting request results."""
    checkpoints = {}
    for cid, row in results.items():
        row = dict(row, subconditions=[dict(sub) for sub in row['subconditions']])
        normalize_unresolved([row])
        checkpoints[cid] = {**row,
                            'criterion': cps[cid]['criterion'], 'time_scope': cps[cid]['time_scope'],
                            'rubric_id': cps[cid].get('rubric_id') or next(
                                rid for rid, rb in rbs.items() if cid in rb['checkpoint_ids'])}
    rubrics = aggregate_rubrics(rbs, checkpoints)
    evaluation = {'schema_version': 1, 'category': task['category'], 'level': task['level'],
                  'case_id': task['case_id'], 'model_id': task['model'],
                  'video_key': task['video_key'], 'video': video, 'query_path': task['query'],
                  'checkpoints_path': str(cp_path), 'rubrics_path': str(rb_path),
                  'request_manifest': task['request_manifest'], **standard,
                  'system_prompt_path': str(args.system_prompt.resolve()),
                  'system_prompt_paths': sorted({row.get('system_prompt_path', str(args.system_prompt.resolve()))
                                                 for row in checkpoints.values()}),
                  'scoring_config': {'base_url': args.base_url, 'buckets': args.buckets,
                                     'fallback': args.fallback},
                  'status': 'complete' if len(checkpoints) == len(cps) else 'partial',
                  'checkpoints': checkpoints, 'rubrics': rubrics, 'errors': errors,
                  'accuracy': {'checkpoint': accuracy(checkpoints, len(cps)),
                               'rubric': accuracy(rubrics, len(rbs))}}
    output = Path(task['output'])
    client.write_json(output / 'evaluation.json', evaluation)
    client.write_json(output / 'task_status.json', {'status': evaluation['status'], 'errors': errors})
    return evaluation


async def process_task(task, args, judge, fallback, sem, decode_sem, prompt, retry_judges=None):
    output = Path(task['output'])
    try:
        if args.cmd == 'retry':
            plans, cps, rbs, cp_path, rb_path, video = prepared_requests(task)
            print(f'{task["video_key"]}: reusing {len(plans)} prepared groups', flush=True)
        else:
            async with decode_sem:
                plans, cps, rbs, cp_path, rb_path, video = await asyncio.to_thread(prepare, task, args)
            print(f'{task["video_key"]}: prepared {len(plans)} groups', flush=True)
        if args.cmd == 'prepare':
            client.write_json(output / 'task_status.json', {'status': 'prepared', 'groups': len(plans)})
            return
        previous = output / 'evaluation.json'
        if previous.is_file():
            evaluation = load(previous)
            if (evaluation['status'] == 'complete'
                    and set(evaluation['checkpoints']) == set(cps)
                    and set(evaluation['rubrics']) == set(rbs)):
                for kind, total in (('checkpoint', len(cps)), ('rubric', len(rbs))):
                    items = evaluation[kind + 's']
                    normalize_unresolved(items.values())
                    evaluation['accuracy'][kind] = accuracy(items, total)
                client.write_json(previous, evaluation)
                client.write_json(output / 'task_status.json', {'status': 'complete', 'errors': []})
                print(f'{task["video_key"]}: complete; reusing result', flush=True)
                return
        results, errors = {}, []

        async def one(folder, payload):
            state_path = folder / 'retry_state.json'
            request_judges = retry_judges
            oversized = any(max(page['pixel_width'], page['pixel_height']) > 3000
                            for page in payload.get('montages', []))
            if request_judges and oversized:
                request_judges = [runner for runner in request_judges
                                  if runner.buckets[0].model != 'claude-opus-5-5']
                if len(request_judges) != len(retry_judges):
                    print(f'[skip] {payload["execution_request_id"]}: claude-opus-5-5; '
                          'a supplied montage dimension exceeds 3000 pixels', flush=True)
            retry_count = load(state_path).get('failed_attempts', 0) if request_judges and state_path.is_file() else 0
            while True:
                runner = request_judges[(retry_count // 2) % len(request_judges)] if request_judges else judge
                try:
                    if request_judges:
                        got = await judge_group(runner, folder, payload, prompt, sem, attempts=1)
                        client.write_json(state_path, {'status': 'complete', 'failed_attempts': retry_count,
                                                      'judge_model': runner.buckets[0].model})
                    else:
                        got = await judge_group(runner, folder, payload, prompt, sem, fallback)
                    print(f'{payload["execution_request_id"]}: {len(got)} checkpoints', flush=True)
                    return got, None
                except Exception as error:
                    retry_count += 1
                    route = ''
                    if request_judges:
                        next_runner = request_judges[(retry_count // 2) % len(request_judges)]
                        client.write_json(state_path, {'status': 'retrying', 'failed_attempts': retry_count,
                                                      'last_judge_model': runner.buckets[0].model,
                                                      'next_judge_model': next_runner.buckets[0].model})
                        route = f'{runner.buckets[0].model} -> {next_runner.buckets[0].model}; '
                    print(f'[retry] {payload["execution_request_id"]}: '
                          f'{getattr(error, "category", "request_failed")}; '
                          f'requeue {retry_count}; {route}{str(error)[:300]}', flush=True)
                    await asyncio.sleep(0)

        for got, error in await asyncio.gather(*(one(folder, payload) for folder, payload in plans)):
            results.update(got)
            if error:
                errors.append(error)
        standard = plans[0][1]['standards_metadata'] if plans else {}
        evaluation = save_evaluation(task, args, cps, rbs, results, cp_path, rb_path, video, errors, standard)
        print(f'{task["video_key"]}: {evaluation["status"]}; rubric accuracy '
              f'{evaluation["accuracy"]["rubric"]["accuracy"]}', flush=True)
    except Exception as error:
        status = 'missing_result' if isinstance(error, FileNotFoundError) else 'error'
        previous = output / 'evaluation.json'
        if previous.exists():
            archive = output.parent / (output.name + '.history') / str(time.time_ns())
            archive.mkdir(parents=True)
            shutil.move(str(previous), str(archive / previous.name))
        client.write_json(previous, {'schema_version': 1, 'category': task['category'],
                          'level': task['level'], 'case_id': task['case_id'],
                          'model_id': task['model'], 'status': status, 'video': None,
                          'expected_video': task['video'],
                          'query_path': task['query'], 'request_manifest': task['request_manifest'],
                          'checkpoints': {}, 'rubrics': {}, 'error': str(error)})
        client.write_json(output / 'task_status.json', {'status': status, 'error': str(error),
                                                       'task': task})
        print(f'{task["video_key"]}: {status}: {error}', flush=True)


def score(work):
    grouped = defaultdict(list)
    for path in work.glob('*/*/results/*/cases/*/evaluation.json'):
        data = load(path)
        if data['status'] == 'complete':
            for kind in ('checkpoint', 'rubric'):
                items = data[kind + 's']
                data['accuracy'][kind] = accuracy(items, len(items))
        key = (data['category'], data['level'], data['model_id'])
        grouped[key].append(data)
    groups = {}
    for (category, level, model), evaluations in sorted(grouped.items()):
        complete = [e for e in evaluations if e['status'] == 'complete']
        counts = Counter(e['status'] for e in evaluations)
        summary = {'complete_cases': len(complete), 'partial_cases': counts['partial'],
                   'missing_cases': counts['missing_result'], 'error_cases': counts['error']}
        for kind in ('checkpoint', 'rubric'):
            summary[kind] = {}
            for metric in ('accuracy', 'lower_bound', 'upper_bound'):
                values = [e['accuracy'][kind][metric] for e in complete
                          if e['accuracy'][kind][metric] is not None]
                summary[kind][metric] = statistics.fmean(values) if values else None
        groups[f'{category}/{level}/{model}'] = summary
    common = {}
    pairs = sorted({(category, level) for category, level, _ in grouped})
    for category, level in pairs:
        models = {model: {e['case_id']: e for e in values if e['status'] == 'complete'}
                  for (cat, lv, model), values in grouped.items() if (cat, lv) == (category, level)}
        ids = set.intersection(*(set(values) for values in models.values())) if models else set()
        scores = {}
        for model, values in models.items():
            scores[model] = {}
            for kind in ('checkpoint', 'rubric'):
                metrics = [values[cid]['accuracy'][kind]['accuracy'] for cid in sorted(ids)
                           if values[cid]['accuracy'][kind]['accuracy'] is not None]
                scores[model][kind] = statistics.fmean(metrics) if metrics else None
        common[f'{category}/{level}'] = {'cases': sorted(ids), 'models': scores}
    client.write_json(work / 'SCORES.json', {'groups': groups, 'common_cases': common,
                      'rule': 'Case-equal means over complete cases; accuracy counts unresolved as fail; '
                              'bounds include unresolved. Missing and unreviewed items are not failures.'})
    print(json.dumps(groups, ensure_ascii=False, indent=2), flush=True)


async def run(args):
    asyncio.get_running_loop().set_default_executor(
        ThreadPoolExecutor(max_workers=args.decode_workers))
    tasks = read_tasks(args)
    active = tasks
    if args.cmd == 'retry':
        active = []
        for task in tasks:
            status_file = Path(task['output']) / 'task_status.json'
            if status_file.is_file() and load(status_file)['status'] == 'complete':
                print(f'{task["video_key"]}: complete; reusing result', flush=True)
            else:
                active.append(task)
    client.PROGRESS_INTERVAL = args.progress_interval
    # Read the prompt before decoding or issuing requests.
    prompt = args.system_prompt.read_text(encoding='utf-8')
    judging = args.cmd in ('judge', 'retry')
    error_log = args.work.resolve() / 'request_errors_full.jsonl'
    judge = client.Judge(args.buckets, error_log=error_log) if judging else None
    fallback = client.Judge(args.fallback, error_log=error_log) if judging and args.fallback else None
    retry_specs = [spec.strip() for spec in getattr(args, 'retry_buckets', '').split(',') if spec.strip()]
    retry_judges = ([judge] + [client.Judge(spec, error_log=error_log)
                              for spec in retry_specs]) if judging and retry_specs else None
    sem, decode_sem = asyncio.Semaphore(args.workers), asyncio.Semaphore(args.decode_workers)
    try:
        if judging:
            start_monitor(tasks, args.work)
        await asyncio.gather(*(process_task(task, args, judge, fallback, sem, decode_sem, prompt, retry_judges)
                               for task in active))
    finally:
        if judge:
            await judge.close()
        if fallback:
            await fallback.close()
        if retry_judges:
            for runner in retry_judges[1:]:
                await runner.close()
    if judging:
        score(args.work.resolve())
    statuses = [load(Path(task['output']) / 'task_status.json')['status'] for task in tasks]
    return 1 if any(status in ('error', 'missing_result', 'partial') for status in statuses) else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cmd', choices=('prepare', 'judge', 'retry', 'score'))
    parser.add_argument('--work', type=Path, required=True, help='Output root, independent of input definitions')
    parser.add_argument('--tasks', type=Path, help='JSONL task list; relative task paths resolve beside this file')
    for key in ('request-manifest', 'query', 'video', 'definitions-root', 'checkpoints', 'rubrics'):
        parser.add_argument('--' + key, type=Path)
    for key in ('model', 'category', 'level', 'case-id'):
        parser.add_argument('--' + key)
    parser.add_argument('--system-prompt', type=Path, default=HERE / 'system_prompt.md')
    parser.add_argument('--base-url', default=client.BASE_URL)
    parser.add_argument('--buckets', default=client.BUCKETS, help='model:responses|chat:effort:max_output_tokens, ...')
    parser.add_argument('--fallback', default='', help='Fallback bucket specification')
    parser.add_argument('--retry-buckets', default=client.RETRY_BUCKETS,
                        help='Ordered per-request model cycle after the primary bucket; switch after two failed review attempts')
    parser.add_argument('--progress-interval', type=float, default=client.PROGRESS_INTERVAL,
                        help='Seconds between request progress records (default: 60)')
    parser.add_argument('--workers', type=int, default=1000, help='Concurrent model calls (default: 1000)')
    parser.add_argument('--decode-workers', type=int, default=int(os.environ.get('DECODE_WORKERS', '48')),
                        help='Concurrent video decode tasks')
    parser.add_argument('--overwrite', action='store_true', help='Archive existing evidence/results and rerun')
    args = parser.parse_args()
    if args.cmd in ('judge', 'retry'):
        if not args.base_url.strip():
            parser.error('Set JUDGE_BASE_URL or provide --base-url')
        if not args.buckets.strip():
            parser.error('Set JUDGE_BUCKETS or provide --buckets')
    if args.workers < 1 or args.decode_workers < 1 or args.progress_interval <= 0:
        parser.error('Worker counts and progress interval must be positive')
    if args.retry_buckets and (',' in args.buckets or args.fallback):
        parser.error('--retry-buckets requires one primary bucket and no --fallback')
    client.BASE_URL = args.base_url.rstrip('/')
    args.base_url = client.BASE_URL
    if args.cmd == 'score':
        score(args.work.resolve())
        return
    if not args.tasks and not (args.request_manifest and args.model and args.video):
        parser.error('Provide --tasks or --request-manifest --model --video')
    raise SystemExit(asyncio.run(run(args)))


if __name__ == '__main__':
    main()
