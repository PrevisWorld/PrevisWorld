"""Optional Harbor verifier using the same packaged native judges."""
import argparse
from pathlib import Path
import shutil

from .models import EvaluationSpec, load_json
from .runner import evaluate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", type=Path, default=Path("/tests"))
    parser.add_argument("--video", type=Path)
    parser.add_argument("--exports", type=Path, default=Path("/workspace/exports"))
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--output", type=Path, default=Path("/logs/verifier"))
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--resume", action="store_true")
    args = parser.parse_args()
    task = args.task.resolve()
    metadata = load_json(task / "case_meta.json")
    video = args.video
    if video is None:
        found = [args.exports / n for n in ("clay.mp4", "scene.mp4", "final.mp4") if (args.exports / n).is_file()]
        if len(found) != 1:
            raise ValueError("Expected one declared candidate video; set --video if ambiguous")
        video = found[0]
    reference = args.reference
    if metadata["modality"] == "v2c" and reference is None:
        definition = task / "definition"
        case_meta = load_json(definition / "case.json") if (definition / "case.json").is_file() else {}
        declared = case_meta.get("reference_video")
        if isinstance(declared, dict):
            declared = declared.get("video")
        local = definition / declared if isinstance(declared, str) else None
        if local is not None and local.is_file():
            reference = local
        else:
            local = task.parent / "environment/inputs/reference.mp4"
            reference = local if local.is_file() else Path("/workspace/environment/inputs/reference.mp4")
    spec = EvaluationSpec(task_id=metadata["instance_id"], modality=metadata["modality"],
                          language=metadata.get("language"), case_dir=task / "definition", video=video, reference=reference)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    if not args.dry_run:
        for name in ("reward.txt", "reward.json", "evaluation_result.json"):
            (output / name).unlink(missing_ok=True)
    result = evaluate(spec, output / "clay", dry_run=args.dry_run, resume=args.resume)
    if args.dry_run:
        return
    # Harbor reserves reward.json for a flat numeric reward mapping and reads
    # it before reward.txt. Keep the rich native result under a distinct name.
    shutil.copyfile(output / "clay/reward.json", output / "evaluation_result.json")
    # A scalar reward is exported only after a complete native evaluation.
    if not result["is_score_valid"]:
        (output / "reward.txt").unlink(missing_ok=True)
        raise RuntimeError("Native evaluation has unresolved checkpoints; inspect evaluation_result.json and retry")
    shutil.copyfile(output / "clay/reward.txt", output / "reward.txt")
