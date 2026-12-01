#!/usr/bin/env python3
"""Download PrevisWorld input images, ready-to-use clips, and full source videos."""
from __future__ import annotations

import argparse
from fractions import Fraction
from pathlib import Path
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

from prepare_inputs import ROOT, ACCEPTED_REPRODUCTION_STATUSES, load, probe, save, selected, sha256


def transfer(url, path, headers=None, proxy=None):
    temporary = path.with_suffix(path.suffix + ".part")
    request = urllib.request.Request(url, headers={"User-Agent": "PrevisWorld dataset downloader/1.0", **(headers or {})})
    open_url = (urllib.request.build_opener(urllib.request.ProxyHandler({"http": proxy, "https": proxy})).open
                if proxy else urllib.request.urlopen)
    try:
        for attempt in range(2):
            try:
                with open_url(request, timeout=60) as response, temporary.open("wb") as output:
                    expected = int(response.headers.get("Content-Length") or 0)
                    shutil.copyfileobj(response, output, length=1024 * 1024)
                break
            except urllib.error.HTTPError as error:
                if error.code != 429 or attempt:
                    raise
                retry_after = error.headers.get("Retry-After", "60")
                try:
                    delay = max(60, int(retry_after))
                except ValueError:
                    from datetime import datetime, timezone
                    from email.utils import parsedate_to_datetime
                    delay = max(60, int((parsedate_to_datetime(retry_after) - datetime.now(timezone.utc)).total_seconds()))
                print(f"Download rate limited; retrying in {delay} seconds", file=sys.stderr, flush=True)
                time.sleep(delay)
        if expected and temporary.stat().st_size != expected:
            raise ValueError("Incomplete source-file transfer")
        temporary.replace(path)
    except Exception:
        temporary.unlink(missing_ok=True)
        raise


def bilibili_download(url, target, recipe):
    """Fetch every public DURL segment before local concatenation; never use DASH fallback."""
    import json
    import re
    from urllib.parse import urlencode
    bvid = re.search(r"BV[0-9A-Za-z]+", url)
    if not bvid:
        raise ValueError("Bilibili source URL needs a BV identifier")
    headers = {"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"}
    query = urlencode({"bvid": bvid.group(), "cid": recipe["cid"],
                       "qn": recipe["quality"], "fnval": 0})
    request = urllib.request.Request("https://api.bilibili.com/x/player/playurl?" + query, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        document = json.load(response)
    if document.get("code") != 0 or not document.get("data", {}).get("durl"):
        raise ValueError("The requested public Bilibili DURL rendition is unavailable")
    data = document["data"]
    if data.get("quality") != recipe["quality"]:
        raise ValueError("Bilibili returned a different quality; refusing a silent fallback")
    folder = target.parent / (target.stem + ".segments")
    folder.mkdir(parents=True, exist_ok=True)
    segments = []
    for index, entry in enumerate(data["durl"]):
        segment = folder / f"segment-{index:03d}.mp4"
        transfer(entry["url"], segment, headers)
        segments.append(segment)
    if len(segments) == 1:
        shutil.copyfile(segments[0], target)
    else:
        manifest = folder / "concat.txt"
        manifest.write_text("".join(f"file '{p.name}'\n" for p in segments), encoding="utf-8")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "1",
                        "-i", str(manifest), "-c", "copy", str(target)], check=True)


def prepare_downloaded_frames(record, result, output, data_dir):
    if record.get("frame_selection"):
        from reconstruct_selected_frames import reconstruct
        staged = reconstruct(record, result["path"],
                             output / "frame-selected" / (record["media_id"] + ".mp4"), data_dir)
        return {**result, "prepared": staged}
    return result


def download_reference_images(record, output, proxy=None):
    from PIL import Image
    from prepare_inputs import pixel_sha256
    mid = record["media_id"]
    refs = record["reference_images"]
    identity = {"references": [{key: ref[key] for key in ("name", "url", "width", "height", "pixel_sha256")}
                               for ref in refs]}
    state_path = output / (mid + ".download.json")
    cached = load(state_path) if state_path.exists() else {}
    if cached.get("identity") == identity and all(
            Path(ref["path"]).is_file() and sha256(ref["path"]) == ref["sha256"]
            for ref in cached.get("reference_images", {}).values()) and len(cached.get("reference_images", {})) == len(refs):
        return cached
    folder = output / mid
    folder.mkdir(parents=True, exist_ok=True)
    images = {}
    for ref in refs:
        target = folder / ref["name"]
        if ref["url"].startswith(("http://", "https://")):
            time.sleep(2)
        transfer(ref["url"], target, proxy=proxy)
        with Image.open(target) as image:
            image.load()
            if image.size != (ref["width"], ref["height"]):
                raise ValueError("Downloaded reference dimensions differ from the input specification")
        if pixel_sha256(target) != ref["pixel_sha256"]:
            raise ValueError("Downloaded reference pixels differ from the input specification")
        images[ref["name"]] = {"path": str(target.resolve()), "sha256": sha256(target)}
    result = {"identity": identity, "reference_images": images, "full_download_complete": True}
    save(state_path, result)
    return result


def download(record, output, proxy=None, data_dir=None):
    if record.get("input_kind") == "reference_images":
        return download_reference_images(record, output, proxy)
    source = record["source"]
    recipe = source.get("reproduction_download")
    if not recipe:
        raise ValueError("No reproducible public rendition has been recorded for this case")
    mid = record["media_id"]
    method = recipe["method"]
    suffix = recipe.get("extension", "mp4")
    if suffix not in {"mp4", "webm", "mkv", "avi", "mov"}:
        raise ValueError("Unsupported source-file extension")
    target = output / (mid + "." + suffix)
    state_path = output / (mid + ".download.json")
    identity = {"url": source["url"], "recipe": recipe, "input_kind": record.get("input_kind", "full_source")}
    cached = load(state_path) if state_path.exists() else {}
    if cached.get("identity") == identity and target.is_file() and sha256(target) == cached.get("sha256"):
        return prepare_downloaded_frames(record, cached, output, data_dir or ROOT / "data")
    if method == "yt_dlp":
        import yt_dlp
        options = {"format": str(recipe["format_id"]), "outtmpl": str(target), "noplaylist": True,
                   "overwrites": True,
                   "socket_timeout": 30, "retries": 0, "fragment_retries": 0, "extractor_retries": 0,
                   "skip_unavailable_fragments": False,
                   "concurrent_fragment_downloads": 1, "cachedir": False,
                   "js_runtimes": {"node": {}}, "sleep_interval_requests": 1}
        if proxy:
            options["proxy"] = proxy
        with yt_dlp.YoutubeDL(options) as client:
            info = client.extract_info(source["url"], download=True)
        if str(info.get("format_id")) != str(recipe["format_id"]):
            raise ValueError("Downloaded format differs from the recorded rendition")
    elif method == "bilibili_durl":
        bilibili_download(source["url"], target, recipe)
    elif method == "direct":
        transfer(source["url"], target, proxy=proxy)
    else:
        raise ValueError("Unsupported complete-source download method")
    actual = probe(target)
    expected = recipe["expected"]
    if ((actual["width"], actual["height"]) != (expected["width"], expected["height"])
            or Fraction(actual["fps"]) != Fraction(expected["fps"])
            or abs(actual["duration_s"] - expected["duration_s"]) > 2):
        raise ValueError("Downloaded source is incomplete or its rendition differs; reconstruction is unverified")
    result = {"identity": identity, "path": str(target.resolve()), "kind": record.get("input_kind", "full_source"),
              "full_download_complete": True, "sha256": sha256(target), "probe": actual}
    save(state_path, result)
    return prepare_downloaded_frames(record, result, output, data_dir or ROOT / "data")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=ROOT / "data")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--task", action="append", help="Task ID/glob; repeat for multiple selections")
    parser.add_argument("--modality", choices=["i2c", "v2c"])
    parser.add_argument("--level", choices=["L1", "L2", "L3"])
    parser.add_argument("--verified-only", action="store_true", help="Select accepted public sources: exact or author-reviewed visual matches")
    parser.add_argument("--proxy", help="Optional download proxy, e.g. http://127.0.0.1:7890")
    args = parser.parse_args(argv)
    rows = selected(args.data_dir, args.task, args.modality, args.level)
    sources = load(args.data_dir / "sources.json")["sources"]
    mids = sorted({r["media_id"] for r in rows if r["media_id"]})
    if args.verified_only:
        mids = [mid for mid in mids if sources[mid].get("reproduction", {}).get("status") in ACCEPTED_REPRODUCTION_STATUSES]
    if not mids:
        parser.error("No media match the requested reconstruction status")
    output = args.output.resolve(); output.mkdir(parents=True, exist_ok=True)
    report, mapping = {"media": {}, "errors": {}}, {}
    # Sequential transfers limit source-platform requests. Every video is downloaded in full.
    for mid in mids:
        try:
            result = download(sources[mid], output, args.proxy, args.data_dir)
            prepared = result.get("prepared", result)
            mapping[mid] = ({"reference_images": prepared["reference_images"]} if "reference_images" in prepared
                            else {"path": prepared["path"], "kind": prepared["kind"]})
            report["media"][mid] = result
        except Exception as error:
            report["errors"][mid] = f"{type(error).__name__}: {error}"
            print(f"Failed {mid}: {error}", file=sys.stderr, flush=True)
        save(output / "source-map.json", mapping)
        save(output / "download_report.json", report)
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
