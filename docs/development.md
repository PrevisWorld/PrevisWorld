# Development and Validation

[PrevisWorld](../README.md)

The repository uses a shared installation while keeping the three evaluator entry points and protocols independent. Run commands from the repository root unless a module guide says otherwise.

## Install and test

```bash
python -m pip install -r requirements.txt
python -m pip install -e './clay[rewardkit,dev]'

python -m unittest discover -s tools/tests -v
(cd clay && python -m unittest discover -s tests -v)
(cd video/end_to_end && python -m unittest discover -s tests -v)
python video/agentic/scripts/evaluate.py doctor --run-dir runs/v2v-smoke
```

The clay suite exercises all three native media pipelines, local streaming-response replay, protocol/source integrity, RewardKit result handling, resumption, invalid results, and the Harbor output boundary. The optional RewardKit test is skipped if its extra is absent. When testing the real Harbor parser, use a separate Python 3.12+ environment with `harbor==0.23.0`.

The end-to-end suite exercises local manifest/contract freezing, FFmpeg preparation, request construction, audio scope, original-reference media, validated synthetic response replay, and HTML/CSV/JSON reports. A variable-frame-rate regression also verifies preservation of native timestamps and transport duration. It requires PyAV, Pillow, FFmpeg, and FFprobe.

The video preparation commands use sync modes available in FFmpeg 4.4. For fragmented MP4s whose frame records omit duration, reference probing uses the selected video stream's recorded duration before falling back to average frame rate. The scoring prompts, dimensions, sampling policy, and timeline-integrity checks remain unchanged.

The V2V `doctor` command checks executable and font availability. For a local preparation check with real media, run `prepare` with a valid existing frozen source contract. `--generate-contracts` invokes a judge and is intended for configured evaluation runs.

## Build the clay distribution

```bash
(cd clay && python -m build)
```

The package name remains `clay-eval-rewardkit`, and its CLI names remain `clay-eval` and `clay-harbor-verify`. The release layout changes their source directory to `clay/`; it does not alter the native scoring protocols. `clay/dist/` contains the current wheel, source archive, and `SHA256SUMS`.

Source provenance and protocol comparisons remain in [the clay source manifest](../clay/docs/native_sources.json) and [preservation report](../clay/docs/protocol_preservation.json). Historical package checks are described in [the clay validation guide](../clay/docs/validation.md). Repository-level checks for this organization are recorded in [`release_validation.json`](release_validation.json).

## Repository layout

```text
PrevisWorld/
├── README.md
├── requirements.txt
├── .env.example
├── docs/
│   ├── PrevisWorld.pdf
│   ├── assets/
│   ├── data.md
│   ├── evaluation.md
│   └── development.md
├── data/                         # full task definitions and media-source metadata
├── tools/                        # offline input preparation and Harbor templates
├── clay/
│   ├── pyproject.toml
│   ├── clay_eval/
│   ├── examples/
│   ├── tests/
│   └── dist/
└── video/
    ├── agentic/
    │   ├── runtime/
    │   ├── scripts/
    │   ├── examples/
    │   └── docs/
    └── end_to_end/
        ├── runtime/
        ├── ivref/
        ├── protocols/
        ├── scripts/
        └── tests/
```

All 615 task definitions are shipped under `data/`. Offline media tools and shared Harbor templates live under `tools/`. Local source media, processed inputs, task bundles, and evaluation runs stay in ignored output directories.

## Dataset and offline input checks

`tools/tests/` covers actual segment timing under 2× playback, crop coordinates, source-resolution scaling, an image outside the clip window, decoded RGB identity despite PNG metadata changes, native evaluator compatibility, and Harbor task packaging. The inventory check verifies all 615 definitions and checkpoint/rubric partitions.

The real `previsworld_i2c_046` input was reconstructed from its original full video: all four cropped images matched the frozen decoded RGB pixels. Two other crop canvases were inferred from the existing benchmark clips and still need full-original-source pixel verification. Source availability and crop validation status are recorded with the dataset.
