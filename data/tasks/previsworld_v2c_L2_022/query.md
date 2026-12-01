## Production Task and Input Boundaries

Please use **Blender 4.5.3 LTS** to independently complete this case's editable **L2 basic geometric proxy white-model** scene, objects, environments, cameras, animation, necessary checks and repairs, and complete finished video for the scene in the reference video.

L2 uses boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations, preserving coarse proportions, entity counts, spatial layouts, motion, contact, occlusion, shots, and temporal relationships without reproducing the appearance of specific instances. **Do not restore fine surface details, internal component details, brand letterforms, or decorations because of close-ups, visual appeal, or making things “look more like real objects.”**

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the contact sheet `/workspace/reference/sheet_full.jpg`, as the basis for the scene content, timing, composition, actions, and spatial relationships; the actual working-directory mapping is provided by the execution context. **Representational granularity and appearance must follow this query's L2 requirements; do not restore colors, textures, materials, lighting and shading, or detailed geometry removed at this level because of the reference video. Do not use reference frames or the contact sheet as textures, backgrounds, projections, or compositing inputs, and do not package them into the project.**

Use only procedural geometry, simple matte materials, basic lighting, and general-purpose production tools. Do not read other cases, previous automated analyses, design observation histories, or supplementary visual references; do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services; do not ask the designer for supplementary visual information. Scripts, projects, procedural resources, and inspection records created during this case's production may be used; when taking over production, continue according to the same query and these materials from this case.

Remove brand text, model text, internal emblem patterns, ordinary characters, and decorative patterns from the objects and scene. If the physical carrier on which the original text or emblem appeared serves the composition of a detail shot, retain only a coarse block without text or patterns; do not invent replacement text or symbols. Ignore unrelated overlays such as platform watermarks, accounts, added brand graphics, subtitles, and stickers; do not produce them or replace them with blank strips or occluding color blocks. Ignore sound, do not read or transcribe the audio track, and do not infer visual facts from sound; the final video has no audio track.

Use only simple matte materials, stable auxiliary colors, and basic light-dark shading to distinguish entities, components, and spatial layers. Write auxiliary colors into the Base Color of the final Cycles materials; do not set only viewport display colors. Original object colors, original environmental colors, metal, mirror reflections, refraction, complex transparency, textures, volumes, depth of field, motion blur, photographic glare, or detailed simulation are not required. Original lights being switched on may be represented by light-colored matte surface blocks at the lamp positions; emission that illuminates the environment is not required.

## Exact Specifications, Deliverables, and Checks

**The white-model video must be rendered and finally exported using the Cycles engine.** All three-dimensional scenes in the final video and the delivered project must use Cycles; the final engine in Blender 4.5.3 LTS is `CYCLES`.

Keep the final video specifications as follows:

- Resolution: **1920 × 1080**.
- Output scale: **100%**.
- Constant frame rate: **30 frames/second**.
- Duration: **54 seconds**.
- Total frame count: **1620 frames**.
- Project frame range: **frame 1 through frame 1620**.
- Time t corresponds to frame **round(t × 30) + 1**; clamp to a valid frame if outside the range.
- Start time of the last frame: **53.967 seconds**.
- Arrange actions and integer-frame cuts according to the rules above; do not change the overall speed or stretch the timeline, and do not substitute relabeling the encoded frame rate for correct animation and rendering.

Deliver the following in `/workspace/exports/`:

- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene.
- `scene.blend`: reopenable and replayable, retaining the final proxy scene, animation, cameras, actual rendering materials, basic lighting, and necessary self-created resources and caches, without depending on temporary files that have disappeared.
- `scene.mp4`: the complete video actually rendered through Cycles from the delivered project, **H.264 / yuv420p, with no audio track**.
- `scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the title, `SCENE_SUMMARY` records a summary of the actual proxy scenes and actions, `SHOT_PLAN` records actual shot time intervals and cameras, `ENTITY_MANIFEST` records the correspondence between persistent entities, coarse proxies, and necessary components and the project's real object names, and `KEY_EVENTS` records key times and contact, support, and occlusion relationships. Update the contents to match the final implementation; removed appearance fields are not required, and do not enter unverified “pass” conclusions.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify scenes, animation, materials, and cameras, and `get_viewport_screenshot` to assist in viewing the viewport; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to this case's project, and do not treat device-configuration records as evidence of actual rendering use.

Choose the fastest effective checking method according to the purpose:

- Numerical and animation evaluation: check specifications, motion paths, part rotation, ground contact, position continuity during occlusion, and key states.
- Viewport, Workbench, or quick previews: check coarse proportions, layout, shot size, foreground-background layering, camera movement, and cuts.
- EEVEE: may assist in checking auxiliary-color layout and basic lighting trends.
- Necessary representative Cycles frames: confirm L2 matte materials, auxiliary colors, basic lighting, and form readability under the final engine.

Cover key states, contact, both sides of cuts, and the final state; consolidate repairs and recheck affected parts, then render the entire film officially. Not all previews are required to use Cycles, and do not rerender the entire film after every adjustment. Quick previews or the viewport cannot replace the final video or prove that Cycles appearance has been confirmed.

Place previews, temporary frames, and records in `/workspace/work/`, separate from final frames. Record the purpose, time, scene version, engine, resolution and quality settings, findings, and repairs for each check; record numerical checks separately from actual visual inspection, do not repeat checks that add no new information, and do not calculate or verify hashes. Restore Cycles and the final specifications above before final saving and rendering; `scene.mp4` must not contain preview frames from other engines.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Verify and record the actual Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, encoding, no-audio-track status, and actual device configuration; save confirmable evidence of actual rendering and encoding, sources of self-created resources, and the actual use of the reference video `/workspace/reference/reference.mp4` and `/workspace/reference/sheet_full.jpg` as the basis for the scene content without using them as textures, backgrounds, projections, or compositing inputs. Reopen the final project to check cameras and animation, confirm that the source code can rebuild it, and fully decode `scene.mp4` to verify technical specifications. Record actual limitations, unconfirmed items, and failures truthfully; do not write complete if unfinished.
