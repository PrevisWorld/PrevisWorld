## Production Task and Input Boundaries

Independently produce an **L2 basic geometric proxy white-model animation** of the scene in the reference video. Complete the proxy scene, animation, cameras, simple matte materials, basic lighting, necessary checks and repairs, and deliver the complete finished video, editable project, and source code that can independently rebuild the scene.

This case retains the persistent identities, visible counts, coarse proportions, spatial layout, support and contact, motion processes, camera shots, and all timing points for the objects in the scene. Represent the objects in the scene using combinations of boxes, spheres or ellipsoids, cylinders, cones, thin plates, and a small number of coarse curved surfaces, without pursuing the appearance of specific instances or category-specific fine contours. Do not restore details because of close-ups, ease of recognition, attractiveness, or being “more like the real object.”

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the contact sheet `/workspace/reference/sheet_full.jpg`; if a local time interval needs to be checked, `/workspace/resources/contact_sheet.py` may be used to generate a contact sheet. Use `/workspace/reference/reference.mp4` as the source of the scene content, timing, composition, motion, and spatial relationships; the representation granularity and appearance must follow the L2 requirements of this query. **Do not restore deleted colors, textures, materials, lighting and shading, or fine geometry based on the reference video; do not use reference frames or contact sheets as textures, backgrounds, projections, or compositing inputs, and do not package them into the project.** All output frames must be actually rendered from the three-dimensional proxy scene.

Do not read other cases, previous observation records, additional scene descriptions, or supplementary visual references, and do not ask the designer for supplementary visual materials. Use only procedural geometry and general-purpose production tools; do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services, and do not use preinstalled ready-made assets in place of proxy modeling for this case. Scripts, projects, animation caches, renders, and inspection records created during production for this case may be used; when taking over production, continue to follow the same query and these records. The actual working-directory mapping is provided by the execution context; operate only on this case’s scene and workspace.

Remove tiny equipment markings, ordinary text, trademarks, and decorations that have no role in events. Ignore platform watermarks, account text, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not substitute blank strips or color blocks to cover them. Ignore sound; do not read or transcribe the audio track, and do not add actions, people, or off-screen events based on sound; the final video has no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**, and all three-dimensional scenes in the finished video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic light and shade. Auxiliary colors are used to distinguish entities, and need not reproduce the colors in the original video; colors must be written into the material Base Color actually used for Cycles rendering, not only set as viewport display colors.

Do not create photorealistic metal, mirror reflections, refraction, wet highlights, subsurface effects, complex textures, volumetric steam, depth of field, motion blur, or detailed fluid simulation. Remove fine surface and appearance details; dynamic and secondary elements must still use coarse geometry to express their continuous extent, motion, and occlusion effects; do not delete events because the appearance is simplified.

## Finished Video Specifications and Timing Rules

The final video must have a width of **1280**, height of **720**, output scale of **100%**, constant **30 fps**, duration of **23.6 seconds**, and total frame count of **708**; the project range is **frames 1—708**.

Time t corresponds to frame `round(t×30)+1`, clamped to the first or last frame if it falls outside the range; the last frame begins at **23.567 seconds**. Produce according to the timing in the reference video; do not change the speed of the whole sequence, stretch it, or alter motion speed by changing the encoding frame rate.

Do not add fades, transition effects, extra shots, or unsupported camera movement.

## Cameras and Basic White-Model Lighting

Use only basic lighting to make the subjects, surfaces, and contacts readable, with clear layering between background and subjects. Do not reproduce warm-toned photography, metal reflections, shallow depth of field, or motion blur; express fast actions through actual displacement, rotation, and deformation. Retain basic dark contact areas to inspect overlap, landing, contact, and support between objects. No abrupt exposure changes, focus pulls, continuous dolly movement, or panning.

## Delivery, Inspection, and Records

Deliver the following four-item package in `/workspace/exports/`:

- **`generated.py`**: complete Blender Python source code that can be independently executed to rebuild the delivered scene, including procedural proxy geometry, animation, simple materials, basic lighting, camera switching, and generation or loading of necessary resources.
- **`scene.blend`**: reopenable, retaining the final animation, shot switching, materials, lighting, cameras, self-created resources, and necessary caches. Use packed resources, relative paths, or clearly rebuildable sources; do not depend on temporary files that will disappear, and do not include reference media.
- **`scene.mp4`**: the complete video actually rendered through Cycles from the final delivered project, encoded as **H.264, yuv420p, with no audio track**. Do not deliver only code, still frames, previews, or explanations.
- **`scene_manifest.json`**: valid JSON containing the following five main fields, with content matching the final actual implementation; do not enter unverified “inspection passed” conclusions:
  - `SCENE_TITLE`: case title and L2 proxy scene name.
  - `SCENE_SUMMARY`: summary of the final scene, subjects, and actions.
  - `SHOT_PLAN`: actual time intervals, frame ranges, cameras, and compositions of the shots.
  - `ENTITY_MANIFEST`: mapping of stable entities to actual project object names. Describe the coarse proxies and event-essential components; deleted appearance fields are not required.
  - `KEY_EVENTS`: key times and relationships for the main actions and state changes.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, and `get_viewport_screenshot` to assist viewing; full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used.

Choose the fastest method sufficient to answer the question according to the inspection purpose:

- Numerical and animation evaluation: check specifications, states at key times, object visibility, animation bindings, independent entities, contact, and support.
- Viewport or Workbench: check coarse volumes, layout, occlusion, object motion, and contact.
- EEVEE: may be used to quickly inspect auxiliary-color coverage and basic lighting trends.
- Necessary representative Cycles frames from the final project: confirm L2 matte materials, stable auxiliary colors, basic lighting, dark contact areas, and form readability; do not assess against the original's exact colours, textures and realistic materials or photographic effects.

Inspect the main action stages, both sides of every shot cut, and the final state; after focused repairs, recheck affected states, without requiring a full-video rerender for every adjustment. Quick previews cannot replace inspection of the Cycles finished video, and viewport screenshots cannot replace the formal video. Restore Cycles and the prescribed final specifications before final saving and rendering.

Place previews, temporary frames, and inspection records in `/workspace/work/`, separate from final frames. Record the purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs for every actual inspection, distinguishing numerical checks from visual checks. Record the inspection count according to what actually occurred, with no fixed upper limit; do not repeat inspections that add no new information, and do not calculate or verify hashes. The final video must not contain preview frames from other engines.

Save the following in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Truthfully record the actual Blender version, final Cycles engine, output dimensions and scale, frame rate, frame count, duration, device configuration, evidence of final rendering and encoding runs, actual inspection count, sources of self-created resources, failures, limitations, and unconfirmed items. Use of reference media must be recorded as observation and checking only, not incorrectly recorded as completely unread. Device configuration cannot serve as evidence of the device actually used or of successful rendering.

Animation and any necessary caches must be baked or explicitly rebuildable from source code, without depending on temporary callbacks that exist only in the current process. Before completion, reopen `scene.blend`, inspect cameras, animation, resources, Blender version, Cycles engine, and finished-video settings, and confirm that the source code can rebuild the scene. Fully decode `scene.mp4`, verify **1280×720, 100% output scale, constant 30 fps, 708 frames, 23.6 seconds, H.264, yuv420p, and no audio track**, and combine this with actual rendering records to confirm that the final video comes entirely from Cycles, with no preview frames mixed in.
