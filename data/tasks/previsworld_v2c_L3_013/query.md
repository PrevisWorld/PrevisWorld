## Production Task and Input Boundaries

Please independently complete a 3D animation replicating the scene in the reference video, targeting **L3 detailed-geometry white model**. Complete the editable three-dimensional geometry, animation, cameras, simple matte materials, basic lighting, and necessary reveal effects, inspect and repair them, save a project that can be reopened and replayed, and deliver the complete, actually rendered video.

This task retains the specific geometry of the objects and architectural space in the reference video. Completion cannot be judged merely by whether the main objects are roughly recognizable, nor may a small number of smooth blocks, rings, or planar patterns replace the structures shown in the reference video. Exact colors, metallic and rubber appearance, surface textures, reflections, realistic lighting, or photographic effects from the original video are not sought.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, including the contact sheet `/workspace/reference/sheet_full.jpg`; use the reference video as the source for scene content, timing, composition, motion, and spatial relationships, while production requirements follow this query. The level of representation and appearance must follow the L3 requirements of this query, and colors, textures, materials, lighting, and shadows removed at this level must not be restored based on the reference video. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, nor packaged into the project. The actual working-directory mapping is provided by the execution context.

Use only procedural geometry, simple materials, basic lighting, and general-purpose tools. Do not read other cases, additional scene descriptions, external ready-made assets, or supplementary visual references, and do not ask the designer for additional scene facts. Downloading textures, HDRI, models, or material packs is prohibited, as is circumventing this restriction through webpage screenshots, caches, third-party downloading, external asset searches, or generation services. General-purpose tools preinstalled in the execution environment and listed in the documentation under `/workspace/resources/` may be used, but ready-made models, textures, or material packs must not replace the geometry of this case. Scripts, projects, necessary resources, and inspection records generated independently during the production of this case may continue to be used.

Tiny markings on components cannot be read reliably. Do not invent brands, numbers, or technical text, and do not add substitute labels. Ignore platform watermarks, account text, added captions, stickers, and other irrelevant overlay marks; do not model, texture, or composite them, and do not replace them by covering them with blank strips or color blocks. Ignore sound, do not supplement visual facts based on the audio track, and do not produce dialogue, music, or sound effects. The final video must have no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**; all three-dimensional scenes in the final video and the delivered project must use Cycles. Use simple matte materials, stable auxiliary colors, and basic lighting. Do not reproduce the original's exact colours, textures and realistic surface materials or environmental lighting colors.

Set auxiliary colors directly on the material Base Color actually used for Cycles rendering, not only on the viewport display color. Distinguish different components, structural layers, the ground, and architectural divisions with a small number of stable fixed gray levels.

These auxiliary colors must not change with environmental reflections. Only explicitly specified layer-by-layer reveals may vary local opacity and visibility over time; the final solid objects must return to opaque matte surfaces. Textures, external videos, or elaborate materials must not replace key structures. Realistic reflection and refraction, PBR appearance, volumetric effects, emission illuminating the environment, depth of field, motion blur, or reproduction of the reference video's shadows are not required.

Any layer-by-layer appearance effect must be implemented through local visibility and functional transparency animation of real three-dimensional objects at their prescribed positions, not replaced with spliced or overlaid reference imagery.

## Final Video Specifications, Delivery, and Inspection

- The final video must be **1920** wide and **1080** high, at one hundred percent output scale, with a constant **30 frames/second**.
- The video track duration must be **20 seconds**. The project must use **frames 1 through 600**, with a total of **600** frames; the start time of the last frame is **19.967 seconds**, with an exact value of 599/30 seconds.
- Time t corresponds to frame round(t×30)+1, clamped to frame 1 through frame 600 when outside the final video's range. Schedule actions according to the timing in the reference video. Do not change the speed or stretch the entire sequence, and do not alter the pacing by relabeling the encoded frame rate.

Deliver the following in `/workspace/exports/`:

- `generated.py`: complete Blender Python source code that can be executed independently to rebuild the delivered scene.
- `scene.blend`: reopenable, retaining the final geometry, animation, materials, lighting, cameras, and necessary self-created resources and caches, without relying on callbacks that exist only within the current process or temporary files that will disappear.
- `scene.mp4`: the complete white-model video actually rendered from the delivered project through Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene_manifest.json`: valid JSON containing five fields. `SCENE_TITLE` is the scene title; `SCENE_SUMMARY` is a summary of the final white-model scene and main actions; `SHOT_PLAN` records the actual shot time intervals and cameras; `ENTITY_MANIFEST` records the correspondence between each entity and the actual object names in the project; `KEY_EVENTS` records the times of key events, along with contact, support, and covering relationships. The contents must agree with the final project and video. There is no requirement to record removed metallic reflections, rubber appearance, or focus effects, and unverified “inspection passed” conclusions must not be entered.

The execution environment provides Blender MCP, with the service name blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist in viewing the viewport; full names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on the scene for this case.

Choose the fastest effective method according to the purpose of the inspection:

- Use numerical checks and animation evaluation to verify specifications, animation bindings, actual poses at multiple times, module seating, and contact relationships between solid objects.
- Use the viewport, Workbench, or quick previews to inspect silhouettes, composition, occlusion, reveal extent, assembly contact, and shot pacing.
- EEVEE may be used to assist in checking auxiliary-color divisions, basic lighting, and reveal boundaries, but its previews cannot prove that the final Cycles appearance is correct.
- Use necessary Cycles sample renders from the final project to confirm simple matte materials, stable auxiliary colors, geometry readability, functional transparency transitions, and basic shadows.
- Detailed geometric features, openwork, ribs, connections, and holes must be rechecked at a resolution sufficient to recognize them.
- Check key states, the establishment of contact, the moments before and after both cuts, and the final state, and consolidate repairs; there is no need to rerender the entire video after every modification.

Place previews, temporary frames, and inspection records in `/workspace/work/`, separate from final frames, and do not mix preview frames from other engines into the final video. Record the purpose, time, scene version, engine, resolution and quality settings, findings, and repairs for each inspection round; record numerical checks separately from visual viewing, do not repeat inspections that add no new information, and do not calculate or verify hashes. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`.

Verify the real Blender version, actual rendering device, and execution evidence. Do not infer that a particular GPU participated in rendering merely from saved settings. Restore Cycles and the final specifications prescribed by this query before the final save and rendering.

Before completion, reopen the final project and confirm that all three-dimensional scenes in the final video use Cycles, and that the dimensions, scale, frame rate, cameras, and animation are correct; fully decode `scene.mp4`, verify the encoding, pixel format, 600 frames, 20 seconds, timestamps, and absence of an audio track, check for missing frames or irrelevant overlays, and use actual rendering records to confirm that no preview frames from other engines were mixed into the final video. The viewport or quick previews cannot replace the final rendered video.

Verify that the source code can be executed to rebuild the scene, that resources are complete, and that the manifest agrees with the implementation. In the completion record, truthfully describe how the reference media was actually used for observation, the number of inspections, unconfirmed items, and limitations. If unfinished, do not mark it complete.
