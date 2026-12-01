# PrevisWorld V2V Agentic Evaluation

[PrevisWorld](../../README.md) · [Shared evaluation guide](../../docs/evaluation.md) · [Chinese](README_zh.md)

This package evaluates videos generated from 3D proxy (blockout/white-model) reference videos using absolute scores. It scores each generated video independently on R1–R7, Instruction Following (IF; runtime ID `L1`), and Q1–Q3: 11 dimensions on a 1–5 scale with 0.5-point increments. See [the rubric](docs/RUBRIC.md) for scoring criteria and [the harness guide](docs/HARNESS.md) for the evidence workflow.

The runtime/ directory contains contract generation, video frame extraction, evidence tools, judge calls, assessment checks, and score export. runtime/rubric.txt is the rubric text used by the judge; docs/RUBRIC.md is the same English rubric, with document navigation. [Terminology](docs/TERMINOLOGY.md) follows the paper. scripts/evaluate.py is the batch entry point; scripts/run.sh, setup.sh, and stop.sh run, install, and stop a batch. examples/manifest.template.json shows the input format.

Python 3.11+, FFmpeg/FFprobe, curl, and a TrueType font are required. If no font is found, set V2V_FONT to a font file. Install Python dependencies with:

    bash scripts/setup.sh

Set JUDGE_BASE_URL, JUDGE_API_KEY, and JUDGE_MODEL in the environment. The judge endpoint must support image inputs, function tools, and reasoning effort through a Responses-compatible API. JUDGE_EFFORT defaults to xhigh.

Place the reference video, generated video, optional reference images, and manifest in a local data directory. Put the complete source V2V prompt in the manifest and use media.*.path for local file paths. Relative media and frozen-contract paths resolve from the manifest directory by default; use --data-dir when the manifest is elsewhere. Absolute local paths also work. Multiple outputs under one source_case must share the reference video and prompt.

    .venv/bin/python scripts/evaluate.py doctor --run-dir /path/to/run
    bash scripts/run.sh --manifest /path/to/data/manifest.json \
      --run-dir /path/to/run --generate-contracts \
      --workers 8 --prepare-workers 4
    .venv/bin/python scripts/evaluate.py verify --run-dir /path/to/run

For an existing frozen contract, set contract_path in the manifest and omit --generate-contracts. The contract is determined from the source prompt before generated videos are inspected and is shared across outputs of the same case. The run directory stores the input manifest, contracts, evidence images, requests and responses, individual assessments, and scores.csv. Reusing it skips completed assessments. Check progress with scripts/evaluate.py status --run-dir /path/to/run.

English rubric and prompts are the active defaults; `_zh` documents retain Chinese originals. Use a new run directory after switching language: frozen protocols and their hashes intentionally prevent mixing evaluation instructions.
