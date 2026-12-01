#!/usr/bin/env python3
import argparse,json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from runtime.common import load_manifest,run_lock
from runtime.pipeline import execute
from runtime.publish import publish

def main():
    p=argparse.ArgumentParser(description='Video evaluation: source contract, video observation, seven ratings, and report')
    p.add_argument('--data-dir',type=Path,default=Path.cwd(),help='Directory containing manifest.json and media')
    p.add_argument('--manifest',type=Path,help='Manifest filename within the data directory')
    p.add_argument('--run-dir',required=True,help='Independent local work-disk run directory')
    p.add_argument('--concurrency',type=int,default=6)
    p.add_argument('--limit',type=int,help='Run first N cases; later full run with the same manifest/run-dir reuses these results')
    p.add_argument('--prepare-only',action='store_true',help='Compile source contracts and prepare media; skip video observation and rating')
    p.add_argument('--publish-only',action='store_true',help='Read results and regenerate reports without model calls')
    a=p.parse_args()
    if a.concurrency<1 or a.concurrency>32:p.error('concurrency must be 1–32')
    if a.limit is not None and a.limit<1:p.error('limit must be positive')
    with run_lock(a.run_dir) as run:
        if a.publish_only:
            print(json.dumps(publish(run),ensure_ascii=False));return 0
        manifest=a.manifest or Path('manifest.json')
        if not manifest.is_absolute():manifest=a.data_dir/manifest
        items,base=load_manifest(manifest,run)
        errors=execute(items[:a.limit] if a.limit else items,base,run,a.concurrency,a.prepare_only)
        if not a.prepare_only:print(json.dumps(publish(run),ensure_ascii=False))
        return 1 if errors else 0

if __name__=='__main__':
    try:sys.exit(main())
    except Exception as e:print('ERROR:',str(e),file=sys.stderr);sys.exit(1)
