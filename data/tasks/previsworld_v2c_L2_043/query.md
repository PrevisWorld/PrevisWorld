## Production Request and Input Boundaries

Please independently complete the scene in the reference video, and deliver an editable, replayable three-dimensional scene and complete animation. The target level is **L2 basic geometric proxy white model**: use boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations to represent the main objects and environment in the scene; preserve the number of main subjects, rough proportions, spatial layout, actual openings, supports, occlusion, and the timing and camera relationships of the camera movement, without reproducing the detailed contours or appearance of specific instances.

Main entities must be separate, stable entities and occupy the same continuous three-dimensional site; objects must not be moved for different compositions, a scaled-down scene must not be substituted, and planar imagery must not replace actual three-dimensional camera movement. Do not restore brick joints, dense window grids, rust, roof wear, fine railings, detailed machinery, decoration, or other details removed at this level for the sake of close-ups, attractiveness, or making things “look more like the real objects.”

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task as the basis for the scene content, including the contact sheet `/workspace/reference/sheet_full.jpg`; when local verification is needed, `/workspace/resources/contact_sheet.py` may be used to generate a contact sheet for the corresponding interval. **The representational granularity and appearance must follow the L2 requirements in this query, and colors, textures, materials, lighting and shadows, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, nor packaged into the project. All output frames must be actually rendered from the three-dimensional proxy scene.**

Use only procedural geometry, simple materials, basic lighting, and general-purpose tools. Do not obtain ready-made models, textures, images, videos, or supplementary visual references from external assets, websites, or generation services; do not download HDRI, environment maps, or material packs, and do not circumvent these restrictions through webpage screenshots, browser caches, or similar means. Do not read other cases, previous observation records, or additional scene descriptions, and do not request supplementary visual information from the designer. Scripts, projects, caches, previews, and inspection records created during the production phase of this case may be used; general-purpose tools and documentation in `/workspace/resources/` may be used for production and verification, but other cases or visual assets there must not be used to supplement scene facts. The actual working-directory mapping is provided by the execution context.

Remove ordinary text, trademarks, canopy fabric patterns, and purely decorative markings; do not guess unreadable characters or invent substitute symbols. Ignore irrelevant overlays such as platform watermarks, accounts, added subtitles, scrolling comments, and stickers; do not model or composite them, and do not cover them with blank strips or color blocks. Ignore sound, do not read or transcribe the audio track, and do not use sound to add people or off-screen events; the final video must have no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**; all three-dimensional scenes in the final film and the delivered project must use Cycles.

Materials must use only simple matte white-model materials and a small number of stable auxiliary colors to distinguish the identities of main entities, ground, and surrounding objects. Auxiliary colors are not tasked with reproducing the original video's palette and must be written into the material Base Color actually used for Cycles rendering, rather than only setting viewport display colors. Use basic lighting to ensure forms, openings, and spatial layers are readable; realistic metal, glass reflection and refraction, weathering, complex textures, volumetrics, atmospheric whitening, sun glare, depth of field, or motion blur are not required.

The execution environment provides Blender MCP, with the service name `blender`. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene and animation, and `get_viewport_screenshot` to assist viewing; complete tool names and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene and workspace.

## Final Video Specifications and Deliverables

- The final video dimensions are **1920×1080**, with an output scale of **100%**, in landscape format.
- Constant **30 frames/second**, a video-track duration of **25 seconds**, and a total of **750** frames; the project uses frames **1 through 750**.
- Time t corresponds to frame `round(t×30)+1`; when outside the project boundaries, use the first or last frame.
- The start time of frame 750 is **24.967 seconds**, and its display continues until 25 seconds.
- The entire video is **one continuous shot, with no cuts**. Timeline segmentation is only for organizing movement and must not be recorded as multiple shots.
- Do not relabel the frame rate to change the speed of the entire video, stretch time, or use repeated still frames to fill the duration.

Deliver in `/workspace/exports/`:

1. **`scene.mp4`**: the complete L2 white-model video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
2. **`scene.blend`**: reopenable, retaining the final proxy models, animation, camera, simple materials, basic lighting, and necessary resources and caches, without depending on temporary files that will later disappear.
3. **`generated.py`**: complete Blender Python source code that can be independently executed to rebuild the delivered scene, including animation, materials, lighting, and resource organization.
4. **`scene_manifest.json`**: valid JSON containing the following five main fields and consistent with the final project and video:
   - `SCENE_TITLE`: title of the L2 proxy scene.
   - `SCENE_SUMMARY`: summary of the proxy site, camera movement, and final state actually implemented.
   - `SHOT_PLAN`: the time range and camera movement of the single continuous shot, without recording action segments as cuts.
   - `ENTITY_MANIFEST`: map the stable entities in the reference video to actual object names in the project, describing rough proxies, necessary components, and ownership, without requiring appearance fields that have been removed.
   - `KEY_EVENTS`: key times, passages, occlusion, supports, and relationships between the camera and obstacles.

Do not enter unverified conclusions that “inspection passed.”

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`, with preview frames kept separate from final frames. Save the following in that directory:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Record actual inspection purposes, inspection times, scene versions, engine, resolution and quality settings, findings, and repairs; record numerical checks and visual checks separately, do not prescribe a fixed number of rounds, and do not compute or verify hashes. Record the actual Blender version, device, and confirmable rendering evidence; do not treat saved GPU settings as proof that a GPU participated in rendering. The scope of reference-media use must be recorded truthfully; do not claim “reference media were not read” in place of a compliance explanation. Record unfinished or unconfirmed items truthfully.

## Inspection, Repairs, and Final Verification

First verify the independent identities of the main entities, continuous spatial relationships, height differences, and camera path. Focus on whether camera passages truly go through gaps and whether the camera mistakenly penetrates solid structures or obstacles. All grounded objects and structures should have actual support and must not float.

Choose the fastest method sufficient to answer the question according to the inspection purpose:

- **Numerical checks and animation evaluation**: check final specifications, frame range, time mapping, camera position and attitude, continuity, speed changes, and obstacle clearance.
- **Viewport, Workbench, or quick EEVEE previews**: check the layout of the main entities and structures, openings and occlusion, object counts and placement, boundaries, and camera attitude changes.
- **Necessary representative Cycles frames from the final project**: confirm actual matte materials, auxiliary colors, basic lighting, and readability of forms across the key intervals of the reference video.

Not all previews are required to use Cycles, and rerendering the entire video after every adjustment is not required. After consolidated repairs, recheck affected key times; quick previews and viewport views cannot replace final Cycles sample frames or the final video, and preview frames must not be mixed into the final film. Removed textures, detailed structures, and photographic effects are not acceptance criteria and must not be restored on the grounds of “recognizing industrial facilities.”

Check all time intervals and key times segment by segment, confirming:

- The entire video contains only one continuous shot, and action segments have not become cuts.
- Main entities remain independent across views, and no new instances are added when objects reappear.
- Scene objects maintain fixed positions and ground contact where applicable, do not slide with the camera, and have not been moved or replaced for composition.
- Camera movement and attitude changes are expressed through three-dimensional camera motion and attitude, without substitution by two-dimensional rotation, zooming, or subject scaling.
- The final state matches the ending state of the reference video, without adding an extra ending segment.
- Entities in the scene use only L2 rough proxies, without restoring dense window grids, fine spokes, brick textures, roof weathering, detailed railings, decoration, or realistic materials.

Before final saving and rendering, restore **Cycles, 1920×1080, 100% output scale, 30 frames/second, and frames 1–750**, and confirm that animation evaluates correctly at multiple actual times. All animation and necessary caches should be replayable after reopening the project, or explicitly rebuildable by `generated.py`.

Before completion, reopen `scene.blend` and verify the Blender version, final engine, dimensions, frame rate, animation, and resources; fully decode `scene.mp4` and check **750 frames, 25 seconds, H.264, yuv420p, and no audio track**. Use actual rendering records to confirm that the entire final video comes from Cycles, with no preview frames from other engines mixed in.

The final four deliverables, manifest, and `/workspace/work/` records must correspond to the same actual version. Technical verification cannot replace inspection of spatial, event, and camera relationships; unfinished or unconfirmed items must not be recorded as completed.
