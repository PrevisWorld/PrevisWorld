## Production Task and Input Boundaries

Please use **Blender 4.5.3 LTS** to independently complete the editable three-dimensional scene, models, movable structures, animation, cameras, simple materials, basic lighting, necessary checks and repairs, and complete finished video for the scene in the reference video, and save a project that can be replayed and rebuilt. The target is an **L3 detailed geometric white model**: retain the specific proportions and curved surfaces, detailed structures, identification carriers and necessary raised-element arrangements, internal and movable components, hinge and support relationships, and all actions and shot pacing. Objects must not be reduced to basic box proxies, nor is reproduction of the original paint, textures, chrome plating, brand text, or studio-photography appearance a goal.

The executing party will receive the reference video `/workspace/reference/reference.mp4` with the task, including the contact sheet `/workspace/reference/sheet_full.jpg`, as the basis for observing and reconstructing the scene content, timing, composition, actions, and spatial relationships. When necessary, `/workspace/resources/contact_sheet.py` may be used to generate contact sheets for specified time segments to help check shot pacing. **The representational granularity and appearance must follow the L3 requirements of this query; colors, textures, materials, lighting, and shadows removed at this level must not be restored from the reference video. All output frames must be actually rendered from the three-dimensional scene; reference frames, the reference video, or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, nor may they be packed into the project.** Where something in the reference video is unclear, retain that uncertainty and do not fabricate facts based on general knowledge.

Do not read other cases, other design observations, external ready-made assets, or additional scene descriptions; do not request supplementary visual information from the designer; do not call external asset search, download, or generation services. Use only procedural geometry and general-purpose tools; scripts, projects, necessary caches, and inspection records created during production of this case may be used. Do not download textures, HDRI, environment maps, material packs, models, or images, nor obtain them through webpage screenshots, browser caches, or third-party services. Three-dimensional structures must not be replaced with reference imagery or self-made photographic textures. Necessary self-created resources must be saved with the project and their sources recorded.

Do not reproduce the exact brand, model, or other text on objects, plates, badges, or covers. Retain the actual carriers, thickness, and mounting relationships of plates, badges, and nameplates; express independent raised identification elements involved in close-up compositions with simple abstract raised blocks to convey their thickness, arrangement extent, and spacing, without restoring exact words. Remove ordinary tiny labels and nonfunctional decorative patterns, without adding blank strips to cover them.

Ignore platform watermarks, accounts, added captions, scrolling comments, stickers, and other overlays unrelated to the filmed scene; do not model, texture, or composite them, and do not replace them with blank strips or color blocks of equivalent size to obscure them. Ignore sound, do not read or transcribe the audio track, do not infer events from sound, and do not create dialogue, music, or sound effects; the final video has no audio track.

**The Cycles engine must be used to render and finally export the white-model video.** All three-dimensional scenes in the final video and the delivered project use Cycles. During intermediate work, the viewport, Workbench, EEVEE, or low-cost Cycles previews may be used according to inspection needs; the final video must not contain preview frames from other engines, and the viewport cannot replace the final video.

## Finished-Video Specifications, Tools, and Deliverables

- Image width **1280**, height **720**, output scale **100%**.
- Constant **30 frames/second**, video-track duration **52 seconds**.
- Total frame count **1560**, with the project range set to frames **1–1560**.
- Time t corresponds to frame **round(t×30)+1**, clamped to the project's first and last frames when outside the range. The start time of the last frame is **51.967 seconds**.
- Retain the action and shot pacing according to the reference video; do not change the overall speed or stretch the timeline, and do not change the duration solely by modifying the encoding frame rate. Hard cuts fall on integer frame boundaries.
- The final video uses **H.264, yuv420p, no audio track**.

The execution environment provides Blender MCP, with the service name **blender**. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; complete names, prefixes, and parameters are as defined at runtime. Connect only to this case's scene and do not inspect other concurrent cases. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and inspection.

Deliver the following four items in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the final delivered scene, including necessary animation, resource generation, and render organization.
- `scene.blend`: Reopenable, saving the final scene, objects, animation, cameras, basic lighting, and L3 materials; necessary resources are packed, use relative paths, or are explicitly rebuildable, without depending on temporary files that will be deleted.
- `scene.mp4`: The complete white-model video actually rendered from the delivered project through Cycles; delivering only still frames, code, or explanations is not sufficient.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the title; `SCENE_SUMMARY` records an overview of the final white-model scene, subject, and actions; `SHOT_PLAN` records the actual shot time intervals, cameras, and shot changes; `ENTITY_MANIFEST` records the correspondence between entities and actual object names in the project; `KEY_EVENTS` records the times of key events and contact, support, or opening relationships. The content must match the final implementation, must not record removed paint, reflections, text, or focus effects, must not contain unverified “pass” conclusions, and must not substitute the manifest for actual inspection.

Place temporary frames, previews, script execution logs, and inspection records in `/workspace/work/`. This directory must contain `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording the actual version, devices, execution and encoding evidence, inspection history, resource sources, and unconfirmed items.

## White-Model Materials, Basic Lighting, and Cameras

The entire video uses an L3 matte white model and stable auxiliary-gray divisions. Use simple materials to make the scene entities and their components legible, without metallic-paint particles, PBR textures, micro-surfaces, wear, chrome mirrors, or realistic plastic appearance.

Necessary transparent surfaces and covers use functionally simplified transparency, retaining boundaries, thick edges, visible internal components, and front-to-back occlusion. Transparent surfaces remain closed boundaries with actual positions; they must not disappear or permit components to pass through them because of simplification. Realistic reflection, refraction, or studio-light reflections are not required.

Use basic lighting to clearly illuminate the main surfaces, recesses, and internal structures. Geometric readability is the criterion; do not reproduce the original video's highlight positions, exposure changes, rim lighting, or shadow details. Lit elements express only the local light-surface state, without requiring illumination of the environment, halos, or flares.

Wide shots maintain moderate perspective without extreme wide angles. Close-ups are achieved through actual camera distance, orientation, and composition, not by scaling objects to fit the image. The original video's defocus, focus shifts, slight depth of field, and soft imaging are not target effects; the corresponding time segments still retain their complete entity states, cropping, layers, and camera movements. Clear geometry is the criterion throughout; do not add shake, flares sweeping across the screen, or motion blur.

## Inspection, Repairs, and Completion Verification

First use numerical and animation-evaluation checks to inspect specifications, cameras, cuts, movable structures, and support relationships; do not claim that animation is valid merely because keyframe curves exist. Movable components should be checked through actual evaluation at multiple times to ensure that hinges, connections, and occlusion are correct, avoiding floating or interpenetration.

Choose the fastest effective inspection method according to the issue:

- Use the viewport, Workbench, or low-cost animation previews to check surfaces and contours, structural divisions, composition, camera movement pacing, occlusion, ground contact, and cuts.
- EEVEE or material previews may help confirm auxiliary-color coverage and component states; they cannot be used to confirm the final Cycles white-model appearance.
- Use necessary **Cycles representative frames** from the final project to confirm matte materials, actual Base Color auxiliary colors, basic lighting, structural depth, transparent-surface layers, and internal structures. Inspect at a resolution sufficient to distinguish fine structures; do not use thumbnails to conclude that geometric relationships are correct.

Inspection should cover representative shots, key states, and both sides of cuts across the timeline. The focus of inspection is the geometry, states, contact, and shots actually retained; do not continue inspecting removed defocus, exact words, paint, or reflection effects.

After consolidated repairs, recheck only the affected parts; do not rerender the entire video after every adjustment, do not repeat inspections that provide no new information, and do not calculate or verify hashes.

For every inspection, record its purpose, viewed times, scene version, engine, resolution and key quality settings, actual findings, and repairs in `/workspace/work/review_rounds.json`; record numerical checks separately from visual checks. Images that have not been generated or viewed do not count as completed inspection. Temporary engine settings must not contaminate the final project, and previews and final frames must be saved separately.

Before final saving and rendering, restore and verify that all three-dimensional scenes in the finished video use Cycles, 1280×720, 100% output, 30 frames/second, and the frame range 1–1560. Actual device configuration must be based on available devices and render logs; do not treat a saved GPU mode as proof that the device actually participated in rendering. Do not add fixed requirements for sampling, denoising, or device configuration.

After completion, reopen `scene.blend` and check the cameras, L3 materials, animation, resources, and final settings; verify that `generated.py` is executable and can rebuild the delivered scene; fully decode `scene.mp4` and check H.264, yuv420p, no audio track, dimensions, constant frame rate, 1560 frames, 52-second duration, and timestamp continuity. Use the actual render records to confirm that the entire final video comes from Cycles, with no preview frames mixed in and no unrelated text overlays. Also check that the manifest's five fields agree with the project's actual objects, shots, and events.

`production_done.json` records the actual completion status, actual Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, actual inspection history, query input boundaries, use of the reference media as the basis for scene reconstruction and checking, and actual limitations; do not write complete if unfinished. `production_environment.json` records confirmable software, devices, execution and render-encoding methods, directory mappings, actual random seeds, and resource sources for this case; do not guess unknown matters. Finally, truthfully report the delivery paths, technical results, inspection history, and unconfirmed limitations.
