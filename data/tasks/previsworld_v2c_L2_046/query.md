## Production Request and Execution Boundaries

Please use **Blender 4.5.3 LTS** to independently complete this case’s editable **L2 basic geometric proxy white-model scene**, character and equipment proxies, animation, camera, simple matte materials, basic lighting, necessary checks and repairs, and complete video.

The persistent identities of the character and objects, the scene’s connectivity, action order, contact and support, composition, camera movement, all time intervals, and final state in the reference video must be maintained.

The character, equipment, and background all use boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations. **Must not add back facial features, glasses, facial hair, hair strands, detailed hairstyles, fingers and toes, collars, clothing folds, clothing markings, decorations, material textures, or category-specific detailed contours because of close-ups, recognition needs, appearance, or being “more like the real object.”** Do not reconstruct detailed models by piling up large numbers of tiny primitives.

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` and contact sheet `/workspace/reference/sheet_full.jpg` with the task; `/workspace/resources/contact_sheet.py` may be used to help generate contact sheets for specified time intervals. The reference media are the basis for the scene content, timing, composition, actions, and spatial relationships; the representation granularity and appearance are governed by this document’s L2 requirements. Must not use the reference video to add back colors, textures, materials, lighting and shading, or detailed geometry that have been removed at this level.

All final 3D imagery must be actually rendered from this case’s scene. Must not use reference frames or contact sheets as textures, backgrounds, projections, or compositing inputs, or package them into the project. Any image deformation in the reference video may process only this case’s actual rendered results; reference imagery must not be used.

Use only procedural geometry and general-purpose production tools. Must not read other cases, old observation records, historical models, or additional visual references, and must not ask the designer for supplementary visual information; must not obtain models, textures, materials, HDRI, environment images, or videos from the internet, external asset libraries, or generation services. Must not use prefabricated detailed human bodies or local PBR resources to restore the original's exact colours, textures and realistic materials. Resource documentation may only be used to confirm the availability of general-purpose tools, not as supplementary scene specifications. Scripts, projects, caches, renders, and inspection records created during this case’s production are permitted; necessary self-created resources must be saved with the project, and their sources must be recorded.

Remove clothing text, patterns, emblems, wall patterns, and illegible small text within the scene; retain the coarse solid forms of their carriers that serve layout and occlusion functions. Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound, do not supplement visual facts based on the audio track, and do not produce dialogue, music, or sound effects; the final video has no audio track.

## Final Video Specifications and Timing Rules

- Output width **1920**, height **1080**, output scale **100%**.
- Constant **30 frames/second**, video-track duration **25 seconds**.
- Total frame count **750**, with the project range set to frames **1 through 750**.
- Time t corresponds to frame `round(t×30)+1`, clamped to frames 1 through 750 if outside the range.
- The last frame starts at **24.9667 seconds, approximately 24.967 seconds**.
- Maintain all action timings in seconds and the camera movement rhythm in the reference video; do not globally change speed or stretch the sequence, and do not change the duration solely by modifying the encoding frame rate.
- **Rendering and final export of the white-model video must use the Cycles engine.** All 3D frames in the final video and the delivered project use Cycles.
- The final output is `scene.mp4`, encoded as H.264, yuv420p, with no audio track.

## Tools, Deliverables, and Checks

The execution environment provides Blender MCP, with the service name **blender**. **get_scene_info** may be used to query the scene, **execute_blender_code** to create or modify the scene, animation, materials, and camera, and **get_viewport_screenshot** to obtain supplementary viewport screenshots; full names, prefixes, and parameters are governed by their runtime definitions. Blender CLI and FFmpeg may also be used. Connect to and operate only this case’s scene.

Deliver in `/workspace/exports/`:

- **`generated.py`**: Complete Blender Python source code that can be independently executed to rebuild the delivered scene.
- **`scene.blend`**: Reopenable, retaining the final character and equipment proxies, hall, animation, camera, matte materials, basic lighting, necessary self-created resources, and caches, without depending on temporary files that disappear.
- **`scene.mp4`**: The complete video actually rendered through Cycles from the delivered project; delivering only still frames, code, or explanations is not acceptable.
- **`scene_manifest.json`**: Valid JSON containing five main fields:
  - **SCENE_TITLE**: The title of this case’s L2 proxy scene.
  - **SCENE_SUMMARY**: A summary of the final scene and actions.
  - **SHOT_PLAN**: The actual shot time intervals and camera relationships.
  - **ENTITY_MANIFEST**: The mapping between each entity and actual object names in the project, using descriptions of coarse proxies and necessary parts, without requiring appearance fields that have been removed.
  - **KEY_EVENTS**: Key event times, along with gripping, contact, release, support, and necessary occlusion relationships.

Manifest content must agree with the final project and video; do not enter unverified passing conclusions.

Place all temporary frames, previews, and inspection records in `/workspace/work/`. Select the fastest effective method according to the inspection purpose:

- Numerical and animation evaluation: Check specifications, whether actions take effect, feet lifting off and landing on the ground, center of mass, hand-object contact, and equipment continuity.
- Viewport, Workbench, or quick EEVEE: Check coarse silhouettes, composition, occlusion, poses, foot placement, spatial connectivity, and camera movement.
- Necessary representative Cycles frames: Confirm simple matte materials, auxiliary colors, basic lighting, and form readability under the final engine.

Not all previews are required to use Cycles. After consolidated repairs, recheck the affected states; the entire video need not be rerendered after every adjustment. The viewport cannot replace the final video, and quick previews cannot prove that the final Cycles appearance has been confirmed.

Save previews and final frames separately. For each inspection, truthfully record its purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs; record purely numerical checks and actual visual inspections separately. Switching preview engines or temporary settings must not contaminate the final delivery, and the final video must not include preview frames from other engines. Record inspection counts according to what actually occurred, without a fixed number of rounds; do not repeat checks that provide no new information, and do not calculate or verify hashes.

Save in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Record the actual Blender version, actual device configuration, rendering and encoding processes, inspection history, sources of self-created resources, and actual observational use of the designated reference media and its limitations. Animation should evaluate correctly after reopening the project; necessary caches must be saved or rebuildable from the source code, without depending on temporary state in the current session.

Before final saving and rendering, restore Cycles and all final specifications, and confirm the white-model appearance with necessary Cycles sample renders. Before completion, reopen the final project and check the version, Cycles, dimensions, output scale, 30-frame-per-second timing, 750 frames, camera, and animation; verify that the source code is executable and can rebuild the scene. Fully decode the video and confirm dimensions, frame rate, frame count, 25-second duration, relative timestamps, codec, pixel format, and absence of an audio track, and use actual rendering records to confirm that no preview frames from other engines have been mixed in. Truthfully record unconfirmed items and failures; do not report completion if unfinished.

## Camera, White-Model Appearance, and Image Changes

### Camera

Reproduce the camera shot structure, framing, and movement from the reference video. Camera movement and character turning must be implemented separately; character rotation must not masquerade as camera movement, and background images, incorrect subject translation, or scaling must not replace camera movement.

### Materials and Basic Lighting

Use only simple matte materials, stable auxiliary colors, and basic lighting throughout the scene, ensuring that forms, identities, depth layers, and support relationships are readable. Auxiliary colors must be written into the Base Color of the materials actually used for Cycles rendering, rather than only setting viewport display colors.

Remove requirements for the original scene colors, metallic reflections, glass refraction, mat reflections, fabric-lighting details, reproduction of backlit exposure, depth of field, motion blur, and complex lighting. Do not arbitrarily replace the character’s materials as the camera direction changes. Basic light and dark shading and necessary contact shadows are sufficient to keep foot grounding, equipment positions, and background structure readable.
