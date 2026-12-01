# Evaluation Guide

[PrevisWorld](../README.md) · [Data and manifests](data.md)

The stage definitions and paper-facing terminology follow [the PrevisWorld paper](PrevisWorld.pdf).

## Choose a stage

| Question | Evaluator | Entry point |
| --- | --- | --- |
| Does the proxy satisfy its construction task? | Clay checkpoint evaluation | `clay-eval evaluate` or `clay-eval batch` |
| Does the generated video preserve the proxy and satisfy the V2V prompt? | Agentic V2V evaluation | `python video/agentic/scripts/evaluate.py run` |
| How well does the finished video fulfill its original task? | End-to-end base evaluation | `python video/end_to_end/scripts/evaluate_base.py` |
| Does it retain the original image/video reference? | End-to-end reference evaluation | `python video/end_to_end/scripts/evaluate_reference.py` |

All script paths above are relative to the repository root. The code consumes already generated videos. The separately exported Harbor tasks provide the Blender-agent generation environment.

## Configure the judge services

The root [`.env.example`](../.env.example) lists the three configurations. Export the variables for the stage you run; the scripts read the process environment.

| Evaluator | Required variables | Endpoint capabilities |
| --- | --- | --- |
| Clay | `CLAY_JUDGE_BASE_URL`, `CLAY_JUDGE_API_KEY`, `CLAY_JUDGE_MODEL` | Streaming Responses with image inputs |
| Agentic V2V | `JUDGE_BASE_URL`, `JUDGE_API_KEY`, `JUDGE_MODEL` | HTTPS Responses with images, function tools, and supported reasoning effort |
| End-to-end / original reference | `EVAL_API_BASE_URL`, `EVAL_API_TOKEN`, `EVAL_OBSERVER_MODEL`, `EVAL_SCORER_MODEL` | HTTPS Chat Completions with video inputs, plus streaming Responses for scoring |

Use model aliases supported by the configured services. `CLAY_JUDGE_EFFORT` and `JUDGE_EFFORT` select supported reasoning effort; their default is `xhigh`. Clay judges send local image evidence directly in API requests; see [configuration](../clay/docs/configuration.md).

## Proxy construction: T2C / I2C / V2C

Native task checkpoints and rubrics retain their modality-specific prompts, sampling, recheck, and scoring. The CLI reports native checkpoint and rubric fractions in [0, 1]. The scalar reward is the native checkpoint score.

The [RewardKit function](../clay/README.md#rewardkit-function) accepts the candidate video path and task specification. The [Harbor verifier](../clay/docs/harbor.md) uses the same package in a separate verifier environment.

| Output | Meaning |
| --- | --- |
| `reward.json` | Rich CLI result with native scores, validity, coverage, and provenance |
| `reward.txt` | Scalar produced only after a complete valid evaluation |
| `native/` and `native.log` | Native requests, evidence, responses, and execution records |
| `results.json` / `results.csv` | Batch records and explicit scoring denominators |

In Harbor, the rich top-level result is `evaluation_result.json`; the native rich result remains under `clay/reward.json`. Harbor reserves its own top-level `reward.json` for numeric reward mappings.

Unresolved results preserve their native status and score semantics. Inspect `is_score_valid` before using a RewardKit score. `--resume` verifies inputs, judge configuration, and saved native results before reusing a complete evaluation.

## Proxy-to-video: agentic V2V

The judge receives a shared source contract, one proxy reference, and one generated video. It starts with timestamped overview sheets, selects temporal/spatial evidence tools, reviews all dimensions without scores, and submits one complete assessment.

| Group | Dimensions |
| --- | --- |
| Proxy fidelity | R1 Spatial Layout; R2 Camera Motion; R3 Shot Structure; R4 Motion Trajectory; R5 Event; R6 Subject and State Consistency; R7 3D Consistency |
| Instruction | IF Instruction Following, stored as `L1` |
| Output quality | Q1 Physical Plausibility; Q2 Visual and Temporal Quality; Q3 Perceptual Realism |

These 11 dimensions use 1–5 ratings in 0.5-point increments. The 35 subordinate checks structure evidence observations rather than separate numerical scores. The Instruction Following storage ID `L1` is unrelated to the proxy abstraction level L1.

The run directory retains contracts, evidence images, session requests/responses, individual assessments, and `scores.csv`. Reusing the same manifest and run directory skips completed assessments. `status` reports progress; `verify` checks stored scores. Existing frozen contracts allow local `prepare` without judge calls; `--generate-contracts` calls the judge service.

Read [the V2V rubric](../video/agentic/docs/RUBRIC.md), [evidence workflow](../video/agentic/docs/HARNESS.md), and [terminology](../video/agentic/docs/TERMINOLOGY.md) for complete rules.

## Finished video and original references

Base scoring uses integer 1–5 ratings for V1–V7: Instruction Following, Temporal Consistency, Visual Quality, Physical Plausibility, Motion Naturalness, Expressiveness, and Aesthetic Quality. Audio is outside this evaluation.

Original-reference fidelity has five paper-facing dimensions, S1–S5: Subject, Spatial Layout, Camera and Shot, Event and Causal, and Temporal Alignment and Completeness. The runtime stores these as R1–R5. The image route uses its applicable first three dimensions; the video route uses applicable dimensions from all five. These IDs are separate from proxy-reference R1–R7.

The base run exports `index.html`, `scores.csv`, `metrics.json`, and `REPORT.md`, with contracts, observations, scores, and evidence. `--publish-only` regenerates reports from stored results. The original-reference workflow separates `audit`, `compile`, `prepare`, and `evaluate`; `audit` and `prepare` make no model calls.

See [the end-to-end guide](../video/end_to_end/README.md) for commands and [terminology](../video/end_to_end/docs/TERMINOLOGY.md) for the original-reference mapping.

## Reporting and resumption

Keep stage-specific scores and their scales in separate result columns. Preserve failures, unresolved cases, and non-evaluable dimensions using the respective protocol's status fields and denominators. Aggregate only according to that evaluator's documented rules.

Retain original media, task definitions, frozen contracts, and evidence records alongside results. Use a new run directory when changing task inputs, evaluation language, or frozen protocols; the existing integrity checks intentionally reject incompatible reuse.
