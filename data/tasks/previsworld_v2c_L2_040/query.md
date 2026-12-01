## Production Task and Input Boundaries

Independently complete a three-dimensional animation of the scene in the reference video, targeting **L2 basic geometric proxy white models**. You must create editable character proxies, necessary equipment, terrain, crowd animation, cameras, simple matte materials, basic lighting, and coarse geometric dust effects, perform the necessary checks and repairs, and deliver the complete video and a replayable project.

Focus on implementing character count and persistent identities, coarse proportions, crowd density, front-to-back layering, left-to-right arrangement, weapon ownership, running motion, foot support, occlusion, camera movement, cuts, and timing. Characters and the environment must be represented by a small number of boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations; do not create detailed category-specific models, and do not reconstruct a detailed appearance by piling up large numbers of tiny geometric objects.

The reference video `/workspace/reference/reference.mp4` is the basis for the scene content; the actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, including a contact sheet; `/workspace/reference/sheet_full.jpg` may be used, and contact sheets for specified time intervals may be generated through `/workspace/resources/contact_sheet.py` if necessary. Use the reference media to observe and determine scene content, timing, composition, motion, and spatial relationships, while the level of representation and appearance must follow the L2 requirements in this query. You must not use the reference video to restore colors, textures, materials, lighting and shading, or fine geometry removed at this level, including facial features, fingers, clothing folds, hair strands, clothing subdivisions, and decoration.

**All output frames must be actually rendered from the three-dimensional scene; reference frames or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, nor may they be packaged into the project.** Do not read other cases, additional scene descriptions, or design observation histories, and do not request supplementary visual information from the designer. Use only procedural geometry and general-purpose tools; do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services, and do not use local PBR resources, ready-made human models, or material packs to restore appearance. Scripts, projects, animation caches, renders, and inspection records created during production of this case may be used.

Remove ordinary text, trademarks, decorative patterns, and other markings with no role in events. Ignore unrelated overlays such as platform watermarks, account names, added logos, subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not substitute blank bars or color blocks to conceal them. Ignore sound; do not read or transcribe the audio track, do not infer additional events from sound, and do not create dialogue, music, or sound effects; the final video must have no audio track.

Use **Blender 4.5.3 LTS**; the execution environment provides Blender MCP, with the service name **blender**. **Rendering and final export of the white-model video must use the Cycles engine.** All three-dimensional frames of the final video and the delivered project must use Cycles, with the engine identifier `CYCLES`.

Materials must use only simple matte finishes, stable auxiliary colors, and basic lighting. Auxiliary colors distinguish persistent characters and equipment and do not serve to reproduce clothing colors from the original video; colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Realistic skin, fabric, metal, reflection and refraction, transparency, volumes, complex textures, depth of field, motion blur, or detailed fluid and cloth simulations are not required. Do not reproduce the original video's warm/cool tones, exposure, cloud brightness variations, or cinematic imaging style.

**You must not restore facial features, mouths and eyes, teeth, fingers, hair strands, collars, pockets, clothing folds, wrapping patterns, grooves in protective gear, rivets, open toes on footwear, or decoration because of close-ups, recognizability, attractiveness, or being “more like a real object”.** L2 acceptance is based on whether facts, motions, and spatial relationships hold, not on the level of detail, a fixed polygon count, or a text compression ratio.

## Final Video Specifications, Delivery, and Inspection

### Exact Specifications and Timing Rules

- The final video must be **1280** wide and **720** high, in landscape format, with an output scale of **100%** and a constant **30 frames/second**.
- The timeline runs from frame **1 through frame 710**, totaling **710 frames**.
- The target video-track duration is **23.666667 seconds**, and the start time of the last frame is **23.633 seconds**.
- Time t corresponds to frame **round(t×30)+1**, clamped to the range from frame 1 through frame 710.
- Preserve the original motion durations in seconds and shot rhythm; do not change the overall speed, stretch the timing, or change the duration by relabeling the encoding frame rate.

### Final Delivery

Place the final set of four deliverables in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered through Cycles from the delivered project, encoded in H.264, with the yuv420p pixel format and no audio track.
- `scene.blend`: reopenable, containing the final character proxies, crowd animation, necessary equipment, materials, basic lighting, cameras, terrain, coarse geometric dust effects, and necessary self-made resources and caches, without dependence on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can run independently and reconstruct the delivered scene. Animation and necessary caches must be baked or reliably reconstructible from the source code, without dependence on temporary callbacks that exist only in the current process.
- `scene_manifest.json`: containing five main fields:
  - `SCENE_TITLE`: the L2 scene title.
  - `SCENE_SUMMARY`: a summary of the final proxy scene and main actions.
  - `SHOT_PLAN`: actual shot time intervals, relative camera positions, camera movement, and transitions.
  - `ENTITY_MANIFEST`: mappings between persistent entities or view labels and real object names in the project, describing coarse proxies, necessary parts, and equipment ownership; appearance fields that have been removed are not required.
  - `KEY_EVENTS`: key events and relationships involving gripping, attachment, foot support, occlusion, and release of contact.

The Manifest must be consistent with the project and video; do not enter unverified pass conclusions, and do not state uncertain cross-shot character correspondences as confirmed facts.

### Tools and Inspection Records

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; complete tool names and parameters are subject to their runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to the scene for this case; do not inspect other concurrent cases.

When inspecting, choose the fastest method that can answer the current question:

- Use numerical checks and animation evaluation to verify specifications, timing, animation taking effect, object attachments, and contact states.
- Use the viewport, Workbench, or quick previews to inspect coarse proxy volumes, formation density, composition, occlusion, foot placement, weapon ownership, and camera movement.
- EEVEE may be used to inspect auxiliary color layout and basic lighting trends.
- Use the necessary Cycles sample renders from the final project to confirm L2 matte materials, auxiliary colors, basic light and dark values, coarse geometric dust occlusion, and form readability, then perform final rendering with Cycles.

Key shots, camera movements, main character arrangements, held and attached equipment, the moments before and after transitions, edge-member continuity, and the final state at frame 710 should all receive targeted confirmation. Do not rerender the entire video after every adjustment; quick previews cannot prove that the final Cycles white-model appearance is correct, and the viewport cannot replace the final video.

Store previews and final frames separately. For each inspection, record the purpose, times viewed, scene version, engine, resolution and quality settings, findings, and repairs; record numerical and visual inspections separately, and images that have not been viewed do not count as inspected. Do not set a fixed upper limit on inspection rounds, do not repeat inspections that provide no new information, and do not calculate or verify hashes. After consolidated repairs, perform the necessary rechecks; preview frames must not be mixed into the final video.

Save the following in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Record the actual Blender version, final Cycles engine, dimensions, frame rate, frame count, duration, inspection history, real device configuration, and confirmable execution evidence, as well as the resource sources for this case and the scope of observational use of the reference media. Whether a device actually participated in rendering must be confirmed through execution evidence; record unknown configurations, failures, or unconfirmed items truthfully, and do not mark unfinished work as complete.

Before final saving and rendering, restore Cycles and the specified final settings. Reopen the final project to inspect the camera, animation, equipment attachments, and necessary resources, and verify that the source code is executable and can reconstruct the scene. Fully decode `scene.mp4` and verify all 710 frames, constant frame rate, dimensions, encoding, pixel format, duration, relative timestamps, and absence of an audio track, and use the actual rendering records to confirm that the final video contains no preview frames from other engines.
