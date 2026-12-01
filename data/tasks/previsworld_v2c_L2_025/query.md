## L2 Production Task and Input Boundaries

Please independently create an **L2 basic-geometric-proxy white-model video** of the scene in the reference video. Fully implement the subject counts, coarse proportions, part ownership, actions, occlusion, cameras, cuts, and action pacing shown in the reference video. Deliver an editable, replayable three-dimensional scene, complete animation, cameras, simple matte materials, basic lighting, necessary resources, and an actually rendered video.

L2 uses boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations, not a detailed low-poly model of the original instance. Represent people, objects, and components with coarse basic-geometry proxies that carry the operational, assembly, surrounding, and occlusion relationships. These proxies must actually be animated and make contact; rigid translation of the whole object, instantaneous model replacement, or arbitrary placement of bounding boxes must not substitute for the actions.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task (including a contact sheet); they may inspect `/workspace/reference/sheet_full.jpg`, or use `/workspace/resources/contact_sheet.py` to generate contact sheets for the required intervals. The reference video `/workspace/reference/reference.mp4` is the source of the scene content for observing and checking timing, composition, actions, and spatial relationships; the representational granularity and appearance are governed by the L2 requirements of this query. **Details removed at this level must not be restored based on the reference video, including colors, textures, materials, lighting and shading, or fine geometry, including facial features, fully detailed fingers, fingernails, fingerprints, clothing folds, armor prints, and decorations. Reference frames or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, and must not be packaged into the project.**

Use only procedural basic geometry and general-purpose tools. Do not read other cases, prior observation records, additional scene descriptions, or supplementary visual references, and do not ask the designer for additional visual information; do not search for, download, or obtain ready-made models, textures, videos, HDRI, environment maps, or material packs through external generation services, and do not use local PBR resources or human-body tools to restore instance details. Scripts, projects, necessary caches, renders, and inspection records generated independently during the production stage of this case may be used.

Use **Blender 4.5.3 LTS**. **The white-model video must be rendered and finally exported using the Cycles engine**, and all three-dimensional scenes in the finished video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Auxiliary colors distinguish the main subjects, parts, and background masses; they do not need to match the original video's colors. Do not create realistic plastic, skin, or metal, and do not use complex textures, specular reflections, refraction, depth of field, motion blur, detailed cloth simulation, or fluid simulation.

**Do not add detail because the view is close-up, because it looks good, because it is easier to identify, or because it is “more like the real object.”** After removing surface folds, clasps, prints, facial graphics, decorations, and hand surface details, the original actions, orientations, poses, occlusions, and duration of each segment must still be retained; do not invent replacement actions.

Ignore irrelevant overlays such as platform watermarks, accounts, added subtitles, time labels, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank bars or color blocks. Remove text, trademarks, and decorative patterns that have no event function. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not create dialogue, music, or sound effects. The final video must contain no audio track.

## Exact Specifications and Timing Rules

The formal output is **1920 × 1080**, at one hundred percent output scale, a constant **30 fps**, a duration of **23.2 seconds**, and a total of **696 frames**, with the project timeline running from **frame 1 through frame 696**.

Time t corresponds to **frame round(t×30)+1**, clamped to the valid frame range when out of bounds; the start time of the final frame is **23.167 seconds**. Maintain the action pacing according to the reference video; do not globally change speed or stretch the animation, and do not achieve the duration solely by changing the encoding frame rate.

## Production Checks and Deliverables

### Tools and Inspection Methods

The execution environment provides Blender MCP, with the service name **blender**. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify geometry, animation, materials, cameras, and lighting, and `get_viewport_screenshot` to assist with viewport inspection; full names, prefixes, and parameters are governed by their runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's project.

Choose the fastest effective method according to the purpose of the check:

- Use numerical checks and animation evaluation to inspect output specifications, shot frame ranges, persistent entity identities, binding states, assembly positions, and the establishment and release of contact.
- Use the viewport, Workbench, EEVEE, or other fast previews to inspect coarse proportions, composition, occlusion, finger-segment actions, flipping directions, real holes, and insertion paths.
- Inspect the major states, key contacts, both sides of cuts, and the final state; after finding problems, consolidate repairs rather than re-rendering the entire video after every adjustment.
- Use necessary representative Cycles frames from the final project to confirm the actual matte materials, auxiliary colors, basic lighting, and readability of coarse forms, then formally render the entire video with Cycles. Fast previews cannot demonstrate that the final Cycles appearance has been confirmed, and the viewport cannot substitute for the finished video.

Temporary engines and inspection copies must not contaminate the formal project. Before formal saving and rendering, restore Cycles and the specified formal dimensions, output scale, frame rate, and frame range. The formal video must not contain preview frames from other engines.

### Record Requirements

Place previews, temporary frames, logs, and inspection records together in `/workspace/work/`. Record each inspection round's purpose, viewed times, scene version, engine, resolution, key quality settings, findings, and repairs; record numerical checks separately from actual visual inspection. There is no fixed number of inspection rounds; do not repeat checks that provide no new information, and do not calculate or verify hashes.

Save:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Truthfully record the real Blender version, actual device and runtime evidence, rendering and encoding processes, procedural resource sources, inspection history, and unconfirmed items. Device configuration alone does not count as evidence of actual use; incomplete or unconfirmed work must not be recorded as complete.

### Deliverable Files

Deliver the following in `/workspace/exports/`:

- **`scene.mp4`**: the complete L2 white-model video actually rendered from the final three-dimensional project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- **`scene.blend`**: reopenable, retaining the final proxy scene, complete animation, cameras, basic lighting, actual render materials, and necessary resources or caches. Resources must use relative paths, be packed, or have clearly specified reconstructible sources; they must not depend on temporary files that will disappear, and must not include reference frames, contact sheets, or the reference video.
- **`generated.py`**: complete Blender Python source code that can be executed independently to reconstruct the delivered scene, including the generation processes for proxy geometry, animation, assembly relationships, cameras, materials, lighting, and necessary resources.
- **`scene_manifest.json`**: valid JSON containing five main fields:
  - `SCENE_TITLE`: title of the L2 proxy scene.
  - `SCENE_SUMMARY`: summary of the actual scene and the action process.
  - `SHOT_PLAN`: time intervals, frame ranges, and actual project cameras for the shots.
  - `ENTITY_MANIFEST`: mapping between the persistent entities in the scene and the project's actual object names, describing the coarse proxies and event-essential components, and do not fill in removed appearance fields.
  - `KEY_EVENTS`: key event times, part pickups, grasps, releases, insertions, pressing fits, and contact and support relationships.

The Manifest, source code, resources, final project, and finished video must be mutually consistent; do not enter unverified “pass” conclusions.

Before completion, reopen `scene.blend` and verify actual animation evaluation at multiple times, that all scenes in the finished video use Cycles, and that the dimensions and timeline are correct. Fully decode `scene.mp4` and check H.264, yuv420p, no audio track, and **1920 × 1080, 30 fps, 696 frames, 23.2 seconds**; confirm against actual rendering records that all formal frames come from Cycles, with no preview frames mixed in.

Final acceptance is based on subjects and ownership, coarse proportions, space and real openings, grasps and support, continuous assembly, occlusion, motion pacing, the shots, and the final state, not on detailed instance appearance, polygon count, or word count.
