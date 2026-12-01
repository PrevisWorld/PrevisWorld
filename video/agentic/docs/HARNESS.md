# Agentic Evaluation Workflow

[Chinese](HARNESS_zh.md)

1. Read the source blockout reference, one generated video, reference images, and the prompt or contract. Outputs of the same case use the same contract. Compile the contract without seeing generated images, earlier scores, or other outputs.
2. Run one session per generated video. Start with a whole-video overview contact sheet at approximately 3 fps, carrying original timestamps, plus the required text. This is not real-time video playback. Visible context may be transmitted again during the session; do not describe the session as one API call.
3. Let the judge select visual tools based on questions arising from the current images. Investigate suspected problems and plausible normal explanations. Dimensions may share evidence. There is no fixed number of tools or three-clip requirement per dimension.
4. Use review_dimensions to revisit observations, sources, and dimension attribution across all 11 dimensions without giving scores. It may request more evidence. Repeat the review after any newly viewed pixels.
5. Use submit_assessment once to submit all 11 scores together with shared facts, real citations, limitations, and nonnumeric subdimension observations. Citation and structure checks do not grade visual quality or automatically adjust scores. One format repair remains inside the same session; do not run an external second assessment.

## Temporal and spatial tools

| Tool | Purpose | Precise interpretation |
|---|---|---|
| frames | States before and after an event, or different views | A noncontinuous set of frames |
| window | A contact sheet of 0.25–3 seconds of consecutive native frames | Original presentation timestamps; no skipped frames within a window; separate groups are not adjacent |
| sequence | 3–32 consecutive native frames over 0.25–1.25 seconds | Each frame is a separate image; not real-time playback |
| temporal_sweep | Short continuous windows across different periods | Multiple evidence centers, with explicit gaps between groups |
| boundaries | Native frames adjacent to candidate cuts | Locates cut intervals; sparse overviews cannot establish frame-accurate cut times |
| region | A location box on the whole frame plus a crop of that same frame | Area 1%–50%; both crop dimensions at least 24 px; display enlargement at least 1.5× |

The default per-session limits are 14 operations, 3 tool batches, 48 images, 1,400 native frames inspected in continuous chains, and 10 model responses. Reserve 8 images, 3 operations, and 160 native frames for possible follow-up after review. These are ceilings, not quotas. If a dimension remains underobserved, record the scope limit. Do not invent viewed pixels or treat unknowns as defects to satisfy a check.

## Dimension-specific judgment

- R1 Spatial Layout Fidelity: compare semantically corresponding states and global positions; rule out occlusion or objects outside the frame before asserting absence.
- R2 Camera Motion Fidelity: use fixed landmarks, parallax, framing, and reveal functions to separate camera motion from subject motion.
- R3 Shot Structure Fidelity: examine shot functions and sequence structure against authorized timing and native-frame tolerances.
- R4 Motion Trajectory Fidelity: track the root trajectory, nodes, turns, and start and end states.
- R5 Event Fidelity: examine preconditions, process, participant relations, and outcomes.
- R6 Subject and State Consistency: track diagnostic features and persistent states, including replacement or reset after an occlusion or handoff.
- R7 3D Consistency: require actual information gain across views about persistent parts and geometry; a crop of the same frame is not a new view.
- IF Instruction Following (runtime ID `L1`): evaluate the source prompt's task intent and valid constraints. Core functional consequences govern low scores; the number of supporting details alone does not.
- Q1 Physical Plausibility: judge contact, support, weight shift, transmission, and causality in the output itself. Missing an instructed action differs from rendering an action unphysically.
- Q2 Visual and Temporal Quality: check effective clarity, contour and structural stability, texture and exposure stability, and actual temporal progression; return one score.
- Q3 Perceptual Realism: assess salient subjects and materials, lighting and environmental integration, and whole-frame credibility. Judge animation against its intended style rather than photorealism.

R dimensions jointly compare the blockout reference and generated output. Q dimensions score the output's own quality; the prompt identifies the target style and authorized effects. L1 uses the reference only when the prompt explicitly preserves a relevant reference relation, rather than repeating the R-dimension consistency check.

All dimensions use scores from 1 to 5 in 0.5-point increments. High scores need positive evidence, but do not follow automatically from evidence count. The 35 subdimensions organize nonnumeric observations. Do not average local clips into a dimension score.

## Local files and cache

Source videos remain in the selected local data directory; the script creates media links inside the run directory. Frame caches are separate from the images actually sent to the judge. Cache files may be cleaned up after a run, while evidence images, call records, and source contracts should be retained for reproducibility. Do not clean the cache or move linked media during a run.

The run output contains individual assessments, requests and responses, and the images actually used as evidence. Input videos are read from their manifest paths.
