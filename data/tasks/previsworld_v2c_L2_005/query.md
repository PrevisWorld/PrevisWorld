## Production Request and Input Boundaries

Please independently complete an **L2 basic geometric proxy white-model short film**, including scenes, segmented characters, props, animation, cameras, necessary checks and repairs, and the complete finished video, and deliver an editable Blender project that can be reopened and replayed.

Preserve each shot’s subject count, appearance correspondence, coarse proportions, spatial layers, grips and foot placement, action phases, cuts, and continuous object deformation as shown in the reference video. Characters and scenes must actually be reworked into basic geometric proxies; merely replacing detailed models with white materials is not sufficient.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the contact sheet `/workspace/reference/sheet_full.jpg`, as the basis for the scene content, timing, composition, action, and spatial relationships; the representation granularity and appearance are governed by this query’s L2 requirements. Colors, textures, materials, lighting and shading, or fine geometry already removed at this level must not be restored based on the reference video, including facial features, finger details, clothing folds, hair strands, decorations, and so on. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, or packaged into the project.

The actual working-directory mapping is provided by the execution context. Use only procedural geometry and general-purpose tools; do not read other cases, previous analysis records, other finished works, or supplementary visual references, and do not request additional scene descriptions from the designer. Models, textures, videos, or supplementary references must not be obtained through external asset searches, downloads, webpage screenshots, browser caches, proxy downloads, or external generation services; do not use preinstalled ready-made human models, PBR resource packs, or other ready-made appearance assets. Scripts, projects, animations, caches, previews, and inspection records generated independently during this case’s production may continue to be used; save necessary resources with the project and record their actual sources.

Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Remove text, trademarks, and small nonfunctional graphics from clothing, hats, headbands, and equipment; do not guess letters or brand names. Ignore sound; do not read or transcribe the audio track, do not infer off-screen events from sound, and do not produce dialogue, music, or sound effects. The final video has no audio track.

## L2 Representation and Final Rendering Conventions

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the white-model video**; all three-dimensional frames in the finished video and the delivered project use Cycles.

- Geometry uses only boxes, spheres or ellipsoids, cylinders, cones, thin slabs, and simple combinations. Preserve coarse length, width, and height, relative scale, necessary openings, segmentation, and moving parts; do not pursue instance-specific appearance or category-specific fine contours.
- Human bodies use featureless head volumes, torso blocks, pelvis blocks, segmented limbs, and hand and foot blocks. Preserve the shoulder, elbow, wrist, hip, knee, and ankle coordination, weight shifts, and foot placement required for the actions. Walking and running must not be replaced with rigid translation of the entire person.
- Remove eyes, eyebrows, nose and mouth details, teeth, tongue, facial hair, muscle sculpting, and micro-expressions. Express the original gaze-tracking direction through the existing head volume’s orientation; expression segments retain the original head direction, posture, small head adjustments, pauses, and shot duration, without adding substitute actions such as nodding, shaking the head, or raising a hand.
- For ordinary grips, use a hand block and handle to form a stable enclosing grip and contact; a simple grip recess may be used. Do not build a complete hand model with separated fingers. Only explicit finger actions retain the minimum movable finger segments.
- Use a coarse hat block and one thin brim slab for hats, and a simple band-shaped block for headbands. If hair affects the head’s coarse volume or occlusion, retain only one simplified placeholder block; do not restore layers of curls, hair strands, or secondary hair simulation.
- Clothing is represented only through the coarse volumes of the torso and pelvis and large silhouette differences such as short sleeves, sleeveless tops, and shorts; do not create neckline structures, clothing layers, opening or closure lines, cuffs, folds, woven textures, wristwatches, or decorative accessories.
- Materials use only simple matte finishes, stable auxiliary colors, and basic lighting. Character appearances may be distinguished using different auxiliary colors, but do not match the reference’s original clothing, prop, or environment colors. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.
- Do not reproduce realistic skin, hair, fluorescence, metallic highlights, reflection or refraction, strong backlighting, colored rim lighting, complex textures, halos, shallow depth of field, or motion blur. The original front-to-back layers, size relationships, and motion trajectories must still hold through actual three-dimensional positions, cameras, and animation.
- Removed details must not be restored because of a close-up, visual attractiveness, or being “more like the real object,” nor may large numbers of tiny primitives be accumulated to reconstruct fine sculpture.

## Finished Video Specifications, Tools, and Deliverables

### Exact Specifications and Timing Rules

- Final image: **1920 × 1080**.
- Output scale: **100%**.
- Constant frame rate: **30 frames/second**.
- Frame range: **frame 1 through frame 1649**.
- Total frame count: **N=1649**.
- Finished video duration: **54.9667 seconds**, namely 1649 frames played at 30 frames per second.
- Last-frame start time: **54.9333 seconds**.
- Time t corresponds to **frame round(t×30)+1**; clamp to the first through last frame when outside the range.
- Schedule actions and cuts by actual seconds; do not change the overall speed or stretch the timeline, and do not alter the duration solely by changing the encoding frame rate.

### Tools

The execution environment provides Blender MCP, with the service name `blender`. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify geometry, animation, materials, lights, and cameras, and `get_viewport_screenshot` to assist in viewing the viewport. Full tool names, prefixes, and parameters are governed by runtime definitions. Blender CLI and FFmpeg may also be used. Connect to and inspect only this case’s project.

### Deliverable Files

Deliver the following four-file set in `/workspace/exports/`:

- **`scene.mp4`**: The complete video actually rendered through Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track; do not deliver only still frames, previews, or code.
- **`scene.blend`**: Retain the final scene, character rigs or equivalent segmented control structures, all animation, cameras, materials, lights, and necessary resources and caches; it can be reopened and replayed and does not depend on temporary files that will soon be deleted.
- **`generated.py`**: Complete Blender Python source code that can execute independently and rebuild the delivered scene; animation must not depend solely on temporary callbacks within the current process.
- **`scene_manifest.json`**: Include the following five fields, with content consistent with the final project and video; do not enter unverified “pass” conclusions:
  - `SCENE_TITLE`: Title of the L2 proxy scene.
  - `SCENE_SUMMARY`: Summary of the scenes and actions actually implemented.
  - `SHOT_PLAN`: Shot time intervals and corresponding cameras, identifying continuous transitions and hard cuts.
  - `ENTITY_MANIFEST`: Correspondence between the entities in the reference video and actual object names in the project, describing coarse proxies and necessary parts; removed appearance fields are not required.
  - `KEY_EVENTS`: Key event times, along with grip, prop proximity, foot placement, support, deformation, and occlusion relationships; uncertain contact must not be stated as an established fact.

Place temporary frames, previews, and inspection materials in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in that directory, truthfully recording the actual software version, actual device and verifiable rendering evidence, execution and encoding methods, resource sources, random seeds, inspection history, and limitations. Record the reference observations actually performed for this case; do not fabricate a claim that “reference media was not read.” Do not compute or verify hashes.

## Checks, Repairs, and Final Verification

Choose the fastest effective method according to the inspection purpose; not all previews are required to use Cycles, and the full film need not be rerendered after every adjustment:

1. **Numerical and animation-evaluation checks**: Check dimensions, output scale, 30 frames/second, frame range, 1649 frames, time mapping, whether animation is effective, and the timing of each cut, continuous deformation, and final state.
2. **Structure and motion checks**: The viewport, Workbench, quick EEVEE, or appropriate representative frames may be used to check coarse proportions, composition, perspective, occlusion, prop connections, grips, foot placement, and motion continuity.
3. **Cycles white-model confirmation**: After consolidated repairs, use necessary Cycles representative frames from the final project to confirm the actual matte materials, auxiliary colors, basic lighting, and form readability. Viewport or other-engine previews cannot serve as evidence that the final Cycles video has been confirmed.
4. **Final output**: Before final saving and rendering, restore Cycles and all final specifications prescribed by this query; separate preview frames from final frames, and the final video must not mix in frames from other engines.

For each check, record its purpose, time, version, engine, resolution and quality settings, findings, and repairs. Inspection resolution must be sufficient to judge L2 structure, contact, and occlusion; do not restore fine appearance under the pretext of inspection.

Before completion, reopen `scene.blend` and check the Blender version, Cycles, final specifications, cameras, resources, and animation evaluation; verify that `generated.py` can independently rebuild the delivered scene. Fully decode `scene.mp4` to confirm 1920 × 1080, constant 30 frames/second, 1649 frames, a video length corresponding to 54.9667 seconds, H.264, yuv420p, and no audio track, and use actual rendering records to confirm that no preview frames from other engines were mixed in. Confirm that the manifest corresponds to actual objects, shots, and events. Truthfully record incomplete or unconfirmed items; do not substitute configuration values for evidence of actual use or rendering.
