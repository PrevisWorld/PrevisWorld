# Configuration

The CLI and Python API use the current Python interpreter to execute each bundled native judge. They do not read the evaluation workspace's old `.env`, Agent Platform credentials or task parameters. The example environment file is documentation only; load your values into your shell explicitly.

| Variable | Meaning |
| --- | --- |
| `CLAY_JUDGE_BASE_URL` | Vision model service URL ending in the appropriate API prefix, e.g. `/v1` |
| `CLAY_JUDGE_API_KEY` | Evaluation key passed to native judges through environment only |
| `CLAY_JUDGE_MODEL` | Primary model alias supported by your endpoint |
| `CLAY_JUDGE_EFFORT` | Supported reasoning effort; native default is `xhigh` |
| `CLAY_JUDGE_BUCKETS` | T2C explicit primary bucket, formatted `model:responses|chat:effort:max_output_tokens` |
| `JUDGE_RETRY_BUCKETS` | T2C ordered fallback buckets; set to an empty string to disable alternate-model retries |
| `I2C_JUDGE_*`, `V2C_JUDGE_*`, `JUDGE_*` | Original modality configuration, used when corresponding unified values are absent |

Unified settings override the corresponding modality variables. The wrapper requires a real endpoint and key for live execution; there is no default internal inference service. The historical judge aliases `gpt-6.1-sol`, `gpt-6-astra` and T2C retry aliases are preserved by the native implementations. Choose aliases your service supports, and record them with results. I2C retains its original alternate-model fallback after the configured attempts for non-rate-limit failures. V2C's patched transport retries on the same model and key. Do not describe a run as a single-judge run unless its native call records confirm that.

## Local image evidence

T2C, I2C, and V2C prepare frames and contact sheets locally, then send image bytes as base64 data URLs in the model request. No storage bucket, storage credentials, or public image URL is needed. T2C preserves the original evidence-image bytes; its prompts, sampling, review, and scoring rules are unchanged.

Configure a vision-capable endpoint that accepts inline images. A locally hosted compatible endpoint can be used through `CLAY_JUDGE_BASE_URL`; using a remote endpoint sends the images to that service. `--dry-run` keeps evidence local and makes no inference calls.

## Execution limits

Default wrapper limits are four model workers, two decode workers, ten I2C/V2C attempts, a 27,000-second native I2C/V2C deadline and a 28,800-second subprocess timeout. T2C keeps its native per-request retry schedule and call budget; `--max-attempts` and `--deadline-s` apply to I2C/V2C, while the subprocess timeout applies to all three.

Batch rows run sequentially. Increase worker settings only for an endpoint and machine that support them. I2C's optional shared RPM and inflight ledgers coordinate native requests when other processes share the evaluation key. Rate-limit responses retain the source transport's `Retry-After` behavior; the wrapper adds no retry burst or remote monitoring loop.

## Resume boundaries

Use one output directory per candidate, case and judge configuration. `--resume` reuses a complete result only when the recorded source/query/definition/reference/video hashes and judge settings match. Changing worker settings also changes the wrapper identity. Replacing files at the same path is detected by hashing file content. A failed native process is terminated locally on timeout; no remote task is stopped or resubmitted.
