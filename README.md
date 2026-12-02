<h1 align="center"><img src="docs/assets/previsworld-logo.svg" width="38" height="38" alt="" /> PrevisWorld<br />Benchmarking Agentic Video Creation<br />through Multi-Level 3D Previsualization</h1>

<p align="center">
  <a href="https://arxiv.org/abs/2612.02018"><img src="docs/assets/link-paper.svg" height="28" alt="Paper: PDF" /></a>
  <a href="https://previsworld.github.io/"><img src="docs/assets/link-website.svg" height="28" alt="Website: PrevisWorld" /></a>
  <a href="data/README.md"><img src="docs/assets/link-dataset.svg" height="28" alt="Dataset: 615 tasks" /></a>
  <a href="#quickstart"><img src="docs/assets/link-docs.svg" height="28" alt="Docs: Quickstart" /></a>
</p>

<p align="center">
  <a href="#why-previsworld">Why PrevisWorld?</a> ·
  <a href="#previsualization">Previsualization</a> ·
  <a href="#data-and-harbor">Data</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#evaluation">Evaluation</a> ·
  <a href="#documentation">Documentation</a>
</p>

---

**PrevisWorld benchmarks video creation through editable 3D previsualization.** Coding agents turn text, image, or video briefs into animated Blender scenes at three abstraction levels. Rendered proxies carry layout, camera movement, motion, and events into downstream video generation.

The repository includes **all 615 task definitions**, their checkpoints and rubrics, offline input-preparation tools, and evaluators for **proxy construction → proxy-to-video → finished video**. Use the Harbor integration for Blender-agent experiments, or evaluate outputs from your own generation pipeline. The paper evaluates **8 state-of-the-art code agents and 6 state-of-the-art omni-reference video models**.

<p align="center">
  <a href="docs/assets/previsworld-teaser-lavender.pdf">
    <img src="docs/assets/previsworld-teaser-lavender.png" width="100%" alt="PrevisWorld teaser: a lavender montage pairing editable 3D proxies with diverse video scenes." />
  </a>
</p>

---

<a id="what-makes-previsworld-useful"></a>

<a id="why-previsworld"></a>

## 🌟 Why PrevisWorld?

- 🧊 **Inspectable 3D plans.** Inspect layout, camera paths, motion, and events in an animated scene before generating the final video.
- 🎚️ **Three levels, one creative goal.** Compare Blockout, Structured, and Detailed proxies while holding the intended scene and story fixed.
- 📐 **Evaluation across stages.** Measure proxy correctness, preservation of the proxy in generated video, and the quality of the finished result.
- 🔍 **Evidence you can inspect.** Retain sampled frames, source contracts, model requests, judgments, and scores. The V2V judge can inspect temporal windows and image regions.

**Built for integration:** Python package, CLI, RewardKit function, and Harbor verifier for clay evaluation; local manifests and media for video evaluation.

<details>
<summary><strong>Benchmark overview</strong> · Data, generation, and evaluation</summary>

[![PrevisWorld benchmark overview from the paper.](docs/assets/paper-overview.png)](docs/assets/paper-overview.png)

Figure 1 from the [paper](https://arxiv.org/abs/2612.02018): multimodal task curation, agentic Blender construction, proxy-conditioned generation, and evaluation across stages.

</details>

<a id="previsualization"></a>

<a id="multi-level-previsualization"></a>

## 🧊 Multi-level previsualization

How much should an agent specify in 3D, and how much should a video model complete? PrevisWorld makes that division of work an explicit benchmark axis.

<p align="center">
  <a href="docs/assets/forest-chase/comparison.png">
    <picture>
      <source media="(max-width: 600px)" srcset="docs/assets/forest-chase/comparison-mobile.png" />
      <img src="docs/assets/forest-chase/comparison.png" width="100%" alt="Forest chase at 12 seconds: L1 Blockout, L2 Structured and L3 Detailed, each with its actual paired generated frame. Desktop columns show the proxy above the generated video; mobile rows show each pair side by side." />
    </picture>
  </a>
</p>

<p align="center"><sub>The same forest-chase scene at L1–L3, with each proxy paired with its generated result.</sub></p>

| Level | Representation | What the proxy specifies |
| --- | --- | --- |
| <img src="docs/assets/level-l1.svg" width="160" height="30" alt="L1 · Blockout" /> | Spatial previsualization | Minimal functional geometry, layout, global trajectories, occlusion, support, and camera staging |
| <img src="docs/assets/level-l2.svg" width="160" height="30" alt="L2 · Structured" /> | Action previsualization | Task-relevant parts and articulations, poses, coordinated motion, contacts, and state changes |
| <img src="docs/assets/level-l3.svg" width="160" height="30" alt="L3 · Detailed" /> | Detailed previsualization | Recognizable silhouettes, local part geometry, fine contact structure, and detailed motion |

Entity correspondence, spatial relations, event order, timing, and camera design remain tied to the same creative goal. Each level's task brief defines its construction and delivery requirements.

<a id="data-and-harbor"></a>

## 📦 Data & Harbor

PrevisWorld contains **205 independent tasks and 615 L1–L3 versions**. Every production query, checkpoint, and rubric is available in this repository. Source links and offline postprocessing connect the definitions to their original visual references:

| Route | Input | Independent tasks | Level versions |
| --- | --- | ---: | ---: |
| T2C | Text | 105 | 315 |
| I2C | Image(s) + text | 50 | 150 |
| V2C | Video + text | 50 | 150 |
| **Total** | **Three versions per task** | **205** | **615** |

Task identifiers follow `previsworld_<modality>_<level>_<number>`; the same number identifies the same case across L1–L3. [Download the inputs and apply the recorded processing recipes](data/README.md) to prepare all **50 V2C clips and 62 ordered I2C reference images**. [SOURCES.md](data/SOURCES.md) lists every download link.

**Queries and rubrics are included; source media is prepared locally.** The [Hugging Face dataset](https://huggingface.co/datasets/Qwen/PrevisWorld) is a planned additional release location.

[![PrevisWorld task coverage across scene content, object dynamics, and camera design, with representative inputs and Blender reconstructions.](docs/assets/task-coverage.png)](docs/assets/task-coverage.png)

<p align="center"><sub>205 tasks across scene content, object dynamics, and camera design. Representative inputs are paired with Blender reconstructions.<br />Every task has Blockout, Structured, and Detailed versions · Figure from the <a href="https://arxiv.org/abs/2612.02018">paper</a>.</sub></p>

After local inputs are prepared, `tools/prepare_harbor.py` builds complete tasks with an independent verifier, the evaluator wheel, Blender MCP support, Dockerfiles, and Codex / Claude Code profiles. **Blender 4.5.3 LTS** is the task runtime; the package uses **Harbor 0.23.0**, **Python 3.12+**, Docker, and an NVIDIA GPU. See [Harbor integration](clay/docs/harbor.md).

<a id="repository"></a>

## 🗂️ Repository

| Component | What it evaluates | Start here |
| --- | --- | --- |
| [`data/`](data/) | All 615 queries, 22,252 checkpoints, 9,352 rubrics, and source-media specifications | [Dataset](data/README.md) · [Source links](data/SOURCES.md) |
| [`tools/`](tools/) | Offline video segments, frame extraction, image crops, and Harbor task preparation | [Prepare inputs](data/README.md#download-and-prepare-the-complete-dataset) |
| [`clay/`](clay/) | T2C, I2C, and V2C proxy videos against the task's binary checkpoints and rubrics | [Clay evaluator](clay/README.md) |
| [`video/agentic/`](video/agentic/) | A generated video against its 3D proxy reference and V2V prompt | [V2V evaluator](video/agentic/README.md) |
| [`video/end_to_end/`](video/end_to_end/) | Finished-video quality and optional fidelity to the original image/video reference | [End-to-end evaluator](video/end_to_end/README.md) |
| [`docs/`](docs/) | Shared data, evaluation, and development guides | [Documentation](#documentation) |

All entry points work from the repository root. Detailed module guides also support using each evaluator independently.

<a id="quickstart"></a>

## 🚀 Quickstart

### 1. Install

Use **Linux and Python 3.11+**, with **FFmpeg 4.4+**, **FFprobe**, and **curl** on `PATH`. The V2V evidence renderer also needs a TrueType font; set `V2V_FONT` if your system has no supported font.

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

This installs the clay package and both video evaluators' dependencies. For the optional RewardKit function, also run:

```bash
python -m pip install -e './clay[rewardkit]'
```

### 2. Try the clay pipeline locally

Create synthetic two-second examples for all three input modalities and prepare their evaluation evidence:

```bash
python clay/scripts/make_demo.py --output runs/demo-input
clay-eval doctor
clay-eval batch --manifest runs/demo-input/manifest.jsonl \
  --output runs/clay-preview --dry-run
```

**Start without API credentials.** The demo runs native sampling and request construction locally, with no judge calls. It produces evidence previews rather than benchmark scores.

Check the V2V environment and inspect the end-to-end entry point:

```bash
python video/agentic/scripts/evaluate.py doctor --run-dir runs/v2v
python video/end_to_end/scripts/evaluate_base.py --help
```

### 3. Explore the benchmark and prepare inputs

```bash
python tools/prepare_inputs.py verify
python tools/prepare_inputs.py list --modality t2c --level L1
```

Each task uses an anonymous ID such as `previsworld_t2c_L1_001`. Queries and rubrics are included in [`data/tasks/`](data/tasks/). Obtain reference media through the [source links](data/SOURCES.md), then use the offline tool to reconstruct the requested video segments or cropped images:

```bash
python tools/prepare_inputs.py prepare --input-dir /path/to/local-sources \
  --output runs/data --task previsworld_v2c_L1_001
```

The input directory contains full local videos named by their media ID, for example `previsworld_v2c_001.mp4`. The tool applies recorded clip intervals, playback speed, reference-frame times, and crop parameters. See [the dataset guide](data/README.md) for image checks, local path maps, and source availability.

### 4. Evaluate your outputs

Configure the endpoint, credentials, and supported model names for the evaluator you choose. [`.env.example`](.env.example) lists all three configurations; [the evaluation guide](docs/evaluation.md) explains their API requirements. Supply these variables in your shell before running.

**Proxy construction — T2C / I2C / V2C**

```bash
clay-eval batch --manifest /path/to/clay-candidates.jsonl \
  --output runs/clay --resume
```

Each row identifies a delivered proxy video and its exact task definition. See the [clay manifest template](clay/examples/manifest.template.jsonl). All three modalities send local image evidence directly in judge requests, see [the clay configuration guide](clay/docs/configuration.md).

**Proxy-to-video — V2V**

```bash
python video/agentic/scripts/evaluate.py run \
  --manifest /path/to/v2v/manifest.json --run-dir runs/v2v \
  --generate-contracts --workers 4 --prepare-workers 2
```

Use the [V2V manifest template](video/agentic/examples/manifest.template.json) to pair the proxy reference, generated video, and complete source prompt. `--generate-contracts` uses the judge service to compile a source-only contract. For an existing shared frozen contract, provide `contract_path` and omit that flag.

**Finished video — end-to-end**

```bash
python video/end_to_end/scripts/evaluate_base.py \
  --data-dir /path/to/finished-videos --run-dir runs/end-to-end \
  --concurrency 4
```

The data directory contains a `manifest.json` following the [base template](video/end_to_end/examples/base_manifest.template.json). Results include an HTML report, CSV scores, and JSON metrics. To assess the original image/video reference as well, follow the [reference evaluation workflow](video/end_to_end/README.md#original-iv-reference-scoring).

<a id="evaluation"></a>

## 📐 Evaluation

**Was the proxy built correctly? Did the generated video preserve it? Does the finished video succeed?** The three stages answer different questions.

**Keep the score scales separate.** Proxy construction uses fractions in **[0, 1]**; video evaluation uses ratings in **[1, 5]**. Each evaluator retains its own protocol.

| Stage | Evaluation focus | Scores |
| --- | --- | --- |
| Proxy construction | Task-specific checkpoints and rubrics; query and declared visual references | Native checkpoint and rubric fractions in **[0, 1]** |
| Proxy-to-video | Spatial layout, camera motion, shot structure, motion trajectories, events, subject/state consistency, and 3D consistency; instruction following and output quality | **11 dimensions**, **1–5** in **0.5-point increments** |
| Finished video | Instruction following, temporal consistency, visual quality, physical plausibility, motion naturalness, expressiveness, and aesthetics | **V1–V7**, integer **1–5** |
| Original-reference fidelity | Subject, layout, camera/shot, event/causal, and temporal fidelity to the original image or video | Applicable **S1–S5** dimensions, integer **1–5**; stored as `R1`–`R5` |

The V2V agentic evaluator combines **R1–R7**, **Instruction Following (IF)**, and **Q1–Q3**. Its judge selects evidence tools, reviews all dimensions, and submits one complete assessment per video. Source contracts are shared across outputs of the same case and are compiled before generated outputs are inspected.

Clay checkpoint evaluation preserves the native modality-specific sampling, recheck, filtering, and unresolved-result rules. Only complete valid evaluations produce a scalar `reward.txt`; check `is_score_valid` when consuming RewardKit results.

See [the shared evaluation guide](docs/evaluation.md) for metric names, output files, resumption, and the distinction between proxy-reference and original-reference scores.

<a id="documentation"></a>

## 📚 Documentation

| Guide | Contents |
| --- | --- |
| [Paper](https://arxiv.org/abs/2612.02018) | Benchmark design, proxy hierarchy, experiments, and evaluation protocols |
| [Dataset and source links](data/README.md) | All 615 queries and rubrics, anonymous IDs, source timelines, image crops, and offline preparation |
| [Data and manifests](docs/data.md) | Portable task definitions, media roles, and evaluation manifests |
| [Evaluation](docs/evaluation.md) | All evaluation stages, API configuration, metrics, and result handling |
| [Clay evaluation](clay/README.md) | CLI, RewardKit, native protocols, and Harbor adapter |
| [V2V agentic evaluation](video/agentic/README.md) | Batch setup, shared source contracts, and adaptive evidence tools |
| [V2V rubric](video/agentic/docs/RUBRIC.md) | Anchors and criteria for all 11 dimensions |
| [End-to-end evaluation](video/end_to_end/README.md) | V1–V7 scoring, original-reference fidelity, and report export |
| [Development and validation](docs/development.md) | Tests, package builds, and what was verified for this release |

Module guides and protocols include Chinese companion documents. English evaluator prompts are the active video-evaluation defaults; source task quotations keep their original language.

## 🔔 Notice and License

This dataset is intended solely for non-commercial academic research and model evaluation.

The dataset release in this repository consists only of evaluation texts and an index of publicly available URLs for source videos. It does not include, reproduce, or distribute any original videos or their audio tracks.

Copyright in the original content remains with the respective rights holders. This release does not grant any sublicense or authorization to create derivative works from that content. References to the original content are included solely for evaluation and verification and do not represent the views of the repository authors.

When accessing or using referenced or provided materials, users must independently comply with the source platforms’ terms of service, the licensing and authorization requirements applicable to the source materials, and all applicable laws and regulations, including those concerning personal information protection, copyright, and rights to individuals’ likenesses.

If reproducing the evaluation requires third-party model APIs, users must independently ensure that their use complies with the model providers’ terms of service and usage policies. Users are solely responsible for their own use.

This dataset in licensed under the [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) license.

## 📖 Citation
```
@misc{jiang2026previsworldbenchmarkingagenticvideo,
      title={PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization}, 
      author={Chenxing Jiang and Zihao Yang and Zhaohai Li and Xinyu Fang and Shifeng Liu and Songtao Jiang and Shuming Liu and Xin Zhou and Zongchuang Zhao and Zichao Nie and Sibo Song and Sirui Zhao and Bang Zhang and Yawen Zeng and Shaofeng Zhang and Dayiheng Liu and Fei Huang and Yu Cheng and Bo Zheng and Xiaoyong Zhu and Houwen Peng and Zhibo Yang},
      year={2026},
      eprint={2612.02018},
      archivePrefix={arXiv},
      primaryClass={cs.CV},
      url={https://arxiv.org/abs/2612.02018}, 
}
```
