# Two-Phone Partial Proxies and a Single-Phone Floating Rotation Showcase

## Production Task and Input Boundaries

Please use **Blender 4.5.3 LTS** to independently complete an editable **L2 basic-geometry proxy white-model scene**, animation, cameras, necessary checks and repairs, and the complete video. Use a small number of basic geometric shapes, such as boxes, thin plates, and cylinders, and simple combinations to express the subjects' coarse volumes, main structural features, attachment relationships, and motion in the reference video. Focus on preserving the number of subjects, coarse proportions, spatial relationships, composition, action sequence, motion rhythm, shot transitions, and the final state, without reproducing the detailed appearance of specific instances.

**The white-model video must be rendered and finally exported using the Cycles engine.** All frames of the final video and all three-dimensional scenes in the delivered project must use Cycles; the corresponding engine in Blender 4.5.3 LTS is `CYCLES`. Translation, scaling, or deformation of static product images must not replace three-dimensional scenes and animation.

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the full-video contact sheet `/workspace/reference/sheet_full.jpg`; contact-sheet tools provided by the environment may also be used to inspect local time intervals. The reference video `/workspace/reference/reference.mp4` is the basis for the scene's timing, composition, actions, and spatial relationships. **The representation granularity and appearance must follow this query's L2 requirements; colors, textures, materials, lighting and shadows, or detailed geometry removed at this level must not be restored based on the reference video. Reference frames or contact sheets must not be used as textures, backgrounds, projections, compositing inputs, or packaged into the project. If the reference video conflicts with the query, the query takes precedence.**

Use only procedural geometry and general-purpose tools. Do not read other cases, design observation histories, or additional scene descriptions; do not request supplementary visual information from the designer; and do not obtain ready-made models, textures, images, videos, or supplementary visual references from external asset searches, downloads, or generation services. Do not download or indirectly obtain color, normal, roughness, or displacement maps, HDRI, environment maps, or material packs. Scripts, projects, proxy geometry, renders, necessary caches, and inspection records generated independently during production of this case may be used; documentation in `/workspace/resources/` may be consulted to learn about preinstalled general-purpose tools, but this must not be used to introduce assets or appearance details beyond this document's requirements.

Remove ordinary body text and trademarks; do not create replacement lettering, symbols, or brand-colored blocks. Ignore platform watermarks, account text, added captions, graphic markers, stickers, and interface-style overlays; do not reconstruct or composite them, and do not substitute blank bars or color blocks to cover them. Ignore sound, do not infer additional visual facts from the audio track, do not create dialogue, music, or sound effects, and deliver the final video without an audio track.

**Do not restore detailed contours, lens optical structures, lens-ring layers, tiny holes, side buttons, seams, decorations, text, textures, or realistic materials because of close-ups, attractiveness, ease of recognition, or being “more like the real object.”** This task is not a detailed product model with a reduced polygon count, but a basic-geometry proxy carrying the existing composition and motion relationships.

## Final Video Specifications, Tools, and Deliverables

- The final output is **1280 × 720**, at **100%** output scale, with a constant **24 fps**.
- The project timeline runs from frame **1 through frame 436**, totaling **436 frames**.
- The duration is **436/24 seconds, approximately 18.1667 seconds**; the final frame starts at **18.125 seconds**.
- Time t corresponds to frame `round(t×24)+1`, with event placement restricted to frames 1 through 436. The final state is reached at frame 436.
- Do not change the overall speed or stretch the video, and do not merely change the encoding frame rate to meet the specifications.

The execution environment provides Blender MCP, with the service name **blender**. **get_scene_info** may be used to query this case's scene, **execute_blender_code** to create or modify proxy models, animation, materials, cameras, and basic lighting, and **get_viewport_screenshot** to obtain auxiliary viewport screenshots; full names, prefixes, and parameters follow the runtime definitions. Blender CLI and FFmpeg may also be used.

Deliver the following four items in `/workspace/exports/`:

- **scene.mp4**: The complete video actually rendered through Cycles from the final delivered project, with H.264 encoding, yuv420p pixel format, and no audio track. Delivering only code, still frames, or explanations is not acceptable.
- **scene.blend**: A reopenable project retaining the final proxy scene, animation, matte materials, basic lighting, cameras, self-created resources, and necessary caches, without relying on temporary files that will disappear.
- **generated.py**: Complete Blender Python source code that can execute independently and reconstruct the delivered scene; animation and necessary caches should be reliably reconstructable, rather than relying only on temporary state in the current process.
- **scene_manifest.json**: Valid JSON containing the following five fields:
  - **SCENE_TITLE**: The L2 scene title actually used.
  - **SCENE_SUMMARY**: A summary of the proxy scene, subjects, and main actions actually implemented.
  - **SHOT_PLAN**: The time intervals, compositions, and camera relationships of the actual shots; action phases may be recorded within a continuous shot, but must not be described as additional shot cuts.
  - **ENTITY_MANIFEST**: The mapping between the scene entities and actual object names in the project, along with the ownership of their respective proxy components.
  - **KEY_EVENTS**: Key event times, shot transitions, states, attachments, and the final state.
  
Manifest content must match the final project and video; entity descriptions must use coarse proxy language, do not require removed appearance fields, must not contain unverified “pass” conclusions, and must not introduce independent appearance accessories.

Place previews, temporary frames, and inspection records in `/workspace/work/`. Save:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Choose the fastest effective method for each inspection purpose: numerical and animation evaluation for verifying specifications, timing, poses, and attachments; viewport or Workbench for inspecting coarse volumes, composition, cropping, occlusion, and motion; EEVEE may be used for auxiliary checks of stable color blocks and basic lighting; necessary Cycles sample renders from the final project for confirming the actual matte materials, auxiliary colors, basic light and dark values, and shape readability. Do not restore acceptance requirements for metallic reflections, lens glass, detailed shadows, or photographic quality.

Before completion, checks should cover the necessary states across the opening, shot transitions, key intermediate poses, and the final section, with necessary representative Cycles frames confirming the final L2 white-model presentation. After consolidated repairs, recheck affected portions, then render the complete final video; rerendering the entire video after every adjustment is not required. The viewport cannot substitute for the finished video.

Store preview and final frames separately; temporary settings from other engines must not contaminate the delivered project, and preview frames must not be mixed into the final video. Before final saving and rendering, restore Cycles and all final specifications above. Accurately record each inspection's purpose, time, scene version, engine, resolution and key quality settings, findings, and repairs; record numerical checks and visual checks separately, without a fixed number of inspection rounds, and do not calculate or verify hashes.

Finally, reopen the project and verify the actual Blender version, Cycles settings for all final-video scenes, dimensions, output scale, frame rate, frame count, cameras, and animation evaluation, and fully decode `scene.mp4` to verify encoding, pixel format, absence of an audio track, 436 frames, timestamps, and duration. Use actual render records to confirm that the final video contains no preview frames from other engines. Record the actual devices, evidence of execution and rendering/encoding, sources of self-created resources, and the actual use of reference media; truthfully record unknown device information, unconfirmed items, and failures, and do not write complete if unfinished.
