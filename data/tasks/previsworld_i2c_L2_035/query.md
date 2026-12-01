# CASE_ID: youtube_JBF_BCXQkxE_i2v

## 1. Target result

Independently produce an indoor domino chain-toppling **L2 basic geometric proxy clay model video**, completing the scene, animation, camera, checks and repairs, and final rendering deliverables. Represent each domino as an independent thin rectangular prism, and the floor as a plane or thin slab with the necessary large-tile divisions. Preserve the domino count and density, rough proportions, square spiral path, color-segment identities, initial toppled state, piece-by-piece contact, continuous wavefront, and camera pacing; do not reproduce the original materials, textures, reflections, fine bevels, or photographic appearance. The final target is the formally rendered final video for this task, with no subsequent video processing stage to supply missing content.

The scene contains only the floor and one large square spiral of dominoes. No people appear at any point, and no hands, feet, tools, or other triggering objects appear. The chain toppling continues from the outer black route, where it has already begun, passes through white, then yellow and green; the dark blue, light blue, purple, pink, orange, and red inner layers remain upright at the end. These color names identify persistent route identities and their sequence. Corresponding simple matte auxiliary colors may be used to distinguish them; matching the exact hue, saturation, brightness, or material of the input image is not required.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, preserve, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified here. Representation granularity and appearance follow the L2 requirements in this document. The input image must not be used to restore color reproduction, textures, materials, lighting effects, or fine geometry removed at this level. The first frame must also be actually rendered from the 3D scene; the input image must not be used as a texture, background, projection, or compositing input, or packaged into the project.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all 3D scenes in the final video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors.

The final video is 1280x720, landscape, at one hundred percent output scale, constant 30 fps, 14 seconds, totaling 420 frames, with the project range set to frames 1 through 420. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t x 30)+1, clamped to the valid output frames when outside the valid range; the last frame starts at 13.967 seconds, with an exact value of 419/30 seconds. The ending state must be achieved at frame 420, without changing the pacing by relabeling the frame rate, globally changing speed, or stretching the timeline.

There are no cuts, transitions, or audio tracks throughout. Do not read or transcribe sound, infer offscreen events from sound, or add music, dialogue, sound effects, or subtitles. Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not create them or replace them with blank strips or color blocks. Do not add text, trademarks, or decorative patterns to the dominoes or floor.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: Reopenable and replayable, saving the final geometry, animation, materials, lighting, camera, and necessary self-created resources and caches, without dependence on temporary files that will disappear.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the proxy scene and action; SHOT_PLAN records the actual shot time intervals and camera; ENTITY_MANIFEST records the correspondence between the dominoes, floor, and necessary components and their actual object names in the project; KEY_EVENTS records key event times and contact and support relationships. Entity descriptions must use coarse proxy language, without requiring appearance fields that have been removed. Content must agree with the final project and video, and must not include unverified claims of passing checks.
- `generated.py`: Complete Blender Python source code that can run independently and rebuild the delivered scene, including the methods for generating animation and necessary resources. Do not deliver only code fragments or rely on temporary state in the current session.

Place previews, temporary frames, logs, and check records together in `/workspace/work/`.

## 2. Reference roles

The input image governs only the opening count, rough geometry, arrangement, support, initial toppled poses, and camera composition; this document governs subsequent chain toppling, camera changes, and ending state. During modeling, first verify the row-by-row arrangement, corners, route connections, short black segments, and already toppled outer portions. The first frame must not be changed to show all dominoes upright, nor may the continuous spiral be interpreted as disconnected square frames toppling simultaneously.

This query and the sole input image are the entire content basis; the actual working-directory mapping is provided by the execution context. Do not read or search other cases or additional visual references, or request supplementary visual material from the designer. Use only procedural geometry and general production tools. Do not obtain models, textures, material packs, images, or videos from external assets, searches, downloads, or generation services; downloading HDRIs, environment maps, and other texture resources is prohibited, and these restrictions must not be bypassed through screenshots, caches, or proxy downloads. Scripts, projects, simple materials, render results, and check records created during production of this case may be used, with the sources of self-created resources recorded.

If the execution environment provides Blender MCP, its service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Select tools according to the actual environment and purpose of the check, operate only on this case's scene, and do not assume that MCP is configured or specific hardware is available.

Choose check methods according to their purpose:

- Use numerical checks and animation evaluation to check dimensions, frame range, domino count and route order, animation bindings, poses at each time, bottom support, and contact between neighbors.
- Use the viewport, Workbench, or quick EEVEE renders to check rough proportions, density, corners, composition, occlusion, the toppling wavefront, and contact. The preview engine is not restricted to Cycles.
- Use necessary representative Cycles frames from the final project to confirm simple matte auxiliary colors, basic light and shade, and readability of the domino forms; do not check or restore plastic gloss, floor-tile reflections, or the original image's photographic appearance.

Checks must cover the opening, the near-side black wavefront, the white corner, near-side yellow toppling, near-side green toppling, and the final state. Focus on whether the dominoes remain independent entities, whether density and clearance between layers are correct, whether short black segments belong to the correct routes, whether toppled and upright portions connect continuously, and whether image cropping agrees with camera movement. The animation must be reproducible reliably from the saved project or delivered source code; if simulation is used, save the necessary bakes and do not rely on temporary callbacks in the current process.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record check purposes, times, scene versions, engines, resolution and quality settings, findings, and repairs; record numerical checks separately from visual checks. There is no fixed number of check rounds. Do not repeat checks that provide no new information, and do not calculate or verify hashes. Store preview and final frames separately. Preview frames must not be mixed into the final video, and the viewport cannot substitute for the final video.

Before completion, consolidate repairs, then view the necessary Cycles sample frames and formally render the full video. Rerendering the full video after every adjustment is not required. Restore Cycles and the specified settings before final saving and rendering. Reopen `scene.blend` and verify the actual Blender version, final engine, one hundred percent dimensions, 30 fps, 420 frames, camera, and animation; confirm that the source code can run independently to rebuild the scene, the manifest corresponds to the implementation, and self-created resources and caches are available. Fully decode `scene.mp4` and verify H.264, yuv420p, 1280x720, constant 30 fps, 420 frames, 14 seconds, and no audio track, and use actual render records to confirm that no preview frames from other engines have been mixed in.

The environment record must include actual software, actual devices, verifiable evidence of rendering and encoding execution, actual random seeds, and resource sources. Do not guess unknown items; truthfully record failed or unconfirmed items, and do not write complete if unfinished.

## 3. Must preserve

### Scene space and floor proxy

The dominoes stand directly on a flat indoor floor, with no tabletop, baseboard, or fence. Represent the floor with a light neutral matte plane or thin slab; retain large-tile divisions only as coarse geometric boundaries necessary for spatial reference, with the boundaries continuing through the spiral interior and the surrounding open floor. Fine narrow gray-brown grout lines, stone patterns, stains, or surface microvariations are not required.

Expose open floor around the layout, without showing walls, furniture, or a complete room. The open floor on the left is more apparent; in wider framing, floor is also exposed above, to the right, and on the near side. The relationship between the spiral center, dominoes, and floor divisions remains fixed throughout and must not move with the camera.

Remove the requirements for small floor highlights, broad reflections, and their view-dependent appearance; do not turn these highlights into white patches, spheres, or other new entities. Use only basic lighting to provide clear, stable form shading and the necessary sense of contact.

### Domino proxies and spiral layout

There is only one square spiral made up of many independent dominoes. Represent each domino with a single thin rectangular prism: upright height approximately twice its width, thickness clearly smaller than its width, its short bottom edge supported on the floor, and a flat top. Bevels, round holes, pips, lettering, bases, or decorations are not required; do not build fine surfaces from large amounts of tiny geometry.

Use stable, simple matte auxiliary colors to distinguish route identities. Black, white, yellow, green, dark blue, light blue, purple, pink, orange, and red must remain distinguishable, especially dark blue and light blue, which must not be merged. Colors serve only for route identification and wavefront tracking, without attempting to reproduce the original image's palette or the gloss, highlights, or material characteristics of opaque plastic.

The spiral consists of long straight sides and small-radius corners, with an overall nearly square shape. Connect corners with independent dominoes whose orientations change continuously, preserving the coarse path of rounded turns. Do not change it into a circular spiral or completely sharp, disconnected mechanical square frames. The narrowing of the far end in perspective must be produced by the camera.

Each long side consists of densely spaced individual dominoes numbering in the dozens. Preserve the discernible entity count, density, clearance between layers, and local spacing relationships shown in the input image. Do not substantially reduce domino count because of L2 simplification, or replace independent dominoes with long strips, continuous thin walls, or solid panels. Spacing on straight sections is basically uniform, orientations change piece by piece at corners, and clear floor passages remain between adjacent turns.

From the perimeter toward the center, the main visible route identities are, in order, the black-and-white outer route, white, yellow, green, dark blue, light blue, purple, pink, orange, and red. Red continues inward as a compact small square spiral, ending near the center, which is slightly above the midpoint of the opening image.

This is a continuous route spiraling inward and changing color along its course, not ten disconnected closed single-color rings. Preserve the connection from outer green to dark blue on the far side, as well as adjacent color segments such as pink connecting to purple and purple connecting to light blue in the near-side horizontal rows. Do not change everything into single-color rings for generation convenience.

Several near-side horizontal edges contain short black segments made up of a few dominoes, positioned to the left of the image center, distributed among yellow, green, blue, and pink/purple-related horizontal rows. They are approximately aligned vertically, but open floor between turns remains between the segments. Preserve the number of pieces, positions, and relative lengths of each short segment in the input image; do not turn them into a black crossbar running through the turns.

There is also a white straight section at the far left edge, extending toward the lower left outside the outer black line, with a low, continuous strip-like silhouette and a clearly visible lower endpoint. Preserve its initial low state using independent dominoes. Do not delete it, expand it into a complete white square frame, or change it into a new row of dominoes that remains upright throughout. The small red block face at the far upper-left connection retains only its local occupancy and scale; do not expand it into an additional subject or decoration.

### Initial poses, support, and toppling contact

At the opening, all inner colored dominoes are upright; the visible near-side and left-side black outer line still has upright portions, while the far-side black horizontal line is already low, toppled, and overlapping. The chain toppling is already underway when the image begins; do not add a triggering actor or reset the black outer line.

All upright dominoes have bottom support. The wavefront topples dominoes piece by piece along the continuous route, with each domino rotating around its bottom contact edge, contacting and pushing the next; at corners, the falling direction changes with the route. After falling, the independent thin rectangular prisms form a continuous low overlapping band, with some blocks slightly raised or uneven because they rest on neighboring blocks, and a small amount of sideways deviation or fanning at corners is allowed.

Do not allow penetration through the floor, floating, entire rows instantly flattening, radial falling toward the center, or widespread scattering. Toppling must not cross open floor between turns to knock down an adjacent inner layer prematurely. Toppled portions remain toppled and do not reset themselves.

Short black segments are independent dominoes within their colored routes, not static markers. When the yellow and green wavefronts pass through their corresponding short black segments, the black dominoes also fall piece by piece; short black segments in the blue and more inward routes remain upright.

### Camera and basic imaging

Use an elevated downward-looking perspective camera. The initial composition follows the input image: the spiral occupies most of the frame, the left white extension and some open floor are visible, outer near-side and right-side routes are cropped by the edges, the far black line is close to the top boundary, and the red center is fully visible.

Maintain a single continuous shot throughout, with slight handheld-style drift, small angle changes, and continuous distance and downward-angle adjustments. The main arrangement and wavefront remain readable at all times. Do not turn these movements into a locked-off shot or introduce obvious periodic mechanical swaying. Distance changes must be achieved through actual camera movement and downward-angle adjustment, not by globally scaling or translating dominoes or moving the floor as a substitute for camera movement.

Basic lighting is used only to distinguish domino orientation, upright height, overlap, and contact. Black blocks must remain readable, but reproducing the original image's exposure or small highlights is not required. Remove requirements for soft warm daylight, glossy reflections, optical softness, and photographic color grading; do not use depth of field, glare, or extensive motion blur to conceal arrangement and contact, and do not add visible windows or light fixtures.

## 4. Allowed reconstruction

You may independently plan procedural generation methods, reasonable dimensions, editable paths, simple matte materials, basic lighting, and animation methods based on the input image and this document. Although each domino is a basic rectangular prism, it must still participate independently in arrangement, support, and toppling; L2 simplification concerns representational complexity, not reduced count, continuity, or event requirements.

Piece-by-piece contact animation, repaired physics simulation, or a combination may be used. Reproducing indiscernible internal physical mechanisms is not necessary, but the final result must have a continuous wavefront, correct bottom rotation and landing, neighbor contact, and post-fall overlap. Necessary small landing-position deviations are allowed; do not substitute random scattering for propagation along the route.

Reasonable geometric continuation may be used to complete routes cropped from the opening image so that outer edges appear continuously as the camera widens. Such completion must respect the known square spiral, color-segment connections, and spacing, without inventing new turns, branches, hidden mechanisms, or a room. Invisible rear faces only continue the same thin rectangular prism and its auxiliary color; do not add patterns, connectors, or internal structure.

The fixed spiral position, red center, black-white-yellow-green connection order, short black segment membership, and the outcome that the blue-to-red inner layers remain upright at the end must be preserved. Do not add people, tools, or other subjects.

**Do not restore fine detail for close-ups, visual appeal, or to make it "look more realistic".** Do not create plastic surfaces, bevel highlights, floor reflections, fine grout lines, decorations, textures, or complex lighting, or use fine materials to compensate for incorrect counts, spacing, corners, and toppling timing. The primary basis for acceptance checks is whether the proxy forms correctly carry the spatial, support, contact, occlusion, and motion relationships.

## 5. Shot plan and sound requirements

The following is the sole timeline for the same continuous shot. Segments only explain movement and composition and do not indicate cuts. Chain motion continues across segments, and the camera does not teleport. Color names in each segment refer to the matte auxiliary-color route identities defined above.

### [00:00.000–00:01.333] Tight opening framing, with the black outer line continuing to propagate

The first frame is actually rendered from the 3D proxy scene, preserving the composition, count, rough proportions, arrangement, and poses constrained by the input image. The far black horizontal row is already low and toppled, and the wavefront on the right outer black route continues toward the near side; discernible near-side and left-side black dominoes within the frame and all inner colored dominoes remain upright.

The camera retreats slightly and adjusts the viewing area toward the near side, gradually revealing the yellow and green bottom edges and the farther-out black near-side horizontal edge. The red center moves relatively upward within the frame, and far-side portions may temporarily be cropped beyond the top edge. No starting hand or other external touch appears at any point.

### [00:01.333–00:03.333] The black wavefront sweeps along the near side from right to left

The black wavefront rounds the lower-right corner and propagates along the outermost near-side horizontal edge from image right to left. The right half falls first, then the wavefront passes through the middle and approaches the lower-left corner; it leaves a continuous but slightly uneven black overlapping band behind it, with upright black dominoes ahead. The yellow horizontal edge remains upright, and fallen black dominoes must not knock down the yellow row sideways.

The camera widens slightly, drifts up and down, and adjusts its downward angle so that the black near-side wavefront and the complete red-to-blue inner layers are readable together. Use rectangular-prism orientation and basic light and shade to show broad faces after toppling, without creating view-dependent highlights. Floor divisions remain fixed.

### [00:03.333–00:04.333] Black rounds the lower-left corner and travels upward, connecting to the white route

The black wavefront travels up the outer left side toward the far side, with essentially the entire near-side black horizontal edge already toppled. A few black blocks fan out or deviate sideways at the lower-left corner, after which upright black dominoes on the left turn piece by piece into a low toppled band, connecting toward the white segment above them.

The camera raises its viewing direction again, gradually bringing the far boundary back into frame to form a more complete view of the square array. The white extension along the left outer edge remains present. Green and all more inward routes remain upright and must not collapse in sync with black.

### [00:04.333–00:06.333] The white wavefront passes along the far horizontal edge and right side

The wavefront enters the far white horizontal edge via the upper-left white segment, propagates from left to right, and travels down the right side after passing the upper-right corner. Fallen white dominoes expose broader low overlapping surfaces, distinguishable from the adjacent outer black line; white dominoes not yet reached remain upright.

The camera maintains a high downward view, slowly changing the array's tilt and centering within the image, then moves slightly closer. The far black-and-white boundary remains readable, while the near boundary may be partly out of frame. Preserve the camera action and duration; do not create floor highlights or reflections, or move dominoes or the floor as a substitute for framing changes.

### [00:06.333–00:07.333] White connects to yellow on the right, and the camera turns toward the near side

White toppling continues along the right side to the yellow connecting segment, after which the yellow wavefront advances down the right side toward the lower-right corner. Most of the yellow near-side horizontal edge remains upright, as does the green row inside it.

The camera continuously approaches the near side and slightly reduces its downward angle, bringing the yellow bottom edge and the outer black toppled band into a clear foreground. Far-side portions gradually approach the top boundary or become cropped. Do not jump between views, or substitute whole-row deformation or synchronized falling for piece-by-piece propagation.

### [00:07.333–00:08.667] Yellow topples along the near side from right to left

The yellow wavefront rounds the lower-right corner and propagates along the near-side horizontal edge from right to left. A few dominoes at the right-end corner may deviate outward, but still land near the original route. When the wavefront passes through the near-side short black segment, the black dominoes also fall piece by piece, then connect into the yellow dominoes to the left.

Clearly show the height changes between upright dominoes, the few dominoes currently falling, and yellow dominoes already overlapping. The outer black toppled band remains still throughout, while the inner green near-side horizontal edge remains upright. The camera maintains a relatively close oblique downward view with slight handheld drift, emphasizing the foreground wavefront while retaining the red center as a spatial reference.

### [00:08.667–00:10.000] Yellow rounds the lower-left corner and travels upward, beginning to connect to green

The yellow near-side horizontal edge finishes toppling, and the wavefront rounds the lower-left corner and travels up the left side toward the far side. The yellow left edge gradually becomes a continuous low band from bottom to top, approaching the green color segment at the upper left, then beginning to push this green segment.

The camera rises slightly and recenters to make the upward progression on the left and the far-side connection visible. The near-side yellow overlapping surface and the fallen outer black dominoes form two parallel low bands. The green near-side horizontal edge remains upright, and the arrangement, poses, and auxiliary-color identities of the blue-to-red inner layers remain unchanged.

### [00:10.000–00:12.333] Green passes along the far side, then advances down the right

The green wavefront propagates from the upper-left connection along the far horizontal edge from left to right, then rounds the upper-right corner and travels down the right side. Fallen green dominoes form a low overlapping band; the upright green segment further inward, closer to blue, and the dark blue route still retain their height. Do not topple all green dominoes at once.

The camera first widens slightly and rises to make the far green wavefront readable, then slowly reframes toward the lower portion. Slight handheld variations must not form a fixed mechanical sway. White, black, and completed yellow routes remain toppled, with no additional triggering or fallen dominoes in the inner layers.

### [00:12.333–00:14.000] Green topples along the near side from right to left, ending with the inner layers still upright

The green wavefront reaches the lower-right corner and begins propagating along the green near-side horizontal edge from right to left approximately in the early part of this segment. The right half falls first, then the wavefront passes through the middle and the short black segment, approaching the lower-left corner. Near the end, the green near-side horizontal edge is essentially fully toppled, and the lower-left corner begins connecting upward along the left side; the further-inward green segment not yet reached, and the dark blue, light blue, purple, pink, orange, and red routes, remain upright. Do not schedule blue toppling early or add a complete collapse of the entire spiral at the end.

The camera moves slightly closer to the lower portion and maintains a high oblique downward view, with yellow and green toppled horizontal rows clearly occupying the foreground, while the central red spiral and main inner layers remain fully readable. Parts of the outer black-and-white boundary may be cropped by the closer framing. The last valid frame retains this ending state within continuous motion, without resetting, fading out, or changing viewpoints.

Deliver the entire video silent, without adding music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 14.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 420}
