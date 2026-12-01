## Production Task and Input Boundaries

Please independently create an **L2 basic geometric proxy white-model 3D animation** replicating the scene in the reference video. Complete an editable, replayable scene, articulated character animation, camera, necessary checks and repairs, and the full finished video; do not substitute still frames, planar characters, or rigid whole-body translation.

Use featureless head volumes, torso and pelvis blocks, segmented limbs, and hand and foot blocks for the characters; use boxes, ellipsoids, cylinders, cones, thin slabs, and simple combinations for the environment. Preserve coarse proportions, persistent identities, object ownership, spatial layout, ground height differences, contact and support, action order, occlusion, and camera movement. Do not create faces, fingers, hair strands, clothing folds, surface patterns, object details, building textures, or fine plant leaves; these details must not be restored because of close-ups, visual appeal, or being “more like real objects.”

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the contact sheet `/workspace/reference/sheet_full.jpg`; the reference video is the basis for scene content, timing, composition, actions, and spatial relationships. Representation granularity and appearance must follow the L2 requirements of this query, and colors, textures, materials, lighting and shading, or fine geometry removed at this level must not be restored based on the reference video, including facial features, fingers, clothing folds, hair strands, and decoration. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, compositing inputs, or packaged into the project.

Build this case using only procedural geometry and general-purpose tools. Do not read other cases, prior observation records, or additional scene descriptions; do not obtain ready-made models, textures, or videos from external asset searches, downloads, or generation services, and do not use prefabricated human figures, PBR resources, or other ready-made assets to restore instance-specific appearance. Scripts, projects, and inspection records created during the production of this case may be used; when taking over production, continue using the same query and this case’s existing work, without requesting supplementary visual information from the designer.

Remove ordinary text, trademarks, and decorative patterns within the scene; retain only the necessary carriers for building signs. Ignore platform watermarks, accounts, added subtitles, scrolling comments, stickers, prompts, and contact-sheet time labels; do not create these overlays, and do not cover them with blank strips or color blocks. Ignore sound, do not read or analyze the audio track, do not transcribe dialogue, and do not infer identities or off-screen events from sound. Do not create lip movements or microexpressions for the characters; retain the original head orientations, postures, actions, and durations during the relevant periods, without adding other actions to replace expressions. The final video must have no audio track.

## Production and Rendering Conventions

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the white-model video**; all 3D scenes in the finished video and the delivered project must use Cycles.

Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish characters, equipment, and the site. Auxiliary colors are not required to match the actual colors in the reference, and must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Character identity is maintained primarily through entity identifiers, coarse volumes, positions, and stable auxiliary colors, not through facial features or clothing patterns.

Realistic metal, mirror reflections, glass refraction, complex textures, photorealistic daylight, exposure styling, depth of field, motion blur, volumetric effects, or detailed simulation are not required. Basic light and shade and contact shadows are sufficient to make limbs, equipment, ground height differences, and occlusion relationships clear. All final output frames must be actually rendered from the 3D scene; do not use reference images in place of scene content.

## Exact Specifications, Tools, and Deliverables

### Finished Video Specifications and Timing Rules

- Width **1920**, height **1080**, output scale **100%**.
- Constant **30 fps**.
- Total frame count **491 frames**, with the project range from frame **1 to frame 491**.
- Video track duration **491/30 seconds, approximately 16.3667 seconds**.
- The start time of frame 491 is approximately **16.3333 seconds**.
- Time t corresponds to frame **round(t×30)+1**, clamped to the project frame range.
- Preserve the action durations shown in the reference video; do not change the overall speed, stretch the timing, or merely relabel the encoding frame rate.

### Tools

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; the complete names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on the project for this case.

### Deliverable Files

Deliver the following four-file set in `/workspace/exports/`:

- **`scene.mp4`**: the complete video actually rendered through Cycles from the delivered 3D project, with H.264 encoding, yuv420p pixel format, and no audio track, conforming to the dimensions, frame rate, frame count, and duration above.
- **`scene.blend`**: reopenable, retaining the final proxy characters, environment, materials, basic lighting, camera, and all animation. Necessary resources and caches must be packed and saved, use reliable relative paths, or have sources that can explicitly be reconstructed from source code, without depending on temporary files that may disappear.
- **`generated.py`**: complete Blender Python source code that can be executed independently to rebuild the delivered scene. Character joint animation and necessary caches should be bakeable or explicitly reconstructible from source code, without depending on temporary callbacks that exist only in the current process.
- **`scene_manifest.json`**: valid JSON containing five main fields:
  - `SCENE_TITLE`: the L2 proxy scene title.
  - `SCENE_SUMMARY`: a summary of the scene, actions, and proxy representations actually implemented.
  - `SHOT_PLAN`: shot time intervals and camera.
  - `ENTITY_MANIFEST`: map the entities in the reference video and necessary proxy components to object names that actually exist in the project; deleted appearance fields are not required.
  - `KEY_EVENTS`: key event times, along with holding, suspension, foot placement, support, and occlusion relationships.
  
Do not enter unverified passing conclusions.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`, and save:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

## Checks, Repairs, and Completion Conditions

Choose the fastest effective method according to the purpose of the check:

- Use numerical checks and animation evaluation to check dimensions, frame rate, frame range, keyframes, constraints, and whether animation is actually taking effect.
- Use the viewport, Workbench, or other suitable previews to check coarse volumes, gait, footfalls, ground height differences, hand-object contact, object suspension, occlusion, and composition.
- EEVEE may be used to quickly check auxiliary-color layout and basic lighting trends, but cannot serve as evidence that the final Cycles white-model appearance has been confirmed.
- Use necessary representative Cycles frames from the final project to confirm matte materials, actual Base Color, basic light and shade, and shape readability, then perform final rendering with Cycles.

Checks should cover the main states of each action phase, camera movement, and the final state. The proxy granularity required throughout the document must be maintained even in close-ups, with no facial features, fingers, clothing folds, surface patterns, decorative text, or finely detailed plants.

Consolidate repairs to discovered issues, without rerendering the entire video for every small adjustment. Save previews and final frames separately; preview frames must not be mixed into the final video, and the viewport cannot substitute for the finished video. For each check, record its purpose, time, scene version, engine, resolution, main quality settings, findings, and repairs; explain numerical checks and visual checks separately. Record the number of checks according to what actually occurs, without setting a fixed number of rounds, repeating checks that yield no new information, or calculating or verifying hashes.

Before final saving and rendering, restore Cycles and all final specifications in this query. Record the actual Blender version, engine, device, execution and encoding methods, random seed, resource sources, and use of reference-video observation; do not guess unknown items or treat a saved GPU configuration as proof that a GPU actually participated in rendering.

Before completion, reopen the final project and check animation, camera, and resources; verify that `generated.py` can independently rebuild it; fully decode `scene.mp4` and verify dimensions, output scale, frame rate, total frame count, duration, H.264, yuv420p, absence of an audio track, and continuous timestamps, and use actual rendering records to confirm that the final video contains no preview frames from other engines. Record unfinished, failed, and unconfirmed items truthfully, and do not write complete prematurely.
