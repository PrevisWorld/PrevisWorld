## Production Request and Input Boundaries

Independently complete an editable three-dimensional animation of the scene in the reference video in **Blender 4.5.3 LTS**, targeting an **L2 basic geometric proxy clay model**. Complete proxy modeling, necessary rigging, animation, cameras, simple matte materials, basic lighting, inspection and repairs, and the complete finished video, and save a project that can be reopened, replayed, and independently rebuilt from source code.

Use boxes, spheres or ellipsoids, cylinders, cones, thin plates, and a small number of simple combinations to represent the characters and architecture. Preserve the characters’ persistent identities, coarse proportions, formation, motion, contact and support, occlusion, shots, and timing, without reproducing the specific instance appearances. Must not restore facial features, complete fingers, detailed head spikes, hair strands, fur, clothing folds, ornaments, shoe-upper structures, or architectural carvings because of close-ups, visual appeal, or being “more like the real object,” nor reconstruct detailed shapes by piling up large numbers of tiny primitives.

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` and the full-video contact sheet `/workspace/reference/sheet_full.jpg` with the task; use `/workspace/reference/reference.mp4` as the source of the scene content, and use them to observe and check timing, composition, actions, and spatial relationships. **The granularity of representation and appearance must follow this query’s L2 requirements; colors, textures, materials, lighting and shading, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, and must not be packaged into the project.** 

Use only procedural geometry and general-purpose tools. Do not read other cases, previous observation history, additional scene descriptions, or supplementary visual references, and do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services. Scripts, projects, caches, renders, and inspection records generated during the production of this case may be used; when taking over the work, continue based on the same query and these records.

Remove ordinary text, trademarks, and purely decorative patterns. This case has no scene text that needs to be added. Ignore unrelated overlays such as platform watermarks, accounts, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound, do not read or transcribe the audio track, and do not use sound to add actions or off-screen events. The final video must contain no audio track.

**The Cycles engine must be used to render and finally export the clay-model video.** All three-dimensional scenes in the final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms and identities; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Realistic metal, emission, reflection and refraction, hair, complex textures, volumes, depth of field, motion blur, or detailed cloth simulation are not required.

## Final Video Specifications and Deliverables

- Image width **1920**, height **1080**, output scale one hundred percent.
- Constant **30 frames/second**, duration **11 seconds**, total frame count **330**, with the project using frames **1 through 330**.
- Time t corresponds to frame round(t×30)+1; when outside the range, clamp to frames 1 through 330. The start time of the final frame is **10.967 seconds**, approximately 10.9667 seconds.
- Preserve the action timings in seconds and the shot rhythm specified in the reference video; do not change the overall speed, stretch the timing, or merely change the encoding frame rate.

Deliver in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered from the delivered project through Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the final proxy characters, rigging, animation, scene, matte materials, basic lighting, cameras, and necessary self-created resources and caches.
- `generated.py`: complete Blender Python source code that can be executed independently and can rebuild the delivered scene; it must not depend on temporary callbacks that exist only in the current process or on unrecoverable state.
- `scene_manifest.json`: valid JSON recording five main fields consistent with the final project and video.

Manifest requirements:

- `SCENE_TITLE`: record the L2 proxy scene title.
- `SCENE_SUMMARY`: record the scene, the stable character identities, and a summary of the main actions.
- `SHOT_PLAN`: record the actual shot time intervals, cameras, and continuous camera movements.
- `ENTITY_MANIFEST`: map the characters, scene components, and necessary synchronized views to actual object names in the project; character descriptions must record only coarse proxy composition and necessary moving parts.
- `KEY_EVENTS`: record key event times and foot placement, support, approach, occlusion, contact, or contact-release relationships.

Must not enter unverified conclusions that “checks passed”; update the records in sync after scene modifications.

Place temporary frames, previews, and logs in `/workspace/work/`, and do not mix them into the final video. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording actual production, inspections, the scope of reference observation, and runtime limitations.

## Production, Inspection, and Completion Verification

The execution environment provides Blender MCP, with the service name `blender`. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to this case’s scene, and do not inspect other concurrent cases.

Choose the fastest method that can answer the question according to the inspection purpose:

- Use numerical checks and animation evaluation to check frame count, timing, camera switching, whether actions actually take effect, foot support, and the relationships as characters pass one another. Read actual evaluated results at multiple times; do not assume the rig is effective merely because animation curves exist.
- Use the viewport, Workbench, or fast EEVEE checks for coarse proportions, proxy composition, formation, necessary coarse finger segments, foot placement, occlusion, camera paths, and synchronized floor views.
- Material preview or EEVEE may be used to check auxiliary colors and basic light and shade, but must not be used as grounds to claim that the final Cycles clay-model appearance has been confirmed.
- Before completion, use necessary Cycles sample renders from the final project to confirm simple matte materials, auxiliary colors, basic lighting, and form readability.
- For the extreme close-up transition, check camera clipping and paths outside solid entities; restoring motion blur is not required; for multi-character passing, check genuine front-to-back distances and whether meshes intersect.
- Check whether synchronized reflected floor views change correctly with the characters and camera, whether they mistakenly add characters or incorrect support, or restore removed decoration.

The number of checks should follow actual needs, with no fixed upper limit on rounds, and the entire video should not be rerendered after every adjustment. Coarse finger segments and hand–head occlusion must be reviewed at a resolution sufficient to judge contact and intersections, rather than judged only from thumbnails.

For each inspection round, record the purpose, times, scene version, engine, resolution and quality settings, findings, and repairs in `review_rounds.json`; record numerical and visual checks separately. Images that have not been viewed do not count as completed inspections; do not repeat checks that provide no new information, and do not compute or verify hashes.

Save fast previews separately from final frames; preview frames must not be mixed into the final video, and the viewport cannot replace the finished video. Before final saving and rendering, restore all final-video scenes to Cycles, and verify the actual Blender version, **1920×1080**, one hundred percent output, **30 frames/second**, frames **1 through 330**, the correct camera, and final L2 matte materials. Select and record the device backend, sampling, and other settings according to the actual environment, and use real logs to verify which devices participated in rendering; do not infer that the GPU was used from the GPU mode saved in the project.

Reopen `scene.blend` to check animation, cameras, necessary resources, the final engine, and specifications, and confirm that `generated.py` can rebuild independently. Fully decode `scene.mp4`, verify H.264, yuv420p, no audio track, dimensions, constant frame rate, **330 frames**, timestamps, and an **11-second** duration, and use actual render records to confirm that no preview frames from other engines or unrelated overlays have been mixed in.

`production_environment.json` must record actual software versions, confirmable devices, execution and rendering/encoding methods, actual random seeds, and the sources of resources generated for this case; do not guess unknown information.

`production_done.json` must record the true completion status, final engine, specifications, inspection history, the fact that references were used only for permitted observation and checking and did not enter rendering or project resources, and limitations that remain unconfirmed. Truthfully retain failed or incomplete items, and do not write unsubstantiated completion conclusions.
