CASE_ID: youtube_FMdbUJ6m0mw_i2v

## 1. Target result

Create an **L2 basic geometric proxy clay model animation**: looking forward from inside a car onto a sunken multilane highway, the camera car moves continuously forward, gradually approaching a shorter, taller hatchback proxy ahead on the left, and a taller truck-like proxy, a lower small-car proxy, and another small-car proxy arranged near the curb ahead on the right. Retaining walls on both sides converge into the distance, and two foreground windshield wipers continuously sweep back and forth. No people are visible throughout. Use a single continuous in-car wide-angle shot, with no cuts.

Independently complete the entire final video, including editable proxy geometry, animation, camera, simple matte materials, basic lighting, necessary checks and repairs, and actual rendering, and save a replayable project. The video rendered in this task is the official target, with no subsequent video processing stage. Do not substitute image playback, two-dimensional vehicle cards, or scaling of the entire image for three-dimensional space and motion.

L2 represents the scene with boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations. Preserve entity counts, coarse proportions, positions, orientations, occlusion, support, contact, forward-motion parallax, and wiper motion. Do not reproduce the specific vehicles' appearance, detailed body surfaces, window frames, door seams, wheel arches, wheel rims, license plates, trademarks, wall stains, asphalt grains, branch and leaf details, or interior decorations. Do not restore these details because of the input image, close views, visual appeal, or making things "more like real objects."

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All three-dimensional frames of the official final video and the delivered project must use Cycles.

The official specifications are:
- 1280x720, landscape, output scale 100%.
- Constant 30 fps, 8 seconds, 240 frames in total, with the project range set to frames 1 through 240.
- Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1. Endpoints outside the output range are assigned to the last frame.
- The last frame starts at 7.966667 seconds, approximately 7.967 seconds.
- Animate according to the specified times in seconds, without globally changing speed or stretching timing, and without adjusting pacing by changing the encoding frame rate.
- H.264 encoding, yuv420p, no audio track.

Deliver in `/workspace/exports/`:
- `scene.mp4`: the complete official video actually rendered using Cycles from the final project.
- `scene.blend`: reopenable, retaining the final camera, animation, proxy geometry, materials, lighting, and necessary self-created resources and caches, without depending on temporary files that will disappear.
- `scene_manifest.json`: containing the five fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, KEY_EVENTS, recording respectively the L2 title and summary, actual shot timing and camera, mappings between entities and actual project object names, and key events and contact/support relationships. The contents must match the final implementation. Entity descriptions must use coarse proxy language, must not include removed appearance requirements, and must not state unverified conclusions that checks have passed.
- `generated.py`: complete Blender Python source code that can execute independently and reconstruct the delivered scene.

Place previews, temporary frames, and check records in `/workspace/work/`.

## 2. Reference roles

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not seek other cases or additional visual references.

The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified by the text of this query. The representational granularity and appearance must follow this query's L2 requirements. Do not restore removed colors, textures, materials, lighting effects, or detailed geometry based on the input image.

All output frames, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.

The starting viewpoint is near the driver's eye height, facing forward along the road, with the vanishing point near the center of the image:
- The high wall on the left and tree crowns above it occupy the outer left edge.
- On the right are the curb, stepped retaining walls, lamp posts, and buildings behind the walls.
- The hatchback ahead on the left is in the left lane, with an initial width approximately one thirtieth of the image width.
- The three vehicles ahead on the right initially form a small cluster of distant volumes, partially occluding one another.
- The dashboard, narrow edge of the hood, and wiper mechanism occupy the bottom, with the interior frame edges visible only at the image edges.
- In the first frame, one wiper occupies the left foreground diagonally, while the other wiper and its arm are positioned lower.

Glass tinting, upper-to-lower tonal transitions, reflections, refraction, gloss, rain blur, and photographic qualities in the input image are not reproduction requirements, and these imaging phenomena must not be built as entities spanning the road. Preserve only the spatial relationship of looking outward from inside the car, the glass boundary, the extent of attached rainwater, and the wipers' occluding effect.

Ignore unrelated overlays such as platform watermarks, account names, descriptive text, timestamps, added subtitles, and stickers. Do not model, texture, or composite them, and do not cover them with blank strips or color blocks. If the input image contains a red illustrative line, it is not a scene entity, surface texture, or vehicle route and must not appear in any rendered frame; this case adds no extra trajectory constraint.

Ignore sound, and do not supplement visual facts based on an audio track. Do not create dialogue, music, sound effects, or added subtitles for the final video.

## 3. Must preserve

### Road and fixed environment proxies

Represent the road as a broad, nearly straight ground surface, preserving the spatial scale of the sunken highway, its lane layout, and perspective converging into the distance. Keep the central road ahead passable, without adding unsupported central barriers, guardrails, or obstacles.

Use coarse thin surface blocks fixed in road world coordinates for the dashed lane dividers, preserving their actual lengths and spacing. As the camera car advances, they flow from the distance toward the bottom of the image. Represent the two not-quite-parallel longitudinal dark strips in the lower central part of the original road surface with two simple matte elongated surface blocks, leaving a lighter road strip between them; local rectangular repair areas may be represented with a few rectangular surface blocks. These serve only as road-surface placeholders and forward-motion references. Do not create irregular fine edges, grains, seam textures, or wet-asphalt materials, and do not lock them to image coordinates.

Build the high retaining wall on the left from a long wall with thickness or a few continuous wall segments, preserving the relationship in which it occupies a large area on the left in the foreground and its top edge drops toward the distance. Use a few trunk rods and coarse crown blocks of different sizes for the trees above the wall, preserving crown spread, spatial occupancy, variations in silhouette height, and local occlusion extending above the wall. Do not model individual leaves.

Preserve three spatial layers on the right: a lower vertical wall beside the road, a wider sloped facing behind it, and a higher retaining wall. Represent them with cuboids and slanted plates respectively; do not merge the stepped structure into a single flat wall. The low curbs on both sides must have thickness, with the right curb extending continuously along the foot of the wall. Use alternating large segments with two stable auxiliary brightness levels, preserving the perspective rhythm of wider segments nearby and progressively denser segments farther away. The original yellow-and-black color scheme is not required.

Merge shrubs behind the right wall into low coarse blocks, and represent rows of trees with slender trunk rods and sparse crown blocks. The left tree crowns are denser overall, and the right ones are sparser. Preserve the tree rows' placement and occlusion extent, without restoring fine branches, leaves, or the appearance of specific tree species.

Build the right-side lamp posts from slender cylinders, short forked rods at the top, and two small lamp blocks. Preserve the relationships in which the row of posts diminishes toward the vanishing point, spreads toward the upper right of the image as the camera approaches, and exits the view in sequence. Do not create connectors, fixture interiors, or halos.

Represent the distant buildings in the upper right with horizontally elongated building blocks with relatively flat tops, using a few broad horizontal bands to indicate floor rhythm if necessary. Preserve their volumes and positions behind the right wall, gradually spreading out as the camera approaches. Do not create window frames, rooms, equipment, signs, tiny bright points, or detailed corners.

The sky and distant background need only simple background brightness and basic environmental illumination, preserving the depth of the road extending into the distance. Do not reproduce cool blue-cyan tones, realistic rain-and-fog scattering, or dramatic clouds, and do not add a solid "fog wall" blocking the passable space.

### Vehicle proxies and persistent identities

There are four clearly identifiable external vehicles, with persistent identities as follows:
- **Vehicle A**: a shorter, taller hatchback or small multipurpose vehicle proxy ahead on the left.
- **Vehicle B**: a taller truck-like proxy ahead on the right.
- **Vehicle C**: a lower, partially occluded small-car proxy between B and D.
- **Vehicle D**: the rightmost small-car proxy, near the curb.

The white car on the left in the original description corresponds to A; the tall vehicle, gray car, and white car on the right correspond to B, C, and D respectively. Distinguish identities through coarse volumes, stable auxiliary colors, and continuous motion. Reproducing the original paint colors is not required, and do not add numbered labels in the image. If the input image already contains extremely distant, low-contrast vehicle silhouettes, preserve only their coarse spatial occupancy; do not use them as a basis for adding large amounts of traffic.

Build each vehicle from a body block, a cabin block, and wheel cylinders:
- A retains short, relatively tall coarse proportions with a nearly vertical rear. Large rear and side window areas may be represented with simple light and dark surface blocks to support the later change in viewpoint as the right rear side gradually becomes visible. Preserve simplified vertical lamp blocks on both sides of the rear, without creating internal lamp subdivisions, license plates, bumper trim, or detailed body contours.
- B uses a nearly rectangular rear volume clearly taller than the neighboring small cars, with two separate lamp blocks at the top. If coarse volume subdivisions need to be represented lower down, a simple attached block may be used. Do not specify the appearance of an unseen cab, or add tow hooks, towing connections, or accident structures.
- C retains a lower body volume and its position between B and D; more portions become visible as the camera approaches, but it remains partially occluded.
- D stays near the right curb, preserving its rear, a simple rear-window surface block, and rear lamp blocks.

Represent wheels with cylinders and maintain contact with the road surface. Vehicles with driving motion must have corresponding wheel rotation. Do not create tire textures, wheel rims, or suspension details. Do not add people inside vehicle windows; no people appear anywhere in the video.

A travels forward in the same direction along the left lane. The camera car approaches faster, causing A to gradually enlarge and shift toward the left of the image; by the end, it has not been completely passed. B, C, and D always retain same-direction orientations and their respective continuous identities; their increasing visibility and volume growth come mainly from the camera car's approach. Do not arrange crossing traffic, U-turns, collisions, sudden lane changes, or mechanical connections.

Represent vehicle lamps only with simple, stable auxiliary-color surface blocks or light/dark blocks, preserving the process by which lamp blocks become easier to distinguish as the camera approaches. Real emitted illumination, halos, or reflections on the wet road are not required.

### Windshield, wipers, and interior foreground proxies

The camera is inside the camera car. Represent the windshield with a coarse frame and a continuous inclined curved-surface boundary, preserving a reasonable range of curvature and the constraints on rainwater attachment and wiper motion. This boundary still represents enclosed glass; do not introduce a traversable opening through simplification. Its presentation must keep the road ahead visible, without blocking the view with a fully opaque plate. Realistic transparency, refraction, or interior reflections are not required.

Represent rainwater on the glass with a few matte thin pieces attached to the curved surface, coarse water-streak bands, or sparse small blocks, preserving its distribution and the macroscopic change in which it temporarily decreases after the wipers pass and then accumulates again. Do not place rainwater as large particles floating in the road, and do not create detailed droplets, water-film simulation, or optical blur.

Each of the two wipers is driven from its own fixed lower pivot. Each retains only an arm, a relatively wide blade, and the coarse connections needed for coordinated motion. The wipers follow the glass boundary in reciprocating arcs, without linear translation or passing through the glass. During a sweep, they must be able to briefly occlude vehicles and the road. The swept area only temporarily reduces rainwater proxies; it does not remain permanently completely clear.

Represent the bottom dashboard with a broad block and the hood with a narrow thin plate; use a few coarse strip blocks for the interior frame edges on the right and in the upper-right corner. Remove air vents, suede, fine narrow highlights, and other unnecessary decorations. These move with the camera in the same car and must not slide backward like road objects.

The triangular attached foreground silhouette toward the lower right may be reduced to a simple thin piece, maintaining its position relative to the camera car. Do not treat it as a road arrow or let it flow past with the road surface; do not reproduce its reflective material. Do not create tiny markings, patches, or text at the glass edges.

### Cinematography and motion relationships

The camera moves physically forward with the camera car, maintaining a forward-looking wide-angle road view, a position near the driver's eye height, and a vanishing point near the center. Slight body vibration is allowed, but there must be no obvious panning, downward-looking shots, lateral orbits around vehicles, or zooming.

Retaining walls, curbs, road markings, lamp posts, trees, and buildings are fixed in the world; they naturally enlarge and spread toward both sides as the camera approaches. Do not substitute vehicle scaling, scaling of the entire background, or incorrect translation for camera advance. Do not deliberately move A to the center of the image to track it.

Both the first frame and the last frame retain walls on both sides, sky, road, and bottom interior edges. Distinguish the interior, exterior, and individual entities with simple matte brightness levels and stable auxiliary colors. The original overcast morning light, cool glass tint, or realistic photographic quality is not required.

## 4. Allowed reconstruction

Based on the input image and text, continuous coarse geometry may be used to fill in invisible backs and undersides, and to provide the road length and camera clearance needed for animation. Such additions are only for maintaining volume, support, and motion continuity. Do not invent key hidden structures, new vehicles, people, rooms, or mechanical interfaces.

Use only basic geometry procedurally generated for this case, simple materials, and general-purpose tools. Do not search for, download, or obtain ready-made models, textures, HDRIs, material packs, or videos through screenshots, caches, proxy downloads, external assets, or generation services. Scripts, projects, and check records created during production of this case may be used; necessary self-created resources and caches must be saved with the project and their sources recorded.

Materials must use only simple matte surfaces and stable auxiliary colors. Colors must be written into the Base Color of the actual materials used by Cycles, not only set as viewport display colors. Basic lighting must aim for readable shapes, occlusion, and spatial depth. Metal, mirror reflections, complex transparency, textures, volumes, emission illuminating the environment, depth of field, motion blur, and detailed fluid simulation are not required. Do not restore removed details through materials or by accumulating large numbers of tiny primitives.

If the execution environment provides Blender MCP (service name blender), get_scene_info may be used to query the scene, execute_blender_code to edit the scene and animation, and get_viewport_screenshot to assist viewport inspection; complete names and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Do not assume tools are already configured or hardware has been verified.

Choose the fastest effective checking method for each purpose:
- Use numerical checks and animation evaluation to verify specifications, vehicle identities and positions, wheel-road contact, wiper pivots and arc paths, camera motion, and the final state.
- Use the viewport, Workbench, or quick EEVEE previews to check coarse shapes, composition, occlusion, forward-motion parallax, vehicle reveal order, and wiper sweeps.
- Use necessary Cycles sample renders from the final project to confirm matte materials, auxiliary colors, basic lighting, and L2 shape readability.
- After a consolidated repair pass, recheck affected parts; rerendering the entire video after every adjustment is not required. Previews cannot replace the official final video, and preview frames must not be mixed into the official video.
- Before official saving and rendering, restore Cycles and all official specifications in this query.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record check purposes, inspected times, scene versions, engines, resolution and quality settings, findings, and repairs, distinguishing numerical checks from visual checks. Images that have not been viewed do not count as inspected. Do not calculate or verify hashes.

Before completion, reopen the project to verify animation and resources, fully decode the video, and verify the actual Blender version, final Cycles engine, dimensions, output scale, frame rate, frame count, duration, encoding, and absence of an audio track. Confirm from actual render records that no preview frames from other engines were mixed into the official video. Verify that the source code can independently reconstruct the scene and that the manifest matches actual objects. Record the actual device, execution and render evidence, sources of self-created resources, and unconfirmed items. Do not write complete if unfinished.

## 5. Shot plan and sound requirements

The following is the sole timeline. All segments belong to the same continuous shot, not separate cuts. The entire video is silent, with no music, dialogue, sound effects, or added subtitles. All vehicles, environment elements, and foreground elements must use the L2 coarse proxies described above.

### [00:00.000–00:00.750] Driving forward from the starting composition behind the glass

Reconstruct the subjects' coarse proportions, relative positions, and wiper poses in the first frame according to the input image. A is small, in the lane ahead on the left; B, C, and D form small distant volumes and simplified lamp blocks ahead on the right. Longitudinal road references point toward the central distance, and retaining walls of different heights on both sides, the building on the right, and the bottom interior edges are all present.

The camera car immediately moves continuously forward, and nearby dashed lane markings, longitudinal road-surface strips, and segmented curbs begin flowing downward and outward.

The wipers continue from the diagonal upright pose on the left to complete this sweep, returning to the lower edge of the glass near the end of this segment. Express the sweep through brief occlusion by the wiper bodies and glass-attached rainwater proxies; image blur is not required. After the sweep, rainwater proxies in the center temporarily decrease. Slight body vibration is allowed, but distant vehicle identities and road layout remain continuous.

### [00:00.750–00:02.250] Continuously approaching vehicle A on the left

The camera maintains a wide-angle road composition and advances steadily. A becomes slightly larger, and its rear lamp blocks become easier to distinguish as distance decreases. The three vehicles on the right remain in the distance and do not disappear. Perspective changes in the walls, curb segments, and right-side lamp posts remain continuously readable, without reproducing fine wall seams or wet-road reflections.

The wipers continue reciprocating. Around 1.250 seconds and 1.750 seconds, the arms and blades sweep diagonally across the lower-middle and rightward portions of the view, briefly occluding the road ahead; around 2.250 seconds, they return to a low position. Both wipers maintain coordinated arc motion. After clearing, rainwater proxies in the center of the glass temporarily decrease, while a few coarse water streaks remain and subsequently accumulate again.

### [00:02.250–00:03.750] Vehicle A enlarges and the right-side vehicle group begins to resolve

A spreads farther toward the left of the image, still entirely ahead of the camera car, with its large rear-window surface block and vertical lamp blocks on both sides becoming easier to distinguish. Elongated road-surface strips and rectangular repair surface blocks continuously approach from the distance and pass through the bottom image edge, always fixed in road world coordinates.

The taller B and lower D ahead on the right begin to form distinct volumes, while C remains partially hidden between them. Right-side building blocks, coarse horizontal bands, trunks, and lamp posts gradually spread out as the camera approaches. A nearer lamp post moves out of view toward the upper right, and the posts behind it enlarge in sequence. Do not restore fine tree branches or building details.

Around 2.750 seconds, the wipers again sweep to a higher position on the left and then return to the lower edge; around 3.250 to 3.750 seconds, they mainly pass along the bottom of the view or pause briefly there. Wiper occlusion does not change vehicle identities or lane relationships.

### [00:03.750–00:05.500] Vehicle A's side becomes visible and right-side lamp blocks become easier to distinguish

Continue advancing without zooming. A grows to a clearly midground volume. In addition to its rear, more of its right rear body blocks, side-window surface blocks, and wheel cylinders enter view. It continues forward in the same direction along the left lane, and the camera car has not yet completely passed it.

The right-side vehicle group gradually approaches, and the two separate lamp blocks at the top of B and the rear lamp blocks of D become distinguishable. The three vehicles remain clustered ahead on the right near the curb. Do not add new vehicles, arrange collisions, or create lamp reflections on the wet road.

Around 4.250 seconds, the wipers sweep toward the upper left and then descend; around 4.750 seconds, the view is more open, and around 5.250 seconds, a blade again crosses diagonally through the lower-middle area toward the right. Maintain a continuous rhythm of a back-and-forth cycle taking a little over a second; do not suddenly switch to extremely slow swinging or high-speed flashing.

### [00:05.500–00:06.750] Approaching the three vehicles on the right while keeping the central road clear

A is now relatively close, with its rear, right-side window surface blocks, and wheel-cylinder silhouettes clearer. It continues shifting toward the left of the image without leaving the frame. The camera still faces forward along the highway and does not deliberately center A to track it.

B, C, and D separate further into distinguishable volumes. More portions of C become visible between B and D, but it remains partially occluded. Do not mistake newly revealed parts for a new vehicle. Keep ample visible space in the central road ahead; the vehicle group must not suddenly fill and block the camera car's route.

Around 5.750 seconds, the wipers sweep diagonally across the foreground; around 6.250 seconds, they return to a low position; and around 6.750 seconds, they rise toward the left again. Lamp blocks naturally enlarge as distance decreases. Auxiliary colors and basic lighting remain stable, without adding sudden tonal changes or optical effects.

### [00:06.750–00:08.000] Approaching the final state while the wipers continue working

A becomes a prominent subject ahead on the left, with a width approximately one seventh of the image width. Its complete rear and right rear side remain visible, and it has not been fully passed by the camera car. B, C, and D are all much larger than at the start, with their rear orientations, B's top lamp blocks, D's rear lamp blocks, and the respective occlusion relationships among the three vehicles clear. Do not add towing connections or accident events as the camera approaches.

Walls on both sides, the right-side building, tree rows, and lamp posts continue producing genuine forward-motion parallax, while nearby segmented curbs flow past the lower right. Around 7.250 to 7.750 seconds, the wipers mainly pass along the lower edge of the glass, then continue into the next sweep. The last frame is still within ongoing driving and wiper operation, without freezing or fading out.

The final valid frame maintains the same in-car wide-angle composition: the bottom dashboard and narrow hood edge remain present, the road ahead converges into the distance, and A and the three right-side vehicles have all remained in the image. 8 seconds is the end boundary of the final video, and the last state falls on frame 240.

Output specification:
{"duration_seconds": 8.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 240}
