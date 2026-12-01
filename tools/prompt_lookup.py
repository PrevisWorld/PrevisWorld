#!/usr/bin/env python3
"""Look up the exact released V2V generation prompt for a task and video backend."""
from __future__ import annotations

import argparse
import csv
import fnmatch
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def select(data_dir, identifier=None, generator=None, level=None, modality=None):
    data_dir = Path(data_dir).resolve()
    manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
    index = data_dir / "prompt_index.csv"
    if hashlib.sha256(index.read_bytes()).hexdigest() != manifest["files"]["prompt_index.csv"]["sha256"]:
        raise ValueError("V2V prompt index checksum mismatch")
    with index.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    rows = [r for r in rows if
        (not identifier or any(fnmatch.fnmatchcase(r[k], identifier) for k in ("sample_id", "task_id", "case_id")))
        and (not generator or generator.casefold() in (r["generator_id"].casefold(), r["generator_model"].casefold()))
        and (not level or r["level"] == level)
        and (not modality or r["case_id"].startswith(f"previsworld_{modality}_"))]
    if not rows:
        raise ValueError("No V2V prompt matches the selection; use --list to inspect available variants")
    return rows


def prompt_bytes(data_dir, row):
    data_dir = Path(data_dir).resolve()
    path = (data_dir / row["prompt_entry"]).resolve()
    if not path.is_relative_to(data_dir):
        raise ValueError("The prompt path escapes the dataset directory")
    payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != row["prompt_sha256"]:
        raise ValueError("V2V prompt text checksum mismatch")
    return payload


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("identifier", nargs="?", help="Public task, case, or sample ID; globs are accepted")
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data/v2v")
    parser.add_argument("--generator", help="Backend ID or display name; inspect --list for choices")
    parser.add_argument("--level", choices=["L1", "L2", "L3"])
    parser.add_argument("--modality", choices=["t2c", "i2c", "v2c"])
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--list", action="store_true", help="Print matching index rows as CSV")
    output.add_argument("--json", action="store_true", help="Print the index row with its full prompt text")
    args = parser.parse_args(argv)
    if not args.identifier and not args.list:
        parser.error("Provide an identifier, or use --list")
    try:
        rows = select(args.data_dir, args.identifier, args.generator, args.level, args.modality)
        if args.list:
            writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            return 0
        if len(rows) != 1:
            raise ValueError(f"Selection matches {len(rows)} prompts; choose one task/level and --generator")
        payload = prompt_bytes(args.data_dir, rows[0])
        if args.json:
            print(json.dumps({**rows[0], "prompt": payload.decode("utf-8")}, ensure_ascii=False, indent=2))
        else:
            # Preserve the original UTF-8 bytes, including segment headers and final newlines.
            sys.stdout.buffer.write(payload)
    except (OSError, ValueError, KeyError) as error:
        parser.error(str(error))
    return 0


if __name__ == "__main__":
    sys.exit(main())
