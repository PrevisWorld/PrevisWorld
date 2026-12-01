## Production Task and L2 Input Boundaries

Please independently complete an **L2 basic geometric proxy white-model replication** of the scene in the reference video, delivering an editable, replayable three-dimensional scene, character animation, camera, simple matte materials, basic lighting, and a complete video. Prioritize preserving the characters’ persistent identities and count, coarse volumes, spatial layout, object ownership, contact and occlusion, action timing, continuous camera movement, and final composition.

This case is not a detailed white model of characters or objects, nor is it merely a reduction in polygon count for existing detailed models. All entities must be reimplemented as boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations of these. Facial features, fingers, beards, hair strands, clothing folds, clothing layers, object decorations, dense meshes, or mechanical parts must not be restored because of close views, ease of recognition, attractiveness, or being “more like the real object.” Only openings, support surfaces, moving parts, and coarse connecting structures genuinely required by existing events may be retained.

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` and the contact sheet `/workspace/reference/sheet_full.jpg` with the task. Use the reference video `/workspace/reference/reference.mp4` and the contact sheet `/workspace/reference/sheet_full.jpg` as the source of the scene content, timing, composition, actions, and spatial relationships; the granularity of representation and appearance must follow this query’s L2 requirements, and colors, textures, materials, lighting and shading, or detailed geometry removed at this level must not be restored based on the reference video. If the reference video and query disagree on L2 representation rules, the query takes precedence.

**All output scene imagery must be actually rendered from this case’s three-dimensional scene. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, or packaged into the project.** Do not read other cases, earlier design observation records, finished products from other levels, or supplementary visual references, and do not request additional visual information from the designer. Scripts, projects, renders, and inspection records created during the production stage of this case may continue to be used.

Use only procedural basic geometry and general-purpose tools for production. Do not obtain ready-made models, textures, HDRI, material packs, or videos from external asset searches, downloads, or generation services, and do not borrow local detailed characters, PBR resources, or other ready-made assets to restore deleted appearance and structure. Necessary self-created resources and caches must be saved with the project, and their actual sources must be recorded.

Remove text, trademarks, graphics, and patterns from products, cards, printed materials, and decorative surfaces; retain their carriers, coarse volumes, placement, and occlusion. Ignore unrelated overlays such as platform identifiers, watermarks, account text, added subtitles, and stickers; do not create blank bars or color blocks to replace them. Ignore sound, do not read or transcribe the audio track, do not infer events from sound, and do not create dialogue, music, or sound effects; the final video must have no audio track. Do not create lip synchronization or microexpressions for the characters; retain their original head directions, body movements, pose holds, and timing as usual, and do not add actions to replace expressions.

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the white-model video**; all three-dimensional scenes in the final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms and identities; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Do not reproduce the original video’s color scheme, textures, wear and grime, realistic metal, reflection and refraction, complex transparency, cinematic image softness, depth of field, or motion blur. The direction and rhythm of rapid camera movement must still be expressed through actual camera and character motion.

## Final Video Specifications, Tools, and Deliverables

The final video must be **1920 × 1080, at one hundred percent output scale, with a constant 30 frames/second, totaling 421 frames, project frames 1 through 421**. The specified video-track duration is **14.0333 seconds**, with 421 frames corresponding to approximately **14.033333 seconds**, and the final frame beginning at **14.000 seconds**.

Time t corresponds to frame **round(t×30)+1**; event frames are restricted to this case’s valid frame range, and the ending state must hold at frame 421. Arrange actions according to the original times in seconds, without changing the overall speed or stretching them, and without changing the rhythm by relabeling the encoding frame rate.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, lighting, and camera, and `get_viewport_screenshot` to assist in viewing the viewport; use the runtime tool definitions for complete names, prefixes, and parameters. Blender CLI and FFmpeg may also be used. Operate only on this case’s scene.

Deliver the following in `/workspace/exports/`:

- **`scene.mp4`**: The complete L2 white-model video actually rendered through Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track, meeting the dimensions, output scale, frame rate, frame count, and duration above.
- **`scene.blend`**: A reopenable project retaining the final proxy scene, animation, camera, simple materials, basic lighting, and necessary resources and caches; resources must be packed, use relative paths, or have clearly specified reconstructible sources saved with the delivery.
- **`generated.py`**: Complete Blender Python source code that can be executed independently to reconstruct the delivered scene; it must not contain only local patches or temporary operations dependent on the current session.
- **`scene_manifest.json`**: Valid JSON containing five main fields:
  - `SCENE_TITLE`: The L2 scene title.
  - `SCENE_SUMMARY`: A summary of the proxy scene and events actually implemented.
  - `SHOT_PLAN`: Shot time intervals, camera positional relationships, continuous movement, and final state.
  - `ENTITY_MANIFEST`: A mapping between entity identifiers and actual object names in the project, describing coarse proxies and event-essential parts; deleted appearance fields are not required.
  - `KEY_EVENTS`: Key times, held-object ownership, establishment and release of contact, support and occlusion relationships, converted at 30 frames/second.
  
Manifest contents must agree with the final project and video; do not enter unverified conclusions of passing.

Place temporary frames, previews, and inspection materials in `/workspace/work/`; they must not be mixed into the final video. Save the following in that directory:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Record the actual Blender version, the actual rendering device and verifiable runtime evidence, the rendering and encoding process, resource sources, and the actual number of inspections and their limitations; accurately record the use of reference media, and do not falsely claim “reference media not read.” Device configuration alone cannot serve as evidence that the device was actually used for rendering.

Choose the fastest effective method according to the inspection purpose: use numerical and animation-evaluation checks for specifications, timing, and positions; use viewport or Workbench checks for coarse silhouettes, poses, composition, occlusion, and contact; EEVEE may be used to inspect auxiliary-color distribution and basic lighting tendencies; use necessary representative Cycles frames from the final project to confirm the actual matte materials, form readability, and engine behavior. Not all previews need to use Cycles, and the entire video need not be rerendered after every adjustment. After completing the necessary inspections, consolidate corrections, then formally render the complete video.

For each inspection, record its purpose, time, scene version, engine, resolution, key quality settings, findings, and corrections; record numerical inspections and visual inspections separately, do not repeat inspections that provide no new information, and do not calculate or verify hashes. Inspection copies and temporary engine settings must not contaminate the delivered project, preview frames must not be mixed into the final video, and viewport screenshots cannot replace the final video.

Restore Cycles and the prescribed final specifications before final saving and rendering. Before completion, reopen the project to verify the camera, animation, Cycles, output scale, and specifications, and fully decode `scene.mp4` to confirm its dimensions, frame rate, frame count, duration, encoding, pixel format, and absence of an audio track; use the actual rendering records to confirm that no preview frames from other engines were mixed into the final video. Accurately record unconfirmed items, failures, or incomplete states.

## Basic Materials and Lighting

Use a limited set of stable matte auxiliary colors to distinguish characters, objects, and major spatial layers. Auxiliary colors do not serve to reproduce the original video’s colors; do not create realistic wood, leather, metal, glass, ceramic, or fabric materials.

Basic lighting is only for making coarse forms, character and background layers, objects, and contact positions visible. Do not reproduce the original video’s atmosphere, specific projected shadows, metallic highlights, or exposure effects. Maintain basic readability during camera movement; do not add white flashes, blackouts, light flickering, or other lighting events.

The background must not be hidden through depth of field, blur, or overly dark exposure; rapid camera movement does not require motion blur, but the changes in camera angle and the direction and speed of background elements sweeping through the view must actually occur.
