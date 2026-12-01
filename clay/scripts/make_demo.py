"""Create tiny synthetic fixtures for packaging and native-request smoke tests."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from PIL import Image, ImageDraw


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def make_demo(output):
    root = Path(output).resolve()
    root.mkdir(parents=True, exist_ok=True)
    if (root / "manifest.jsonl").exists():
        raise ValueError("demo output already exists; select a new directory")
    image = Image.new("RGB", (320, 180), "#cccccc")
    draw = ImageDraw.Draw(image)
    draw.ellipse((105, 35, 215, 145), fill="#f0f0f0", outline="#888888", width=3)
    image.save(root / "reference.png")
    subprocess.run(["ffmpeg", "-v", "error", "-loop", "1", "-i", str(root / "reference.png"),
                    "-t", "2", "-r", "24", "-c:v", "libx264", "-threads", "1", "-pix_fmt", "yuv420p",
                    str(root / "candidate.mp4")], check=True)
    query = "Show one matte white circular subject against a plain gray background for 2 seconds.\n"
    sampling = {"time_unit": "seconds", "segments": [
        {"start": 0.0, "end": 2.0, "fps": 4.0, "kind": "base", "reason": "Synthetic smoke fixture", "scope_role": ""}],
        "grid_origin_seconds": 0, "interval_padding_applied": True, "padding_seconds": 0.5,
        "boundary_times": [0.0, 2.0],
        "frame_selection": {"base": "nearest_source_frame_half_up", "dense": "all_source_frames_in_interval", "boundary": "floor_and_ceil_source_frames"},
        "clip_to_video": True, "deduplicate_source_frames": True}
    checkpoint = {"id": "CP01", "title": "Single white circular subject", "rubric_id": "RB01",
                  "criterion": "Exactly one white circular subject remains visible against a plain gray background.",
                  "time_scope": "0–2 seconds", "query_quotes": [query.strip()], "sampling": sampling}
    rubric = {"id": "RB01", "title": "Subject and presentation", "checkpoint_ids": ["CP01"]}
    rows = []
    for modality in ("t2c", "i2c", "v2c"):
        folder = root / "cases" / modality
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "query.md").write_text(query, encoding="utf-8")
        save(folder / "checkpoints.json", [checkpoint])
        save(folder / "rubrics.json", [rubric])
        case = {"case_id": "case_demo", "source_case_id": "case_demo", "language": "en", "level": "L3",
                "query_sha256": hashlib.sha256(query.encode()).hexdigest(), "duration_s": 2.0}
        if modality == "t2c":
            save(folder / "request_manifest.json", {"schema_version": 2, "manifest_kind": "case_level",
                "case_key": "demo/L3/case_demo", "checkpoints_path": "checkpoints.json", "rubrics_path": "rubrics.json",
                "groups": [{"group_id": "TG001", "request_group_id": "demo_TG001", "checkpoint_ids": ["CP01"], "shared_sampling": sampling}]})
        if modality == "i2c":
            case["ordered_references"] = [{"index": 1, "path": "../../reference.png", "in_output": True,
                                            "t_output": 0.0, "sha256": hashlib.sha256((root / "reference.png").read_bytes()).hexdigest()}]
        if modality == "v2c":
            case.update(clip_id="demo", reference_video="../../candidate.mp4")
        save(folder / "case.json", case)
        row = {"task_id": modality + "_demo", "modality": modality, "case_dir": "cases/" + modality,
               "video": "candidate.mp4"}
        if modality == "v2c":
            row["reference"] = "candidate.mp4"
        rows.append(row)
        save(root / (modality + ".spec.json"), row)
    (root / "manifest.jsonl").write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
    return root


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    print(make_demo(parser.parse_args().output))
