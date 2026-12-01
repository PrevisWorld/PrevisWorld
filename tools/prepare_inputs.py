#!/usr/bin/env python3
"""Offline PrevisWorld preparation: clip local videos, extract frames, and crop images."""
from __future__ import annotations

import argparse
from bisect import bisect_left
from collections import Counter
import fnmatch
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
VIDEO_SUFFIXES = {".mp4", ".webm", ".mkv", ".avi", ".mov", ".m4v"}
ACCEPTED_REPRODUCTION_STATUSES = {"exact", "visual_accepted"}


def visually_accepted(record):
    """The dataset author approved this source/recipe by visual comparison."""
    return record.get("reproduction", {}).get("status") == "visual_accepted"


@lru_cache(maxsize=1)
def processing_runtime():
    from PIL import __version__ as pillow_version
    return {"implementation_sha256": sha256(Path(__file__)), "pillow": pillow_version,
            **{name: hashlib.sha256(subprocess.check_output([name, "-version"])).hexdigest()
               for name in ("ffmpeg", "ffprobe")}}


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def sha256(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            value.update(chunk)
    return value.hexdigest()


def pixel_sha256(image):
    from PIL import Image
    if not isinstance(image, Image.Image):
        with Image.open(image) as original:
            return pixel_sha256(original)
    image = image.convert("RGB")
    digest = hashlib.sha256(f"RGB:{image.width}:{image.height}:".encode())
    digest.update(image.tobytes())
    return digest.hexdigest()


def video_pixel_sha256(path):
    """Hash decoded RGB frames and their relative presentation times, not MP4 metadata."""
    path = Path(path).resolve()
    return _video_pixel_sha256(str(path), path.stat().st_mtime_ns)


def video_timing_sha256(path):
    """Check native presentation times without rounding them to the output FPS grid."""
    path = Path(path).resolve()
    return _video_timing_sha256(str(path), path.stat().st_mtime_ns)


@lru_cache(maxsize=8)
def _video_timing_sha256(path, modified_ns):
    document = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-threads", "2", "-select_streams", "v:0",
        "-show_entries", "stream=time_base:frame=best_effort_timestamp,pkt_duration,duration",
        "-of", "json", path], text=True))
    time_base = Fraction(document["streams"][0]["time_base"])
    frames = document.get("frames", [])
    if not frames:
        raise ValueError("The video has no native frame timestamps")
    origin = int(frames[0]["best_effort_timestamp"])
    digest = hashlib.sha256(b"previsworld-native-frame-timing-v1:")
    for frame in frames:
        duration = frame.get("duration", frame.get("pkt_duration"))
        if duration is None:
            raise ValueError("Native frame duration is missing")
        relative = (int(frame["best_effort_timestamp"]) - origin) * time_base
        digest.update(f"{relative}:{int(duration) * time_base}:".encode())
    return digest.hexdigest()


@lru_cache(maxsize=8)
def _video_pixel_sha256(path, modified_ns):
    info = probe(path)
    output = subprocess.check_output([
        "ffmpeg", "-nostdin", "-v", "error", "-threads", "2", "-i", path,
        "-map", "0:v:0", "-an", "-filter_threads", "1", "-pix_fmt", "rgb24",
        "-vsync", "0", "-f", "framehash", "-hash", "sha256", "-"], text=True)
    match = re.search(r"^#tb 0:\s*(\d+/\d+)", output, re.MULTILINE)
    if not match:
        raise ValueError("Decoded video frame time base is missing")
    time_base = Fraction(match.group(1))
    digest = hashlib.sha256(f"RGB:{info['width']}:{info['height']}:{Fraction(info['fps'])}:".encode())
    count, origin = 0, None
    for line in output.splitlines():
        if not line or line.startswith("#"):
            continue
        values = [v.strip() for v in line.split(",")]
        if len(values) != 6 or values[0] != "0":
            raise ValueError("Unexpected decoded frame-hash record")
        pts, duration = int(values[2]), int(values[3])
        origin = pts if origin is None else origin
        digest.update(f"{(pts-origin)*time_base}:{duration*time_base}:".encode())
        digest.update(bytes.fromhex(values[5]))
        count += 1
    if not count:
        raise ValueError("The video has no decoded frames")
    return {"pixel_sha256": digest.hexdigest(), "frame_count": count,
            "format": "previsworld-rgb-frame-timeline-sha256-v1"}


def selected(dataset, patterns=None, modality=None, level=None):
    rows = [json.loads(line) for line in (Path(dataset) / "manifest.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    rows = [r for r in rows if (not modality or r["modality"] == modality)
            and (not level or r["level"] == level)
            and (not patterns or any(fnmatch.fnmatchcase(r["task_id"], p) for p in patterns))]
    if not rows:
        raise ValueError("No tasks match the selection")
    return rows


def safe_path(root, relative):
    root = Path(root).resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError("A dataset path escapes its root")
    return path


def verify(dataset, rows=None, require_media=False):
    dataset = Path(dataset).resolve()
    rows = rows or selected(dataset)
    sources = load(dataset / "sources.json")["sources"]
    decoded_videos = {}
    if len({r["task_id"] for r in rows}) != len(rows):
        raise ValueError("Duplicate task IDs")
    for row in rows:
        folder = safe_path(dataset, row["path"])
        for name, expected in row["definition_sha256"].items():
            path = safe_path(folder, name)
            if not path.is_file() or sha256(path) != expected:
                raise ValueError(f"Definition checksum mismatch: {row['task_id']}/{name}")
        def members(name, key):
            value = load(folder / name)
            return value[key] if isinstance(value, dict) else value
        cps, rbs = members("checkpoints.json", "checkpoints"), members("rubrics.json", "rubrics")
        cp_ids, rb_ids = [c["id"] for c in cps], [r["id"] for r in rbs]
        if not cp_ids or not rb_ids or len(set(cp_ids)) != len(cp_ids) or len(set(rb_ids)) != len(rb_ids):
            raise ValueError(f"Empty or duplicate checkpoint/rubric IDs: {row['task_id']}")
        if Counter(c for r in rbs for c in r["checkpoint_ids"]) != Counter(cp_ids):
            raise ValueError(f"Invalid rubric partition: {row['task_id']}")
        if row["modality"] == "t2c":
            request = load(folder / "request_manifest.json")
            if Counter(c for group in request["groups"] for c in group["checkpoint_ids"]) != Counter(cp_ids):
                raise ValueError(f"Invalid request-group partition: {row['task_id']}")
        elif row["modality"] == "i2c":
            refs = load(folder / "references.json")["references"]
            metadata = load(folder / "case.json")
            if refs != metadata["ordered_references"]:
                raise ValueError("Reference order differs between definitions")
            for index, ref in enumerate(refs, 1):
                if ref["index"] != index or type(ref["in_output"]) is not bool:
                    raise ValueError("Reference ordering/role must be explicit")
                if ref["in_output"] and not 0 <= ref["t_output"] <= metadata["duration_s"]:
                    raise ValueError("In-output reference time lies outside the requested duration")
                if require_media:
                    p = safe_path(folder, ref["path"])
                    if not p.is_file() or sha256(p) != ref["sha256"]:
                        raise ValueError(f"Missing or changed reference: {row['task_id']}/{ref['name']}")
                    source_ref = sources[row["media_id"]]["reference_images"][index-1]
                    from PIL import Image
                    with Image.open(p) as image:
                        image.load()
                        if image.size != (source_ref["width"], source_ref["height"]):
                            raise ValueError(f"Reference dimensions differ from the input specification: {row['task_id']}/{ref['name']}")
                    if not visually_accepted(sources[row["media_id"]]) and source_ref.get("pixel_sha256") and pixel_sha256(p) != source_ref["pixel_sha256"]:
                        raise ValueError(f"Reference pixels differ from the benchmark: {row['task_id']}/{ref['name']}")
        elif require_media:
            video = folder / "references/reference.mp4"
            if not video.is_file():
                raise ValueError(f"Missing reference video: {row['task_id']}")
            info = probe(video)
            spec = sources[row["media_id"]]["clip"]
            if (info["width"], info["height"]) != (spec["width"], spec["height"]) or Fraction(info["fps"]) != Fraction(spec["fps"]) or abs(info["duration_s"]-spec["duration_s"]) > 2/float(Fraction(spec["fps"])):
                raise ValueError(f"Reference video does not meet the input specification: {row['task_id']}")
            expected = sources[row["media_id"]].get("benchmark_video_pixel_sha256")
            if expected and not visually_accepted(sources[row["media_id"]]):
                digest = sha256(video)
                if digest not in decoded_videos:
                    decoded_videos[digest] = {
                        "pixels": video_pixel_sha256(video)["pixel_sha256"],
                        "timing": video_timing_sha256(video)}
                if decoded_videos[digest]["pixels"] != expected:
                    raise ValueError(f"Reference video frames or timing differ from the benchmark: {row['task_id']}")
                timing = sources[row["media_id"]].get("benchmark_video_timing_sha256")
                if timing and decoded_videos[digest]["timing"] != timing:
                    raise ValueError(f"Native reference video timing differs from the benchmark: {row['task_id']}")
        if row["media_id"] and row["media_id"] not in sources:
            raise ValueError(f"Missing source record: {row['task_id']}")
    return {"verified_tasks": len(rows), "media_checked": require_media,
            "counts_by_modality": dict(Counter(r["modality"] for r in rows))}


def probe(path):
    result = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_streams",
        "-show_format", "-of", "json", str(path)], text=True))
    if not result.get("streams"):
        raise ValueError("Source has no video stream")
    stream = result["streams"][0]
    duration = float(stream.get("duration") or result.get("format", {}).get("duration") or 0)
    fps = stream.get("avg_frame_rate") or stream.get("r_frame_rate")
    if not duration > 0 or not fps or Fraction(fps) <= 0:
        raise ValueError("Source duration and frame rate must be available")
    return {"width": stream["width"], "height": stream["height"], "fps": fps, "duration_s": duration}


def clip_video(source, target, start, end, speed=1.0, fps=None, width=None, height=None, duration=None,
               resize_mode="stretch", scale_filter="lanczos", preset="medium", crf=18,
               threads=None, timestamp_mode="first_frame", frame_rate_mode="filter", fps_round="near",
               seek_mode="input"):
    values = [start, end, speed] + ([] if duration is None else [duration])
    if not all(math.isfinite(float(v)) for v in values) or start < 0 or end <= start or speed <= 0:
        raise ValueError("Use finite times with 0 <= start < end and speed > 0")
    source, target = Path(source).resolve(), Path(target).resolve()
    if source == target:
        raise ValueError("The output must differ from the source")
    info = probe(source)
    rate = Fraction(fps or info["fps"])
    if rate <= 0 or rate > 1000:
        raise ValueError("Invalid output fps")
    if (width is None) != (height is None):
        raise ValueError("Specify both width and height")
    if resize_mode not in {"stretch", "contain"} or scale_filter not in {"lanczos", "bicubic", "bilinear"}:
        raise ValueError("Use stretch/contain resizing and lanczos/bicubic/bilinear scaling")
    if timestamp_mode not in {"first_frame", "requested_start"}:
        raise ValueError("Use first_frame or requested_start timestamp alignment")
    if frame_rate_mode not in {"filter", "output"}:
        raise ValueError("Use filter or output frame-rate conversion")
    if seek_mode not in {"input", "output"}:
        raise ValueError("Use input or output seeking")
    if fps_round not in {"near", "down", "up", "zero", "inf"}:
        raise ValueError("Invalid frame-rate timestamp rounding mode")
    if preset not in {"ultrafast", "superfast", "veryfast", "faster", "fast", "medium", "slow", "slower", "veryslow"}:
        raise ValueError("Invalid H.264 preset")
    if not math.isfinite(float(crf)) or not 0 <= float(crf) <= 51:
        raise ValueError("CRF must be finite and between 0 and 51")
    if threads is not None and (type(threads) is not int or not 1 <= threads <= 128):
        raise ValueError("Encoder threads must be an integer between 1 and 128")
    tolerance = max(0.1, 2 / float(rate))
    if end > info["duration_s"] + tolerance or start >= info["duration_s"]:
        raise ValueError("The requested interval lies outside the source video")
    end = min(end, info["duration_s"])
    timestamp = "PTS-STARTPTS" if timestamp_mode == "first_frame" else "PTS"
    filters = ([] if seek_mode == "output" else [f"trim=duration={end-start:.9f}"])
    filters.append(f"setpts=({timestamp})/{speed:.9f}")
    if frame_rate_mode == "filter":
        filters.append(f"fps={rate}:round={fps_round}")
    if width is not None:
        if width <= 0 or height <= 0 or width % 2 or height % 2:
            raise ValueError("H.264 dimensions must be positive and even")
        scale = f"scale={width}:{height}:flags={scale_filter}"
        if resize_mode == "contain":
            scale += ":force_original_aspect_ratio=decrease"
            filters.extend([scale, f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2", "setsar=1"])
        else:
            filters.extend([scale, "setsar=1"])
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(target.stem + ".partial.mp4")
    args = ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y", "-threads", "2"]
    if seek_mode == "input":
        args.extend(["-ss", f"{start:.9f}"])
    args.extend(["-i", str(source)])
    if seek_mode == "output":
        args.extend(["-ss", f"{start/speed:.9f}"])
    args.extend(["-map", "0:v:0", "-an",
            "-filter_threads", "1", "-vf", ",".join(filters),
            "-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-pix_fmt", "yuv420p", "-movflags", "+faststart"])
    if threads is not None:
        args.extend(["-threads", str(threads)])
    if frame_rate_mode == "output":
        args.extend(["-r", str(rate), "-vsync", "cfr"])
    if duration is not None:
        if duration <= 0 or abs(duration - (end-start)/speed) > tolerance:
            raise ValueError("Recorded duration disagrees with interval and playback speed")
        args.extend(["-t", f"{duration:.9f}"])
    elif seek_mode == "output":
        args.extend(["-t", f"{(end-start)/speed:.9f}"])
    try:
        subprocess.run([*args, str(temporary)], check=True)
        actual = probe(temporary)
        expected = duration if duration is not None else (end-start)/speed
        if abs(actual["duration_s"] - expected) > tolerance:
            raise ValueError("Decoded clip duration differs from the requested interval")
        temporary.replace(target)
        return {"start_s": start, "end_s": end, "playback_speed": speed, **actual, "sha256": sha256(target),
                "processing": {"resize_mode": resize_mode, "scale_filter": scale_filter,
                               "preset": preset, "crf": crf, "threads": threads,
                               "timestamp_mode": timestamp_mode, "frame_rate_mode": frame_rate_mode,
                               "fps_round": fps_round, "seek_mode": seek_mode}}
    finally:
        temporary.unlink(missing_ok=True)


@lru_cache(maxsize=8)
def frame_times(path, modified_ns):
    result = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "frame=best_effort_timestamp_time", "-of", "csv=p=0", str(path)], text=True)
    times = []
    for line in result.splitlines():
        try:
            times.append(float(line.split(",")[0]))
        except ValueError:
            pass
    if not times:
        raise ValueError("No presentation timestamps were found")
    origin = min(times)
    return tuple(sorted({t-origin for t in times}))


def crop_box(size, crop=None, normalized=None, reference_size=None):
    width, height = size
    if crop is not None and normalized is not None:
        raise ValueError("Choose pixel or normalized crop coordinates")
    if normalized is not None:
        if len(normalized) != 4 or not all(math.isfinite(v) for v in normalized):
            raise ValueError("A normalized crop needs finite x, y, width, height")
        x, y, w, h = normalized
        if min(x, y) < 0 or min(w, h) <= 0 or x+w > 1.000001 or y+h > 1.000001:
            raise ValueError("Normalized crop lies outside the source image")
        left, top = round(x*width), round(y*height)
        right, bottom = round((x+w)*width), round((y+h)*height)
    elif crop is not None:
        if len(crop) != 4 or any(type(v) is not int for v in crop):
            raise ValueError("A pixel crop needs integer x, y, width, height")
        x, y, w, h = crop
        if reference_size:
            rw, rh = reference_size
            if rw <= 0 or rh <= 0 or abs(width/height-rw/rh) > .01:
                raise ValueError("Source aspect ratio differs from the crop reference canvas")
            return crop_box(size, normalized=[x/rw, y/rh, w/rw, h/rh])
        left, top, right, bottom = x, y, x+w, y+h
    else:
        return (0, 0, width, height)
    if min(left, top) < 0 or right > width or bottom > height or right <= left or bottom <= top:
        raise ValueError("Crop rectangle lies outside the source image")
    return left, top, right, bottom


def crop_image(source, target, crop=None, normalized=None, resize=None, reference_size=None):
    from PIL import Image
    source, target = Path(source), Path(target)
    if source.resolve() == target.resolve():
        raise ValueError("The output must differ from the input image")
    with Image.open(source) as original:
        box = crop_box(original.size, crop, normalized, reference_size)
        image = original.convert("RGB").crop(box)
        if resize:
            if len(resize) != 2 or min(resize) <= 0:
                raise ValueError("Resize dimensions must be positive")
            if image.size != tuple(resize):
                image = image.resize(tuple(resize), Image.Resampling.LANCZOS)
        target.parent.mkdir(parents=True, exist_ok=True)
        image.save(target, format="PNG")
        return {"crop_ltrb": list(box), "width": image.width, "height": image.height,
                "sha256": sha256(target), "pixel_sha256": pixel_sha256(image)}


def apply_annotation(path, recipe):
    """Draw a coordinate guide or restore a historical sparse annotation."""
    from PIL import Image, ImageDraw
    with Image.open(path) as original:
        image = original.convert("RGB")
    if image.size != (recipe["width"], recipe["height"]):
        raise ValueError("Camera-path annotation canvas differs from the processed frame")
    if recipe.get("format") == "previsworld-camera-path-polyline-v1":
        points, color, width = recipe.get("points", []), recipe.get("color", []), recipe.get("stroke_width")
        if len(points) < 2 or any(len(p) != 2 or any(type(v) is not int for v in p)
                                 or not (0 <= p[0] < image.width and 0 <= p[1] < image.height) for p in points):
            raise ValueError("Camera-path points must lie within the reference canvas")
        if len(color) != 3 or any(type(v) is not int or not 0 <= v <= 255 for v in color):
            raise ValueError("Camera-path color needs three RGB integers")
        if type(width) is not int or not 1 <= width <= min(image.size):
            raise ValueError("Invalid camera-path stroke width")
        ImageDraw.Draw(image).line([tuple(p) for p in points], fill=tuple(color), width=width, joint="curve")
        temporary = Path(path).with_name(Path(path).stem + ".annotated.partial.png")
        try:
            image.save(temporary, format="PNG")
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
        return {"sha256": sha256(path), "pixel_sha256": pixel_sha256(image),
                "annotation": {"applied": True, "method": "polyline", "pixel_check_required": False}}
    if recipe.get("format") != "previsworld-camera-path-delta-v1":
        raise ValueError("Unsupported camera-path annotation format")
    if pixel_sha256(image) != recipe["base_pixel_sha256"]:
        raise ValueError("Camera-path annotation needs the matching unannotated frame; "
                         "the source resolution, frame time, or encoding differs")
    pixels = image.load()
    previous_y, previous_end, count = -1, 0, 0
    for run in recipe["runs"]:
        if len(run) != 6 or any(type(v) is not int for v in run):
            raise ValueError("An annotation run needs six integers")
        y, x, length, dr, dg, db = run
        if not (0 <= y < image.height and 0 <= x < x+length <= image.width):
            raise ValueError("Camera-path annotation lies outside the frame")
        if y < previous_y or (y == previous_y and x < previous_end):
            raise ValueError("Camera-path annotation runs overlap or are unordered")
        if any(abs(v) > 255 for v in (dr, dg, db)):
            raise ValueError("Invalid camera-path annotation delta")
        for column in range(x, x+length):
            rgb = tuple(c+d for c, d in zip(pixels[column, y], (dr, dg, db)))
            if min(rgb) < 0 or max(rgb) > 255:
                raise ValueError("Camera-path annotation exceeds RGB bounds")
            pixels[column, y] = rgb
        previous_y, previous_end = y, x+length
        count += length
    if count != recipe["changed_pixels"] or pixel_sha256(image) != recipe["output_pixel_sha256"]:
        raise ValueError("Camera-path annotation output checksum differs from the frozen input")
    temporary = Path(path).with_name(Path(path).stem + ".annotated.partial.png")
    try:
        image.save(temporary, format="PNG")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    return {"sha256": sha256(path), "pixel_sha256": pixel_sha256(image),
            "annotation": {"applied": True, "changed_pixels": count}}


def extract_frame(source, target, time_s, crop=None, normalized=None, resize=None, reference_size=None):
    source, target = Path(source).resolve(), Path(target).resolve()
    if not math.isfinite(time_s) or time_s < 0 or time_s >= probe(source)["duration_s"]:
        raise ValueError("Frame time must lie within the full source video")
    times = frame_times(str(source), source.stat().st_mtime_ns)
    index = bisect_left(times, time_s)
    choices = times[max(0,index-1):min(len(times),index+1)]
    # Halfway ties choose the later source frame; original-source times are not output times.
    actual_time = min(choices, key=lambda t: (abs(t-time_s), -t))
    temporary = target.with_name(target.stem + ".frame.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-y",
            "-ss", f"{max(0,actual_time-.000001):.9f}", "-i", str(source), "-map", "0:v:0", "-frames:v", "1", str(temporary)], check=True)
        result = crop_image(temporary, target, crop, normalized, resize, reference_size)
        return {"requested_source_time_s": time_s, "actual_source_time_s": actual_time, **result}
    finally:
        temporary.unlink(missing_ok=True)


def source_path(media_id, entry, input_dir, map_root):
    if isinstance(entry, str):
        entry = {"path": entry}
    entry = entry or {}
    if entry.get("path"):
        path = Path(entry["path"]).expanduser()
        return path.resolve() if path.is_absolute() else (map_root/path).resolve()
    if input_dir:
        candidates = [p for p in Path(input_dir).glob(media_id+".*") if p.suffix.lower() in VIDEO_SUFFIXES]
        if len(candidates) > 1:
            raise ValueError("Multiple source videos match the same media identifier")
        if candidates:
            return candidates[0].resolve()
    return None


def local_reference(reference_dir, media_id, name):
    """A downloaded frozen-input bundle uses <media_id>/<reference-name>."""
    if reference_dir:
        path = safe_path(reference_dir, f"{media_id}/{name}")
        if path.is_file():
            return path
    return None


def clip_processing(record):
    fields = {"resize_mode", "scale_filter", "preset", "crf", "threads", "timestamp_mode", "frame_rate_mode", "fps_round", "seek_mode"}
    recipe = record.get("clip_processing", {})
    if not isinstance(recipe, dict) or set(recipe) - fields:
        raise ValueError("Unsupported clip-processing recipe")
    return recipe


def check_clip_spec(path, spec):
    actual = probe(path)
    if ((actual["width"], actual["height"]) != (spec["width"], spec["height"])
            or Fraction(actual["fps"]) != Fraction(spec["fps"])
            or abs(actual["duration_s"] - spec["duration_s"]) > 2 / float(Fraction(spec["fps"]))):
        raise ValueError("The processed clip does not meet the recorded input specification")
    return actual


def cached_clip(source, target, spec, recipe, source_kind="full_source"):
    """Keep independent video and reference-image processing chains reproducible."""
    state_path = target.with_suffix(".complete.json")
    identity = {"source_sha256": sha256(source), "source_kind": source_kind,
                "clip": spec, "processing": recipe, "runtime": processing_runtime()}
    state = load(state_path) if state_path.exists() else {}
    if state.get("identity") != identity or not target.exists() or sha256(target) != state.get("sha256"):
        if source_kind == "processed_clip":
            actual = check_clip_spec(source, spec)
            shutil.copyfile(source, target)
            result = {**actual, "sha256": sha256(target), "method": "supplied_processed_clip"}
        else:
            result = clip_video(source, target, spec["start_s"], spec["end_s"], spec["playback_speed"],
                                spec["fps"], spec["width"], spec["height"], spec["duration_s"], **recipe)
        save(state_path, {"identity": identity, **result})
    return load(state_path)


def clear_task_inputs(output, rows, record):
    for row in rows:
        case_dir = safe_path(output, row["path"])
        for name in ["references/reference.mp4", "source_clip.mp4",
                     *["references/" + ref["name"] for ref in record["reference_images"]]]:
            safe_path(case_dir, name).unlink(missing_ok=True)


def prepare(args):
    dataset, output = args.data_dir.resolve(), args.output.resolve()
    if output == dataset or output.is_relative_to(dataset):
        raise ValueError("Choose an output outside the tracked data directory")
    rows = selected(dataset, args.task, args.modality, args.level)
    sources = load(dataset / "sources.json")["sources"]
    if getattr(args, "verified_only", False):
        rows = [row for row in rows if not row["media_id"]
                or sources[row["media_id"]].get("reproduction", {}).get("status") in ACCEPTED_REPRODUCTION_STATUSES]
        if not rows:
            raise ValueError("No tasks have an accepted public-source reconstruction")
    verify(dataset, rows)
    mapping = load(args.source_map) if args.source_map else {}
    map_root = args.source_map.resolve().parent if args.source_map else Path.cwd()
    grouped = {}
    for row in rows:
        if row["media_id"]:
            grouped.setdefault(row["media_id"], []).append(row)
    if args.dry_run:
        print(json.dumps({"tasks": len(rows), "media_sets": len(grouped), "local_sources": {
            k: bool(source_path(k, mapping.get(k), args.input_dir, map_root)) for k in grouped}}, indent=2))
        return 0
    output.mkdir(parents=True, exist_ok=True)
    for row in rows:
        shutil.copytree(safe_path(dataset,row["path"]),safe_path(output,row["path"]),dirs_exist_ok=True,
            ignore=shutil.ignore_patterns("*.png","*.jpg","*.mp4","*.webm","*.avi"))
    for name in ("manifest.json", "sources.json"):
        shutil.copyfile(dataset / name, output / name)
    report = {"selected_tasks": len(rows), "media": {}, "errors": {}, "network_access": False}
    for media_id, task_rows in sorted(grouped.items()):
        entry = mapping.get(media_id, {})
        entry = {"path": entry} if isinstance(entry,str) else entry
        record = sources[media_id]
        visual = visually_accepted(record)
        clear_task_inputs(output, task_rows, record)
        folder = output / "media" / media_id
        folder.mkdir(parents=True, exist_ok=True)
        details = {"tasks": [r["task_id"] for r in task_rows], "references": [],
                   "acceptance_mode": "author_visual_review" if visual else "frozen_pixel_identity"}
        try:
            source = source_path(media_id, entry, args.input_dir, map_root)
            default_kind = "processed_clip" if record.get("input_kind") == "processed_clip" else "full_source"
            source_kind = entry.get("kind", default_kind)
            processed_dir = getattr(args, "processed_input_dir", None)
            if source is None and processed_dir:
                source = source_path(media_id, None, processed_dir, map_root)
                if source:
                    source_kind = "processed_clip"
            if source_kind not in {"full_source", "processed_clip"}:
                raise ValueError("Source-map kind must be full_source or processed_clip")
            if source and not source.is_file():
                raise FileNotFoundError("Mapped local source video does not exist")
            if source:
                spec = record["clip"]
                video = folder / "reference.mp4"
                recipe = {} if record.get("input_kind") == "processed_clip" else clip_processing(record)
                details["video"] = cached_clip(source, video, spec, recipe, source_kind)
                expected = record.get("benchmark_video_pixel_sha256")
                video_ready = True
                if record["modality"] == "v2c" and expected and not visual:
                    decoded = video_pixel_sha256(video)
                    details["video"].update(decoded, pixel_identical=decoded["pixel_sha256"] == expected)
                    timing = record.get("benchmark_video_timing_sha256")
                    actual_timing = video_timing_sha256(video)
                    details["video"].update(timing_sha256=actual_timing,
                                           timing_identical=not timing or actual_timing == timing)
                    video_ready = details["video"]["pixel_identical"] and details["video"]["timing_identical"]
                    if not video_ready and not args.inspection_only:
                        raise ValueError("Processed video frames or timing differ from the frozen input; "
                                         "check the source rendition and per-case processing recipe")
                if record["modality"] == "v2c" and visual:
                    details["video"].update(pixel_check_required=False, accepted_by="dataset_author_visual_review")
                details["canonical_video_ready"] = video_ready
                for row in (task_rows if video_ready else []):
                    name = "references/reference.mp4" if record["modality"] == "v2c" else "source_clip.mp4"
                    target = safe_path(output,row["path"]) / name
                    target.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(video,target)
            elif record["modality"] == "v2c" or args.video_only:
                raise ValueError("Provide a full local source video in --input-dir or --source-map")
            for ref in ([] if args.video_only else record["reference_images"]):
                override = entry.get("reference_images",{}).get(ref["name"],{})
                override = {"path":override} if isinstance(override,str) else override
                image = folder / ref["name"]
                crop = override.get("crop_xywh",ref.get("crop_xywh"))
                canvas = override.get("crop_reference_size",ref.get("crop_reference_size"))
                normalized = override.get("crop_normalized")
                if not override.get("path"):
                    frozen = local_reference(getattr(args, "reference_dir", None), media_id, ref["name"])
                    if frozen:
                        override = {**override, "path": str(frozen)}
                if override.get("path"):
                    local = Path(override["path"]).expanduser()
                    local = local if local.is_absolute() else map_root/local
                    from PIL import Image
                    with Image.open(local) as provided:
                        prepared_size = provided.size == (ref["width"], ref["height"])
                    visual_reference = visual and prepared_size and not override.get("crop_xywh") and not override.get("crop_normalized")
                    if visual_reference or sha256(local) == ref["sha256"] or (not visual and pixel_sha256(local) == ref.get("pixel_sha256")):
                        shutil.copyfile(local,image)
                        result = {"sha256":sha256(image),"pixel_sha256":pixel_sha256(image),
                                  "method":"provided_reference" if visual_reference else "original_image"}
                    else:
                        result = crop_image(local,image,crop,normalized,[ref["width"],ref["height"]],canvas)
                else:
                    if not source:
                        raise ValueError(f"Provide a local video or image for {ref['name']}")
                    if ref.get("crop_required") and crop is None and normalized is None:
                        raise ValueError(f"Crop coordinates are missing for {ref['name']}")
                    extraction = ref.get("extraction", {"stage": "full_source"})
                    stage = extraction.get("stage")
                    if stage == "frozen_image":
                        raise ValueError(f"{ref['name']}: the frozen image predates the available clip; "
                                         "provide the matching image in --reference-dir or --source-map")
                    if stage == "processed_clip":
                        # These references were frozen after fitting/padding and H.264 encoding.
                        # Their crop coordinates refer to full-source images, not to this canvas.
                        result = extract_frame(video,image,extraction.get("time_s", 0),
                                               resize=[ref["width"],ref["height"]])
                    elif stage == "reference_clip":
                        if source_kind != "full_source":
                            raise ValueError(f"{ref['name']} needs the full source for its independent reference-image chain")
                        reference_spec = {**record["clip"], **extraction.get("clip", {})}
                        reference_recipe = clip_processing({"clip_processing": extraction["processing"]})
                        reference_video = folder / (Path(ref["name"]).stem + ".reference-stage.mp4")
                        reference_details = cached_clip(source, reference_video, reference_spec, reference_recipe)
                        result = extract_frame(reference_video, image, extraction.get("time_s", 0),
                                               resize=[ref["width"], ref["height"]])
                        result["reference_clip"] = reference_details
                    elif stage == "full_source":
                        if source_kind == "processed_clip":
                            raise ValueError(f"{ref['name']} requires a full source or a frozen image; "
                                             "a processed clip may omit its time or crop canvas")
                        result = extract_frame(source,image,ref["source_time_s"],crop,normalized,
                                               [ref["width"],ref["height"]],canvas)
                    else:
                        raise ValueError("Unknown reference extraction stage")
                    result["method"] = stage
                needs_annotation = (result.get("method") not in {"original_image", "provided_reference"}) if visual else (result["pixel_sha256"] != ref.get("pixel_sha256"))
                if ref.get("annotation_required") and needs_annotation:
                    annotation = ref.get("annotation")
                    if not annotation:
                        raise ValueError(f"Camera-path annotation metadata is missing for {ref['name']}")
                    recipe_path = safe_path(dataset, annotation["path"])
                    if sha256(recipe_path) != annotation["sha256"]:
                        raise ValueError("Camera-path annotation metadata checksum mismatch")
                    try:
                        result.update(apply_annotation(image, load(recipe_path)))
                    except ValueError as error:
                        if visual or not args.inspection_only:
                            raise
                        result["annotation_error"] = str(error)
                result.update(name=ref["name"], in_output=ref["in_output"], t_output=ref["t_output"],
                    benchmark_sha256=ref["sha256"], pixel_check_required=not visual)
                if visual:
                    result.update(accepted=True, accepted_by="dataset_author_visual_review")
                else:
                    result.update(pixel_identical=result["pixel_sha256"] == ref.get("pixel_sha256"),
                                  accepted=result["pixel_sha256"] == ref.get("pixel_sha256") or result["sha256"] == ref["sha256"])
                details["references"].append(result)
                if not result["accepted"]:
                    if not args.inspection_only:
                        raise ValueError(f"{ref['name']}: processed pixels differ from frozen input; see processing_report.json. "
                                         "Supply the original-resolution source or original image. --inspection-only keeps previews.")
                    continue
                for row in task_rows:
                    case_dir = safe_path(output,row["path"])
                    target = case_dir / "references" / ref["name"]
                    target.parent.mkdir(parents=True,exist_ok=True)
                    shutil.copyfile(image,target)
                    # Record the prepared file's checksum for later local integrity checks.
                    metadata = load(case_dir/"case.json")
                    references = load(case_dir/"references.json")
                    for items in (metadata["ordered_references"],references["references"]):
                        item = items[ref["index"]-1]
                        item.update(benchmark_sha256=ref["sha256"],sha256=result["sha256"])
                    save(case_dir/"case.json",metadata)
                    save(case_dir/"references.json",references)
            details["canonical_images_ready"] = not record["reference_images"] or (
                len(details["references"]) == len(record["reference_images"])
                and all(r["accepted"] for r in details["references"]))
            print(f"Prepared {media_id}",flush=True)
        except (ValueError,RuntimeError,OSError,subprocess.CalledProcessError) as error:
            clear_task_inputs(output, task_rows, record)
            report["errors"][media_id] = type(error).__name__+": "+str(error)
            print(f"Failed {media_id}: {error}",file=sys.stderr,flush=True)
        report["media"][media_id] = details
        save(output/"processing_report.json",report)
    for row in rows:
        row["definition_sha256"] = {p.name:sha256(p) for p in sorted(safe_path(output,row["path"]).iterdir()) if p.suffix in {".json",".md"}}
    (output/"manifest.jsonl").write_text("".join(json.dumps(r,ensure_ascii=False)+"\n" for r in rows),encoding="utf-8")
    save(output/"processing_report.json",report)
    print(json.dumps({"selected_tasks":len(rows),"processed_media":len(grouped)-len(report["errors"]),
                      "failed_media":len(report["errors"]),"report":str(output/"processing_report.json")},indent=2))
    return 1 if report["errors"] else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command",required=True)
    for name in ("list","verify","prepare"):
        cmd = commands.add_parser(name)
        cmd.add_argument("--data-dir",type=Path,default=ROOT/"data")
        cmd.add_argument("--task",action="append",help="Public task ID or glob; repeat for multiple patterns")
        cmd.add_argument("--modality",choices=["t2c","i2c","v2c"])
        cmd.add_argument("--level",choices=["L1","L2","L3"])
        if name == "verify":cmd.add_argument("--require-media",action="store_true")
        if name == "prepare":
            cmd.add_argument("--output",type=Path,required=True)
            cmd.add_argument("--input-dir",type=Path,help="Local full videos named <media_id>.<extension>")
            cmd.add_argument("--source-map",type=Path,help="JSON mapping public media IDs to local paths")
            cmd.add_argument("--reference-dir",type=Path,help="Frozen PNGs at <media_id>/<reference-name>")
            cmd.add_argument("--processed-input-dir",type=Path,help="Already clipped videos named <media_id>.<extension>")
            cmd.add_argument("--video-only",action="store_true")
            cmd.add_argument("--verified-only",action="store_true",help="Select accepted public sources: exact or author-reviewed visual matches")
            cmd.add_argument("--inspection-only",action="store_true",help="Keep mismatching image previews outside canonical inputs")
            cmd.add_argument("--dry-run",action="store_true")
    cmd = commands.add_parser("clip")
    cmd.add_argument("--input",type=Path,required=True)
    cmd.add_argument("--output",type=Path,required=True)
    cmd.add_argument("--start",type=float,required=True)
    cmd.add_argument("--end",type=float,required=True)
    cmd.add_argument("--speed",type=float,default=1)
    cmd.add_argument("--fps")
    cmd.add_argument("--width",type=int)
    cmd.add_argument("--height",type=int)
    cmd.add_argument("--resize-mode",choices=["stretch","contain"],default="stretch")
    cmd.add_argument("--scale-filter",choices=["lanczos","bicubic","bilinear"],default="lanczos")
    cmd.add_argument("--preset",default="medium")
    cmd.add_argument("--crf",type=float,default=18)
    cmd.add_argument("--threads",type=int)
    cmd.add_argument("--timestamp-mode",choices=["first_frame","requested_start"],default="first_frame")
    cmd.add_argument("--frame-rate-mode",choices=["filter","output"],default="filter")
    cmd.add_argument("--fps-round",choices=["near","down","up","zero","inf"],default="near")
    cmd.add_argument("--seek-mode",choices=["input","output"],default="input")
    for name in ("frame","crop"):
        cmd=commands.add_parser(name)
        cmd.add_argument("--input",type=Path,required=True)
        cmd.add_argument("--output",type=Path,required=True)
        group=cmd.add_mutually_exclusive_group()
        group.add_argument("--crop",type=int,nargs=4,metavar=("X","Y","WIDTH","HEIGHT"))
        group.add_argument("--crop-ltrb",type=int,nargs=4,metavar=("LEFT","TOP","RIGHT","BOTTOM"),
                           help="Pixel corners, as written in the source CSV")
        group.add_argument("--crop-normalized",type=float,nargs=4,metavar=("X","Y","WIDTH","HEIGHT"))
        cmd.add_argument("--crop-reference-size",type=int,nargs=2,metavar=("WIDTH","HEIGHT"),
                         help="Canvas on which the pixel crop coordinates were recorded")
        cmd.add_argument("--resize",type=int,nargs=2,metavar=("WIDTH","HEIGHT"))
        if name=="frame":cmd.add_argument("--time",type=float,required=True)
    args=parser.parse_args(argv)
    try:
        if args.command in {"frame", "crop"} and args.crop_ltrb:
            left, top, right, bottom = args.crop_ltrb
            args.crop = [left, top, right-left, bottom-top]
        if args.command=="prepare":return prepare(args)
        if args.command=="clip":
            result=clip_video(args.input,args.output,args.start,args.end,args.speed,args.fps,args.width,args.height,
                              resize_mode=args.resize_mode,scale_filter=args.scale_filter,preset=args.preset,
                              crf=args.crf,threads=args.threads,timestamp_mode=args.timestamp_mode,
                              frame_rate_mode=args.frame_rate_mode,fps_round=args.fps_round,seek_mode=args.seek_mode)
        elif args.command=="frame":
            result=extract_frame(args.input,args.output,args.time,args.crop,args.crop_normalized,args.resize,args.crop_reference_size)
        elif args.command=="crop":
            result=crop_image(args.input,args.output,args.crop,args.crop_normalized,args.resize,args.crop_reference_size)
        else:
            rows=selected(args.data_dir,args.task,args.modality,args.level)
            if args.command=="list":
                for r in rows:print(f"{r['task_id']}\t{r['language']}\t{r['checkpoint_count']} CP\t{r['rubric_count']} rubrics")
                return 0
            result=verify(args.data_dir,rows,args.require_media)
        if args.command in {"clip","frame","crop"}:save(args.output.with_suffix(".json"),result)
        print(json.dumps(result,indent=2))
    except (ValueError,RuntimeError,OSError,subprocess.CalledProcessError) as error:
        parser.exit(1,f"{type(error).__name__}: {error}\n")
    return 0


if __name__=="__main__":
    sys.exit(main())
