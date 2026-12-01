"""Read source tables and translate image-processing notes into public metadata."""
from __future__ import annotations

from collections import Counter
import csv
from pathlib import Path
import re


def read_source_links(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    lookup = {}
    for original in rows:
        row = dict(original)
        row["platform_metadata"] = row.get("platform") or row.get("platform_metadata", "")
        row.setdefault("source_media_uri", "")
        row.setdefault("clip_window_note", "")
        key = (row["task"].lower(), row["final_case_id"])
        if key in lookup:
            raise ValueError(f"Duplicate source-table identity: {key}")
        lookup[key] = row
    return lookup


def source_case_keys(rows):
    """Resolve category-based source-table IDs from stable public task numbers."""
    counts, identities, result = Counter(), {}, {}
    for row in sorted(rows, key=lambda r: (r["modality"], r["base_id"], r["level"])):
        if row["modality"] == "t2c":
            continue
        base = row["base_id"]
        group = (row["modality"], row["category"])
        if base not in identities:
            counts[group] += 1
            identities[base] = counts[group]
        result[row["task_id"]] = (row["modality"],
            f"{row['category']}/{row['level']}/case_{identities[base]:04d}")
    return result


def crop_instructions(note, names, fallback_canvas=None):
    """CSV corners are x0,y0,x1,y1; internal rectangles are x,y,width,height."""
    note = note.replace("（", "(").replace("）", ")").replace("，", ",")
    boxes = list(re.finditer(r"\((\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\)", note))
    if not boxes:
        return None
    canvas_match = re.search(r"(\d+)\s*[×xX]\s*(\d+)", note)
    canvas = [int(v) for v in canvas_match.groups()] if canvas_match else fallback_canvas
    if not canvas or len(canvas) != 2 or min(canvas) <= 0:
        raise ValueError("The crop note needs its original frame canvas dimensions")
    crops = {}
    for index, match in enumerate(boxes):
        left, top, right, bottom = map(int, match.groups())
        if not 0 <= left < right <= canvas[0] or not 0 <= top < bottom <= canvas[1]:
            raise ValueError("A CSV crop lies outside its reference canvas")
        prefix = note[boxes[index-1].end() if index else 0:match.start()]
        labels = list(re.finditer(r"ref_(\d+)(?:\.png)?(?:\s*[–—−-]\s*(?:ref_)?(\d+)(?:\.png)?)?", prefix))
        if labels:
            label = labels[-1]
            first = int(label.group(1)); last = int(label.group(2) or first)
            if last < first:
                raise ValueError("A reference range is reversed")
            selected = [f"ref_{n:02d}.png" for n in range(first, last+1)]
        elif len(boxes) == 1:
            selected = names
        else:
            raise ValueError("Every per-image crop needs a reference name")
        for name in selected:
            if name not in names or name in crops:
                raise ValueError(f"Unknown or duplicate crop reference: {name}")
            crops[name] = [left, top, right-left, bottom-top]
    for name in names:
        if name not in crops:
            if "整帧" not in note:
                raise ValueError(f"The crop note omits {name}")
            crops[name] = [0, 0, *canvas]
    return {"crop_reference_size": list(canvas), "reference_images": {
        name: {"crop_xywh": box, "crop_ltrb": [box[0], box[1], box[0]+box[2], box[1]+box[3]],
               "crop_required": box != [0, 0, *canvas]}
        for name, box in crops.items()}}


def apply_reference_note(record, note):
    refs = record["reference_images"]
    if not refs:
        return None
    canvases = {tuple(r["crop_reference_size"]) for r in refs if r.get("crop_reference_size")}
    fallback = list(next(iter(canvases))) if len(canvases) == 1 else None
    if fallback is None and "整帧" in note:
        fallback = [max(r["width"] for r in refs), max(r["height"] for r in refs)]
    instructions = crop_instructions(note, [r["name"] for r in refs], fallback)
    if "裁剪" in note and instructions is None:
        raise ValueError("A source-table crop note has no explicit pixel bounds")
    for ref in refs:
        if instructions:
            crop = instructions["reference_images"][ref["name"]]
            if crop["crop_xywh"][2:] != [ref["width"], ref["height"]]:
                raise ValueError(f"CSV crop size differs from the frozen input: {ref['name']}")
            ref.update(crop, crop_reference_size=instructions["crop_reference_size"])
        if "红色运镜示意线" in note:
            ref["annotation_required"] = True
    return instructions
