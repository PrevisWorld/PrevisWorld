# Data and Evaluation Manifests

[PrevisWorld](../README.md) · [Dataset](../data/README.md) · [Source links](../data/SOURCES.md)

All **615 L1–L3 task definitions** are included under `data/tasks/`. Input videos and images are represented by original-source links and transformation metadata. Use [the dataset guide](../data/README.md) for media preparation, cropping, timestamps, and input-consistency checks.

## Evaluate a proxy video

Task identifiers use `previsworld_<modality>_<level>_<number>`. The same number refers to the same case across levels. Definitions contain the complete original query, checkpoint list, rubric list, and native sampling/request groups.

| Route | Required inputs |
| --- | --- |
| T2C | Query, checkpoints, rubrics, case-level request manifest, and candidate proxy video |
| I2C | Query, checkpoints, rubrics, declared ordered images, and candidate proxy video |
| V2C | Query, checkpoints, rubrics, source reference clip, and candidate proxy video |

After preparing local media, each `runs/data/tasks/<task_id>/` directory can be used directly as `case_dir`. T2C can use its tracked `data/tasks/` definition without media preparation.

```bash
clay-eval evaluate --modality t2c --task-id previsworld_t2c_L1_001 \
  --case-dir data/tasks/previsworld_t2c_L1_001 \
  --video /path/to/candidate.mp4 --output runs/t2c-preview --dry-run
```

For a batch, write JSONL rows whose paths resolve from the manifest directory:

```json
{"task_id":"previsworld_t2c_L1_001","modality":"t2c","case_dir":"data/tasks/previsworld_t2c_L1_001","video":"submissions/previsworld_t2c_L1_001.mp4"}
{"task_id":"previsworld_i2c_L1_001","modality":"i2c","case_dir":"runs/data/tasks/previsworld_i2c_L1_001","video":"submissions/previsworld_i2c_L1_001.mp4"}
{"task_id":"previsworld_v2c_L1_001","modality":"v2c","case_dir":"runs/data/tasks/previsworld_v2c_L1_001","video":"submissions/previsworld_v2c_L1_001.mp4"}
```

Save this manifest at the repository root, or adjust the relative paths. See [the batch template](../clay/examples/manifest.template.jsonl). Preserve I2C image order, `in_output`, and `t_output`; a reference may describe shape outside the output's timeline.

## Build Harbor tasks

```bash
python tools/prepare_inputs.py prepare --output runs/data \
  --task previsworld_t2c_L1_001
python tools/prepare_harbor.py --dataset runs/data --output runs/harbor \
  --task previsworld_t2c_L1_001
```

The generated layout is:

```text
runs/harbor/
├── manifest.json
├── profiles/codex.json
├── profiles/claude-code.json
└── tasks/<task_id>/
    ├── query.md
    ├── instruction.md
    ├── task.toml
    ├── environment/
    └── tests/
        ├── case_meta.json
        ├── definition/
        └── evaluator/
```

Task directories include their own build contexts and input media. Run Harbor with Python 3.12+, Harbor 0.23.0, Docker, and an NVIDIA GPU. The task environment installs Blender 4.5.3 LTS. Configure the model and agent/judge endpoints before generation. See [the Harbor guide](../clay/docs/harbor.md).

## Proxy-to-video manifests

Use [the V2V template](../video/agentic/examples/manifest.template.json). `REF` is the generated 3D proxy; `OUTPUT` is the finished generated video:

```json
{
  "format": "v2v-samples",
  "samples": [{
    "id": "previsworld_t2c_L1_001_candidate",
    "source_case": "previsworld_t2c_L1_001",
    "model_label": "Candidate",
    "prompt": "The complete V2V prompt for this case",
    "media": {
      "REF": {"path": "media/proxy.mp4"},
      "OUTPUT": {"path": "media/generated.mp4"},
      "images": []
    }
  }]
}
```

Relative media and contract paths resolve from the manifest directory unless `--data-dir` selects another base. Outputs of one `source_case` share the source prompt, reference media, and frozen source contract.

## Finished-video manifests

Use [the base template](../video/end_to_end/examples/base_manifest.template.json) for one `cases` entry per finished video, with `prompt` or `prompt_path`, `video_path`, and optional grouping labels.

Use [the original-reference template](../video/end_to_end/examples/iv_manifest.template.json) for separate `cases` and `evaluations` lists. `cases` identifies the original visual reference and delivery prompt; `evaluations` identifies generated videos and their source-case relationships. Relative paths resolve from `--data-dir`.

The finished-video original-reference image route uses one explicitly declared first-frame image. Clay I2C evaluation follows each task's full ordered reference-image list.
