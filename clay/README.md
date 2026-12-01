# PrevisWorld Clay Evaluation

[PrevisWorld](../README.md) · [Shared evaluation guide](../docs/evaluation.md) · [中文](README_zh.md)

Packaged native evaluation scripts for PrevisWorld's text-to-clay (T2C), image-to-clay (I2C), and video-to-clay (V2C) tasks. The package provides a Python API, CLI, RewardKit function, and optional Harbor verifier. It evaluates a delivered clay video against the selected query, checkpoints, and reference media.

The original modality protocols remain separate. T2C uses checkpoint-specific sampling and case-level request groups; I2C uses ordered image references and paired video windows; V2C uses paired reference/render windows, targeted recheck and the fixed V2C-H-A10 mask. This evaluator uses candidate videos as evidence. It does not render or inspect `.blend` files; BlenderWorld's project and structural evaluation is a separate workflow.

## Install

Use Linux, Python 3.11+, and `ffmpeg` / `ffprobe` on `PATH`. FFmpeg 4.4.2 is the validated runtime for this release.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
clay-eval doctor
```

For the actual Fireworks RewardKit decorator and result types:

```bash
python -m pip install -e '.[rewardkit]'
```

The tested SDK is `reward-kit==0.4.1` (Python module `reward_kit`). Its MCP integration requires MCP 1.x, so the optional extra constrains `mcp<2`. The base CLI does not import RewardKit or its SDK dependencies.

## Run a complete offline example

```bash
python scripts/make_demo.py --output /tmp/clay-demo
clay-eval batch --manifest /tmp/clay-demo/manifest.jsonl \
  --output /tmp/clay-demo-preview --dry-run
```

This creates synthetic two-second media and valid sample definitions for all three modalities, then runs their native evidence construction without API calls. The demo tests packaging and request construction; it is not a benchmark score. Preview media and request JSON are retained in each task's `preview/` directory. No `reward.txt` is produced by an offline run.

## Evaluate a candidate

Configure your vision-capable streaming Responses endpoint through environment variables. Use a model alias and reasoning effort supported by that endpoint.

```bash
export CLAY_JUDGE_BASE_URL='https://YOUR_ENDPOINT/v1'
export CLAY_JUDGE_API_KEY='YOUR_KEY'
export CLAY_JUDGE_MODEL='YOUR_MODEL_ALIAS'
export CLAY_JUDGE_EFFORT='xhigh'
clay-eval evaluate --modality i2c --task-id previsworld_i2c_L1_001 \
  --case-dir /path/to/PrevisWorld/runs/data/tasks/previsworld_i2c_L1_001 \
  --video /path/to/candidate/clay.mp4 --output /path/to/run/previsworld_i2c_L1_001
```

T2C requires a schema-version 2 case-level `request_manifest.json`. All three modalities send local image evidence directly in API requests; no object storage is required. T2C embeds the original image bytes without resizing or reencoding. Configure a vision endpoint that accepts base64 image data URLs; see [.env.example](.env.example) and [configuration](docs/configuration.md). Explicit modality variables such as `I2C_JUDGE_BASE_URL` remain supported. Unified `CLAY_JUDGE_*` values override them when set.

```bash
clay-eval evaluate --modality t2c --task-id previsworld_t2c_L1_001 \
  --case-dir /path/to/PrevisWorld/data/tasks/previsworld_t2c_L1_001 \
  --video /path/to/clay.mp4 --candidate-model my_model --output /path/to/run/previsworld_t2c_L1_001

clay-eval evaluate --modality v2c --task-id previsworld_v2c_L1_001 \
  --case-dir /path/to/PrevisWorld/runs/data/tasks/previsworld_v2c_L1_001 \
  --reference /path/to/source_clip.mp4 --video /path/to/clay.mp4 \
  --output /path/to/run/previsworld_v2c_L1_001
```

Paths in a JSON spec or batch JSONL resolve relative to that file. Each row selects one candidate and one exact case/level. See [examples/manifest.template.jsonl](examples/manifest.template.jsonl). Run `clay-eval batch --manifest your_manifest.jsonl --output /path/to/run`, adding `--dry-run` for evidence preparation. Batch tasks run sequentially; each native judge uses bounded internal concurrency (four model workers by default).

### Use local benchmark data

All 615 definitions are included under the repository's [`data/tasks/`](../data/tasks/) directory with anonymous identifiers such as `previsworld_t2c_L1_001`. See [the dataset guide](../data/README.md) for source links and offline video/image preparation.

| Modality | Definition directory | Extra input |
| --- | --- | --- |
| T2C | `data/tasks/previsworld_t2c_<level>_<number>/` | Candidate video |
| I2C | `runs/data/tasks/previsworld_i2c_<level>_<number>/` | Ordered local images and candidate video |
| V2C | `runs/data/tasks/previsworld_v2c_<level>_<number>/` | Prepared reference clip and candidate video |

Legacy native definitions and prepared Harbor `tests/definition/` directories remain supported. Keep each task's reference ordering and time roles unchanged.

## RewardKit function

```python
import json
from clay_eval.rewardkit import clay_reward

result = clay_reward(
    messages=[{"role": "assistant", "content": json.dumps({"video": "/path/to/clay.mp4"})}],
    ground_truth=json.dumps({
        "task_id": "previsworld_i2c_L1_001", "modality": "i2c",
        "case_dir": "/path/to/cases/case0001/L3",
    }),
    output="/path/to/run/candidate_0001",
)
if result.is_score_valid:
    print(result.score, result.metrics["rubric"].score)
```

`ground_truth` supplies the task definition, not a reference answer text. The delivered video comes from an explicit `video=` argument or the latest assistant message containing a video path / JSON video field. A unique output directory is required for each candidate. `RewardFunction(func=clay_reward, mode="local")` is supported too. The task's query and references enter the native judge from the selected definition, preserving their input roles.

## Scores, outputs and resume

`reward.json` preserves native checkpoint and rubric scores in `[0, 1]`, plus eligible/scored/pending counts, coverage, protocol version, source identity and the full native evaluation path. The scalar reward is the native checkpoint score. [Protocol details](docs/evaluation.md) explain the different unresolved denominators across modalities.

Unscored evaluations keep `null` scores. Partial evaluations retain their native scores and counts but set `is_score_valid=false`; `reward.txt` is emitted only for complete results. RewardKit requires a float, so a null score becomes a **zero placeholder with `is_score_valid=false`** in the SDK result. Callers must check this flag. Execution failures raise exceptions and remain failed rows in batch summaries.

Each task also contains `plan.json`, `identity.json`, `status.json`, `native.log`, and the complete native evaluation and trace. Batch evaluation writes `results.json` and `results.csv`, reporting complete and partial means with their actual task denominators. Missing/failed tasks are counted separately rather than silently filled with zeros.

Add `--resume` to reuse complete results. The adapter checks query, definition, reference, candidate video, native code and judge configuration hashes before reuse, and revalidates the saved result against the native JSON. Changed inputs require a new output directory. Failed/incomplete runs can reuse native request state where supported; no remote job is submitted or restarted by this package.

## Harbor and verification

See [Harbor integration](docs/harbor.md) for a verifier using the same package. Source provenance and the small portability edits are recorded in [native_sources.json](docs/native_sources.json). The [validation report](docs/validation.md) records tests actually run for this release.

```bash
python -m unittest discover -s tests -v
python -m build
```

The evaluator entry points work with local task definitions and candidate media. Dataset definitions are shipped in the repository; benchmark media stays external to the installable package. Source organization and the optional Harbor adapter follow [BlenderWorld](https://github.com/QwenLM/BlenderWorld)'s public package pattern.
