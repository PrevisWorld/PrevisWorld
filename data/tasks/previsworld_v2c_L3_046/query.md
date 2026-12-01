## Production Request and Execution Boundaries

Please use **Blender 4.5.3 LTS** to independently complete this case's editable three-dimensional scene, character and equipment, animation, camera, simple materials, basic lighting, necessary inspection and repairs, and complete video. The target is an **L3 detailed-geometry white model**: accurately depict the specific physical forms, clothing layers, palm and finger grips, continuous movements, venue structure, and orbiting camera of the scene in the reference video. This is not a photorealistic appearance reconstruction, nor a basic proxy scene consisting only of a few boxes, spheres, and cylinders.

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, including the contact sheet `/workspace/reference/sheet_full.jpg`, as the basis for the scene content, timing, composition, movement, and spatial relationships; the level of representation and appearance must follow this document's L3 requirements, and colors, textures, materials, lighting, and shadows removed at this level must not be restored based on the reference video. If local movements need to be checked, `/workspace/resources/contact_sheet.py` may be used to generate a contact sheet for a specified interval. **Reference frames or contact sheets must not be used as textures, backgrounds, projections, compositing inputs, or packaged into the project. All output frames must be actually rendered from the three-dimensional scene.**

Do not read other cases, old observation records, external ready-made assets, or supplementary visual references; do not request supplementary visual information from the designer; do not call external asset search, download, or generation services. Use only procedural geometry and general-purpose tools; the MPFB human-body tools preinstalled in the execution environment and listed in the documentation under `/workspace/resources/` may be used to help create this case's character. Resource documentation is only for confirming tool availability, not as an additional scene description. Do not obtain models, textures, material packs, HDRI, environment images, or other references from the internet; do not use local PBR resources to restore photorealistic surfaces. Scripts, projects, geometry, caches, renders, and inspection records generated during production of this case may be used; necessary self-created resources must be saved with the project and their sources recorded.

Clothing print, brands, exact national-flag colors and patterns, internal emblem lines, small document text, and ordinary sign text are not reproduction targets. Retain the outlines, dimensions, thicknesses, and layout of existing picture frames, cloth patches, and sign carriers, with their specific representation simplified with simple auxiliary-color regions or grayscale surfaces; do not add nonexistent label boards or use blank strips to obscure the original locations. Ignore irrelevant overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank occluders.

Ignore sound; do not transcribe the audio track, infer movements or character identity from sound, or create dialogue, music, or sound effects; the final video must contain no audio track.

### Finished Video Specifications

- Output width **1920**, height **1080**, output scale **100%**.
- Constant **30 frames/second**, video-track duration **25 seconds**.
- Total frame count **750**, with the project range set to **frames 1 through 750**.
- Time t corresponds to frame `round(t×30)+1`, clamped to frames 1 through 750 when outside the range. The start time of the last frame is **24.9667 seconds, approximately 24.967 seconds**.
- Preserve the movement timings and the camera rhythm in the reference video; do not change the overall speed, stretch the timing, or change the duration solely by modifying the encoding frame rate.
- **Rendering and final export of the white-model video must use the Cycles engine.** All three-dimensional frames of the finished video and the delivered project must use Cycles.
- The final output must be `scene.mp4` in H.264, yuv420p, with no audio track.

### Tools, Delivery, and Inspection

The execution environment provides Blender MCP, with the service name **blender**. **get_scene_info** may be used to query the scene, **execute_blender_code** to create or modify the scene, animation, materials, and camera, and **get_viewport_screenshot** to obtain supplementary viewport screenshots; full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used. Connect to and operate only on this case's scene.

Deliver the following in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the delivered scene.
- `scene.blend`: Reopenable, retaining the final character, equipment, venue, animation, camera, simple matte materials, basic lighting, and necessary self-created resources and caches, without depending on temporary files that may disappear.
- `scene.mp4`: The complete white-model video actually rendered through Cycles from the delivered project; delivering only still frames, code, or instructions is not acceptable.
- `scene_manifest.json`: Valid JSON containing five main fields. **SCENE_TITLE** records the title; **SCENE_SUMMARY** records a summary of the final white-model scene and movements; **SHOT_PLAN** records the actual shot time intervals and camera; **ENTITY_MANIFEST** records the correspondence between each entity and actual object names in the project; **KEY_EVENTS** records key-event times and grip, contact, and support relationships. Describe the geometry, auxiliary colors, and movements actually implemented; recording removed photorealistic materials, reflections, or imaging effects is not required. The contents must be consistent with the final project and video; do not enter unverified passing conclusions.

Place temporary frames, previews, and inspection records together in `/workspace/work/`. During inspection, choose the fastest effective method for the purpose:

- Numerical and animation evaluation for specifications, whether key movements take effect, equipment continuity, and contact relationships.
- Viewport, Workbench, or quick EEVEE for silhouettes, composition, occlusion, poses, contact relationships, clothing, equipment paths, and camera movement.
- After consolidated repairs, use necessary representative Cycles frames from the final project to confirm simple matte materials, auxiliary colors, basic lighting, and geometry readability. Quick previews cannot replace confirmation of the final Cycles appearance.
- Cover key states, both sides of movement-segment boundaries, key character and equipment interactions, camera movement, and the final state.
- Recheck states affected by repairs; there is no need to rerender the entire video after every adjustment.

Save previews separately from final frames. For each inspection, record its purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs; record purely numerical checks separately from actual visual viewing. Switching preview engines or temporary settings must not contaminate the final delivery. Before final saving and rendering, restore Cycles and the specified final specifications; the final video must not include preview frames from other engines, and viewport screenshots cannot replace the finished video. Record inspection counts according to what actually occurred; do not set a fixed number of rounds, repeat inspections that add no information, or calculate or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the actual Blender version, actual device configuration, rendering and encoding process, inspection history, sources of self-created resources, and actual observational use of the specified reference media and its restrictions. Available devices must be verified against the actual environment; do not describe device availability as confirmed use for rendering.

Animation should evaluate correctly after reopening the project; necessary simulations should be baked or rebuildable from the source code and must not depend on temporary state in the current session. Before completion, reopen the final project and check the version, Cycles, dimensions, output scale, 30-frame rate, 750 frames, camera, and animation; verify that the source code is executable and can rebuild the scene. Fully decode the video and confirm dimensions, frame rate, frame count, 25-second duration, last-frame time, relative timestamps, codec, pixel format, and absence of an audio track, and combine this with actual rendering records to confirm that no preview frames from other engines or irrelevant overlays have been included. Record unconfirmed items and failures truthfully; do not mark unfinished work as complete.

## L3 Materials and Readability Conventions

Use simple matte materials throughout the scene, predominantly gray-white, with a small amount of stable auxiliary color to distinguish identity, regions, and front-to-back layers. Auxiliary colors must be implemented in the material **Base Color** actually used for Cycles rendering, not only in viewport display colors.

Use simple, stable grayscale or low-saturation auxiliary color blocks to distinguish the character's skin, hair, clothing, and held equipment, as well as the floor, walls, structural elements, and background objects; do not reproduce the reference video's bright colors and dense patterns.

Geometry is responsible for depicting structural seams, surface relief, clothing folds, hair locks, and equipment layers; do not substitute textures or detailed materials for these. Basic lighting is intended to make silhouettes, curved surfaces, contacts, and spatial layers readable; moderate support shadows may be retained, but do not match the reference video's exposure, backlit light-dark contrast, blue reflections, or shadow shapes.

Skin microdetail, individual hair strands, weave, wear, realistic metal reflections, refraction, PBR appearance, volumetric effects, light fixtures illuminating the environment, depth of field, and motion blur are not required. Use stable white-model imaging throughout the video; do not create full-frame ripple distortion, colored ghosting, or black gaps at frame edges; retain the original movements, camera path, and duration during the relevant interval.
