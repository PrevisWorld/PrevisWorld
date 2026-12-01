## Production Request and Shared Conventions

Please independently produce the **L2 basic-geometry proxy white-model 3D animation** for this case, complete the scene, character proxies, animation, cameras, simple matte materials, basic lighting, necessary checks and repairs, and the complete finished video, and save an editable, replayable, independently rebuildable project.

The goal is to preserve the persistent identities, coarse proportions, spatial positions, prop ownership, action phases, contact and support of the characters, and the composition and timing relationships of the shots in the reference video. Use boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations for characters, environments, and props; do not reproduce detailed object contours, human faces, packaging designs, clothing, or the photographic appearance of an advertisement. Do not restore facial features, mouths and eyes, teeth, hair strands, clothing folds, decorations, printed text, detailed textures, or high-precision hand models because of close-ups, visual appeal, or being “more like the real thing.”

The executor will receive the reference video `/workspace/reference/reference.mp4` (including a contact sheet) with the task as the basis for the scene content, may use `/workspace/reference/sheet_full.jpg` for navigation, and may use `/workspace/resources/contact_sheet.py` to generate a contact sheet for a particular time interval if necessary. **The granularity of representation and appearance must follow the L2 requirements of this query, and colors, textures, materials, lighting and shading, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or contact sheets must not be used as textures, backgrounds, projections, compositing inputs, or packaged into the project.**

The actual working-directory mapping is provided by the execution context. Use only procedural basic geometry, simple materials, and general-purpose tools; do not read other cases, historical models, finished work for the same task, or supplementary visual references, and do not obtain models, textures, images, or videos from external asset searches, downloads, or generation services. Do not use local PBR material packs or human-generation tools to restore removed appearance and structures. Scripts, projects, caches, previews, and check records written by the executor during production of this case may be used.

Ignore platform watermarks, account names, subsequently added subtitles, scrolling comments, stickers, and irrelevant overlay logos in the corners of the image; do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not generate dialogue, music, or sound effects; the final video must have no audio track. Original lip movements, blinking, gaze, and micro-expressions are not produced in L2; during the corresponding intervals, still retain the existing poses, head-body orientations, actions, shots, and hold durations, and do not invent replacement actions.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**, and all 3D scenes in the final video and the delivered project must use Cycles. Materials must use only simple matte surfaces and stable auxiliary colors to distinguish entities and forms; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not only set as viewport display colors. There is no need to reproduce the original video's color scheme, baked gradients, food particles, packaging highlights, glass refraction, specular reflections, fabric, leather, metal, volumetric lighting, depth of field, or motion blur. Lighting should aim for readability of basic forms and contact shadows, not reproduce the advertisement's lighting item by item.

## Exact Specifications and Timing Rules

- Resolution: **1920×1080**.
- Output scale: **100%**.
- Constant frame rate: **24 frames/second**.
- Finished video duration: **21 seconds**.
- Total frame count: **504 frames**.
- Project range: **frame 1 through frame 504**.
- Time t corresponds to frame **round(t×24)+1**, clamped to the first and last frames of the project if out of range.
- Start time of the last frame: **20.958 seconds**.
- Arrange actions according to the timing in the reference video; do not change the speed of the entire sequence, stretch the image, or change the rhythm by relabeling the encoded frame rate.
- The final video must be H.264 encoded, use the yuv420p pixel format, and have no audio track.

Use landscape composition and normal perspective, not an extreme wide angle. Maintain depth layers, relative frame occupancy, frame cropping, occlusion by equipment at the edges, and continuous camera movement. Do not substitute incorrect character scaling or translation for camera movement.

## Checks, Repairs, and Final Rendering

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist viewing; full names, prefixes, and parameters follow the runtime tool definitions. Blender CLI and FFmpeg may also be used. Connect only to this case's scene.

Choose the fastest sufficient method according to the purpose of the check:

- Numerical and animation evaluation: verify specifications, character count and identities, object bindings, whether actions take effect, camera switches, prop instance count, and establishment and release of contact.
- Viewport, Workbench, or quick EEVEE: verify coarse silhouettes, composition, depth layers, occlusion, poses, actions, prop trajectories, and support.
- Necessary representative Cycles frames from the final project: confirm actual material auxiliary colors, matte appearance, basic light and shade, form readability, and contact shadows. Packaging printing, faces, eyeglass light transmission, fabric, or depth of field must not be acceptance criteria.

Checks cover main states, key events, both sides of every cut, and the final state at frame 504. Perform final rendering after consolidated repairs; not all previews are required to use Cycles, and the entire video need not be re-rendered after every modification. The viewport cannot replace the finished video, and quick previews cannot prove that the final Cycles appearance has been confirmed.

Before final saving and rendering, restore Cycles, Blender 4.5.3 LTS, and this query's final dimensions, output scale, frame rate, and frame range. The final video must not contain preview frames from Workbench, EEVEE, or other engines.

Place previews, temporary frames, and check records in `/workspace/work/`, and save:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

For each check, truthfully record the purpose, time, scene version, engine, resolution, quality settings, findings, and repairs; record numerical checks and actual image viewing separately. There is no fixed number of review rounds; do not repeat checks that provide no new information, and do not compute or verify hashes. Record the actual Blender version, device, evidence of rendering runs, encoding method, random seed, sources of self-created resources, and actual use of the reference media.

Before completion, reopen the project, confirm that the final scene uses Cycles and has correct dimensions and timeline, and verify that the source code can rebuild it independently; fully decode `scene.mp4` and verify dimensions, frame rate, 504 frames, 21 seconds duration, H.264, yuv420p, and no audio track. Confirm, together with actual render records, that the entire video contains no preview frames from other engines. Truthfully state unknown or unfinished items; do not falsely report completion.

## Deliverable Files

Deliver the following final files in `/workspace/exports/`:

- **`scene.mp4`**: the complete L2 white-model video actually rendered through Cycles from the final 3D project, 1920×1080, constant 24 frames/second, 504 frames, 21 seconds, H.264, yuv420p, no audio track.
- **`scene.blend`**: reopenable, retaining the final basic-geometry proxies, animation, cameras, simple matte materials, basic lighting, and necessary self-created resources and caches, without depending on temporary files that will soon disappear.
- **`generated.py`**: complete Blender Python source code that can execute independently and rebuild the delivered scene.
- **`scene_manifest.json`**: valid JSON containing the following five main fields, with content consistent with the final implementation:
  - `SCENE_TITLE`: case title and L2 scene title.
  - `SCENE_SUMMARY`: summary of the final proxy scene and main actions.
  - `SHOT_PLAN`: time intervals, cameras, composition, and movement of the actual shots.
  - `ENTITY_MANIFEST`: correspondence of characters and scene props to actual object names in the project; describe the coarse proxies and event-essential components used, and do not enter removed facial, texture, or printing requirements.
  - `KEY_EVENTS`: key event times, and relationships for main actions, prop interactions, and contact and support.

The Manifest and check records must not include unverified “pass” conclusions. The delivered project and source code must not contain the reference video, reference frames, or contact sheets.
