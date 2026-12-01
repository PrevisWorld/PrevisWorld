## Production Request and Input Boundaries

Please independently complete a three-dimensional video based on the scene in the reference video, targeting **L2: basic geometric proxy white models**. Complete the proxy scene, segmented characters, props, animation, cameras, basic materials and lighting, necessary checks and repairs, and the complete finished video, and deliver a project that can be reopened, replayed, and independently rebuilt.

Use boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations for all subjects, retaining only the structures needed for rough proportions, relative positions, visible counts, persistent identity, passage, gripping, contact, support, occlusion, and actions. Do not create category-specific detailed contours, and do not restore facial features, finger details, hair strands, clothing folds, decoration, printing, surface textures, or realistic materials because of close-ups, visual appeal, or making something “look more like the real object.”

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` (including a contact sheet) with the task as the basis for the scene content, timing, composition, actions, and spatial relationships; `/workspace/reference/sheet_full.jpg` may be used to check the entire video, and `/workspace/resources/contact_sheet.py` may be used to generate contact sheets when specific time intervals need checking. **The granularity of representation and appearance must follow this query’s L2 requirements. Colors, textures, materials, lighting and shading, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, or packaged into the project.**

Use only procedural geometry and general-purpose tools. Do not read other cases, previous analysis records, or supplementary visual references; do not obtain ready-made models, textures, material packages, images, or videos from external asset searches, downloads, or generation services; do not use ready-made human models or PBR resources to restore details. Scripts, projects, proxy previews, and inspection records created during production of this case may be used to continue production, with necessary resources saved alongside the project and their sources recorded truthfully.

Remove all ordinary text, trademarks, packaging printing, and decorative patterns. Ignore added brand corner logos, advertising slogans, explanatory text, legal fine print, platform watermarks, accounts, subtitles, stickers, and other overlays; do not create these overlay layers or replace them with blank strips, color blocks, or occluders. Present the three-dimensional proxy scene normally in their original locations. Ignore sound, do not infer additional visual facts from the audio track, and do not create dialogue, music, or sound effects. The final video must have no audio track.

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the white-model video**; all three-dimensional scenes in the finished video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting; auxiliary colors distinguish identities and forms, do not reproduce the original video’s color scheme, and must be written into the material Base Color actually used for Cycles rendering, rather than only setting viewport display colors. Reflections, refraction, realistic transparency, skin layering, complex textures, volumetric effects, depth of field, motion blur, or detailed rainwater and cloth simulation are not required.

## Finished Video Specifications and Deliverables

The finished video must have a width of **1920**, a height of **1080**, an output scale of **100%**, and a constant **30 fps**. The project uses frames **1 through 901**, totaling **901 frames**. The finished video’s duration is **901/30 seconds, approximately 30.0333 seconds**, and the last frame starts at **30.000 seconds**.

Time t corresponds to frame **round(t×30)+1**, clamped to frames 1 through 901 if outside the range. Preserve the actual seconds, action speeds, and shot rhythm shown in the reference video; do not change the overall speed, stretch the timing, or make up the duration by changing only the encoding frame rate. An interval endpoint of 30.033 seconds must not be used to recalculate or change the total frame count.

Deliver in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the final proxy scene, animation, cameras, actual rendering materials, basic lighting, and necessary resources, without depending on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can be executed independently to rebuild the delivered scene.
- `scene_manifest.json`: valid JSON containing five main fields:
  - `SCENE_TITLE`: the L2 proxy scene title.
  - `SCENE_SUMMARY`: a summary of the final proxy scene and main actions.
  - `SHOT_PLAN`: actual shot time intervals, cameras, hard cuts, and viewpoint transitions through occlusion.
  - `ENTITY_MANIFEST`: mappings between persistent entities, rough proxies and necessary components, and actual object names in the project; partial views in shots do not count as additional people, and deleted appearance fields are not required.
  - `KEY_EVENTS`: key event times, along with gripping, foot placement, occlusion, contact, and support relationships.

The Manifest must match the final project and video; do not enter unverified “pass” conclusions. Place all temporary frames, previews, logs, and inspection records in `/workspace/work/`.

## Production Tools, Checks, and Records

The execution environment provides Blender MCP under the service name **blender**: `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify scenes, animation, materials, and cameras, and `get_viewport_screenshot` to assist with viewport viewing; full names, prefixes, and parameters are governed by their runtime definitions. Blender CLI and FFmpeg may also be used, operating only on this case’s project.

Choose the fastest effective method according to the purpose of the check:

- Use numerical checks and animation evaluation to verify specifications, time mapping, cameras, persistent identity, foot placement, gripping, support, and occlusion boundaries.
- Use the viewport, Workbench, EEVEE, or other fast previews to check rough geometry, segmented poses, composition, frame entries and exits, layering, and motion.
- After focused repairs of the main issues, use necessary **representative Cycles frames** to confirm the actual matte materials, auxiliary colors, basic lighting, and readability of L2 forms, then formally render the entire video using Cycles.

Not all previews are required to use Cycles, and do not rerender the entire video after every adjustment. Fast previews and the viewport cannot replace the final video or prove that the formal Cycles presentation has passed. Checks must not target detailed surface textures, realistic materials, reflections, refraction, printing, or depth of field.

Save preview and formal frames separately. Record each check’s purpose, time, scene version, engine, resolution and quality settings, findings, and repairs; record numerical checks separately from actual visual inspection. Do not impose a fixed number of inspection rounds, repeat checks that add no new information, or compute or verify hashes.

Temporary engine switches must not contaminate delivery settings. Before formal saving and rendering, restore Cycles and all formal specifications in this query; the formal video must not include preview frames from other engines.

Save in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Truthfully record the Blender version, final Cycles engine, dimensions, output scale, frame rate, frame range, 901 frames, duration, encoding, actual device and execution evidence, procedural resource sources, and permitted observations of reference media. Do not treat device configuration declarations as evidence of actual rendering; truthfully record unknown or unconfirmed items, and do not write complete for unfinished work.

Reopen the formal project and verify actual animation evaluation, cameras, resources, version, and Cycles settings; confirm that the source code can independently rebuild it. Fully decode `scene.mp4`, verify H.264, yuv420p, no audio track, 1920×1080, constant 30 fps, 901 frames, and timestamps, and use actual rendering records to confirm that the entire finished video comes from formal Cycles rendering.

Final acceptance is based on whether the L2 rough proxies preserve subjects, identity, counts, space, actions, cameras, timing, contact, occlusion, and the final state, not on instance appearance, detailed geometry, polygon counts, or a fixed text compression ratio.
