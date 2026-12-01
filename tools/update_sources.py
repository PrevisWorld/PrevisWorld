#!/usr/bin/env python3
"""Update a PrevisWorld release from a source CSV without changing task definitions."""
from __future__ import annotations

import argparse
from collections import defaultdict
import json
import math
from pathlib import Path
import re

from prepare_inputs import load, save, selected, sha256, verify, safe_path
from source_metadata import apply_reference_note, read_source_links, source_case_keys


def update(dataset, source_links):
    dataset = Path(dataset).resolve()
    rows = selected(dataset)
    verify(dataset, rows)
    links, keys = read_source_links(source_links), source_case_keys(rows)
    groups = defaultdict(list)
    for row in rows:
        if row["media_id"]:
            groups[row["media_id"]].append(row)
    expected = {keys[r["task_id"]] for r in rows if r["media_id"]}
    if set(links) != expected:
        raise ValueError("Source CSV identities must match all 300 I2C/V2C task versions")
    document = load(dataset / "sources.json")
    transforms = load(dataset / "media_transforms.json")
    crop_ids, annotated_ids = [], []
    for media_id, task_rows in sorted(groups.items()):
        record = document["sources"][media_id]
        previous = processing_signature(record)
        recipes = []
        for row in task_rows:
            link = links[keys[row["task_id"]]]
            if link["language"] != row["language"] or link["level"] != row["level"]:
                raise ValueError(f"Source CSV language or level mismatch: {row['task_id']}")
            recipes.append({k: link.get(k, "") for k in (
                "original_page_url", "platform_metadata", "clip_start_sec", "clip_end_sec",
                "playback_speed", "reference_times_sec", "note")})
        if any(recipe != recipes[0] for recipe in recipes):
            raise ValueError(f"Source processing differs across levels: {media_id}")
        if record.get("input_kind") in {"processed_clip", "reference_images"}:
            continue
        link = recipes[0]
        if link["original_page_url"]:
            record["source"].update(url=link["original_page_url"], kind="page")
        # The new table omits Amazon direct links and archive details. Retain known
        # public links and their verification status when no replacement is supplied.
        if link["platform_metadata"]:
            record["source"]["platform"] = link["platform_metadata"]
        start, end, speed = (float(link[k]) for k in ("clip_start_sec", "clip_end_sec", "playback_speed"))
        if not all(math.isfinite(v) for v in (start, end, speed)) or not 0 <= start < end or speed <= 0:
            raise ValueError(f"Invalid source interval or speed: {media_id}")
        if abs((end-start)/speed-record["clip"]["duration_s"]) > .1:
            raise ValueError(f"CSV interval disagrees with the frozen clip duration: {media_id}")
        record["clip"].update(start_s=start, end_s=end, playback_speed=speed)
        times = {name: float(time) for name, time in re.findall(
            r"([\w.-]+\.png)\s*=\s*([0-9.]+)", link["reference_times_sec"])}
        if set(times) != {r["name"] for r in record["reference_images"]}:
            raise ValueError(f"Source CSV reference names differ from the dataset: {media_id}")
        for ref in record["reference_images"]:
            ref["source_time_s"] = times[ref["name"]]
        crop = apply_reference_note(record, link["note"])
        if crop:
            crop_ids.append(media_id)
            existing = transforms["sources"].setdefault(media_id, {})
            existing.update(crop_reference_size=crop["crop_reference_size"],
                validation="Pixel bounds supplied in the updated source CSV; frozen input dimensions checked.")
            for name, value in crop["reference_images"].items():
                existing.setdefault("reference_images", {}).setdefault(name, {}).update(value)
            for ref in record["reference_images"]:
                ref["crop_validation"] = existing["validation"]
        if any(r.get("annotation_required") for r in record["reference_images"]):
            annotated_ids.append(media_id)
            for ref in record["reference_images"]:
                if not ref.get("annotation"):
                    raise ValueError(f"Missing camera-path annotation recipe: {media_id}/{ref['name']}")
                if sha256(safe_path(dataset, ref["annotation"]["path"])) != ref["annotation"]["sha256"]:
                    raise ValueError(f"Camera-path annotation checksum mismatch: {media_id}")
            annotation_note = "The red camera-path annotation is applied after frame extraction, cropping, and resizing."
            if annotation_note not in record["notes"]:
                record["notes"].append(annotation_note)
        if record.get("reproduction") and processing_signature(record) != previous:
            record["reproduction"] = {"status": "unverified",
                "reason": "Source URL, clip interval, frame time, or crop changed after the recorded reconstruction check."}
            transforms["sources"].setdefault(media_id, {})["reproduction"] = record["reproduction"]
    document["source_table"] = {"sha256": sha256(source_links), "records": len(links),
        "crop_note_coordinate_order": "x0, y0, x1, y1"}
    save(dataset / "sources.json", document)
    save(dataset / "media_transforms.json", transforms)
    write_source_table(dataset, document["sources"])
    refresh_checksums(dataset)
    return {"source_records": len(groups), "task_versions": len(links),
        "crop_media_ids": crop_ids, "annotated_media_ids": annotated_ids,
        "task_definitions_changed": False}


def processing_signature(record):
    return json.dumps({"url": record["source"].get("url"), "clip": record["clip"],
        "references": [{key: ref.get(key) for key in ("name", "source_time_s", "crop_xywh",
                                                     "crop_reference_size", "annotation")}
                       for ref in record["reference_images"]]}, sort_keys=True)


def write_source_table(dataset, sources):
    lines = ["# Input sources", "", "[Download and prepare inputs](README.md) · [Processing recipes](sources.json)", "",
             "| Case | Download | Processing |", "| --- | --- | --- |"]
    for media_id, record in sorted(sources.items()):
        source, clip, refs = record["source"], record["clip"], record["reference_images"]
        kind = record.get("input_kind", "full_source")
        if kind == "reference_images":
            link = " · ".join(f"[{ref['name']}]({ref['url']})" for ref in refs)
        elif source.get("url"):
            link = f"[Source]({source['url']})"
        elif source.get("archive_index_url"):
            link = f"[Official archive index]({source['archive_index_url']})"
        elif source.get("candidate_url"):
            link = f"[Candidate; unverified]({source['candidate_url']})"
        else:
            link = "Unavailable"
        steps = []
        if kind in {"reference_images", "processed_clip"}:
            lines.append(f"| `{media_id}` | {link} | Use downloaded {'images' if kind == 'reference_images' else 'clip'} directly |")
            continue
        steps.append(f"Segment {clip['start_s']:g}–{clip['end_s']:g} s")
        if clip['playback_speed'] != 1:
            steps.append(f"{clip['playback_speed']:g}× playback")
        if any(r.get("crop_required") for r in refs):
            steps.append("Fixed crop")
        if any(r.get("annotation_required") for r in refs):
            steps.append("Red camera-path guide")
        if record.get("frame_selection"):
            steps.append("Explicit source-frame sequence → encode")
        stages = {r.get("extraction", {}).get("stage") for r in refs}
        if "processed_clip" in stages:
            steps.append("Encoded clip → frame")
        if "reference_clip" in stages:
            steps.append("Independent reference-image clip → frame")
        lines.append(f"| `{media_id}` | {link} | {'; '.join(steps)} |")
    (dataset / "SOURCES.md").write_text("\n".join(lines)+"\n", encoding="utf-8")


def refresh_checksums(dataset):
    files = sorted(p for p in dataset.rglob("*") if p.is_file() and p.name != "SHA256SUMS")
    (dataset / "SHA256SUMS").write_text("".join(
        f"{sha256(p)}  {p.relative_to(dataset).as_posix()}\n" for p in files), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=Path(__file__).resolve().parents[1] / "data")
    parser.add_argument("--source-links", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(update(args.data_dir, args.source_links), indent=2))
