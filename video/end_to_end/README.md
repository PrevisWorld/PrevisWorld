# PrevisWorld End-to-End Video Evaluation

[PrevisWorld](../../README.md) · [Shared evaluation guide](../../docs/evaluation.md) · [中文](README_zh.md) · [Dimension terminology](docs/TERMINOLOGY.md)

This package assesses finished videos on seven base dimensions, V1–V7. When original images or videos are supplied, a separate module assesses original-reference fidelity on R1–R5. Audio is not scored.

## Directory

| Path | Contents |
| --- | --- |
| `scripts/evaluate_base.py` | Text contract, video observation, base scoring, HTML/CSV/JSON export |
| `scripts/evaluate_reference.py` | Original I/V reference audit, contract compilation, paired scoring |
| `scripts/export_reference.py` | Reference-score CSV export |
| `runtime/` | Base evaluation, API calls, result validation, report generation |
| `ivref/` | I/V reference media, contracts, and score validation |
| `protocols/base/` | V1–V7 rubric and prompts |
| `protocols/reference/` | R1–R5 rubric and prompts |
| `examples/` | Input manifest templates |

## Installation and Configuration

Requires Python 3.11+, FFmpeg 4.4+, and FFprobe. Install Python dependencies from this component's directory:

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Set `EVAL_API_BASE_URL`, `EVAL_API_TOKEN`, `EVAL_OBSERVER_MODEL`, and `EVAL_SCORER_MODEL` before running. The endpoint must support video inputs through `chat/completions` and scoring through `responses`. Model names and credentials come from environment variables.

## Seven-Dimension Base Scoring

Copy `examples/base_manifest.template.json` to `manifest.json` in your data directory. Fill `prompt` or `prompt_path`, `video_path`, and optional `labels`. Relative paths resolve from the data directory; each finished video occupies one `cases` entry. If `--data-dir` is omitted, the current directory is used.

```bash
.venv/bin/python scripts/evaluate_base.py --data-dir /path/to/evaluation_data --run-dir /tmp/video_eval_base --concurrency 8
```

The run directory contains `index.html`, `scores.csv`, `metrics.json`, and `REPORT.md`, plus contracts, observations, scores, and evidence. The same manifest and run directory support resumption. Use `--publish-only` to regenerate reports only.

## Original I/V Reference Scoring

Copy `examples/iv_manifest.template.json` to `manifest.json` in the reference data directory. `cases` specifies source text, delivery target, and original image/video paths; `evaluations` specifies corresponding generated videos, statuses, and grouping labels. Relative paths resolve from the data directory. I2C uses one first-frame image; V2C uses the complete original video.

```bash
.venv/bin/python scripts/evaluate_reference.py audit --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py compile --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py prepare --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py evaluate --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/export_reference.py --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref --output /tmp/video_eval_ref/reference_scores.csv
```

`audit` and `prepare` make no model calls. `compile` freezes the source contract; `evaluate` produces R1–R5 score records.

English rubric/prompt files are the active defaults; `_zh` files retain the Chinese originals for reference. Use a new run directory when switching protocol language: protocol hashes and frozen contracts intentionally prevent mixing different evaluation instructions in one run.
