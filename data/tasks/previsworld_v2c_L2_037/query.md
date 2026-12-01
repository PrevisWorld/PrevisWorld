## Production Task and L2 Input Boundaries

Please use **Blender 4.5.3 LTS** to complete this video's editable **L2 basic geometric proxy white-model scene**, character proxies, necessary rigging, animation, cameras, basic lighting, inspection and corrections, and complete finished video, and deliver a replayable project.

Use boxes, spheres or ellipsoids, cylinders, cones, thin panels, and simple combinations to represent the characters, objects, and environment in the reference video. Preserve the subject count, persistent identities, coarse proportions, spatial layers, support and contact relationships, actions and trajectories, cameras, and transition timing; do not reproduce the appearance of specific instances.

**Cycles must be used to render and finally export the white-model video.** All three-dimensional scenes in the finished video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.

The executor will receive the reference video `/workspace/reference/reference.mp4` and the contact sheet `/workspace/reference/sheet_full.jpg` for navigation along with the task. Use the reference video as the source for the scene content, timing, composition, actions, and spatial relationships; **the level of representation and appearance must follow the L2 requirements in this query, and observation of the reference video must not restore colors, textures, materials, lighting and shading, or fine geometry removed at this level, including facial features, fingers, toes, clothing folds, hair strands, earrings, and other decorations.** Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, nor packaged into the project.

Use only procedural basic geometry and general-purpose tools. Do not read other cases, design observation histories, or additional scene descriptions; do not request supplementary visual information from the designer; do not obtain ready-made characters, models, textures, images, or videos from external asset searches, downloads, or generation services; and do not use local PBR resources or ready-made human models to restore appearance. Scripts, projects, necessary caches, previews, and inspection records created during production of this case may continue to be used.

Remove ordinary text, trademarks, decorative patterns, and earrings; this video has no legible text that must be produced. Ignore unrelated overlays such as platform watermarks, accounts, added subtitles, identifiers, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound; do not read or transcribe the audio track, infer off-screen events from sound, or produce dialogue, music, or sound effects; the final video must have no audio track.

**Do not add facial features, oral cavities, teeth, complete fingers or toes, clothing layers, folds, fine hair-lock lines, sole tread, bark cracks, rock surface textures, or other fine structures because of close-ups, visual appeal, or being “more like a real object.”** In expression segments, preserve the original head and body orientations, poses, motion, shots, and durations; do not replace removed expressions with newly added nodding, hand-raising, or turning around.

## Exact Finished-Video Specifications and Timing Rules

- Output width **1920**, height **1080**, one hundred percent output scale, landscape format.
- Constant **24 frames/second**, video track duration **26.5 seconds**.
- The project and video include frames **1—636**, with a total of **636** frames.
- Time t corresponds to frame `round(t×24)+1`, clamped to frames 1—636 when outside the range; the final frame starts at **26.458 seconds**.
- Schedule actions and transitions according to real seconds; do not change the overall speed, stretch the duration, or fill the length by relabeling the frame rate or repeating still frames. Apply cuts and fades at the corresponding sampled frames, and keep the final frame in the action state of the last shot.
- The finished video must be `scene.mp4`, with H.264 encoding, yuv420p pixel format, and no audio track.
- All shot intervals and key times in the reference video across 0—26.5 seconds must be preserved. Action subdivisions within the same viewpoint do not count as additional shot cuts, and darkening processes do not add separate narrative shots.

## L2 Material, Lighting, and Camera Conventions

- Use simple matte surfaces and stable neutral auxiliary colors throughout the video. The objective is readable character identities, forms, front-to-back layers, and contact, without reproducing original skin tones, hair colors, clothing color schemes, environmental textures, or differences in shot color temperature.
- Use basic lighting to provide clear light and shade on forms and readable contact layers; reproduction of overcast cinematography, realistic reflections, refraction, volumetric fog, depth of field, or motion blur is not required.
- Distant environmental layers may be expressed through real spatial distance, scale, and simple matte brightness differences; do not replace three-dimensional distant environments with complex fog effects or background textures.
- Close-ups still preserve the original shot scale, cropping, and background positions, but do not add facial features because the head volume is close to the camera. Wide and full-body shots must keep environmental relationships discernible.
- Hair blocks, clothing proxies, and environmental particles need only necessary macro-level motion; detailed hair, cloth, or fluid simulation is not required.
- Camera following and viewpoint changes must all be implemented through real camera relationships, not replaced with incorrect character scaling, translation, or movement of a flat background.
- The original overall darkening, near-black state, and subsequent recovery are shot transitions, and their timing must be preserved; they are not changes in weather or characters entering a new lighting area. Process only the three-dimensional render results for this case, without using reference imagery.
- During transitions, the characters continue the corresponding actions; do not conceal switches with still frames, suddenly disappearing weight-bearing feet, or unjustified stops.

## Deliverables and Production Checks

Deliver the following four-item set in `/workspace/exports/`:

- **`generated.py`**: Complete Blender Python source code that can execute independently and rebuild the delivered scene, including basic geometry, character rigging, animation, matte materials, basic lighting, cameras, transitions, and methods for rebuilding necessary caches.
- **`scene.blend`**: Reopenable and retaining the final editable scene, animation, materials, cameras, lighting, and necessary self-created resources or caches, without depending on temporary files that will disappear, and without packaging the reference video, reference frames, or contact sheet.
- **`scene.mp4`**: The complete video actually rendered through Cycles from the final project; delivering only code, still frames, previews, or descriptions is not permitted.
- **`scene_manifest.json`**: Valid JSON containing five main fields:
  - `SCENE_TITLE`: Records the L2 scene title.
  - `SCENE_SUMMARY`: Records a summary of the final proxy scene, the subjects, and the main actions.
  - `SHOT_PLAN`: Records actual shot time intervals, cameras, and necessary transitions; action subdivisions within continuous shots do not count as additional shot cuts.
  - `ENTITY_MANIFEST`: Records correspondences between coarse proxy entities, necessary parts, shot versions, and actual object names in the project.
  - `KEY_EVENTS`: Records key event times and contact and support relationships.

The Manifest must be updated in synchronization with the final project; deleted appearance fields are not required, and unverified pass conclusions must not be entered.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; complete tool names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Connect to and edit only the project for this case.

### Select Previews and Corrections According to Inspection Purpose

- Use numerical checks and animation evaluation to verify specifications, frame count, whether animation takes effect, character ownership, and support and contact relationships.
- Use viewport, Workbench, or quick EEVEE previews to verify proxy geometry, composition, occlusion, camera parallax, character actions, and states on both sides of each transition.
- Use necessary representative Cycles frames from the final project to confirm matte materials, auxiliary colors, basic lighting, and form readability. Quick previews cannot establish that the final Cycles appearance has been confirmed.
- Focus inspection on representative frames across all shots, key action and contact states, transitions, and frame 636.
- After corrections, recheck only the necessary affected states; rendering the entire video again after every adjustment is not required. Restore Cycles and the prescribed final specifications before final saving and rendering; the finished video must not mix in preview frames from other engines, and the viewport cannot substitute for the finished video.

Place previews, temporary frames, and inspection records in `/workspace/work/`, separate from final frames. Record inspection purpose, time, scene version, engine, resolution and quality settings, findings, and corrections; record purely numerical checks separately from actual image viewing, and do not compute or verify hashes.

Save the following records:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Truthfully record the Blender version, actual rendering device, execution and encoding methods, sources of self-created resources or caches, actual observational uses of the reference media, and confirmable execution evidence; do not infer that a particular GPU actually participated in rendering from a saved GPU mode.

### Final Verification

Before completion, reopen `scene.blend` and verify that all three-dimensional scenes in the finished video use Cycles and that dimensions, output scale, cameras, animation, resources, and final state are correct. Review segment by segment:

- Character count, persistent identities, and support and contact relationships match the reference video throughout.
- Limbs and body parts have correct ownership, with no extra limbs.
- Character locomotion and actions have necessary joint and center-of-mass changes.
- Spatial order, occlusion, and ground or obstacle interactions are continuous and free of interpenetration.
- All interval endpoints, key times, switches, darkening transitions, and the final-frame state conform to the reference video and this query.
- No fine geometry, original colors, textures, complex materials, or photographic appearance have been restored because of reference observation or close-up needs.

Fully decode `scene.mp4` and verify H.264 encoding, yuv420p pixel format, constant 24 frames/second, 1920×1080, 636 frames, relative timestamps, 26.5-second duration, and no audio track, and use actual rendering records to confirm that all final frames come from Cycles. Confirm that the source code can execute to rebuild the scene and that the manifest matches the actual implementation.

Completion records must truthfully list the inspection history, unconfirmed items, and limitations; do not record completion if incomplete.
