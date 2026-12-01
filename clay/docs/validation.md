# Release validation

## Current evaluator: 0.1.2

T2C sends original local image bytes directly in model requests, without object storage. The source and isolated installed-wheel suites each ran 13 tests: 12 passed and the optional RewardKit test was skipped because its extra is absent. Tests compare transmitted image bytes with local evidence and exercise all three native judges through a local streaming test server.

The 42 input/preparation tests passed. T2C, I2C, and V2C Harbor bundles were prepared with the 0.1.2 wheel and no storage settings. A video-preview regression covers audio that continues after the video ends. T2C sampling, prompts, request groups, review, and score functions retain their original definitions. No paid inference or GPU model generation was performed.

## Historical releases

Validation performed on 2026-11-23 for `clay-eval-rewardkit==0.1.0`.

The test interpreter was an isolated Python 3.11.14 virtual environment. Installed runtime versions were Pillow 13.0.0, httpx 0.28.1, RewardKit (`reward-kit`) 0.4.1 and MCP 1.30.0. `ffmpeg` and `ffprobe` were 4.4.2 from `/usr/bin`. RewardKit's actual `reward_kit` import was tested; MCP 2.x was observed to fail its import, so the optional extra includes `mcp<2`.

## Automated tests

```bash
python -m unittest discover -s tests -v
```

Eleven tests passed, covering:

- All three native offline media pipelines, including V2C recheck request construction, with no exported score.
- All three native live execution paths against a local streaming Responses test server: native subprocess launch, video decoding, request transport, response validation, score aggregation and `reward.txt` export. Model verdicts were simulated; T2C OSS upload was mocked while local image hashing and URL signing still ran.
- The real RewardKit decorator, `RewardFunction` local wrapper, SDK result types and validity flags for both scored and unscored evaluations.
- Source hashes and actual runtime inspection.
- Query/reference integrity, legacy wrapped I2C JSON input and required duration handling.
- V2C fixed-mask exclusions and null scores, plus T2C's native unresolved denominator.
- Complete-result reuse, native-result revalidation and changed-video rejection.
- Failure/missing-score batch denominators and timeout log redaction with local process termination.

Selected real core60 definitions were also loaded successfully for T2C (55 checkpoints / 20 rubrics), I2C (23 / 17), and V2C (50 / 19), as was the adjacent legacy I2C case0001/L3 schema (24 checkpoints). This was a definition/path compatibility check, not a model-quality judgment.

## Protocol preservation

[protocol_preservation.json](protocol_preservation.json) records AST comparisons of sixteen native sampling, validation, merge and score functions, plus four I2C/V2C prompt literals, against the source scripts from the actual core60 run. All comparisons passed. Source and shipped file hashes, including the T2C system prompt and V2C standard files, are recorded in [native_sources.json](native_sources.json).

## Distribution checks

Both a wheel and source archive are provided under `dist/`. The wheel includes all modality scripts, T2C's system prompt, the V2C standard JSON files and the runtime source manifest. The source archive also includes the English/Chinese guides, configuration example, batch template, demo script and tests.

The installed wheel was checked from outside the source checkout using `clay-eval doctor`, the three-modality synthetic `--dry-run` batch, and the local Harbor preview adapter. The source archive was extracted separately and its demo script executed with the installed package. `dist/SHA256SUMS` records the final distribution hashes.

No paid inference request, actual model-quality regrading, remote Agent Platform job, artifact download or real OSS upload was performed for this packaging validation. That historical version used T2C OSS transport. The current evaluator uses inline images and requires the caller's compatible judge endpoint and model settings.

## Version 0.1.1 Harbor compatibility revision

On 2026-11-24, the Harbor adapter was corrected to keep rich results in `evaluation_result.json`, with a complete scalar in `reward.txt`. Harbor 0.23.0 interprets the reserved top-level `reward.json` as numeric rewards and prefers it over the text file. Native `clay/reward.json`, criteria, sampling, scoring and RewardKit behavior are unchanged.

The twelve-test suite passed eleven tests; one optional RewardKit SDK test was skipped because that extra is absent from the revision test environment. The local SSE test now runs the real Harbor entrypoint and all three native judges, then parses each resulting scalar with Harbor 0.23.0 itself. A new partial-result test checks removal of stale reward files and retention of diagnostics. The installed wheel is checked separately from the source checkout. Container builds, GPU generation and paid endpoint execution remain outside this validation.

## PrevisWorld repository organization

On 2026-11-25, this package was placed under `clay/` in the unified PrevisWorld repository, alongside the agentic V2V and end-to-end video evaluators. Native source files and protocol hashes were preserved. The source suite passed all twelve tests in the environment with RewardKit installed; a separate Harbor 0.23.0 environment passed eleven and skipped only the optional SDK test. The 0.1.1 wheel and source archive were rebuilt to include the updated documentation. Their current hashes are in `dist/SHA256SUMS`; earlier validation records refer to the historical distributions. See the repository's shared development guide for the combined release checks.
