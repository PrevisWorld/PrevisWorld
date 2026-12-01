## Production Task and Input Boundaries

Please use **Blender 4.5.3 LTS** to independently complete the **L2 basic geometric proxy white model** for the scene in the reference video: build the necessary editable proxies; complete the animation, cameras, basic matte materials and lighting, inspection and repairs, and the full finished video; and save a project that can be replayed and independently rebuilt.

This task is neither a reproduction of specific object appearances nor a low-poly model that retains detailed category-specific styling. The subject should be represented by boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations. Retain rough proportions, ground contact, structural divisions, necessary openings, support connections, occlusion, each shot's composition, and action timing; remove paint finishes, textures, trademark text, and other fine details not required for the events. **Do not restore fine geometry or appearance removed by this query because of close-ups, visual appeal, or making it “more like the real object.”**

The reference video `/workspace/reference/reference.mp4` and contact sheet `/workspace/reference/sheet_full.jpg` are the source of scene content, timing, composition, actions, and spatial relationships; the actual working-directory mapping is provided by the execution context. When needed, `/workspace/resources/contact_sheet.py` may be used to generate contact sheets for specified time periods to help confirm shot pacing. **The representation granularity and appearance must follow this query's L2 requirements; do not use the reference video to restore colors, textures, materials, lighting and shadows, or fine geometry removed at this level.**

All output frames must be actually rendered from a three-dimensional scene. Do not use the reference video, reference frames, or contact sheets as textures, backgrounds, projections, or compositing inputs, and do not package them into the project. Where the reference video is unclear, retain that uncertainty; do not invent structures or events based on general knowledge of the objects.

Use only procedural geometry and general-purpose production tools; do not read other cases, other design observations, or additional scene descriptions, do not request supplementary visual information from the designer, and do not obtain models, textures, images, videos, or supplementary visual references through external asset searches, downloads, or generation services. Do not download color, normal, roughness, displacement, HDRI, environment maps, or material packs, and do not obtain them indirectly through webpage screenshots, browser caches, or third-party services. Scripts, projects, necessary caches, and inspection records created during production of this case may be used; necessary resources must be saveable with the project or rebuildable from source code, and their sources must be recorded.

Remove all text, trademarks, and decorative patterns from objects in the scene. Retain necessary rough thin blocks that serve placement, composition, or occlusion functions, but do not create glyphs, and do not restore removed content through substitute text, symbols, or letter-shaped small blocks. Ignore unrelated overlays such as platform watermarks, account names, added captions, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks used as coverings.

Any title graphic external to the scene must not be reconstructed; retain only a clean background and the original duration for such segments. Ignore sound, do not read or transcribe the audio track, and do not use sound to supplement visual facts; the final video must have no audio track.

**Cycles must be used to render and finally export the white-model video.** All three-dimensional scenes in the finished video and the delivered project must use Cycles. Intermediate viewport, Workbench, EEVEE, or low-cost Cycles previews may be used according to inspection needs; the finished video must not include preview frames from other engines, and viewport screenshots cannot replace the finished video.

## Finished-Video Specifications, Tools, and Deliverables

- Image width **1280**, height **720**, output scale **100%**.
- Constant **30 frames/second**, video-track duration **52 seconds**.
- Total frame count **1560**, project range **frames 1–1560**.
- Time t corresponds to **frame round(t×30)+1**; values outside the range are clamped to the project's first and last frames.
- The last frame starts at **51.967 seconds**.
- Preserve action and shot pacing according to the reference video; do not globally change speed or stretch the video, and do not change the duration solely by modifying the encoding frame rate. Hard cuts must fall on integer frame boundaries.
- The final video must use **H.264, yuv420p, no audio track**.

The execution environment provides Blender MCP, with the service name **blender**. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are governed by the runtime tool definitions. Connect only to this case's scene; do not inspect other concurrent cases. Blender CLI and FFmpeg may also be used for production, rendering, encoding, and inspection.

Deliver the following four items in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the final delivered scene, including necessary proxy geometry, animation, resource generation, and render organization.
- `scene.blend`: A reopenable file saving the final proxies, animation, cameras, basic lighting, and matte materials. Necessary resources must be packaged, use relative paths, or be explicitly rebuildable, without depending on temporary files that will soon be deleted.
- `scene.mp4`: The complete video actually rendered through Cycles from the delivered project; delivering only still frames, code, or explanations is not acceptable.
- `scene_manifest.json`: Valid JSON containing the following five top-level fields, with content consistent with the final implementation:
  - `SCENE_TITLE`: L2 scene title.
  - `SCENE_SUMMARY`: Summary of the subject's rough proxies, scene, and actions.
  - `SHOT_PLAN`: Actual shot time intervals, cameras, and shot changes, including hard cuts within intervals.
  - `ENTITY_MANIFEST`: Correspondence between entities and necessary rough components and the project's actual object names; fields for removed colors, textures, trademarks, or fine structures are not required.
  - `KEY_EVENTS`: Key event times and the relationships among contact, support, opening, and shot states.

Do not enter unverified “pass” conclusions, and do not substitute the manifest for actual inspection.

Place temporary frames, previews, script execution logs, and inspection records in `/workspace/work/`. This directory must contain `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording actual versions, devices, execution and encoding evidence, inspection history, resource sources, and unconfirmed items.

## L2 Material, Lighting, and Camera Conventions

Use simple matte materials, stable auxiliary colors, and basic lighting for all subjects to distinguish entities and forms. Colors must be written into the material Base Color actually used for Cycles rendering, not only set as viewport display colors.

Do not reproduce real metallic paint, chrome plating, rubber textures, glossy-black reflections, glass refraction, light transmission through lamp covers, strip-shaped studio-light reflections, complex transparency, volumetric effects, depth of field, motion blur, or detailed simulation. Close-ups also show only rough proxies; do not restore text, trademarks, spokes, fine grilles, or fine piping.

Maintain moderate perspective and do not use extreme wide angles. All pullbacks, framing changes, and local composition changes must be accomplished by the camera, not by scaling or translating stationary subjects.

The transition from blurred to sharp in the reference video is a photographic appearance requirement that has been removed; retain the original viewing angle, pullback pacing, framing extent, and full duration of that segment, using a clearly readable L2 rough proxy, without adding substitute actions or material switches.

## Inspection, Repairs, and Completion Verification

First use numerical checks and actual animation evaluation to inspect specifications, cameras, cuts, and support relationships; do not claim that animation is valid merely because keyframe curves exist. Check actual object states at multiple times to ensure valid support connections, reasonable occlusion, and no floating or interpenetration.

Choose the fastest effective inspection method for each issue:

- **Numerical checks and animation evaluation**: Check frame range, time mapping, camera positions and movement, object states, and ground-contact relationships.
- **Viewport, Workbench, or low-cost animation previews**: Check rough proportions, object placement, structural divisions, composition, camera pacing, visibility relationships, poses, occlusion, and cuts.
- **EEVEE or material previews**: May be used to check auxiliary-color coverage and basic light/dark trends, but cannot replace final Cycles sample renders.
- **Necessary representative Cycles frames**: Confirm actual material Base Color, L2 matte appearance, form readability, contact shadows, and spatial depth. Acceptance does not require the original video's paint finishes, reflections, text, or fine structures.

After consolidated repairs, recheck only affected portions; do not rerender the entire video for every adjustment, do not repeat checks that provide no new information, and do not calculate or verify hashes.

For each inspection, record the purpose, viewed times, scene version, engine, resolution and key quality settings, actual findings, and repairs in `/workspace/work/review_rounds.json`; record numerical checks and visual checks separately. Images that have not been generated or viewed do not count as completed inspections. Save preview frames separately from final frames, and do not let temporary engines or temporary specifications contaminate the final project.

Before final saving and rendering, restore and verify that all three-dimensional scenes in the finished video use **Cycles, 1280×720, 100% output, 30 frames/second, frames 1–1560**. Actual device use must be based on available devices, execution evidence, and render logs; do not treat a saved GPU mode as proof that the device actually participated in rendering.

After completion:

1. Reopen `scene.blend` and check the actual Blender version, Cycles engine, cameras, matte materials, animation, resources, and final specifications.
2. Verify that `generated.py` is executable and can independently rebuild the delivered scene.
3. Fully decode `scene.mp4` and check **H.264, yuv420p, no audio track, 1280×720, constant 30 frames/second, 1560 frames, 52 seconds duration**, and timestamp continuity.
4. Use actual render records to confirm that the entire finished video comes from Cycles, without preview frames from other engines, reference media, unrelated overlays, or removed text and trademarks mixed in.
5. Check that the manifest's five fields agree with the project's actual objects, shot times, key events, and contact and support relationships.

`production_done.json` records actual completion status, the real Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, real inspection history, this query's L2 input boundaries, reference-media use, and actual limitations; do not write complete if unfinished.

`production_environment.json` records confirmable software, devices, execution and render-encoding methods, directory mappings, actual random seeds, and resource sources for this case; do not guess unknown matters. Finally, truthfully report delivery paths, technical results, inspection history, and unconfirmed limitations.
