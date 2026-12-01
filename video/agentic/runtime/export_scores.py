"""Export completed video assessments without changing scores."""

import csv
from collections import Counter
from pathlib import Path

from common import FIELDS, OUT, dump, read


def export_scores():
    samples = read(OUT / 'manifest.json')['samples']
    columns = ['id', 'source_case', 'model_label', 'status', *FIELDS, 'mean_11']
    rows = []
    counts = Counter()
    for sample in samples:
        path = OUT / 'runs' / f"{sample['id']}_main1.json"
        record = read(path) if path.is_file() else {'status': 'pending'}
        status = record['status']
        counts[status] += 1
        row = {key: sample[key] for key in ('id', 'source_case', 'model_label')}
        row['status'] = status
        if status == 'complete':
            scores = {d: record['judgment']['dimensions'][d]['score'] for d in FIELDS}
            row.update(scores)
            if all(isinstance(value, (int, float)) for value in scores.values()):
                row['mean_11'] = round(sum(scores.values()) / len(FIELDS), 4)
        rows.append(row)
    target = OUT / 'scores.csv'
    temp = target.with_suffix('.csv.tmp')
    with temp.open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)
    temp.replace(target)
    status = {'expected': len(samples), 'counts': dict(counts), 'scores_csv': str(target)}
    dump(OUT / 'status.json', status)
    return status


def verify_scores():
    status = export_scores()
    assert status['counts'] == {'complete': status['expected']}, status
    return status
