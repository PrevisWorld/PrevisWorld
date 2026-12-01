## Production Request and Input Boundaries

Please independently complete an **L2 basic geometric proxy white-model replication** of the scene in the reference video using **Blender 4.5.3 LTS**, including editable scene geometry, main subjects, animation, cameras, and simple matte materials and basic lighting. Complete the necessary checks and repairs, and deliver the complete finished video and a rebuildable project.

The L2 goal in this case is to represent the scene with boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations, not to continue reproducing detailed industrial models after reducing their polygon counts. Preserve the identities of the main subjects, rough proportions, equipment layout, spatial connectivity, supports and connections, front-to-back layering, occlusion, joint motion, production rhythm, and camera cuts. Remove instance colors, textures, metallic reflections, trademarks, tiny labels, precision mechanical assemblies, and details that have no role in events. Do not restore stamped ribs, small holes, bolts, cable bundles, corrugations, fine bevels, or other detailed structures because of close-ups, visual appeal, or making things “more like real objects.”

**Rendering and final export of the white-model video must use the Cycles engine.** All three-dimensional scenes in the finished video and delivered project must use Cycles; all output frames must come from the three-dimensional proxy scene created for this case.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the full-video contact sheet `/workspace/reference/sheet_full.jpg`. Use the reference video `/workspace/reference/reference.mp4` as the basis for the scene content, timing, composition, motion, and spatial relationships; the provided contact sheet tool may be used to assist with checking the timing. **The representation granularity and appearance must follow this document’s L2 requirements; do not use the reference video to restore colors, textures, materials, lighting and shading, or detailed geometry already removed at this level. Do not use reference frames or the contact sheet as textures, backgrounds, projections, or compositing inputs, and do not package them into the project. When the reference video conflicts with this document’s L2 requirements and specifications, this document takes precedence.**

Do not read other cases, old observation records, or additional scene descriptions; do not request supplementary visual materials from the designer; do not obtain ready-made models, textures, videos, or additional visual references from external asset searches, downloads, or generation services. Use only procedural basic geometry, simple materials, basic lighting, and general-purpose production tools; scripts, projects, and inspection records created during production for this case may be used. The actual working-directory mapping is provided by the execution context.

Remove trademarks, equipment text, illegible small labels, decorative bands, indicator-light details, and graphics on no-entry signs within the scene; existing control cabinets, monitors, and sign carriers may be merged into coarse blocks or small plates occupying the corresponding positions, without creating text or interfaces. Ignore platform watermarks, accounts, added subtitles, stickers, and prompts: do not model, texture, or composite them, and do not replace them with blank strips or color blocks that conceal them. Ignore sound, do not read or transcribe the audio track, and do not use sound to add manufacturing facts; the final video must contain no audio track.

## Finished-Video Specifications, Tools, and Deliverables

The finished video must be **1280 × 720, 100% output scale, constant 30 fps, 13.8 seconds, 414 frames**, with the project range set to **frame 1 through frame 414**. Time t corresponds to **frame round(t×30)+1**, clamped to the project frame range; the start time of the final frame is **13.767 seconds**.

Do not change the speed of the entire video, stretch the image, alter the rhythm by relabeling the frame rate, or fill out the duration with repeated still frames.

The execution environment provides Blender MCP, with the service name **blender**. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify scenes, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; the complete names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case’s scene and working directory.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: A video actually rendered in full with Cycles from the final project, encoded as H.264, with yuv420p pixel format and no audio track.
- `scene.blend`: The final project, which can be reopened and replayed, retaining proxy geometry, cameras, animation, materials, lights, and necessary self-created resources and caches; all finished-video scenes must use Cycles.
- `generated.py`: Complete Blender Python source code that can run independently and rebuild the delivered scene; it must not consist merely of fragments or depend on temporary state in the current session.
- `scene_manifest.json`: Valid JSON containing the following five main fields, with content consistent with the final project and video:
  - `SCENE_TITLE`: Records the L2 proxy scene title.
  - `SCENE_SUMMARY`: Records a summary of the actual proxy scene, actions, and final state.
  - `SHOT_PLAN`: Records the actual shot time intervals, exact cut frames, and cameras.
  - `ENTITY_MANIFEST`: Maps persistent entities and necessary moving parts to object names that actually exist in the project, describing their coarse proxy composition, ownership, and connections; removed appearance fields are not required.
  - `KEY_EVENTS`: Records key event times and relationships involving contact, support, release, clearance, and conveyance.
  
Do not enter unverified “pass” conclusions.

Place previews, temporary frames, inspection images, and logs in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording software versions, devices, actual rendering and encoding methods, inspection versions, resource sources, findings, and repairs. The completion record should describe how the reference media were actually used, as well as any unconfirmed items; do not fabricate evidence of device participation in rendering or of passed checks.

### Inspection and Final Rendering

First use numerical checks and animation evaluation to verify specifications, camera cuts, object positions, connections, support relationships, and motion. Silhouettes, layout, occlusion, and motion may be examined using the viewport, Workbench, fast EEVEE, or Cycles representative frames according to the purpose of the check.

After consolidated repairs, use the necessary **Cycles representative frames** from the final project to confirm simple matte materials, auxiliary colors, basic lighting, and readability of coarse forms; reproduction of metallic reflections, detailed cable appearance, depth of field, motion blur, or photographic lighting and shading is not required. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.

For each inspection, record its purpose, time, version, engine, resolution, and quality settings, and recheck the affected parts; rerendering the entire video after every adjustment is not required. Inspections should cover the main states, key occlusions, key actions and transitions, both sides of each camera cut, and the final state. Restore Cycles and the formal specifications above before final saving and rendering; preview frames must not be mixed into the finished video, and the viewport cannot substitute for the finished video.

Before delivery, reopen the project and verify the actual Blender version, Cycles settings for all finished-video scenes, dimensions, output scale, frame rate, frame range, and animation evaluation. Fully decode `scene.mp4` and verify **414 frames, 13.8 seconds, constant 30 fps**, encoding, pixel format, and absence of an audio track, and use actual rendering records to confirm that the finished video contains no preview frames from other engines. Confirm that the script can rebuild the scene, that resources do not depend on temporary files that will be deleted, and that the manifest is synchronized with the actual implementation. Truthfully record any incomplete or unconfirmed parts.
