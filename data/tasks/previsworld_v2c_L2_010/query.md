# Production Request: Four-Axle Dropside Truck with a Truck-Mounted Crane in an Open-Air Vehicle Yard—L2 Basic Geometric Proxy White Model

Independently complete an editable, replayable Blender three-dimensional scene, including L2 proxy modeling, simple matte materials, basic lighting, cameras, animation, necessary inspections and repairs, and a complete final video. The target level is **L2: Basic Geometric Proxy White Model**.

The subject is the same four-axle cab-over truck: a tall, wide cab at the front, a folded crane immediately behind the cab, and an empty, long dropside cargo bed at the rear. Represent the subject and environment using boxes, ellipsoids, cylinders, thin plates, and a small number of coarse rod members, retaining counts, rough proportions, four-axle positions, assembly ownership, openings, supports, occlusions, the driving sequence, and camera relationships. At the beginning, the truck actually approaches and passes the camera, then parks, after which the camera presents the whole vehicle, cargo bed, folded crane, rear frame, side panels, and front from multiple angles.

This task is neither a detailed vehicle model nor an instance replica with only a reduced polygon count. Do not restore brand lettering, fine body contours, honeycomb hole arrays, tire tread, bolts, hydraulic fittings, dense piping, embossed panel patterns, fabric textures, stains, or realistic materials because of close-ups, ease of recognition, visual appeal, or being “more like the real object.” The basic geometry must correctly carry the spatial and event relationships; it cannot be replaced by arbitrarily placed bounding boxes.

## Inputs, Resources, and Audio Boundaries

The actual working-directory mapping is provided by the execution context. The executor will receive the reference video `/workspace/reference/reference.mp4` with the task, along with the contact sheet `/workspace/reference/sheet_full.jpg`; if necessary, `/workspace/resources/contact_sheet.py` may be used to generate contact sheets for specified time intervals. Use the reference video `/workspace/reference/reference.mp4` (and contact sheets) as the source of the scene content, timing, composition, actions, and spatial relationships; **the representation granularity and appearance must follow the L2 requirements of this query**. Do not restore colors, textures, materials, lighting and shading, or fine geometry removed at this level because of the reference video, including markings, fine perforated grilles, screws, precision mechanisms, as well as facial features, fingers, clothing folds, hair strands, decorations, and so on.

All final output frames must actually be rendered from the three-dimensional scene. Do not use reference frames or contact sheets as textures, backgrounds, projections, or compositing inputs, and do not package them into the project. When the reference video and the L2 representation rules in this query differ, the L2 rules in this query take precedence. Do not read other cases, additional design descriptions, other observation histories, or supplementary visual references, and do not ask the designer for supplementary visual information. Scripts, projects, previews, and inspection records created during production of this case may be used.

Use only procedural basic geometry and general-purpose tools; do not search for, download, or obtain ready-made models, textures, HDRI, material packs, or videos through external generation services, and do not bypass these restrictions through screenshots, browser caches, third-party downloading, or similar methods. Self-created resources and necessary caches must be saved with the project, and their sources must be recorded truthfully; do not invent invisible internal structures or off-screen components.

Remove ordinary text, brands, URLs, trademarks, warning labels, numbered circular plates, decorative graphics, and reflective stripes from the scene. If the boxes, posts, vehicle bodies, or beams and panels to which they are attached still carry volume, support, or occlusion relationships, retain the carriers' coarse geometry; do not replace them with new text, symbols, or blank labels. Ignore unrelated overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not cover them with blank strips or color blocks.

Ignore audio, do not read or transcribe the reference audio track, do not infer actions or off-screen content from sound, and do not create dialogue, music, or sound effects. The final video must have no audio track.

## Final Specifications, Tools, and Deliverables

Use **Blender 4.5.3 LTS**. **Rendering and final export of the white-model video must use the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles.

- Output width **1280**, height **600**, at one hundred percent output scale.
- Constant **30 frames/second**.
- Duration **37 seconds**, totaling **1110 frames**.
- The project range is frame **1 through frame 1110**.
- Time t corresponds to frame **round(t×30)+1**, clamped to the project range.
- The start time of the last frame is **36.967 seconds**.
- Do not change the overall speed, stretch the duration, or merely relabel the encoded frame rate. Cuts must fall on integer frame boundaries, preserving the action durations and shot rhythm shown in the reference video.

The execution environment provides Blender MCP, with the service name **blender**. `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist with viewport inspection; full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's project.

Deliver in `/workspace/exports/`:

- **`scene.mp4`**: The complete video actually rendered from the delivered project through Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- **`scene.blend`**: The final project that can be reopened, retaining the final animation, cameras, simple matte materials, basic lighting, self-created resources, and necessary caches, without depending on temporary files that will disappear.
- **`generated.py`**: Complete Blender Python source code that can execute independently and rebuild the delivered scene; the animation cannot depend only on temporary state in the current process.
- **`scene_manifest.json`**: Valid JSON containing five main fields. `SCENE_TITLE` records the L2 scene title; `SCENE_SUMMARY` records the proxy scene, subject, and main actions actually implemented; `SHOT_PLAN` records the actual shot time intervals and cameras; `ENTITY_MANIFEST` records the correspondence between stable entities, necessary coarse proxy components, and actual object names in the project; `KEY_EVENTS` records key event times and contact and support relationships. The content must be consistent with the final project and video; appearance fields are not required, unverified “inspection passed” conclusions must not be entered, and action subdivisions within the same shot must not be incorrectly recorded as cuts.

Store previews, temporary frames, logs, and inspection materials in `/workspace/work/`. Save the following there:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

## I. Shared Conventions for L2 Materials, Lighting, and Cameras

Use simple matte materials throughout the scene, with white, light gray, and a small amount of stable auxiliary colors to distinguish the subject, components, or background entities. Auxiliary colors must not reproduce the reference video's original colors and must not change between shots. Colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.

Basic lighting only needs to ensure that volumes, gaps and spatial relationships are readable; do not replicate sunny-day exposure, metallic highlights, reflections, refractions, galvanized mottling, or precise cast shadows. Textures, complex transparency, volumetric effects, depth of field, motion blur, lens flare, or detailed simulation are not required. The sky may use a simple world background; do not use reference images or environment images.

Retain the framing, camera angles, and perspective relationships shown in the reference video. Keep the main subject and middle-distance background readable; do not use strong blur to conceal missing structures. Camera movement must be smooth, retaining the original slight changes in viewing angle; do not add shake, subtitles, glare, fades, or transition effects. Near-to-far size changes must be expressed through perspective cameras and actual positions, not replaced by orthographic projection, incorrect scaling of the subject, or incorrect translation.

## II. Inspection, Repairs, and Final Rendering Requirements

Choose the fastest effective method according to the inspection purpose:

- Numerical and animation evaluation: verify final specifications, frame mapping, subject motion and states, camera paths, and necessary contacts.
- Viewport or Workbench: verify rough proportions, composition, background identities, occlusions, structural gaps, component positions, and motion.
- EEVEE: may be used to inspect simple color-block coverage and basic lighting trends, but not as evidence of the final Cycles white-model appearance.
- Necessary Cycles sample renders: confirm the final project's matte materials, auxiliary colors, basic lighting, and form readability. After completing a consolidated repair pass, recheck the affected states, then perform final rendering through Cycles; do not rerender the whole video after every adjustment.

Representative states should cover the key shots, actions, and the final state; inspect both sides of every cut. Verify that cameras do not pass through solid structures and that key occlusion, support, and gap relationships are preserved.

Truthfully record inspection purposes, times, scene versions, engines, resolutions, quality settings, findings, and repairs. Record numerical inspections and visual inspections separately; do not record unseen images as inspected, do not calculate or verify hashes, and do not prescribe a fixed number of inspection rounds in advance.

Store final frames separately from preview frames; preview frames must not be mixed into the final video. Restore Cycles and all prescribed specifications before final saving and rendering; the viewport cannot replace the finished video.

Before delivery, reopen `scene.blend` and verify the actual Blender version, final Cycles engine, dimensions, one hundred percent output scale, frame rate, 1110-frame range, cameras, and animation evaluation. Fully decode `scene.mp4` and verify H.264, yuv420p, no audio track, frame count, timestamps, 37-second duration, and the start time of the last frame; confirm through actual execution and rendering records that preview frames from other engines have not been mixed into the final video.

Record the actual equipment, execution and rendering evidence, self-created resource sources, and actual number of inspections. Truthfully mark unknown, failed, and unconfirmed items; do not write complete when unfinished. The V2C input record must state that reference media were used as the source of the scene content and for verification, not as rendering assets.

The final project, source code, Manifest, and finished video should all follow the L2 granularity of this query: retain facts, actions, timing, space, and cameras, without restoring realistic appearance or fine structures because of the reference video or close-ups.
