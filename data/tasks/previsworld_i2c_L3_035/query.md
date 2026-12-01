# CASE_ID: youtube_JBF_BCXQkxE_i2v

## 1. Target result

Independently produce a three-dimensional video of an indoor domino chain reaction, targeting an **L3 detailed geometry clay model**. Complete the modeling of the dominoes and floor, continuous toppling animation, camera movement, necessary checks and repairs, and final rendering. Preserve the dominoes' specific silhouettes, count and arrangement density, square spiral structure, local color-section assignments, initial poses, floor-tile joints, piece-by-piece contact, and camera pacing; use simple matte materials, stable auxiliary colors, and basic lighting, without reproducing plastic appearance, exact colors, floor reflections, textures, or photorealistic imaging. Do not compress large numbers of individual dominoes into a few proxy blocks, long strips, or continuous thin walls. The final goal is the final video rendered in this production; there is no subsequent video-processing stage to fill in missing content.

The scene contains only an indoor tiled floor and a large square domino spiral. No people appear at any time, nor do hands, feet, tools, or other triggering objects. The chain reaction continues along the black outer route where toppling has already begun, proceeds through white, and then through yellow and green; the dark blue, light blue, purple, pink, orange, and red inner sections remain standing at the end. These color names distinguish route sections and action stages; use stable, simple matte auxiliary colors in practice, without requiring the input image's exact colors, saturation, or surface effects. The camera remains at a high oblique overhead angle throughout, in a single continuous shot, retaining slight handheld drift and continuous adjustments in distance and downward viewing angle, without using blur or photorealistic photographic effects to conceal structure.

The implementer receives only this query and the sole input image, `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and initial composition at 0 seconds; subsequent action, photography, and timing are specified by the text. The representation granularity and appearance must follow this query's L3 requirements; the input image must not be used to restore exact color reproduction, textures, materials, or lighting requirements removed at this level. **All output frames, including the first frame, must be actually rendered from the three-dimensional scene; the input image must not be used as a texture, background, projection, or compositing input, or packaged into the project.** Do not read or search for other cases, external ready-made assets, or supplementary visual references, and do not ask the designer for additional visual materials. Scripts, scenes, materials, render results, and inspection records generated during production of this case may be used.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**, and all three-dimensional scenes for the final video and the delivered project must use Cycles. The final video is 1280x720, landscape, at one hundred percent output scale, constant 30 fps, 14 seconds, totaling 420 frames, with the project range set to frames 1 through 420. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t*30)+1, clamped to the valid output frame range when out of range; the final frame starts at 13.967 seconds, exactly 419/30 seconds. The required ending state must be achieved at frame 420, without changing the pacing through frame-rate relabeling, global speed changes, or stretching.

Do not add text, pips, logos, or decorative patterns to the dominoes or floor in this case. Ignore unrelated platform watermarks, account names, added subtitles, scrolling comments, stickers, and other overlays; do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound, do not read or transcribe an audio track, do not infer offscreen events from sound, and do not produce dialogue, music, or sound effects; the final video has no audio track.

Use only procedural geometry and general-purpose tools to produce this case. Downloading textures from the internet is prohibited, including color, normal, roughness, and displacement maps, HDRIs, environment maps, and material packs containing these resources; do not circumvent this restriction through webpage screenshots, caches, or third-party downloads. Do not call external asset search, download, or generation services to obtain models, material packs, images, or supplementary references. Do not use textures, external video, or elaborate materials as substitutes for the dominoes, tile joints, arrangement, or contact structure. Simple material nodes, basic lighting, and necessary procedural resources may be created locally; save self-created resources and necessary caches with the project and record their origin as generated for this case.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the delivered project, using H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: A reopenable, replayable project containing the final geometry, animation, simple matte materials, basic lighting, camera, and necessary self-created resources and caches, without dependence on temporary files that will disappear.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the title; SCENE_SUMMARY records the L3 scene and action summary; SHOT_PLAN records the actual shot time intervals and camera; ENTITY_MANIFEST records the correspondence between entities and actual object names in the project; KEY_EVENTS records key event times and contact and support relationships. Its content must agree with the final project and video, must not record the removed plastic gloss, floor reflections, or photorealistic photographic effects, and must not include unverified claims of passing checks.
- `generated.py`: Complete, independently executable Blender Python source code that reconstructs the delivered scene, including how the animation and necessary resources are generated; do not deliver only code fragments or rely on temporary state from the current session.

Store previews, temporary frames, logs, and inspection records together in `/workspace/work/`. The actual working-directory mapping is provided by the execution context.

## 2. Reference roles

The input image governs the discernible opening geometry of the subjects and floor, domino count and density, spatial arrangement, existing toppled state, and composition; the text governs L3 representation, the subsequent chain reaction, camera changes, and ending state. First observe the input image's row-by-row arrangement, corners, section transitions, short black sections, and already toppled outer portion, then build a complete, editable three-dimensional scene. The first frame must not be mechanically changed to "all dominoes standing," nor may the spiral be interpreted as a set of disconnected square frames toppling simultaneously. Material, reflection, and color details in the input image are not a basis for restoring L4 appearance.

If the execution environment provides Blender MCP, its service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Select tools according to the actual environment and inspection purpose, and operate only on this case's scene.

Choose the fastest effective inspection method for each issue:

- Use numerical and animation-evaluation checks for dimensions, frame count, object count, animation bindings, actual poses at multiple times, and support and contact between dominoes and the floor and between adjacent dominoes.
- Use the viewport, Workbench, or fast EEVEE previews to check silhouettes, arrangement, composition, occlusion, the continuous toppling wavefront, and continuity around corners.
- Use necessary representative Cycles frames from the final project to confirm simple matte materials, auxiliary-color sections, basic lighting, and the readability of thin geometry. Auxiliary colors must be implemented in the Base Color of the final Cycles materials, not merely set as viewport display colors.

Low-cost previews cannot prove that the final Cycles clay model appearance has been confirmed, and the entire video need not be re-rendered after every change. Checks should cover the opening, black near-side wavefront, white corner, yellow near-side toppling, green near-side toppling, and final state, as well as poses and composition on both sides of the boundaries between continuous time intervals. Review domino density, thin edges, short black sections, passages between spiral turns, and contact edges at a resolution sufficient to distinguish them. The animation must be reproducible reliably from the saved project or delivered source code; if simulation is used, save the necessary bakes rather than relying on temporary callbacks in the current process.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the purpose, times, scene version, engine, resolution and quality settings, findings, and repairs for checks actually performed; record numerical checks separately from visual checks. There is no fixed upper limit on review rounds; do not repeat checks that yield no new information, and do not compute or verify hashes. Store previews separately from final frames; preview frames must not enter the final video, the viewport cannot substitute for the final video, and temporary engine settings must not contaminate the final project.

Before completion, view the necessary Cycles samples and carry out a consolidated repair pass, then restore Cycles and the specified final settings and render the entire video. Reopen `scene.blend` and verify the actual Blender version, final Cycles engine, one hundred percent dimensions, 30 fps, 420 frames, camera, and animation; confirm that the source code can execute to reconstruct the scene, that the manifest corresponds to the implementation, and that self-created resources and caches are available. Fully decode `scene.mp4` and verify H.264, yuv420p, 1280x720, constant 30 fps, 420 frames, 14 seconds, and no audio track, and use actual rendering records to confirm that the final video contains no preview frames from other engines. The environment record must include actual software, actual devices, verifiable evidence of rendering and encoding runs, actual random seeds, and resource origins; do not guess unknown items, record failed or unconfirmed items truthfully, and do not write complete if unfinished.

## 3. Must preserve

### Scene space and floor

The dominoes stand directly on large indoor floor tiles, with no tabletop, baseboard, or enclosure. The floor consists of regular large tiles, with narrow joints continuously crossing the spiral interior and the surrounding open floor, providing a clear spatial reference on the ground. Represent tile separation with a flat, light neutral matte floor and slightly darker narrow joints, preserving the positions, widths, and continuity of the joints, without adding stone veining, patterns, stains, or surface texture.

Open floor is visible around the layout, and the frame does not show walls, furniture, or a complete room. The open area on the left is more prominent; in wider framing, floor tiles are also visible above, to the right, and on the near side. The domino positions, spiral center, and relationships to tile joints remain fixed and must not move along with camera changes.

Glossy reflections, white highlights, and reflective patches on the floor are not required. Do not turn these removed optical effects into white patches, emissive spheres, floor geometry, or new entities. Depth relationships between the tiles and dominoes must be readable through geometry, stable auxiliary colors, and basic lighting.

### Domino instances and spiral layout

There is only one square spiral composed of a large number of individual dominoes. Each domino is a thin, tall rectangular cuboid, with a standing height approximately twice its width and a thickness clearly smaller than its width; its short bottom edge contacts the floor tiles, its top is flat, and its edges retain slight rounded bevels while maintaining a clear overall rectangular silhouette. There are no circular holes, pips, printing, bases, or extra decorations.

The dominoes use opaque, simple matte materials, with stable auxiliary colors distinguishing sections. The black route may use a dark gray auxiliary color, and the white route may use a light gray auxiliary color; yellow, green, dark blue, light blue, purple, pink, orange, and the central red use mutually distinguishable simple auxiliary colors. Dark blue and light blue must not merge into one section, and short black sections must not disappear through uniform clay model treatment. Each section's color remains stable before and after toppling, without requiring exact color values, plastic gloss, edge highlights, metallic appearance, or micro-surface detail.

The spiral consists of long straight sides and gently rounded, small-radius corners, with an overall near-square shape that narrows toward the far side in perspective; it must not be reconstructed as a circle or a mechanical square frame with entirely sharp corners. Each long side consists of dozens of densely arranged individual dominoes; spacing along straight sections is generally uniform, and orientations change piece by piece around corners to continue the path. Check discernible counts, density, clear spacing between turns, and local irregularities against the input image; do not substantially reduce the domino count or replace them with long strips or continuous thin walls.

From the outside toward the center, the main visible sections are the black-and-white outer route, white, yellow, green, dark blue, light blue, purple, pink, orange, and red; red continues inward as a compact small square spiral, ending near the center, which is slightly above the midpoint of the opening frame. Preserve clear floor passages between adjacent turns.

This is a single route spiraling inward and changing sections along its course, not ten disconnected, solid-color closed loops. On the far outer section, there is a green-to-dark-blue color transition; near-side horizontal rows show adjacent color sections such as pink joining purple and purple joining light blue. Do not make all these mixed sections single-colored for modeling convenience. Auxiliary colors clarify section relationships within the same route without changing the path's connectivity.

Several near-side horizontal runs contain short black sections composed of a few dominoes, positioned to the left of the frame center, within the yellow, green, blue, and pink-purple-related rows. They roughly align vertically to form an intermittent marking rhythm, but floor space between turns separates them; do not make them into a black crossbar running through all turns. Preserve the piece counts, positions, and relative lengths of these sections in the input image.

At the outermost left edge, an additional straight white section extends toward the lower left outside the outer black line, forming a low, continuous strip silhouette with a clearly visible lower end; it is not an additional complete white square frame. Do not delete it or arbitrarily turn it into a new domino row standing upright throughout. At the far upper-left connection, there is a very small red block face; represent it with the same type of red auxiliary color, retain its original local scale, do not expand it into an additional subject, and do not invent invisible structure.

### Initial state, support, and toppling behavior

At the opening, all dominoes in the inner colored sections are standing. Visible portions of the black outer line on the near and left sides are still standing, but the far black horizontal line is already in a low, toppled, overlapping state. The chain reaction is already in progress when the video begins; do not add a person to trigger it or reset the entire black outer line to standing.

All standing dominoes have actual bottom support. At the wavefront, dominoes topple one by one, rotating around the bottom contact edge, contacting and pushing the next piece, and changing their falling direction with the route at corners. Preserve continuous pose changes between standing, tilting, contacting the neighboring piece, and falling into overlap; do not merely switch between two states.

After falling, the dominoes form a continuous overlap of thin rectangular pieces, some resting on neighboring pieces with slight height variations; corners may have minor sideways deviations or fanning. They must not pass through the floor, float, flatten instantaneously as an entire row, fall radially toward the center, or scatter widely. Domino thickness, bottom rotation pivots, and contact positions with neighboring pieces must be expressed through actual geometry, not simulated by shadows or material patterns.

Short black sections are independent dominoes within their colored routes. When the yellow and green wavefronts pass through the corresponding short black sections, those pieces also topple in sequence; short black sections within the blue and deeper inner routes remain standing. Toppled portions remain down and do not reset themselves.

### Photography and basic lighting

Use a perspective camera looking downward from a high position, with an initial geometric composition matching the input image: the spiral occupies most of the frame, the white extension on the left and some open floor are visible, the outer near-side and right-side routes are cropped by the edges, the far black line is close to the upper boundary, and the red center is fully visible.

Use stable basic lighting to make the dominoes' broad faces, thin edges, standing height, overlapping height variations, and floor contacts readable. Dark dominoes must retain sufficient form definition and must not become featureless silhouettes. Simple shadows that aid form recognition may be retained, but do not match the input image's sunlight color temperature, small shadow shapes, floor highlights, or reflections. Lights may be placed offscreen; do not add visible windows or light fixtures.

Preserve slight handheld drift, small angle changes, and continuous framing adjustments, keeping the main arrangement and wavefront readable throughout. Depth of field, motion blur, glare, cinematic color grading, and reproduction of casual handheld image quality are not required. There are no cuts or transitions in the entire video; changes in distance come from actual camera movement and downward-angle adjustments, not overall scaling or moving the dominoes in place of camera work.

## 4. Allowed reconstruction

Based on the input image's opening geometric constraints and the text, you may independently plan an editable domino-generation method, reasonable dimensions, path connections, simple matte materials, basic lighting, and animation methods. Piece-by-piece contact animation, repaired physical simulation, or a combination may be used, but the final toppling must have a clear continuous wavefront, correct support, and visible collisions; indiscernible internal physical mechanisms are not required.

Reasonable geometric continuation may be used to complete routes cropped out of the frame so that the outer edges appear continuously when the camera widens. Such completion must follow the known square spiral, section connections, and spacing, without inventing new loops, branches, hidden mechanisms, or rooms. Invisible back sides of dominoes may only continue the same entity's shape and auxiliary color, without adding patterns, interfaces, or internal structures.

Appropriate subtle geometric bevels, changes in orientation at corners, local irregularities in domino arrangement, and small deviations after toppling may be used to realize L3 geometry. Elaborate materials, reflections, textures, or procedural surface textures must not substitute for domino count, tile joints, clear spacing between turns, or contact relationships, and unsupported details must not be added to conceal structural errors.

Do not change the spiral's fixed position, red center, black-white-yellow-green sequence, or the result in which blue through red remain standing, and do not add people or other subjects. Do not change the existing toppled state to an all-standing opening, and do not change a single route into multiple loops triggered simultaneously. Efficient implementation methods may be chosen, but the result must not be reduced to an L2 basic geometric proxy with only category-level silhouettes.

## 5. Shot plan and sound requirements

The following is the sole timeline for the same continuous shot. Segments only describe movement and composition and do not indicate cuts. The chain reaction continues across segments, and the camera does not teleport. All color names refer to the stable matte auxiliary-color sections defined in section 3.

### [00:00.000–00:01.333] Tight opening framing, black outer line continues propagating

The first frame must realize the input image's composition, arrangement, and poses through three-dimensional rendering. The far black horizontal row is already low and toppled, and the wavefront on the right-side outer black route continues toward the near side; the discernible near-side and left-side black dominoes and all inner colored-section dominoes in the frame are still standing.

The camera moves slightly backward and adjusts the viewing area toward the near side, gradually revealing the yellow and green bottom edges and the outer black near-side horizontal edge. The red center shifts relatively toward the upper part of the frame, and the far portion may temporarily be cropped beyond the upper edge. No triggering hand or other external contact appears at any point.

### [00:01.333–00:03.333] Black wavefront sweeps along the near side from right to left

The black wavefront rounds the lower-right corner and propagates along the outermost near-side horizontal edge from screen right to left. The right half topples first, then the wavefront passes through the middle and approaches the lower-left corner; behind it remains a continuous but slightly irregular black overlapping band, while standing black dominoes remain ahead. The yellow horizontal edge stays upright, and the falling black dominoes do not knock over the yellow row sideways.

The camera widens slightly, drifts up and down, and adjusts its downward viewing angle so that the black near-side wavefront and the complete red-to-blue inner sections remain readable together. The broad faces, thin edges, and overlapping height variations of the fallen black dominoes are made readable through matte materials and basic lighting; view-dependent highlights are not required. Tile joints remain fixed.

### [00:03.333–00:04.333] Black rounds the lower-left corner and travels upward, continuing into the white route

The black wavefront travels toward the far side along the outer left edge, with the near-side black horizontal edge now almost entirely down. A few black pieces fan out or deviate sideways at the lower-left corner, then the standing black dominoes on the left become a low toppled band piece by piece, continuing into the white section above them.

The camera raises its viewing direction again, gradually bringing the far boundary back into the frame to form a more complete view of the square array. The white extension at the outer left edge remains present. Green and all deeper inner routes remain standing and must not collapse in synchronization with black.

### [00:04.333–00:06.333] White wavefront passes along the far horizontal edge and right side

The wavefront enters the far white horizontal edge through the upper-left white section, propagates from left to right, and travels downward along the right side after passing the upper-right corner. Fallen white dominoes reveal broader light-colored overlapping faces on the floor, distinct from the adjacent low black outer line; white dominoes not yet reached remain standing. This distinction comes from stable auxiliary colors and geometric layering, not bright white highlights.

The camera maintains a high downward view, slowly changes the square array's tilt and centering in the frame, and then moves slightly closer. The far black-and-white boundary remains readable, while the near boundary may partly leave the frame. Dominoes, floor, and tile joints all remain fixed; do not animate floor reflection changes in this segment, and do not add any object movement as a replacement for the removed reflection effects.

### [00:06.333–00:07.333] Right-side white connects into yellow, camera turns toward the near side

White toppling continues along the right side to the yellow connecting section, after which the yellow wavefront advances along the right side toward the lower-right corner. Most of the yellow near-side horizontal edge remains standing, as does the green row inside it.

The camera moves continuously closer to the near side and slightly reduces its downward viewing angle, bringing the yellow bottom edge and fallen outer black band into a clear foreground; the far portion gradually approaches the upper boundary or is cropped out. Do not jump-cut or use whole-row deformation instead of local propagation.

### [00:07.333–00:08.667] Yellow topples along the near side from right to left

After rounding the lower-right corner, the yellow wavefront propagates from right to left along the near-side horizontal edge. A few dominoes at the right-end corner may deviate outward, but still land near the original route. When the wavefront passes through the near-side short black section, the black dominoes also topple piece by piece, then continue into the yellow dominoes on the left.

This segment clearly shows the height changes between standing dominoes, the few currently falling pieces, and the already overlapping yellow dominoes. The outer fallen black band remains motionless throughout, and the green near-side horizontal edge inside it is still standing. The camera maintains a relatively close oblique overhead view with slight handheld drift, emphasizing the foreground wavefront without losing the red center as a spatial reference.

### [00:08.667–00:10.000] Yellow rounds the lower-left corner and travels upward, beginning to connect into green

The yellow near-side horizontal edge completes its toppling, and the wavefront rounds the lower-left corner and travels toward the far side along the left. The yellow left edge gradually becomes a continuous low band from bottom to top, approaching the green section at the upper left, then beginning to push that green section.

The camera rises slightly and recenters so that the upward travel on the left and the far-side connection are visible. The near-side overlapping yellow faces and outer fallen black dominoes form two parallel low bands, while the green near-side horizontal edge remains standing and the arrangement and auxiliary colors of the blue-to-red inner sections remain unchanged.

### [00:10.000–00:12.333] Green passes along the far side, then advances downward along the right

The green wavefront propagates from the upper-left connection along the far horizontal edge from left to right, then rounds the upper-right corner and travels downward along the right side. Fallen green dominoes form a low green overlapping band, while the standing green section farther inward, closer to blue, and the dark blue route retain their height; do not topple all green dominoes simultaneously.

The camera first widens and rises slightly to make the far-side green wavefront readable, then slowly reframes toward the lower part. Slight handheld variation must not form a fixed mechanical oscillation. The white, black, and completed yellow routes remain toppled, with no additional triggers or falling dominoes in the inner sections.

### [00:12.333–00:14.000] Green topples along the near side from right to left, ending with the inner sections still standing

The green wavefront reaches the lower-right corner and begins propagating from right to left along the green near-side horizontal edge approximately in the early part of this segment. The right half falls first, then the wavefront passes through the middle and short black section and approaches the lower-left corner. Near the end, the green near-side horizontal edge is almost entirely down, and the lower-left corner begins continuing upward along the left side, but the more inward green sections not yet reached, along with the dark blue, light blue, purple, pink, orange, and red routes, remain standing. Do not schedule blue toppling early, and do not add a complete collapse of the entire spiral at the end.

The camera moves slightly closer to the lower part while maintaining a high oblique overhead view. The toppled yellow and green horizontal rows clearly occupy the foreground, while the central red spiral and main inner sections remain fully readable; the outer black-and-white boundary may be partly cropped out by the closer framing. The last valid frame retains this ending state within continuous motion, without resetting, fading out, or cutting to another angle.

Deliver the entire video silently, without adding music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 14.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 420}
