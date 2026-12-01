# Download and prepare inputs

615 task versions use text, **50 V2C clips**, and **62 ordered I2C reference images**.

## Install

Use Python 3.11, Node.js 22+, FFmpeg/FFprobe 4.4.2 (Ubuntu 22.04), and Pillow 11.3.0.

```bash
python -m pip install -U 'yt-dlp[default]>=2026.11.23' Pillow==11.3.0
```

## Download and prepare the complete dataset

Run from the repository root:

```bash
python tools/download_sources.py --output local-sources
python tools/prepare_inputs.py prepare \
  --source-map local-sources/source-map.json --output runs/data
python tools/prepare_inputs.py verify --data-dir runs/data --require-media
```

If your network needs a proxy, add `--proxy http://127.0.0.1:7890` to the download command. Downloads are complete files; preparation runs locally.

The output contains all 615 task folders under `runs/data/tasks/`. V2C inputs are `references/reference.mp4`; I2C inputs are the ordered PNG files in `references/`.

## Ready-to-use inputs

| Cases | Downloaded input | Preparation |
| --- | --- | --- |
| V2C `026/033/036/037/040/049/050` | Already clipped YouTube videos | Copy directly; no segment selection, resize, or reencoding |
| I2C `006/013/039` | Final Wikimedia PNG | Copy directly |
| I2C `046` | Four final Wikimedia PNGs | Copy directly in `ref_01`–`ref_04` order; no additional crops |

All links are in [SOURCES.md](SOURCES.md). Fixed video formats and processing parameters are in [sources.json](sources.json).

## Processing other sources

The download and preparation commands apply each case's stored recipe automatically:

| Operation | Recipe |
| --- | --- |
| Segment selection and speed | `clip.start_s`, `clip.end_s`, `clip.playback_speed` |
| Resize, black padding, frame rate, encoding | `clip` dimensions/FPS and `clip_processing` |
| Select source frames before encoding | `frame_selection` and [frame_selections/](frame_selections/) |
| Extract from the processed clip | `reference_images[].extraction.stage = processed_clip` |
| Extract through a separate reference-image clip | `extraction.stage = reference_clip`, with its clip and encoding settings |
| Extract directly from the full source | `extraction.stage = full_source`, with `source_time_s` |
| Crop or remove borders | `crop_xywh` / `crop_ltrb`, `crop_reference_size`, final image dimensions |
| Add a red camera-path guide | `annotation` recipe in [annotations/](annotations/), applied after extraction/cropping |

I2C `047/050` use individual full-source frame times and crops. I2C `024/030/031/032/038/043` receive red camera-path guides. Reference order and `in_output` / `t_output` remain specified in each task's `references.json`.

For a single case, add `--task previsworld_i2c_L1_047` or `--task previsworld_v2c_L1_001` to both download and preparation commands.

## Manual editing commands

Select a video segment:

```bash
python tools/prepare_inputs.py clip --input source.mp4 --output clip.mp4 \
  --start 114.5 --end 162.5 --speed 2 --fps 30 --width 1280 --height 720 \
  --resize-mode contain --scale-filter bicubic
```

Extract a frame:

```bash
python tools/prepare_inputs.py frame --input clip.mp4 --output reference.png --time 0
```

Extract and remove surrounding borders using a fixed crop:

```bash
python tools/prepare_inputs.py frame --input source.mp4 --output reference.png \
  --time 12.150 --crop-ltrb 209 98 1995 1319 --crop-reference-size 2202 1440
```

Crop a local image:

```bash
python tools/prepare_inputs.py crop --input image.png --output cropped.png \
  --crop 273 96 581 384
```

For existing local full videos, provide `--input-dir local-sources`. For already corrected clips or final images, use the paths in a [source map](../tools/source-map.example.json). Sources with `frame_selection` can first be prepared with:

```bash
python tools/reconstruct_selected_frames.py --source-map local-sources.json \
  --output local-corrected-sources
python tools/prepare_inputs.py prepare \
  --source-map local-corrected-sources/source-map.json --output runs/data
```
