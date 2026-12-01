"""Lossless wire representation. No image, timestamp, contract atom or weight is removed."""
from collections import defaultdict
import copy
import json
import re

WIRE_INSTRUCTIONS = "\nInput transport format (does not change scoring rules): frame_table/shared_contract may use $table columnar tables. Each block's common fields apply to all its rows; columns correspond in order to values in rows. at is the block's starting position in the original table; positions gives explicit original indices. Merge common with each row to reconstruct a full record. In $range_ids, prefix plus an integer zero-padded to digits identifies a real frame_id; each segment gives inclusive start and end indices. Gaps between segments are not continuous frames. In dense_windows, $by_role=native_windows groups native_windows by role without changing its contents. Retain original frame_id citations; encoded ranges are not new frames or new evidence.\n"


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))


def pack_table(rows, group_fields):
    if not rows:
        return []
    groups = defaultdict(list)
    for i, row in enumerate(rows):
        key = (tuple(sorted(row)), tuple(canonical(row.get(k)) for k in group_fields))
        groups[key].append((i, row))
    blocks = []
    for items in groups.values():
        first = items[0][1]
        common = {k: v for k, v in first.items() if all(row[k] == v for _, row in items)}
        columns = [k for k in first if k not in common]
        positions = [i for i, _ in items]
        block = {'common': common, 'columns': columns,
                 'rows': [[row[k] for k in columns] for _, row in items]}
        if positions == list(range(positions[0], positions[0] + len(positions))):
            block['at'] = positions[0]
        else:
            block['positions'] = positions
        blocks.append(block)
    result = {'$table': {'count': len(rows), 'blocks': blocks}}
    # Small tables may be clearer and smaller in their original form.
    return result if len(canonical(result)) < len(canonical(rows)) else rows


def ranges(value):
    if isinstance(value, list):
        if len(value) >= 4 and all(isinstance(x, str) for x in value):
            matches = [re.fullmatch(r'(.*?)(\d+)', x) for x in value]
            if all(matches):
                prefix, width = matches[0][1], len(matches[0][2])
                if all(m[1] == prefix and len(m[2]) == width for m in matches):
                    nums = [int(m[2]) for m in matches]
                    segments = []
                    for n in nums:
                        if segments and n == segments[-1][1] + 1:
                            segments[-1][1] = n
                        else:
                            segments.append([n, n])
                    candidate = {'$range_ids': {'prefix': prefix, 'digits': width, 'segments': segments}}
                    if len(canonical(candidate)) < len(canonical(value)):
                        return candidate
        return [ranges(x) for x in value]
    if isinstance(value, dict):
        return {k: ranges(v) for k, v in value.items()}
    return value


def expand(value):
    if isinstance(value, list):
        return [expand(v) for v in value]
    if not isinstance(value, dict):
        return value
    if set(value) == {'$range_ids'}:
        x = value['$range_ids']
        return [x['prefix'] + str(n).zfill(x['digits'])
                for lo, hi in x['segments'] for n in range(lo, hi + 1)]
    if set(value) == {'$table'}:
        x = value['$table']; result = [None] * x['count']
        for block in x['blocks']:
            block = expand(block)
            positions = block.get('positions', list(range(block.get('at', 0), block.get('at', 0) + len(block['rows']))))
            for i, row in zip(positions, block['rows']):
                assert result[i] is None
                result[i] = {**block['common'], **dict(zip(block['columns'], row))}
        assert all(row is not None for row in result)
        return result
    return {k: expand(v) for k, v in value.items()}


def pack(payload):
    out = copy.deepcopy(payload)
    if 'frame_table' in out:
        out['frame_table'] = pack_table(out['frame_table'], ['role', 'kind', 'dimension', 'source_sha256', 'bbox_xyxy'])
    if 'shared_contract' in out:
        out['shared_contract'] = pack_table(out['shared_contract'], ['goal_id', 'source_id', 'core', 'weight'])
    if 'native_windows' in out and 'dense_windows' in out:
        expected = {role: [w for w in out['native_windows'] if w['role'] == role] for role in out['dense_windows']}
        if expected == out['dense_windows']:
            out['dense_windows'] = {'$by_role': 'native_windows', 'roles': list(expected)}
    out = ranges(out)
    assert unpack(out) == payload, 'Lossless codec round-trip failed'
    return out


def unpack(payload):
    out = expand(copy.deepcopy(payload))
    dense = out.get('dense_windows', {})
    if isinstance(dense, dict) and dense.get('$by_role') == 'native_windows':
        out['dense_windows'] = {role: [w for w in out['native_windows'] if w['role'] == role] for role in dense['roles']}
    return out


def wire_text(payload):
    return json.dumps(pack(payload), ensure_ascii=False, separators=(',', ':'))
