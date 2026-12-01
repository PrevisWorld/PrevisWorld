# Harbor verifier adapter

This adapter follows BlenderWorld's separation between model rollout and evaluation. It accepts the existing clay task layout and uses the same packaged native judges as the CLI:

```text
task/
  environment/inputs/reference.mp4  # V2C input
  tests/
    case_meta.json
    definition/
      query.md
      case.json
      checkpoints.json
      rubrics.json
      request_manifest.json         # T2C
      references/                   # I2C where declared
```

`case_meta.json` needs `instance_id`, `modality` (`t2c`, `v2c`, or `i2c`) and optionally `language`. Install `clay-eval-rewardkit` in the verifier Python environment and retain the case definition plus its declared input references. The bundled historical `tests/native/` directory is not required by this adapter.

Example verifier `test.sh`:

```bash
#!/usr/bin/env bash
set -Eeuo pipefail
exec clay-harbor-verify --task /tests --output /logs/verifier
```

At runtime the adapter selects exactly one video among `/workspace/exports/clay.mp4`, `scene.mp4`, and `final.mp4`. Use `--video` to select another declared output. For V2C, it resolves `--reference`, the `reference_video` path declared in `tests/definition/case.json`, the task's sibling `environment/inputs/reference.mp4`, or `/workspace/environment/inputs/reference.mp4` inside the verifier runtime.

Judge endpoint settings must be supplied to the verifier's environment. Do not put a judge key in model-visible task definitions. The adapter writes `/logs/verifier/clay/` as the native evaluation workspace, preserves the rich result at `/logs/verifier/evaluation_result.json`, and exports `/logs/verifier/reward.txt` only after a complete evaluation. A partial/unscored evaluation preserves diagnostic JSON and exits unsuccessfully without a scalar reward file. Harbor reserves the top-level `reward.json` for a flat numeric reward mapping and reads it before `reward.txt`; rich records must not use that reserved filename. The native `clay/reward.json` is unchanged. Version 0.1.1 fixes this compatibility boundary.

You can test the adapter locally with the same explicit paths:

```bash
clay-harbor-verify --task /path/to/task/tests \
  --video /path/to/candidate.mp4 --reference /path/to/reference.mp4 \
  --output /path/to/harbor-preview --dry-run
```

This package contains the verifier adapter. The model-generation harness, Blender installation, `.blend` packaging, Agent Platform jobs and artifact synchronization remain external workflows.

## Prepare benchmark task bundles

The repository includes all 615 anonymous task definitions. From the repository root, prepare local reference media according to [the dataset guide](../../data/README.md), then build Harbor tasks:

```bash
python tools/prepare_inputs.py prepare --output runs/data --task previsworld_t2c_L1_001
python tools/prepare_harbor.py --dataset runs/data --output runs/harbor --task previsworld_t2c_L1_001
```

For I2C and V2C, first supply the locally obtained source media. The builder validates the required images and video specification before packaging. All task queries, Docker build contexts, Blender MCP resources, verifier definitions, and the existing evaluator wheel are copied into the resulting bundle. Third-party BlenderWorld bridge notices are retained in the template directory.

Run with Python 3.12+, Harbor 0.23.0, Docker, and an NVIDIA GPU. Set agent credentials in the host environment and configure judge credentials for the verifier. Edit `profiles/codex.json` or `profiles/claude-code.json` to set `agents[0].model_name` to a supported model. From the generated bundle directory:

```bash
harbor run --config profiles/codex.json
```

Profiles preserve the tested agent CLI versions and use one concurrent trial by default. Building containers and GPU generation are separate from local task preparation.
