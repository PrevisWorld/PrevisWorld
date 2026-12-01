## Production Request and Input Boundaries

Independently complete a three-dimensional replication of the scene in the reference video, targeting **L3 detailed-geometry white model**. You must complete modeling, continuous animation, camera setup, basic lighting, necessary checks and repairs, and deliver a complete, editable, replayable Blender project and the final video.

This task retains the objects' specific silhouettes, realistic thicknesses, component structures, fine geometric details, poses, support, occlusion relationships, and pacing shown in the reference video; do not simplify the subject into a basic geometric proxy. All surfaces use simple matte materials and stable auxiliary colors; do not reproduce realistic coloring, metallic reflections, gemstone appearance, glass refraction, fine surface textures, brand text, or studio photography effects.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task (with contact sheets, including `/workspace/reference/sheet_full.jpg` and time-segment contact sheets generated from that video) as the basis for the scene content, timing, composition, motion, and spatial relationships. Representation granularity and appearance are governed by this query's L3 requirements; colors, textures, materials, lighting, and shadows removed at this level must not be restored based on the reference video. Reference frames or contact sheets must not be used as textures, backgrounds, projections, or compositing inputs, and the reference video, reference frames, or contact sheets must not be packaged into the project.

All output frames must be actually rendered from the three-dimensional scene. Two-dimensional image cards, image rotation, or re-encoding the reference video must not be used in place of three-dimensional replication. Use only procedural geometry, simple materials, basic lighting, and general-purpose tools; do not read other cases, additional scene descriptions, design observation histories, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading or using external textures, HDRI, environment maps, or textured material packs is prohibited, and this must not be circumvented through webpage screenshots, caches, or third-party services. Scripts, projects, necessary resources, and inspection records created during production of this case may be used; when taking over production, continue based on the same query and these case-specific outputs.

Text and logos in the scene must be simplified into low-relief or simple geometric marks where needed for component identification, and otherwise omitted; do not reproduce brands, trademarks, or tiny product text. Ignore unrelated overlays such as platform watermarks, account text, added captions, scrolling comments, and stickers; do not model, texture, or composite them, and do not substitute blank strips or color blocks to cover them. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not create dialogue, music, or sound effects. The final video has no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**. All three-dimensional scenes in the final video and the delivered project use Cycles. Auxiliary colors must be implemented in the material Base Color that actually participates in Cycles rendering, not merely set as viewport display colors.

## Final Video Specifications, Deliverables, and Checks

### Exact Specifications and Timing Rules

- The final output is **1920 × 1080**, with the output scale at one hundred percent and a constant **30 fps**.
- The video track duration is **17.0333 seconds**, and the project spans **frames 1 through 511**, totaling **511 frames**; the actual whole-frame duration is 511/30 seconds, and the last frame begins at **17.000 seconds**.
- Time t corresponds to frame `round(t×30)+1`, clamped to frames 1 through 511.
- Schedule the motion and any overall brightness changes according to the reference video; do not change the overall speed, stretch the timing, or merely modify the encoding frame rate.

### Deliverable Files

- `/workspace/exports/scene.mp4`: the complete white-model video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `/workspace/exports/scene.blend`: the final project that can be reopened, retaining complete geometry, animation, simple materials, basic lighting, camera, and necessary self-created resources and caches, without depending on temporary files that will disappear.
- `/workspace/exports/generated.py`: complete Blender Python source code that can run independently and rebuild the delivered scene, containing everything required to reconstruct this case's L3 geometry, materials, animation, and camera.
- `/workspace/exports/scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the title, `SCENE_SUMMARY` records a summary of the final white-model scene and its main actions, `SHOT_PLAN` records the actual shot time intervals and camera, `ENTITY_MANIFEST` records the correspondence between entities and actual object names in the project, and `KEY_EVENTS` records the times of key events and contact and support relationships. The contents must be consistent with the final project and video; there is no requirement to record removed brand text, metallic reflections, refraction, or focus effects, and do not enter unverified “check passed” conclusions.

The actual working-directory mapping is provided by the execution context; the logical delivery paths above and the `/workspace/work/` convention for inspection records remain unchanged.

### Tools and Inspection Workflow

The execution environment provides Blender MCP, with the service name blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify geometry, animation, materials, camera, and lighting, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene.

Choose the fastest effective method according to the inspection objective:

- Use numerical checks and animation evaluation to verify specifications, actual motion, coordinated movement of components, support contact, and occlusion relationships.
- Use the viewport, Workbench, or fast animation previews to check the silhouette, composition, pose, component structures, and motion progression.
- EEVEE may be used to quickly check the readability of auxiliary-color regions and basic lighting.
- Use necessary representative Cycles frames from the final project to confirm matte materials, actual auxiliary colors, fine geometric details, functionally simplified transparent boundaries, and the brightness states across the video.

Fast previews cannot prove that the final Cycles result is correct. You must check representative key angles, key occlusion states, and the beginning and ending states, then carry out consolidated repairs before formally rendering the complete video. Not all previews are required to use Cycles, and do not re-render the entire video after every small adjustment.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`, separate from final frames. For each inspection, record the purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs; record numerical checks and actual visual inspections separately, do not record unviewed images as inspected, do not repeat checks that add no new information, and do not calculate or verify hashes. Before final saving and rendering, restore Cycles and the specified final settings; temporary engines and low-quality settings must not contaminate the final project, and the final video must not contain Workbench or EEVEE preview frames. Viewport screenshots cannot replace the final video.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully verify the Blender version, final Cycles engine, dimensions, output scale, frame rate, total frame count, duration, and actual device configuration; record verifiable rendering and encoding evidence, the sources of self-created resources, and the actual circumstances of using reference media only as the visual reference for the scene (not as textures, backgrounds, projections, or compositing inputs). GPU settings do not constitute evidence of actual use; which device was used must be confirmed from actual runtime records.

Before completion, reopen the final project, check the camera, animation, resources, and final engine, and confirm that the source code can execute to rebuild the scene; fully decode `scene.mp4`, verify its encoding, pixel format, absence of an audio track, dimensions, constant frame rate, 511 frames, and timestamps, and confirm from actual render records that the finished video contains no preview frames from other engines. Truthfully record anything incomplete, failed, or unconfirmed.

## Materials, Basic Lighting, and Brightness Events

The final imagery is a detailed-geometry white model. Main structural components use a uniform light warm-gray matte material; the background and support surface are light gray, and functional sub-regions and markings are distinguished with stable dark-gray and light-gray auxiliary colors. Do not restore the original metallic colors, two-tone reflections, or gemstone colors.

Use basic soft lighting to make curved surfaces, component thicknesses, fine geometric grooves, and small details clearly readable. Soft shadows at support contact points may help indicate grounding relationships, but do not match the reference video's shadow shapes, reflection-based shaping, or studio highlights. Do not create strong ground mirror images, metallic mirror reflections, realistic glass refraction, volumetric effects, or emission that illuminates the environment.

Depth of field, motion blur, sudden focus pulls, or blurring of rear components are not required. Front-to-back layering is expressed through actual positions, perspective, and occlusion, and all main components should remain readable.

Retain the clear overall brightness events shown in the reference video (such as fade-in or closing darkening) by changing the overall intensity of the basic illumination, without changing the objects' material colors or pursuing replication of the reference video's exposure, lighting, and shadows. Ordinary geometry-based light-dark changes caused by motion may occur naturally, but do not additionally create moving reflection strips, glass masks, or flashes.
