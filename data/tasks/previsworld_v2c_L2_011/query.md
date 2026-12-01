## Production Request and Input Boundaries

Independently complete a three-dimensional replication of the scene in the reference video, targeting an **L2 basic geometric proxy white model**. Complete proxy modeling, animation, camera, basic lighting, necessary inspection and repairs, and the complete finished video, and deliver an editable, replayable Blender project and source code that can be independently rebuilt.

Represent objects using boxes, cylinders, ellipsoids, thin plates, and simple combinations of these. Preserve the continuous identity of entities, poses, coarse proportions, support, front-to-back occlusion, coarse layout, and presentation pacing shown in the reference video; do not reproduce a specific branded instance, detailed category-specific contours, or real product materials. Do not restore fine sub-part details, surface grooves, knurling, gemstone facets, metal trim, logos, text, tiny tick marks, holes and pins, fine bevels, or other decoration for the sake of close-ups, visual appeal, or making it “more like the real object.”

The reference video `/workspace/reference/reference.mp4` (including a contact sheet, with the full contact sheet path `/workspace/reference/sheet_full.jpg`) is the source for scene facts, timing, composition, motion, and spatial relationships, while this query defines the production requirements; the actual working-directory mapping is provided by the execution context. Representation granularity and appearance must follow the L2 requirements in this query, and colors, textures, materials, lighting and shading, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, and the reference video, reference frames, or contact sheet must not be packaged into the project.

All final output frames must be actually rendered from the three-dimensional proxy scene. Do not substitute a two-dimensional image card of the subject, image rotation, or re-encoding of the reference video for three-dimensional production. Use only procedural geometry and general-purpose tools; do not read other cases, additional scene descriptions, design observation histories, or supplementary visual references; do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services; do not use HDRI, environment maps, or textured material packs. Scripts, projects, and inspection records created during production of this case may be used; when taking over production, continue based on the same query and this case’s existing production files.

Remove all brand logos, ordinary text, and numbers from the objects in the scene, and do not create readable wording or substitute symbols. Preserve the coarse layout regions and component positions shown in the reference video, but do not restore their printed text or decoration. Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers, and do not replace them with blank strips or color blocks. Ignore sound, do not read or transcribe the audio track, and do not supplement visual facts based on sound; the final video must have no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting; do not reproduce metal, glass, gemstones, reflection or refraction, complex textures, depth of field, or motion blur. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.

## Exact Specifications, Deliverables, and Inspection

### Finished Video Specifications and Timing Rules

- Final output must be **1920 × 1080**, at **100%** output scale, with a constant **30 fps**.
- The video track duration must be **17.0333 seconds**; the project frame range must be **frame 1 through frame 511**, totaling **511 frames**.
- The actual whole-frame duration must be **511/30 seconds**, and the last frame must start at **17.000 seconds**.
- Time t corresponds to frame `round(t×30)+1`, clamped to frames 1 through 511.
- Schedule motion and brightness changes according to the reference video; do not globally change playback speed, stretch the timing, or merely modify the encoding frame rate.

### Final Deliverables

Place all final deliverable files in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: the final project that can be reopened, retaining proxy geometry, complete animation, materials, basic lighting, the camera, and necessary self-created resources and caches, without depending on temporary files that may disappear.
- `generated.py`: complete Blender Python source code that can be independently executed to rebuild this case’s proxy scene, materials, animation, camera, and lighting.
- `scene_manifest.json`: valid JSON containing five main fields:
  - `SCENE_TITLE`: record the L2 proxy scene title.
  - `SCENE_SUMMARY`: record the final scene, poses, motion, and brightness changes.
  - `SHOT_PLAN`: record the actual shot time intervals, camera behavior, and shot relationships.
  - `ENTITY_MANIFEST`: record the correspondence between entities, necessary coarse components, and actual object names in the project.
  - `KEY_EVENTS`: record key event times, as well as support, contact, occlusion, and component motion relationships.

The Manifest must use coarse proxy descriptions; fields for removed colors, materials, brands, or detailed appearance are not required, and unverified conclusions that “inspection passed” must not be entered.

### Tools and Inspection Records

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify geometry, animation, materials, the camera, and lighting, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on this case’s scene.

Choose the fastest effective method for each inspection purpose:

- Numerical checks and animation evaluation: check specifications, whether animation actually takes effect, whether components remain synchronized, support height, and interpenetration.
- Viewport, Workbench, or quick animation previews: check coarse volumes, composition, front-to-back occlusion, and continuous motion.
- EEVEE: may assist in checking stable auxiliary colors and basic brightness trends.
- Representative Cycles frames: confirm matte materials, basic lighting, form readability, and brightness changes; do not inspect or restore removed effects such as metal reflections, glass, gemstones, fine text, or depth of field.

Cover representative moments across the full timeline, including the initial state, key intermediate phases, and the final state. After consolidated repairs, render the complete final video; do not rerender the entire video for every small adjustment. Previews cannot replace the finished video, and quick previews cannot prove that the final Cycles white-model appearance is correct.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`, separate from final frames. For each inspection, truthfully record its purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs; record numerical checks separately from actual visual inspections, do not record unviewed images as inspected, do not repeat inspections that add no new information, and do not calculate or verify hashes.

Save the following in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Restore Cycles and the above final specifications before final saving and rendering; the final video must not include Workbench, EEVEE, or other preview frames. Truthfully verify the Blender version, final engine, dimensions, output scale, frame rate, total frame count, duration, and actual device configuration; record verifiable rendering and encoding evidence, sources of self-created resources, and the actual use of reference media. Saved GPU settings must not be used as a substitute for evidence of actual device operation.

Reopen the final project to inspect the camera and animation, and confirm that the source code can execute a rebuild; fully decode `scene.mp4` and verify its encoding, pixel format, absence of an audio track, dimensions, constant frame rate, 511 frames, and timestamps. Confirm that all final frames come from Cycles in conjunction with actual rendering records. Truthfully record anything incomplete, failed, or unconfirmed.
