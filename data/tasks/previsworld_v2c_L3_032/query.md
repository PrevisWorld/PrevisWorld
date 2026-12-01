## Production Request and Input Boundaries

Independently complete an editable three-dimensional animation of the scene in the reference video in Blender 4.5.3 LTS, targeting **L3 detailed geometric clay modeling**. Complete character and architectural modeling, rigging, animation, cameras, simple matte materials, basic lighting, necessary checks and repairs, and the full video, and save a project that can be reopened, replayed, and independently rebuilt from source code.

Preserve each character’s proportions, specific face shape, head silhouettes, solid hair tufts, clothing layers, palm and finger movements, footwear construction, and the architectural structures and divisions shown in the reference video. Generic heads, uniform bodies, heads without facial features, hand blocks, or a small number of basic geometric proxies must not be used as substitutes. Do not restore realistic fur, fine textures, the original footage’s color scheme, gloss, emission, mirror images, or photographic effects.

The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the full-video contact sheet `/workspace/reference/sheet_full.jpg`; use the reference video as the source of the scene content, timing, composition, movements, and spatial relationships. **Representation granularity and appearance must follow the L3 requirements in this query; colors, textures, materials, and lighting effects removed at this level must not be restored based on the reference video. Reference frames or the contact sheet must not be used as textures, backgrounds, projections, or compositing inputs, and must not be packaged into the project. All output frames must be actually rendered from the three-dimensional scene.**

Do not read other cases, previous observation histories, external ready-made assets, or additional visual references; do not ask the designer for supplementary visual information; and do not call external asset search, download, or generation services. Use only procedural geometry and general-purpose tools to produce this case; general-purpose tools preinstalled in the execution environment and listed in the documentation under `/workspace/resources/` may be used, but ready-made characters, buildings, textures, HDRI, environment maps, or material packs must not be introduced. Scripts, projects, necessary caches, renders, and inspection records created during production of this case may be used; when taking over the work, continue based on the same query and these records. The actual working-directory mapping is provided by the execution context.

This case has no clear scene text that needs to be reproduced. Do not transcribe brands, trademarks, or ordinary decorative text. Ignore unrelated overlays such as platform watermarks, accounts, added subtitles, bullet comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound; do not read or transcribe the audio track, do not supplement actions or off-screen events based on sound, and do not produce dialogue, music, or sound effects. The final video contains no audio track.

**The Cycles engine must be used to render and finally export the clay-model video**. All three-dimensional scenes in the final video and the delivered project must use Cycles.

## Final Video Specifications and Deliverables

- Image width **1920**, height **1080**, output scale one hundred percent.
- Constant **30 frames/second**, duration **11 seconds**, total frame count **330**; the project uses frames **1 through 330**.
- Time t corresponds to frame round(t×30)+1; when outside the range, clamp to frames 1 through 330. The start time of the last frame is **10.967 seconds**, or approximately 10.9667 seconds.
- Preserve the action timings in seconds and shot rhythm in the reference video; do not change the overall speed, stretch the timing, or merely change the encoding frame rate.

Deliver in `/workspace/exports/`:

- `scene.mp4`: the complete clay-model video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the final characters, rigs, animation, scene, simple matte materials, basic lighting, cameras, and necessary self-created resources and caches.
- `generated.py`: complete, independently executable Blender Python source code that can rebuild the delivered scene; it must not depend on temporary callbacks that exist only in the current process or on unrecoverable state.
- `scene_manifest.json`: valid JSON recording five main fields consistent with the final project and video.

In the Manifest, `SCENE_TITLE` records the clay-model scene title; `SCENE_SUMMARY` records a summary of the scene, characters, and their main actions; `SHOT_PLAN` records the actual shot time intervals, cameras, and camera movements; `ENTITY_MANIFEST` maps the scene entities to real object names in the project; `KEY_EVENTS` records key event times and relationships involving foot placement, support, contact, or release of contact. Describe the geometry, auxiliary colors, and actions actually implemented; there is no requirement to record removed fur materials, emission, reflections, or blur effects. Do not enter unverified conclusions of “checks passed”; update the manifest in sync after scene modifications.

Place temporary frames, previews, and logs in `/workspace/work/`; do not mix them into the final video. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording actual production, checks, the scope of reference observation, and runtime limitations.

## Clay-Model Representation and Persistent Spatial Relationships

### Unified Materials and Lighting

Use simple matte materials, stable auxiliary colors, and basic lighting to make the geometry clearly readable. Use simplified auxiliary colors for the respective character bodies to maintain identity recognition; for the remaining clothing, facial regions, and structural divisions, use a small number of stable light, dark, and contrasting auxiliary colors, without pursuing the reference’s exact color values or complete color scheme.

All auxiliary colors must be implemented in the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Preserve the main color-block boundaries that support recognition; do not create dense patterns, textures, PBR qualities, or micro-surface detail.

Use stable basic illumination to make faces, palms and fingers, spikes, garment hems, shoe soles, column bases, and window mullions clearly readable. Do not reproduce realistic backlighting, and the characters do not require the original footage’s rim lighting, highlights, or shadow gradients. Use a matte floor surface; reflections of characters or architecture are not required. Make foot support readable through real contact, poses, and basic contact shadows; do not add reflection duplicates or duplicate floor decorations.

Realistic reflection and refraction, volumetric scattering, emission that illuminates the environment, depth of field, motion blur, grain, or reproduction of the reference video’s shadows are not required. Keep the main geometric boundaries clear throughout the video.

## Production, Inspection, and Completion Verification

The execution environment provides Blender MCP, with the service name `blender`. Use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters follow the runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to this case’s scene; do not inspect other concurrent cases.

Choose the fastest method that can answer the question according to the inspection purpose:

- Use numerical evaluation to check frame count, timing, camera switching, whether movements actually take effect, foot support, and characters’ passing relationships. Read actual evaluated results at multiple times; do not assume the rig is effective merely because animation curves exist.
- According to the purpose, use the viewport, Workbench, fast EEVEE, or representative Cycles frames to check head silhouettes, clothing structures, formation, palms and fingers, foot placement, occlusion, and camera movement. The viewport, Workbench, and EEVEE may only assist preview inspections and cannot replace the final Cycles video.
- Material preview or EEVEE may be used to check auxiliary-color divisions and basic lighting trends, but must not be used as a basis for claiming that the final Cycles clay-model appearance has been confirmed. Finally, use necessary Cycles sample renders to check whether auxiliary colors are implemented in the actual rendering materials, whether matte materials and basic lighting make shapes readable, and whether geometry is recognizable in close-ups and multi-character views.
- Before completion, use necessary Cycles sample renders from the final project to confirm the characters' structural details, facial features, clothing and footwear components, the architecture’s main contours, camera clipping and solid boundaries during close transitions, and actual spatial relationships and occlusions. Do not conceal interpenetration with blur or dark surfaces.

Representative times should cover key poses, camera transitions, and the last-frame state in the reference video. The number of checks follows actual needs, with no fixed upper limit on rounds; not all previews are required to use Cycles, and the entire video is not to be rerendered after every adjustment. Fingers, fur-tuft silhouettes, shoe-upper components, sole grooves, eyes, and main relief must be reviewed at a resolution sufficient for recognition, not judged only from thumbnails.

For each inspection round, record the purpose, times, scene version, engine, resolution and quality settings, findings, and repairs in `review_rounds.json`; record numerical checks and visual checks separately. Images that have not been viewed do not count as completed inspections; do not repeat checks that provide no new information, and do not compute or verify hashes. Repair identified problems together, and truthfully retain unresolved items.

Save fast previews separately from final frames; preview frames must not be mixed into the final video, and temporary engines and settings must not contaminate the deliverables. Before final saving and rendering, restore all final-video scenes to Cycles and the specified final specifications, and verify the actual Blender version, 1920×1080, one hundred percent output, 30 frames/second, frames 1 through 330, the correct cameras, and final matte materials. Select and record the Cycles device backend and quality settings such as sampling after verifying support in the actual environment; do not introduce fixed sampling or denoising parameters. Verify participating devices that can be confirmed through real logs; do not infer that a GPU actually participated in rendering from GPU availability, viewport operation, or project settings.

Reopen `scene.blend` to check animation, cameras, resources, and final settings, verify the Blender version, Cycles engine, and final specifications, and confirm that `generated.py` can rebuild independently. Fully decode `scene.mp4`, check H.264, yuv420p, no audio track, dimensions, constant frame rate, 330 frames, timestamps, and an 11-second duration, and confirm from actual rendering records that all final frames were actually rendered by Cycles, without preview frames from other engines or unrelated overlays mixed in.

`production_environment.json` records actual software versions, confirmable devices, runtime and rendering/encoding methods, actual random seeds, and sources of resources generated for this case; do not guess unknown information. `production_done.json` records the true completion status, final engine, specifications, inspection history, the fact that references did not enter rendering or project resources, and limitations that remain unconfirmed. Truthfully retain failed or incomplete items; do not write unsubstantiated completion conclusions.
