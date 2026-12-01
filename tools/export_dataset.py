#!/usr/bin/env python3
"""Export anonymous, media-free PrevisWorld definitions from a frozen Harbor bundle."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess

from source_metadata import apply_reference_note, read_source_links


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def portable_provenance(value):
    """Localize quote paths and omit inaccessible historical revision locations."""
    if isinstance(value, list):
        return [portable_provenance(v) for v in value]
    if isinstance(value, dict):
        result = {}
        for key, item in value.items():
            if key == "revision_path":
                continue
            if key == "path" and isinstance(item, str) and item.endswith("query.md") and Path(item).is_absolute():
                item = "query.md"
            result[key] = portable_provenance(item)
        return result
    return value


def probe(path):
    result = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_streams", "-of", "json", str(path)], text=True))
    stream = result["streams"][0]
    return {"width": stream["width"], "height": stream["height"],
            "fps": stream["avg_frame_rate"], "duration_s": float(stream["duration"])}


def export(bundle, source_links, output, transforms=None, source_overrides=None):
    from PIL import Image

    bundle, output = Path(bundle).resolve(), Path(output).resolve()
    if output.exists():
        raise ValueError("Use a new output directory; existing releases are never overwritten")
    source = read_json(bundle / "manifest.json")
    transforms_root = Path(transforms).resolve().parent if transforms else None
    transforms = read_json(transforms)["sources"] if transforms else {}
    source_overrides = read_json(source_overrides)["sources"] if source_overrides else {}
    lookup = read_source_links(source_links)
    identities, counts, category_counts, category_numbers = {}, Counter(), Counter(), {}
    for task in source["tasks"]:
        key = (task["modality"], task["category"], task["case_id"])
        if key not in identities:
            counts[task["modality"]] += 1
            identities[key] = counts[task["modality"]]
            group = (task["modality"], task["category"])
            category_counts[group] += 1
            category_numbers[key] = category_counts[group]
    if counts != Counter(t2c=105, i2c=50, v2c=50):
        raise ValueError(f"Expected 205 independent tasks, found {dict(counts)}")
    output.mkdir(parents=True)
    rows, sources, media_cache = [], {}, {}
    topics = {"human", "scene", "product", "manipulation", "vehicle", "nature",
              "ad", "film", "dance", "embodied", "driving", "other"}
    for task in source["tasks"]:
        mod, level = task["modality"], task["level"]
        number = identities[(mod, task["category"], task["case_id"])]
        base_id = f"previsworld_{mod}_{number:03d}"
        task_id = f"previsworld_{mod}_{level}_{number:03d}"
        definition = bundle / task["task_path"] / "tests/definition"
        target = output / "tasks" / task_id
        target.mkdir(parents=True)
        query = (definition / "query.md").read_bytes()
        if digest(definition / "query.md") != task["query_sha256"]:
            raise ValueError(f"Frozen query integrity failure: {task_id}")
        (target / "query.md").write_bytes(query)
        checkpoints = read_json(definition / "checkpoints.json")
        rb_file = "rubrics.json" if (definition / "rubrics.json").exists() else "rubric.json"
        rubrics = read_json(definition / rb_file)
        clean_checkpoints = portable_provenance(checkpoints)
        if clean_checkpoints == checkpoints:
            (target / "checkpoints.json").write_bytes((definition / "checkpoints.json").read_bytes())
        else:
            write_json(target / "checkpoints.json", clean_checkpoints)
        (target / "rubrics.json").write_bytes((definition / rb_file).read_bytes())
        original = read_json(definition / "case.json")
        category = task["category"] if task["category"] in topics else "general"
        metadata = {"case_id": task_id, "source_case_id": task_id, "clip_id": base_id,
                    "modality": mod, "level": level, "language": task["language"],
                    "category": category, "query_sha256": digest(target / "query.md")}
        if "duration_s" in original:
            metadata["duration_s"] = original["duration_s"]
        if mod == "t2c":
            manifest = read_json(definition / "request_manifest.json")
            manifest["case_key"] = f"t2c/{level}/{task_id}"
            manifest["checkpoints_path"] = "checkpoints.json"
            manifest["rubrics_path"] = "rubrics.json"
            for group in manifest["groups"]:
                group["request_group_id"] = task_id + "_" + group["group_id"]
            write_json(target / "request_manifest.json", manifest)
        else:
            key = (mod, task["category"], task["case_id"])
            link = lookup[(mod, f"{task['category']}/{level}/case_{category_numbers[key]:04d}")]
            if link["language"] != task["language"] or link["level"] != level:
                raise ValueError(f"Media identity mismatch: {task_id}")
            if base_id not in media_cache:
                # Source paths are used only for export-time inspection and never published.
                if mod == "v2c":
                    clip = definition / "reference.mp4"
                else:
                    clip = Path(source["source_root"]) / "I2C" / task["case_id"] / "source_clip.mp4"
                media_cache[base_id] = probe(clip)
            media_spec = media_cache[base_id]
            url = link["original_page_url"] or None
            kind = "page" if url else "unavailable"
            if not url and link["source_media_uri"].startswith(("http://", "https://")):
                url, kind = link["source_media_uri"], "direct"
            # Private OSS paths and unverified platform identifiers are not release links.
            media = {"media_id": base_id, "modality": mod,
                     "source": {"url": url, "kind": kind, "platform": link["platform_metadata"]},
                     "clip": {"start_s": float(link["clip_start_sec"]),
                              "end_s": float(link["clip_end_sec"]),
                              "playback_speed": float(link["playback_speed"]), **media_spec},
                     "reference_images": [], "notes": []}
            transform = transforms.get(base_id, {})
            for field in ("input_kind", "clip_processing", "benchmark_video_pixel_sha256", "benchmark_video_timing_sha256", "reproduction", "frame_selection"):
                if field in transform:
                    media[field] = transform[field]
            if transform.get("source", {}).get("reproduction_download"):
                media["source"]["reproduction_download"] = transform["source"]["reproduction_download"]
            if media.get("input_kind") in {"processed_clip", "reference_images"}:
                media["source"] = dict(transform["source"])
                media["clip"] = dict(transform["clip"])
                url = media["source"]["url"]
            if not url and base_id in source_overrides:
                previous = source_overrides[base_id]["source"]
                if previous.get("url") and not previous["url"].startswith(("http://", "https://")):
                    raise ValueError("Source overrides must use external HTTP(S) URLs")
                if link["platform_metadata"] and previous.get("platform") != link["platform_metadata"]:
                    raise ValueError("Source override platform differs from the CSV")
                media["source"].update(previous)
                url = previous.get("url")
            if not url:
                media["notes"].append("An external source URL or a local source-video override is required.")
            if link["platform_metadata"] == "ikea_asm" and media.get("input_kind") != "reference_images":
                media["source"].update(dataset_url="https://ikeaasm.github.io/",
                    archive_name="ikea_asm_RGB_Lack_Coffee_Table_dev3.tar",
                    archive_member="Lack_Coffee_Table/0001_oak_table_02_01_2019_08_16_14_03/dev3/images/scan_video.avi")
            if mod == "v2c":
                metadata["reference_video"] = "references/reference.mp4"
                media["benchmark_video_sha256"] = digest(definition / "reference.mp4")
                if media.get("frame_selection"):
                    selection = media["frame_selection"]
                    resource = (transforms_root / selection["path"]).resolve()
                    if not resource.is_relative_to(transforms_root) or digest(resource) != selection["sha256"]:
                        raise ValueError("Frame-selection resource integrity failure")
                    destination = output / selection["path"]
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    destination.write_bytes(resource.read_bytes())
            else:
                parsed_times = dict((name, float(time)) for name, time in re.findall(
                    r"([\w.-]+\.png)\s*=\s*([0-9.]+)", link["reference_times_sec"]))
                refs = read_json(definition / "references.json")
                ordered = []
                for ref in refs["references"]:
                    name = ref["path"]
                    if name not in parsed_times:
                        raise ValueError(f"Missing original-source frame timestamp: {task_id}/{name}")
                    clean = {"index": ref["index"], "in_output": ref["in_output"],
                             "t_output": ref.get("t_output"), "name": name,
                             "path": "references/" + name, "sha256": ref["sha256"]}
                    ordered.append(clean)
                    with Image.open(definition / name) as im:
                        width, height = im.size
                        pixel_hash = hashlib.sha256(f"RGB:{width}:{height}:".encode())
                        pixel_hash.update(im.convert("RGB").tobytes())
                    cropped = "裁剪" in link["clip_window_note"]
                    media["reference_images"].append({"name": name, "index": ref["index"],
                        "in_output": ref["in_output"], "t_output": ref.get("t_output"),
                        "source_time_s": parsed_times[name], "sha256": ref["sha256"],
                        "width": width, "height": height, "pixel_sha256": pixel_hash.hexdigest(),
                        "crop_required": cropped, "crop_xywh": None})
                    if transform:
                        media["reference_images"][-1].update(transform.get("reference_images", {}).get(name, {}))
                        if transform.get("crop_reference_size"):
                            media["reference_images"][-1].update(crop_reference_size=transform["crop_reference_size"],
                                crop_validation=transform["validation"])
                if media.get("input_kind") == "reference_images":
                    for ref in media["reference_images"]:
                        for field in ("source_time_s", "crop_required", "crop_xywh", "crop_ltrb", "crop_reference_size",
                                      "crop_validation", "annotation_required", "annotation", "extraction"):
                            ref.pop(field, None)
                else:
                    apply_reference_note(media, link["note"])
                for ref in media["reference_images"]:
                    if ref.get("annotation"):
                        annotation = ref["annotation"]
                        resource = (transforms_root / annotation["path"]).resolve()
                        if not resource.is_relative_to(transforms_root) or digest(resource) != annotation["sha256"]:
                            raise ValueError("Annotation resource integrity failure")
                        annotation_target = output / annotation["path"]
                        annotation_target.parent.mkdir(parents=True, exist_ok=True)
                        annotation_target.write_bytes(resource.read_bytes())
                metadata["ordered_references"] = ordered
                write_json(target / "references.json", {"type": refs.get("type"), "references": ordered})
                if media.get("input_kind") != "reference_images":
                    media["notes"].append("Reference images use the recorded source, frame time, crop, and dimensions.")
                if any(r.get("crop_required") and r.get("crop_xywh") is None for r in media["reference_images"]):
                    media["notes"].append("Some reference images are cropped. Supply exact image URLs or crop coordinates before reconstructing them.")
                if any(r.get("annotation_required") for r in media["reference_images"]):
                    media["notes"].append("The red camera-path annotation is applied after frame extraction, cropping, and resizing.")
            if base_id in sources and sources[base_id] != media:
                raise ValueError(f"Media differs across levels: {base_id}")
            sources[base_id] = media
            metadata.setdefault("duration_s", media_spec["duration_s"])
        write_json(target / "case.json", metadata)
        cps = checkpoints["checkpoints"] if isinstance(checkpoints, dict) else checkpoints
        rbs = rubrics["rubrics"] if isinstance(rubrics, dict) else rubrics
        if Counter(cid for r in rbs for cid in r["checkpoint_ids"]) != Counter(c["id"] for c in cps):
            raise ValueError(f"Invalid frozen checkpoint partition: {task_id}")
        rows.append({"task_id": task_id, "base_id": base_id, "modality": mod, "level": level,
                     "language": task["language"], "category": category,
                     "path": f"tasks/{task_id}", "media_id": base_id if mod != "t2c" else None,
                     "checkpoint_count": len(cps), "rubric_count": len(rbs),
                     "source_definition_sha256": {"query.md": digest(definition / "query.md"),
                         "checkpoints.json": digest(definition / "checkpoints.json"), "rubrics.json": digest(definition / rb_file)},
                     "definition_sha256": {f.name: digest(f) for f in sorted(target.iterdir())}})
    rows.sort(key=lambda r: (r["modality"], r["task_id"]))
    if len(rows) != 615 or Counter(r["level"] for r in rows) != Counter(L1=205, L2=205, L3=205):
        raise ValueError("The release must contain all 615 L1-L3 versions")
    (output / "manifest.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    write_json(output / "sources.json", {"format": "previsworld-media-v1", "sources": sources,
        "source_table": {"sha256": digest(source_links), "records": len(lookup),
                         "crop_note_coordinate_order": "x0, y0, x1, y1"}})
    write_json(output / "manifest.json", {"format": "previsworld-dataset-v1", "independent_tasks": 205,
        "task_versions": 615, "counts_by_modality": dict(Counter(r["modality"] for r in rows)),
        "counts_by_level": dict(Counter(r["level"] for r in rows)),
        "checkpoints": sum(r["checkpoint_count"] for r in rows),
        "rubrics": sum(r["rubric_count"] for r in rows), "binary_media_in_repository": False,
        "missing_external_source_ids": sorted(k for k, v in sources.items() if not v["source"]["url"]),
        "reference_image_links": "Final image URLs or source-video frame and crop recipes", "excluded_levels": ["L4"],
        "preservation": {"queries_byte_identical": True, "checkpoint_scoring_fields_unchanged": True,
                         "rubrics_byte_identical": True,
                         "changes": ["Anonymous task IDs and neutral categories", "Relative definition/media paths",
                                     "Anonymous request-group IDs; sampling and group membership retained",
                                     "Local quote provenance paths; inaccessible revision paths omitted"]}})
    files = sorted(p for p in output.rglob("*") if p.is_file())
    (output / "SHA256SUMS").write_text("".join(f"{digest(p)}  {p.relative_to(output).as_posix()}\n" for p in files), encoding="utf-8")
    print(json.dumps(read_json(output / "manifest.json"), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--harbor-source", type=Path, required=True)
    parser.add_argument("--source-links", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--transforms", type=Path, help="Public image-crop metadata keyed by media_id")
    parser.add_argument("--source-overrides", type=Path,
                        help="Existing public sources.json to retain links omitted from the source CSV")
    args = parser.parse_args()
    export(args.harbor_source, args.source_links, args.output, args.transforms, args.source_overrides)
