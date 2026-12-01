## Production Request and Input Boundaries

Please independently complete this case’s **L2 basic geometric proxy scene, animation, cameras, inspection and repairs, and complete finished video** in **Blender 4.5.3 LTS**. Use boxes, spheres or ellipsoids, cylinders, cones, thin panels, and simple combinations to represent the people, props, and environment in the reference video. Prioritize preserving subject counts and persistent identities, coarse proportions, spatial layout, grips and support, occlusion, action phases, camera relationships, and all time intervals, without pursuing instance-specific appearance or category-specific fine contours.

Characters use featureless head volumes, torso and pelvis blocks, segmented limbs, and hand and foot blocks. Locomotion and body actions must include the necessary joint, center-of-mass, and contact changes, rather than merely translating a rigid whole. Outer garments and handheld props retain only coarse structures that affect silhouette, occlusion, and large-scale motion. Do not restore facial features, mouths and eyes, teeth, finger details, hair strands, beards, tattoos, clothing folds, clothing layers, accessories, decorations, embossed leather, or fine mechanical structures because of close-ups, ease of recognition, visual appeal, or making something “look more like the real object.”

The reference video `/workspace/reference/reference.mp4` and contact sheet `/workspace/reference/sheet_full.jpg` are the source for the scene content, timing, composition, actions, and spatial relationships; the actual working-directory mapping is provided by the execution context. If needed, `/workspace/resources/contact_sheet.py` may be used to generate contact sheets for specified time intervals. **The representational granularity and appearance are governed by this query’s L2 requirements; do not restore colors, textures, materials, lighting and shading, or fine geometry removed at this level based on the reference video. Do not use reference frames or contact sheets as textures, backgrounds, projections, or compositing inputs, and do not package them into the project. All output frames must be actually rendered from the three-dimensional proxy scene.**

Use only procedural geometry and general-purpose tools. Do not use local PBR material packs, MPFB detailed human bodies, or other ready-made models to restore appearance; do not obtain models, textures, images, videos, or supplementary visual references from external asset searches, downloads, or generation services. Do not read other cases, previous automated observation records, or additional scene descriptions, and do not ask the designer for supplementary information. Scripts, projects, and inspection records created during this case’s production may be reused; necessary self-created resources and caches should be saved with the project and their sources recorded.

Remove surface labels, printed text, fine lettering, and graphic decorations on props, structures, clothing, and accessories; do not invent brands, names, text, or replacement symbols. Retain structures in the site as coarse solid silhouettes, without surface decoration. Ignore platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound, do not read or transcribe the audio track, and do not infer character identities, action outcomes, or off-screen events from sound. Remove lip movements and microexpressions while retaining the original head directions, body poses, and hold durations; the final video has no audio track.

## Exact Specifications, Tools, and Deliverables

### Finished Video and Timing Rules

The final video is:

- **1280×720**, at one hundred percent output scale.
- Constant **30 frames per second**.
- **45.4 seconds, 1362 frames**.
- Project frame range: **frame 1 through frame 1362**.
- Time t corresponds to frame **round(t×30)+1**, clamped to the project frame range.
- The final frame begins at **45.367 seconds**, and the complete video ends at **45.4 seconds**.

Schedule actions according to the timing in the reference video; do not change the overall speed or stretch the timeline, do not alter the encoding frame rate to reach the duration, and do not round the fractional-second ending to a whole second.

**The Cycles engine must be used to render and finally export the white-model video.** All three-dimensional frames of the final video and the delivered project use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish identities and forms; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Do not reuse the original clothing, prop, or environment colors from the reference video; realistic metal, glass refraction, wet reflections, textures, volumetric scattering, hair, depth of field, motion blur, optical glare, or detailed fluid and cloth simulation are not required.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist with viewport inspection; full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Connect only to this case’s scene; do not inspect other concurrent cases.

### Deliverable Files

Deliver the following in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can run independently and rebuild the delivered scene, including proxy geometry, animation, cameras, materials, necessary resources, and render organization.
- `scene.blend`: The final project, which can be reopened, replayed, and edited, retaining the final animation, materials, basic lighting, cameras, and necessary resources and caches, without dependence on temporary files that will disappear.
- `scene.mp4`: A video actually rendered in full from the delivered project using Cycles, with **H.264 encoding, yuv420p pixel format, and no audio track**. Do not deliver only code, still frames, or previews.
- `scene_manifest.json`: Valid JSON containing the following five top-level fields, with contents consistent with the final project and video:
  - `SCENE_TITLE`: L2 scene title.
  - `SCENE_SUMMARY`: Summary of the actual proxy scene, subjects, and actions.
  - `SHOT_PLAN`: Actual shot time intervals, cut or continuity points, and camera relationships.
  - `ENTITY_MANIFEST`: Mapping between persistent entities and actual object names in the project, describing coarse proxies and components required for events.
  - `KEY_EVENTS`: Key times, action phases, and grip, contact, support, and occlusion relationships.

The Manifest does not require removed appearance fields; do not enter unverified “inspection passed” conclusions.

### Inspection and Records

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. Choose the fastest effective method for each inspection purpose:

- Numerical and animation evaluation: Check specifications, keyframes, paths, joints, persistent object identities, and contact timing.
- Viewport or Workbench: Check coarse silhouettes, composition, front-to-back occlusion, foot placement, palm and knee load-bearing, prop grips, and falling phases.
- EEVEE or other applicable previews: Check auxiliary-color separation and basic lighting tendencies.
- Necessary representative Cycles frames from the final project: Confirm matte proxies, auxiliary colors, basic light and shade, and form readability.

Inspect all major states, both sides of cuts, camera continuity points, and the final state, and consolidate repairs; do not rerender the entire video after every adjustment, and not all previews are required to use Cycles. Fast previews and the viewport cannot replace the final video or prove that the Cycles white-model appearance has been confirmed. Restore Cycles and all final specifications before final saving and rendering; the finished video must not contain preview frames from other engines.

Save:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Record inspection purposes, times, scene versions, engines, resolution and quality settings, actual findings, and repairs; record numerical inspections and visual inspections separately, and images that have not been viewed do not count as inspected. There is no fixed number of inspection rounds, and no hash verification is to be performed. Verify the actual Blender release version, final Cycles engine, dimensions, output scale, frame rate, frame count, and duration; truthfully record devices, rendering and encoding processes, resource sources, and limitations, and do not claim that a device actually participated in rendering based solely on saved GPU settings.

Reopen the final project and confirm that animation actually evaluates at multiple times, resources are available, and the source code can rebuild it. Fully decode `scene.mp4`, check its encoding, absence of an audio track, 1362 frames, constant 30-frame-per-second timing, timestamps, and duration, and use the actual rendering records to confirm that the finished video contains no preview frames. Truthfully record any items that are incomplete or unconfirmed.
