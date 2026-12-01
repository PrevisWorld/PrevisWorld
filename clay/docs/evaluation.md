# Native evaluation protocol

The scalar reward is each modality's original checkpoint score. The adapter exposes rubric scores separately and never combines the three modalities into a new scoring rule. A definition selects an exact category, level and case. Query text, criterion text, grouping, image order and sampling policies are read from that definition.

| Modality | Target evidence | Sampling / judgment | Native denominator |
| --- | --- | --- | --- |
| T2C | Selected query | Per-checkpoint sampling, normalized source-frame selection, request groups and 4×4 montages | Passed checkpoints / reviewed checkpoints; reviewed unresolved checkpoints remain in the denominator |
| I2C | Query and ordered reference images | Nearest source frames at 4 fps, 8-second windows with 7-second stride; source-resolution contact sheets; conflict/unverifiable recheck | Matched / (matched + violated) for scored checkpoints |
| V2C | Query and reference video | 4 fps reference/render pairs, 8-second windows with 7-second stride; targeted denser recheck | Matched / (matched + violated), excluding `scored=false` and `all_pass_filtered` |

T2C sampling is driven by the supplied normalized manifest; no universal frame rate overrides it. Dense segments use every source frame in the selected interval, and boundary selection preserves floor/ceil frames. Rubric pass requires all member checkpoints to pass; a failed member makes the rubric fail. Unresolved members keep the rubric unresolved. Native accuracy uses reviewed rubrics as its denominator.

I2C reference roles are mandatory. `in_output=true` requires `t_output` inside the declared required duration; the reference image is paired with the nearest candidate frame at that time. `in_output=false` constrains the query-designated shape or structure. The first image does not automatically represent time zero. Short candidate videos receive explicit ended-video evidence. A reference/source video is not an I2C target.

I2C merges conflicting window outcomes into unresolved judgments for recheck. Known outcomes determine its native checkpoint score. For rubrics, a known violation fails; all known matches can contribute a provisional positive score even if other members remain unresolved. The adapter therefore preserves the native score while exposing `pending_checkpoints` and marking partial scores invalid for scalar export. I2C's native pending count includes `not_applicable` checkpoints; that count is retained exactly.

V2C keeps the original V2C-H-A10 filtering flags from the selected checkpoints. The bundled `standards/VERSION.json` and `FILTER_MASK_A10.json` record the frozen source standard; the judge's operative mask is the checkpoint-level flags. The adapter does not infer a mask from candidate outcomes. V2C `unverifiable` results undergo native recheck; `not_applicable` stays outside the score denominator.

## Validity and aggregation

- Complete: real native scores exist and no native pending checkpoint remains. `is_score_valid=true`; emit `reward.txt`.
- Partial: real scores exist with pending judgments. Preserve the scores and counts in `reward.json`, set `is_score_valid=false`, and omit `reward.txt`.
- Unscored: a native score is null. Keep it null in `reward.json`; the RewardKit float field receives an explicitly invalid zero placeholder.
- Failed: an execution, validation or transport error occurred. Record `status.json`; batch summaries retain a failed task row without a score.

`coverage` is the number of definite checkpoint verdicts divided by eligible checkpoints. It complements each native score; it does not replace the native denominator. Batch means are task-weighted, with complete-task means and all scored-task means reported separately. Failed, unscored and prepared tasks remain visible in task counts. The adapter does not invent a benchmark-wide score for absent tasks.

## Evidence and provenance

Native JSON retains per-checkpoint verdicts, rubric status, inspected evidence, judge calls and request trace where supplied by the original script. Each wrapper output records source/video/reference hashes and judge endpoint/model settings without keys. `clay-eval doctor` verifies the shipped source hashes against `clay_eval/native_sources.json`.

The native I2C/V2C transport helpers include the already-used FFmpeg expression and 429 fixes from the core60 evaluation run. The public portability edits remove private endpoint/cache defaults and replace deployment-specific docstring examples. Prompts, sampling functions, merge functions and score functions are preserved. T2C sends the original local evidence-image bytes directly in API requests. Source hashes and individual edits appear in [native_sources.json](native_sources.json).
