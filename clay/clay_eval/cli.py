"""Platform-independent single-task and batch evaluation commands."""
import argparse
import csv
from dataclasses import asdict
import importlib.metadata
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from .cases import sha256
from .models import EvaluationSpec, JudgeConfig, load_json, write_json
from .results import summarize
from .runner import HERE, evaluate, scrub


def doctor():
    report = {"python": sys.executable, "python_version": sys.version.split()[0], "tools": {}, "native_sources": []}
    for name in ("ffmpeg", "ffprobe"):
        path = shutil.which(name)
        report["tools"][name] = {"path": path}
        if path:
            proc = subprocess.run([path, "-version"], capture_output=True, text=True, timeout=10)
            report["tools"][name]["version"] = proc.stdout.splitlines()[0]
    for name in ("Pillow", "httpx", "reward-kit", "mcp"):
        try:
            report[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            report[name] = None
    if report["reward-kit"] is not None:
        try:
            import reward_kit
            report["rewardkit_import"] = {"ok": True, "module": reward_kit.__file__}
        except Exception as exc:
            report["rewardkit_import"] = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
    manifest = load_json(HERE / "native_sources.json")
    for row in manifest["files"]:
        path = HERE.parent / row["path"]
        report["native_sources"].append({"path": row["path"], "hash_matches": path.is_file() and sha256(path) == row["sha256"]})
    report["ok"] = (all(x["path"] for x in report["tools"].values())
                    and all(x["hash_matches"] for x in report["native_sources"])
                    and report.get("rewardkit_import", {"ok": True})["ok"])
    return report


def load_manifest(path):
    path = Path(path).resolve()
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    specs = [EvaluationSpec.from_dict(row, path.parent) for row in rows]
    if not specs:
        raise ValueError("manifest is empty")
    if len({s.task_id for s in specs}) != len(specs):
        raise ValueError("duplicate task_id in batch manifest")
    return specs


def batch(specs, output, config, *, dry_run=False, resume=False):
    output = Path(output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    results = []
    for spec in specs:
        print(f"Evaluating {spec.task_id} ({spec.modality})", file=sys.stderr, flush=True)
        try:
            result = evaluate(spec, output / spec.task_id, config=config, dry_run=dry_run, resume=resume)
        except Exception as exc:
            # Preserve early definition/path errors as well as native execution failures.
            result = {"task_id": spec.task_id, "modality": spec.modality, "status": "failed",
                      "is_score_valid": False, "error_type": type(exc).__name__, "error": scrub(str(exc), os.environ)}
        results.append(result)
    report = {"summary": summarize(results), "results": results}
    write_json(output / "results.json", report)
    keys = ["task_id", "modality", "status", "checkpoint", "rubric", "is_score_valid", "coverage", "pending_checkpoints", "native_evaluation"]
    with (output / "results.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=keys, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results)
    return report


def options(parser):
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--dry-run", action="store_true", help="Build native request evidence without model calls")
    parser.add_argument("--resume", action="store_true", help="Reuse only results with matching input and judge identities")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--decode-workers", type=int, default=2)
    parser.add_argument("--max-attempts", type=int, default=10)
    parser.add_argument("--deadline-s", type=float, default=27000)
    parser.add_argument("--process-timeout-s", type=float, default=28800)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    commands.add_parser("doctor", help="Check installed runtime and bundled source hashes")
    one = commands.add_parser("evaluate", help="Evaluate one candidate video")
    one.add_argument("--spec", type=Path)
    one.add_argument("--task-id")
    one.add_argument("--modality", choices=("t2c", "v2c", "i2c"))
    one.add_argument("--case-dir", type=Path)
    one.add_argument("--video", type=Path)
    one.add_argument("--reference", type=Path)
    one.add_argument("--language", choices=("en", "zh"))
    one.add_argument("--candidate-model", default="candidate")
    one.add_argument("--duration-s", type=float)
    options(one)
    many = commands.add_parser("batch", help="Evaluate every manifest row and write JSON/CSV summaries")
    many.add_argument("--manifest", type=Path, required=True)
    options(many)
    summary = commands.add_parser("summarize", help="Recalculate a batch summary from saved results")
    summary.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        if args.cmd == "doctor":
            report = doctor()
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 0 if report["ok"] else 1
        if args.cmd == "summarize":
            report = summarize(load_json(args.results)["results"])
        else:
            config = JudgeConfig(**{k: getattr(args, k) for k in asdict(JudgeConfig())})
            if args.cmd == "batch":
                result = batch(load_manifest(args.manifest), args.output, config, dry_run=args.dry_run, resume=args.resume)
                report = result["summary"]
                print(json.dumps(report, ensure_ascii=False, indent=2))
                return 1 if report["failed_tasks"] else 0
            if args.spec:
                if args.video or args.modality or args.case_dir:
                    raise ValueError("Use either --spec or explicit case/video arguments")
                spec = EvaluationSpec.from_file(args.spec)
            else:
                if not all((args.modality, args.case_dir, args.video)):
                    raise ValueError("provide --spec, or --modality --case-dir --video")
                spec = EvaluationSpec(task_id=args.task_id or (args.modality + "_" + args.case_dir.name),
                                      modality=args.modality, case_dir=args.case_dir, video=args.video,
                                      reference=args.reference, language=args.language,
                                      candidate_model=args.candidate_model, duration_s=args.duration_s)
            report = evaluate(spec, args.output, config=config, dry_run=args.dry_run, resume=args.resume)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0
    except Exception as exc:
        print(f"{type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
