#!/usr/bin/env python3
"""Rebuild recorded video frame sequences after complete public-source downloads."""
from __future__ import annotations

import argparse
from fractions import Fraction
import math
from pathlib import Path
import subprocess
import sys

from prepare_inputs import (ROOT, check_clip_spec, clip_processing, load, probe,
                            processing_runtime, safe_path, save, sha256,
                            source_path, video_pixel_sha256, video_timing_sha256)


def reconstruct(record, source, target, data_dir):
    """Select complete decoded source frames; never change or patch their pixels."""
    source, target = Path(source).resolve(), Path(target).resolve()
    if source == target:
        raise ValueError("The corrected output must differ from the complete source")
    resource = record["frame_selection"]
    profile_path = safe_path(data_dir, resource["path"])
    if sha256(profile_path) != resource["sha256"]:
        raise ValueError("Frame-selection profile checksum mismatch")
    profile = load(profile_path)
    spec = record["clip"]
    if profile.get("format") != "previsworld-frame-selection-v1" or profile["nominal_clip"] != spec:
        raise ValueError("Frame selection predates the current source interval or clip specification")
    indices = profile["source_frame_indices"]
    if (not indices or any(type(i) is not int or i < 0 for i in indices)
            or any(a > b for a, b in zip(indices, indices[1:]))):
        raise ValueError("Frame indices must be nonnegative integers in presentation order")
    if abs(len(indices) / float(Fraction(spec["fps"])) - spec["duration_s"]) > .0001:
        raise ValueError("Frame-selection length differs from the frozen clip duration")
    start, end = profile["decode_window_s"]
    full = probe(source)
    if not all(math.isfinite(x) for x in [start, end]) or not 0 <= start < end <= full["duration_s"] + .1:
        raise ValueError("The decode window lies outside the complete source")
    recipe = clip_processing(record)
    scale = f"scale={spec['width']}:{spec['height']}:flags={recipe.get('scale_filter', 'bicubic')}"
    if recipe.get("resize_mode") == "contain":
        scale += ":force_original_aspect_ratio=decrease"
        scale += f",pad={spec['width']}:{spec['height']}:(ow-iw)/2:(oh-ih)/2"
    scale += ",setsar=1"
    expected = record.get("benchmark_video_pixel_sha256")
    expected_timing = record.get("benchmark_video_timing_sha256")
    if not expected or not expected_timing:
        raise ValueError("Frame selection requires complete frozen video identity hashes")
    identity = {"source_sha256": sha256(source), "profile_sha256": resource["sha256"],
                "clip": spec, "encoding": recipe,
                "runtime": {**processing_runtime(), "frame_selection_implementation_sha256": sha256(Path(__file__))}}
    state_path = target.with_suffix(".frame-selection.json")
    previous = load(state_path) if state_path.exists() else {}
    if previous.get("identity") == identity and target.exists() and sha256(target) == previous.get("sha256"):
        return previous
    target.parent.mkdir(parents=True, exist_ok=True)
    target.unlink(missing_ok=True)
    raw = target.with_suffix(".decoded-window.yuv")
    partial = target.with_suffix(".partial.mp4")
    w, h = spec["width"], spec["height"]
    frame_bytes = w * h * 3 // 2
    try:
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-threads", "2", "-ss", str(start),
            "-i", str(source), "-t", str(end-start), "-filter_threads", "1", "-vf",
            scale,
            "-pix_fmt", "yuv420p", "-vsync", "0", "-f", "rawvideo", str(raw)], check=True)
        native_count, remaining = divmod(raw.stat().st_size, frame_bytes)
        if remaining or native_count != profile["decoded_source_frames"] or indices[-1] >= native_count:
            raise ValueError("Decoded source frames differ from the recorded rendition/seek window")
        args = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pixel_format", "yuv420p",
            "-video_size", f"{w}x{h}", "-framerate", str(spec["fps"]), "-i", "-", "-an", "-c:v", "libx264",
            "-preset", recipe.get("preset", "medium"), "-crf", str(recipe.get("crf", 18)),
            "-threads", str(recipe.get("threads", 1)), "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
        colors = {"color_space": "colorspace", "color_primaries": "color_primaries",
                  "color_transfer": "color_trc", "color_range": "color_range"}
        for key, value in profile.get("color_metadata", {}).items():
            if key not in colors:
                raise ValueError("Unknown frame color metadata")
            args.extend(["-" + colors[key], value])
        with raw.open("rb") as frames, subprocess.Popen([*args, str(partial)], stdin=subprocess.PIPE) as encoder:
            previous_index, frame = -1, None
            try:
                for index in indices:
                    if index != previous_index:
                        frames.seek(index * frame_bytes)
                        frame = frames.read(frame_bytes)
                        previous_index = index
                    if len(frame) != frame_bytes:
                        raise ValueError("Incomplete decoded source frame")
                    encoder.stdin.write(frame)
            finally:
                encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError("Frame-selection encoding failed")
        check_clip_spec(partial, spec)
        decoded = video_pixel_sha256(partial)
        timing = video_timing_sha256(partial)
        if decoded["pixel_sha256"] != expected or timing != expected_timing:
            raise ValueError("Selected video frames or native timing differ from the frozen input")
        partial.replace(target)
        result = {"identity": identity, "path": str(target), "kind": "processed_clip",
                  "full_source_sha256": identity["source_sha256"], "sha256": sha256(target),
                  **decoded, "timing_sha256": timing, "decoded_source_frames": native_count}
        save(state_path, result)
        return result
    finally:
        raw.unlink(missing_ok=True)
        partial.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--source-map", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    mapping = load(args.source_map)
    sources = load(args.data_dir / "sources.json")["sources"]
    args.output.mkdir(parents=True, exist_ok=True)
    corrected, report = {}, {"media": {}, "errors": {}, "network_access": False}
    for mid, entry in mapping.items():
        kind = entry.get("kind", "full_source") if isinstance(entry, dict) else "full_source"
        corrected[mid] = entry
        if sources[mid].get("frame_selection") and kind == "full_source":
            try:
                local = source_path(mid, entry, None, args.source_map.resolve().parent)
                if local is None:
                    raise ValueError("Frame selection requires a complete local source video")
                result = reconstruct(sources[mid], local, args.output / (mid + ".mp4"), args.data_dir)
                metadata = entry if isinstance(entry, dict) else {}
                corrected[mid] = {**metadata, "path": result["path"], "kind": "processed_clip"}
                report["media"][mid] = result
                print(f"Reconstructed {mid}", flush=True)
            except Exception as error:
                corrected.pop(mid)
                report["errors"][mid] = str(error)
        if mid not in corrected:
            save(args.output / "source-map.json", corrected)
            save(args.output / "frame_selection_report.json", report)
            continue
        current = corrected[mid]
        if isinstance(current, str):
            local = Path(current).expanduser()
            if not local.is_absolute():
                local = args.source_map.resolve().parent / local
            corrected[mid] = str(local.resolve())
        elif isinstance(current, dict):
            # The returned map lives in a different directory. Keep image-only
            # overrides and resolve their paths against the original map.
            corrected[mid] = {**current}
            if current.get("path"):
                corrected[mid]["path"] = str(source_path(mid, current, None, args.source_map.resolve().parent))
            if current.get("reference_images"):
                corrected[mid]["reference_images"] = {}
                for name, override in current["reference_images"].items():
                    item = {"path": override} if isinstance(override, str) else {**override}
                    if item.get("path"):
                        local = Path(item["path"]).expanduser()
                        if not local.is_absolute():
                            local = args.source_map.resolve().parent / local
                        item["path"] = str(local.resolve())
                    corrected[mid]["reference_images"][name] = item
        save(args.output / "source-map.json", corrected)
        save(args.output / "frame_selection_report.json", report)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
