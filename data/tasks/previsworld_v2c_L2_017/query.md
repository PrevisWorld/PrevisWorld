## Production Task and Input Boundaries

Please use **Blender 4.5.3 LTS** to independently complete this case's editable, replayable **L2 basic-geometry proxy white-model scene**, the articulated animation of the people, camera, simple matte materials, basic lighting, necessary checks and repairs, and complete video.

Use boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations to represent the people and environment. The goal is to accurately preserve the people's persistent identities, coarse proportions, front-to-back occlusion, arm paths, necessary finger gestures, steps, footfalls, center of gravity, turns, and formation changes, rather than reproduce specific people, clothing, and the appearance of indoor photography. Walking and dancing must be performed through articulated limbs and changes in center of gravity, not by translating rigid humanoids as whole units or making them sway in loops.

**Rendering and final export of the white-model video must use the Cycles engine.** All three-dimensional scenes in the final production and the delivered project must use Cycles; viewport, Workbench, or EEVEE preview frames must not be mixed in.

The reference video `/workspace/reference/reference.mp4` and the contact sheet `/workspace/reference/sheet_full.jpg` are the basis for the scene content, timing, composition, movements, and spatial relationships; the actual working-directory mapping is provided by the execution context. Representation granularity and appearance are governed by this query's L2 requirements, and **the reference video must not be used to restore deleted colors, textures, materials, lighting and shadows, or fine geometry, including facial features, complete fingers, clothing folds, hair strands, and decorations**.

All output frames must be actually rendered from the three-dimensional proxy scene. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, nor packed into the project. Do not read other cases, previous observation records, or additional scene descriptions, and do not ask the designer for supplementary visual information.

Use only procedural basic geometry and general-purpose production tools. Do not obtain ready-made models, textures, images, videos, or supplementary visual references from external asset searches, downloads, or generation services; do not use PBR, HDRI, realistic human bodies, or other detailed assets to restore the deleted appearance. You may continue using scripts, projects, caches, renders, and inspection records created by yourself during production of this case.

Delete clothing text, trademarks, graphics, decorative patterns, and illegible glyph blocks. Ignore unrelated overlays such as platform watermarks, accounts, added subtitles, and stickers; do not create or composite them, and do not replace them with blank strips or color blocks. Ignore sound; do not read, transcribe, or copy the audio track, and do not infer beats, personal identities, or off-screen events from sound. Delete open-mouth, makeup, and microexpression representations, but retain the head directions, body movements, and hold durations already present in the corresponding intervals, without adding replacement movements. The final video has no audio track.

**Do not restore details because of close views, identification needs, attractiveness, or being “more like the real thing.”** The people are distinguished primarily by persistent identifiers, stable auxiliary colors, coarse volumes, and poses.

### Final Video Specifications

- Width **1920**, height **1080**, output at one hundred percent scale.
- Constant **30 frames/second**, duration **25 seconds**.
- The project timeline runs from frame **1 to frame 750**, with a total of **750** frames.
- Time t corresponds to frame round(t×30)+1; clamp out-of-range values to frame 1 through frame 750.
- The start time of the final frame is **24.9667 seconds, approximately 24.967 seconds**.
- Preserve the movement rhythm according to the reference video; do not change the overall speed, stretch the timing, or use repeated still frames to fill the duration.
- The entire video is one continuous shot, with no cuts, inserted close-ups, transitions, or end fade-out.
- All final three-dimensional imagery must be actually rendered using **Cycles**.

### Delivery and Project Requirements

Deliver the following in `/workspace/exports/` at completion:

- `scene.mp4`: the complete video actually rendered from the final project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the final proxy scene, character animation, camera, lighting, materials, and necessary resources and caches.
- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene, not merely a partial modification script.
- `scene_manifest.json`: valid JSON whose contents match the saved project and actual video.

The Manifest contains five main fields:

- `SCENE_TITLE`: record the title of this case's L2 proxy scene.
- `SCENE_SUMMARY`: record a summary of the final scene, proxy people, and movements.
- `SHOT_PLAN`: record the time interval, composition, and camera changes of the single continuous shot.
- `ENTITY_MANIFEST`: record the correspondence between the entities in the scene, necessary proxy components, and actual object names in the project. Describe people using coarse proportions, auxiliary colors, components, and identifiers; do not fill in deleted fine-appearance fields.
- `KEY_EVENTS`: record key moments, sole-to-ground contacts, hand contacts with the dancer's own body, occlusions, and formation relationships.

The contents within the fields may be organized according to the actual implementation; do not add unverified “checks passed” conclusions. 

Place working files, previews, temporary frames, logs, and inspection records in `/workspace/work/`. Use relative paths, packed resources, or an explicitly rebuildable resource organization; the project must not depend on temporary files that will be cleaned up. Articulated animation and necessary coarse-proxy secondary motion should be baked or stably rebuildable by the delivered script, and must not work only within the current Blender process.

The execution environment provides Blender MCP, with the service name `blender`: `get_scene_info` can query the scene, `execute_blender_code` can create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` can obtain auxiliary viewport screenshots; complete names, prefixes, and parameters are governed by runtime definitions. Blender CLI and FFmpeg may also be used. Connect to and inspect only this case; do not operate on other cases.

### Inspection and Completion Records

Choose the fastest effective method according to the inspection purpose:

- Use numerical checks and animation evaluation to confirm whether specifications, the people's continuous presence, joint motion, and camera animation are effective.
- Use viewport, Workbench, or low-cost animation previews to confirm coarse silhouettes, composition, occlusion, footfalls, joint continuity, and formations.
- EEVEE may be used for auxiliary checks of color blocks and basic lighting trends.
- Finally, use necessary representative Cycles frames to confirm simple matte materials, auxiliary colors, basic light and shade, contact shadows, and readability of proxy forms. Fast previews cannot prove that the final Cycles appearance has been confirmed.

Inspect continuity during motion; correctly arranging static key poses alone is insufficient.

Check whether weight-bearing feet slide, crossed steps cause legs to intersect, foot blocks penetrate the ground, hand blocks penetrate head masses or torsos, coarse hair blocks penetrate shoulders or arms, and occluded people remain continuously present throughout. Check whether key gestures remain readable through the minimum finger segments; do not fix every hand as a fist block or a fully open palm.

Do not rerender the entire video after every repair; after a consolidated set of repairs, recheck the affected intervals, confirm the L2 white-model appearance using necessary final Cycles samples before completion, and then render the complete video.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. For each inspection, truthfully record its purpose, time, scene version, engine, resolution, quality settings, findings, and repairs; record numerical and visual inspections separately. Save previews and final frames separately; preview frames must not be mixed into the final video, and the viewport cannot replace the finished video. Temporary engine or quality settings must not contaminate the final project; restore Cycles and the final specifications above before the final save and render. No fixed number of inspection rounds is required; do not repeat inspections that provide no new information, and do not calculate or verify hashes.

Before completion, reopen `scene.blend`, verify the actual Blender version, Cycles settings for all final-video scenes, dimensions, one hundred percent scale, 30 frames/second, 750 frames, camera and animation evaluation, and confirm that the source code can execute to rebuild the scene. Fully decode `scene.mp4` and check its encoding, pixel format, absence of an audio track, constant frame rate, frame count, timestamps, and 25-second duration. Use actual rendering records to confirm that the final production contains no preview frames from other engines.

Record the devices actually used, rendering and encoding processes, random seeds, and resource sources; a saved GPU mode cannot substitute for evidence of actual device execution. Record actual access to the reference media and its observation-only purpose; do not falsely claim “reference not read.” Truthfully fill in unconfirmed items, failures, and limitations; do not mark complete if unfinished.
