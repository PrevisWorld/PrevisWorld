#!/usr/bin/env python3
"""Export validated I/V reference records without API calls."""
import argparse
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from ivref.core import validate_record
from ivref.runner import audit
from runtime.common import read


def main():
    parser = argparse.ArgumentParser(description='Export validated R1–R5 scores')
    parser.add_argument('--data-dir', type=Path, default=Path.cwd(), help='Directory containing manifest.json')
    parser.add_argument('--manifest', type=Path, help='Manifest filename within the data directory')
    parser.add_argument('--run-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    manifest_path = args.manifest or Path('manifest.json')
    if not manifest_path.is_absolute():
        manifest_path = args.data_dir/manifest_path
    manifest = read(manifest_path)
    audit(manifest, manifest_path.resolve().parent)
    by_case = {item['source_case']: item for item in manifest['cases']}
    rows = []
    for slot in manifest['evaluations']:
        path = args.run_dir/'evaluations'/slot['id']/'record.json'
        if not path.is_file():
            continue
        record = validate_record(read(path), by_case[slot['source_case']])
        ratings = {rating['dimension']: rating for rating in record['result']['ratings']}
        row = {key: record[key] for key in
               ('id', 'source_case', 'modality', 'code_agent', 'level', 'video_model')}
        row['reference_mean'] = record['result']['reference_mean']
        for dimension in ('R1', 'R2', 'R3', 'R4', 'R5'):
            rating = ratings[dimension]
            row[dimension] = rating['score']
            row[dimension+'_status'] = rating['status']
            row[dimension+'_reason'] = rating.get('reason', '')
        rows.append(row)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = ['id', 'source_case', 'modality', 'code_agent', 'level',
              'video_model', 'reference_mean']
    for dimension in ('R1', 'R2', 'R3', 'R4', 'R5'):
        fields += [dimension, dimension+'_status', dimension+'_reason']
    with args.output.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(json.dumps({'validated_records': len(rows), 'output': str(args.output)},
                     ensure_ascii=False))


if __name__ == '__main__':
    main()
