# S0 | L0 Task-Space Clay Model Unified Production Specification v0.4.3-i2c2

## Sole input

This MD and the sole input image `/workspace/reference/input.png` are all the scene-content inputs available to the production agent. The MD contains this S0 and one case Q0. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent actions, photography, and timing are specified by Q0. Reconstruct the space in the image using the minimum blocks required by this specification; do not restore details removed by this specification merely because the image is realistic. The input image is for observation and modeling only. It must not be used as the first frame, background, texture, projection, or compositing input of the final video, nor packaged into the project; the first frame must be actually rendered from the reconstructed three-dimensional scene. If the input image contains a red trajectory line, it constrains camera movement only in conjunction with Q0's camera movement requirements. It is not an entity, surface texture, or subject route, and must not appear in any rendered frame. You may inspect the project, source code, and previews produced in this run. Do not read other skills, the original video, other source frames, Q3, old code, other cases, or external implicit directing plans to supplement the scene. Code must be self-contained and must not depend on externally injected scene data.

Develop the directing plan from this MD. Previews and the final video must use the same scene, camera, and timeline; after corrections, update the outputs and production records together. If issues remain when the execution budget is reached, retain a buildable version and existing frames, and explicitly identify the items that did not pass.

## L0 geometry allocation

L0 is a spatial/photographic reference with three-dimensional volume and real parallax. Retain geometry that carries entity counts, overall movement, front-to-back relationships, spatial connectivity, traversal openings, occlusion, photographic anchors, support, rigid-body states, and final states. Skin qualities, clothing, natural limbs, and realistic environmental details are not geometric requirements at this level and must not be modeled.

Register the function of every actually retained component in `GEOMETRY_DECISIONS`: identity / route / camera_anchor / occlusion / support / state_event. Do not force all decoration into the anchor category. Do not build components that have none of these functions and provide only material detail or decorative segmentation. There is no global mesh-count limit; necessary entity counts take priority over object budgets.

- For architecture, use the ground, main enclosing volumes, thick walls, main elevation changes, and actual doorways/passages. Retain the overall roofs and key silhouettes that the camera will move around to view; openings must connect to genuine spaces beyond. Window grids, brick joints, decorative cornices, fine railings, and roof tiles are normally removed; if the source explicitly establishes that a grille creates occlusion or perforations, retain only the relevant sparse structure and aperture sizes.
- For vehicles, use one rounded cuboid body (different front and rear bevels indicate the front direction, at the same level of abstraction as the person proxies). Do not sculpt the front, hood, windshield, roof, or rear sloping surfaces; do not separate static wheels, mirrors, windshields, or lights into components. Preserve the number, size, position, and occlusion of the original independent vehicles. If wheel rotation is visible in the original video or wheel-ground/wheel-lifting events are involved, add only the necessary plain cylindrical wheels/support points; this does not justify restoring detailed styling of the whole vehicle.
- For furniture, use supporting surfaces, bases, or necessary occluding surfaces, removing slats, stitching, and decoration. Tables/chair backs that affect camera and person occlusion remain independent spatial components.
- For plants, use a small number of coherent, closed crown volumes without regular repetition, providing only the necessary near-camera passes, occlusion, and background mass. Do not build arrays of leaves or branches. Unrelated groups of trees may be merged; specific independent trees or traversal gaps must not be merged. Do not use an obviously repetitive array of spherical trees as a reference for real tree forms.
- Retain props according to events that can undergo acceptance checks. Doors/lids/drawers may be minimal rigid bodies with explicit hinges or slide rails. No hands does not mean no doors, no lids, or no opening/closing events. Key cups or props with specified counts must not be retained in the text while being entirely removed from the image.
- No text, IDs, arrows, trajectories, coordinates, grid lines, or debug UI may appear in the image. The project may contain planning data that does not participate in rendering, but hidden human bodies must not substitute for compliant proxies.


## Functional whitelist and minimum blocks (v0.4.0, takes precedence over general illustrative suggestions)

First list the functional entities that must exist, then allocate blocks. Do not treat an old project's object list as a mandatory retention list. Build nothing by default; only entities genuinely required by person counts, main spatial connectivity, photographic trajectories/reveals, key occlusion, or key events may enter the visible-geometry whitelist.

- One main body for each independent person. Other functional entities default to one primitive (cuboid, rounded cuboid, or cylinder; different front and rear bevels may indicate direction), at the same level of abstraction as the person proxies. Do not sculpt external contours or segmented slopes, or retain local protrusions, recesses, small panels, or trim from the original shape. Objects of the same type arranged in stacks, rows, piles, or columns (including rows of columns / lights / steps / roadside buildings, expanses of woodland, and a group of objects moving synchronously) must be combined into one overall volume. Only an item that is individually picked up, put down, or serves as the subject of an event gets its own block; for objects of the same type involved in sequential events, combine multiple adjacent objects into a segment, with no more than 12 segments across the entire video. Background objects that do not participate in action and are not major occluders (lights, chairs, small tables, musical instruments, equipment cases, signs, decorative pieces) have zero geometry; actual door and window openings are retained only when a person / object / camera passes through them or the camera frames a view through them. Ground markings, wall markings, light strips, text, residue, debris, stains, water marks, liquid flows, and smoke have zero geometry. Merge distant crowds into crowd-band volumes. For robotic arms with pick-and-place events, each arm has at most 2 straight rods + a pair of gripper blocks; without pick-and-place events, use one block for the whole arm. For mechanical demonstrations, use one block per synchronously moving group; do not build fasteners or small internal parts.
- Do not model clothing, towels, curtains, sheets, bedding, fabric folds, hair, straps, or flexible deformation, and do not build a simulated cloth sheet as a substitute. When they participate in key events, preserve object identity, ownership, movement start and end points, action windows, and outcomes in Q0 as semantic records. Spaces that genuinely determine camera traversal or key reveals must be expressed only with the minimum rigid boundaries, explicitly identifying these as passage constraints rather than cloth geometry.
- Visual furnishings default to zero blocks: do not build books, ornaments, decorative tableware groups, decorative lights, small-appliance buttons/grilles, window grids, cornices, stair railings, or wall panel divisions. Mention in the source text does not mean something must be geometrized. A specific key prop currently being operated still gets one block; do not delete objects whose explicit counts determine an event.
- A table is one supporting block; a chair is one seat block, with one additional block only if the original shot genuinely requires independent backrest occlusion; a bed is one block, with zero blocks for bedding; a static cabinet/appliance is one block, and furniture unrelated to events may be omitted entirely. Do not simplify an unrelated cabinet full of books into a cabinet full of books plus ten small blocks.
- Retain only the ground/main elevation changes, large enclosing walls, actual passages and openings, and important occluding volumes in the background. Do not retain one block for every small wall segment; merge continuous surfaces without openings. Do not merge across doorways, camera traversal holes, or person passages. For non-key vegetation and background buildings, retain only overall occluding bands; do not reconstruct decorative details tree by tree, window by window, or building by building.
- Retain independent moving blocks and real openings for doors/lids/drawers only in key state events. Any component beyond one main body must have a specific time window, event/photographic consequence, and explanation of why deleting it would cause failure; generic labels such as identity, support, or camera_anchor do not qualify it.
- `geometry_manifest` must record retained blocks and deleted details for each functional entity; every visible mesh not on the whitelist must be deleted. Review the actual images after production: a lower mesh count does not mean minimum blocks have been achieved, and joining multiple small parts does not count as merging.

Existing project experiments may reuse photographic/person trajectories as a frozen numerical skeleton, but their visible geometry must still be reconsidered under the whitelist above. Record baseline dependencies, and do not claim that query-only capability has been validated. New production tasks accept only a self-contained query.md.

## Person proxies and identity

Each complete person requiring a visible placeholder uses only one closed, broad, blunt volume with unequal width and depth and different front and rear bevels, with local -Y as the forward direction. No head, face, neck, shoulder/waist/hip shaping, hands, limbs, legs, feet, clothing, skeleton, IK, or hidden appendages. Do not merge a detailed human body and pass it off as a single body.

Fix the mesh and dimensions at creation and apply scale. Throughout the video, scale=(1,1,1). Normally, rotation.x/y=0; only location and yaw around the world vertical axis change. When a person falls or lies down in the source, the same block may be rigidly laid flat as a whole on the ground or a supporting surface (rotating around a horizontal axis, with transition duration following the source action and without penetrating the ground), and returned upright as a whole when getting up. Do not stretch, fold, change shape, or add cyclic gait/breathing jitter; squatting, sitting, kneeling, and bending forward still remain upright and must be recorded in `REPRESENTATION_LIMITS`. Each identity has a fixed `entity_id`, `entity_role='person'`, and `representation_level='L0'`. Do not use colored identity colors (pure plain clay model, user 10-19): all people and entities uniformly use neutral white / light gray matte, with identities distinguished only by position, size, contour, and slight differences in gray-white brightness.

Do not delete people because they leave the frame or become occluded, and do not add seated background guests to the main-character group. Retain corresponding proxies for every identity explicitly stated in the source text or group with an explicit person count; fix ambiguous distant counts according to Q0's implementation choice. Explicit split-frame/duplication effects must have shot branches, appearance windows, and disappearance reasons specified by Q0; do not pass off effect duplicates as naturally the same entity.

Before creation, check the space available to each identity throughout the video. Fixed seated guests may use fixed short bodies supported on seat surfaces; cycling or riding in a vehicle represents identity position only, not anatomy. An identity that must stand -> sit -> lie down still must not change shape or have its column buried in the ground (for lying down, lay the entire block flat as specified above), nor may furniture or camera positions be moved to accommodate the proxy. If the same fixed proxy cannot preserve key frame occupancy/occlusion in all required states, record `REPRESENTATION_LIMITS`, determine that the event is unsuitable for constraints based solely on L0 geometry, and hand it over to a downstream action-reference approach or a higher representation level; do not claim a geometric pass.

Build one coarse volume for attached items such as backpacks only when they change identity frame occupancy, key occlusion, clearance, or have an independent carrying event; do not build straps or assemble limbs out of props. Record support states and actual body contact separately. A source shot showing only a local hand view must not have an entire person column forced into frame.

## Photography and timing contract

Execute Q0's shot order, sole timeline, cut points, split frames, frame format, fps, duration, start and end compositions, viewing directions, rises and falls, roll, trajectories, speed phases, and near-far parallax according to their literal meaning. Phase changes do not introduce new cuts. Do not turn an existing compound flight into a generic push-in; do not add handheld movement to an originally fixed shot; intentional slight handheld movement must not be removed by "stabilizing the camera" either.

For each segment, the directing plan must list the visible landmarks at the start and end, subject screen positions and frame occupancy, foreground/midground/background, occlusion entries and exits, arrival times, actual movement directions, and camera states. Preserve numerical values given by the source; explicitly label values not given as implementation choices. Check world left/right and screen left/right separately; do not determine screen direction solely from yaw or world coordinates.

Record conflicts between original frame counts and duration first; do not silently alter speed. Trajectories are continuous within a shot, with no interpolation across hard-cut boundaries; do not remove original events shorter than a second.

Preserve the established camera viewing angle. Check proxy orientation only under the original photography; do not add arrows or noses or change camera positions to make orientation distinguishable. If it is unobservable, record that truthfully.

## Event causality and states

For every key event, specify: participants and objects -> preconditions -> reachable positions/support or contact conditions -> trigger agent and order -> necessary transition -> post-state -> hold window. If the source text requires a process, do not provide only an already completed state; if it requires only a final state, do not arbitrarily add opening/closing, waving, or new story events.

Actually execute opening/closing, arrival, departure, placement, object reorientation, and occupancy changes that can be expressed with rigid bodies. A door must not close without reason because a person passes through it; if the source requires it to remain open, maintain its original opening angle throughout the segment. Without hands, actual gripping during human operation of a door remains semantic, but the operator's approach timing and the causality of the door movement must be consistent. Moving objects must not teleport, pass through walls, or change state at the wrong time; the camera must actually move around solid objects, and fake doorways must not be rendered.

Only the portions of human/flexible performance that this representation cannot carry are recorded as `SEMANTIC_ONLY`, while preserving the action goals, participants, objects, phases, key ordering, and consequences in Q0. Unobservable does not mean successful. Important hand-object contact, passage between legs, precise footsteps, or full-body poses required by the source cannot be guaranteed solely by limbless columns.

## Rendering

Use only neutral matte materials, broad soft lighting, and readable ground-contact/occlusion layers. Do not bake in cinematic grading, film grain, realistic textures, strong outlines, strong depth of field, or cheap game-style highlights. All geometry throughout the video must use the same family of neutral white / light gray matte materials (pure plain clay model): do not use colors, texture maps, textures, text, emission, transparency, glass, or metal materials; the ground and background enclosure may use slightly darker light gray to distinguish layers. Avoid overexposure that makes blocks disappear or black roofs that obscure the space completely; necessary semi-transparent roofs must preserve readable perspective. This level does not pursue cinematic lighting; rendering serves only spatial legibility.

## Acceptance checks and duration handoff

Production records must include entity/component functions, actual specifications, rigid-body channels, key events, SEMANTIC_ONLY, REPRESENTATION_LIMITS, and UNRESOLVED. For every photographic and spatial requirement, record pass / fail / unobservable and actual frame evidence.

Reopen the saved project to verify meshes, person channels/dimensions, identity counts, actual output branches for each scene, passage clearance, support, and key states. Check the first and last frames, both sides of cut points, occlusion changes, near-camera passes, the pre/mid/post states of key actions, and decoding of the complete video. Correct camera values do not replace actual projection checks; checking only the files does not constitute spatial compliance.

If photography, key counts, routes, states, or causality fail, the result must not be marked as a compliant L1 final video. If key requirements are unobservable because of missing representation, this must be disclosed and a decision made on whether to upgrade; do not remove them from the denominator and then claim a better result. Realism scores cannot offset these mismatches either.

Output the clay model video at the full original duration; do not trim the story or add cuts for downstream API limits. If downstream limits genuinely exist, deliver a continuous time mapping and state-handoff recommendations: prioritize original cut points; for continuous shots, only attempt actual interfaces that support extension/continuation, or treat segmented approximations as experiments requiring explicit labeling. Do not falsely claim that the original continuous shot has been satisfied.

# Q0 | amazon_sports_abc00066_i2v | Assembly and Multi-Environment Display of a Mobile Ball Storage Rack

## 1. Production task and final video contract

Independently produce a product showcase video of a mobile ball storage rack with no people on screen: begin with a garage wide shot of the fully loaded rack, cut to a studio for automatic assembly without people, then show the hook end, the ball positions on each tier, the top basket and bat end, and the casters in sequence, followed by the fully loaded state on a porch and in the final garage. Use the minimum functional primitives to create an L1-level spatial clay model, and follow the S0 boundaries for people, geometry, appearance, and cinematography. This rendered final video is the formal deliverable; there is no subsequent video processing stage.

Use the sole input image `/workspace/reference/input.png` as the composition and layout constraint at second 0 for the first frame. Match the subject's position, scale, grouping, and occlusion in the image with primitives, and actually render the reconstructed three-dimensional scene. The image shows: the rack beside the wall on the right; the wall occupying the left and upper portions; a continuous large panel extending rightward behind the rack; part of a car spanning the bottom foreground; hooks and a bottle at the rack's screen-left end, and bats at its right end. Solve the first-frame camera from these relationships. Do not reconstruct the sunroof, car windows, ball surface panels, rod curvature, mesh, shadow patterns, or other removed details. This case has no additional red trajectory requirement.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All three-dimensional imagery in the formal final video and the delivered project must use Cycles.

The final video is **1280x720, landscape, 100% output scale, constant 30 fps, frames 1 through 548**. The nominal video-track duration is **18.27 seconds**; the actual encoded duration of 548 frames at 30 fps is approximately 18.2667 seconds, and the last frame starts at approximately 18.233 seconds. Frame 1 corresponds to second 0. Time t corresponds to frame round(t x 30)+1, clamped to frames 1 through 548 when outside the valid range. Do not change the overall playback speed, stretch the timeline, or merely change the encoding frame rate; the final state must be reached at frame 548.

There are no people, arms, or assembly tools at any point. Ignore sound, do not infer additional visual facts from the audio track, and do not create dialogue, music, or sound effects. The final video has no audio track. No product text, brands, logos, step labels, titles, subtitles, watermarks, circles or lines, blank labels, substitute color blocks, or debugging information may appear in the image.

## 2. Tools, runtime configuration, and directories

Do not read other cases, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading textures from the internet is prohibited, including color, normal, roughness, displacement, HDRI, environment maps, and material packages containing these files; do not circumvent this through webpage screenshots, caches, or third-party downloads. Use only procedural geometry, simple material nodes, world environments, basic lights, and general-purpose tools. Scripts, projects, and inspection records created during production of this case may be used. Save self-created resources and necessary caches with the project, and truthfully state their sources. Do not replace key events with textures or detailed materials.

If the execution environment provides Blender MCP (service name blender), `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; the full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to this case's scene; do not inspect other concurrent cases.

Use the following implementation choices, and save them in the final project and runtime records:

- Numerical checks directly evaluate the final project; fast composition and motion previews use Workbench or EEVEE, with preview output at 640x360. EEVEE previews use 16 samples, with no additional denoising; do not apply Cycles sampling settings to Workbench.
- Necessary representative Cycles frames use CPU, 32 samples, and OpenImageDenoise denoising; the formal full sequence uses CPU, 64 samples, an adaptive sampling threshold of 0.03, a minimum of 16 samples, and OpenImageDenoise denoising. CPU is the device choice for this case; detecting a GPU is not a substitute for evidence of the actual device used.
- Follow S0 for appearance and basic lighting. Do not assign identity colors, textures, transparency, glass, or metallic effects. Disable depth of field, motion blur, and volumetric effects.
- Implementation choice: output color space sRGB, display transform Standard, Look None, exposure 0, Gamma 1; confirm the actual values using runtime enumerations and by reading them after saving and reopening. Do not silently substitute another display transform.
- Save formal source frames as opaque RGB, 8 bit PNG, at `/workspace/work/final_frames/frame_0001.png` through `frame_0548.png`. Save the original renders of each branch needed for dissolves separately in `/workspace/work/transition_sources/`; all these branches also use the final Cycles configuration.
- Use FFmpeg to encode the final sequence of 548 frames as H.264, yuv420p, constant 30 fps, with no audio track. Implementation choice: libx264, CRF 18, preset medium; do not interpolate frames, drop frames, or change playback speed. Record the actual FFmpeg version, command, and output.

Save previews separately from formal frames. Temporary engine settings must not contaminate the final project. Restore Cycles and the specified settings before formal saving and rendering. The video must not contain preview frames from other engines.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, editable, and replayable, containing the final scene, animation, cameras, lights, materials, and necessary self-created resources and caches.
- `generated.py`: complete Blender Python source code that can execute independently and reconstruct the delivered scene.
- `scene_manifest.json`: entity, shot, and event records consistent with the final project and video.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`. Delivering only code, still frames, or production instructions is not sufficient. The source code must be self-contained and must not read old projects, old code, other source frames, or external scene data.

## 3. Required functional entities and fixed identities

### 3.1 Minimum product blocks

The same rack appears throughout all shots. Different environments may use independent scenes or product instances, but they share the same product identity, dimensions, grouping, and attachment ownership. Do not register newly revealed surfaces or the synchronized view within the door surface as another product.

Implementation choice: use rack width W=1.40 m as the unified scale, with rack height approximately 1.10W and main-body depth approximately 0.30W; these values establish a fixed scale, and the first frame must be checked against the input image for proportions and projection. All entities use cuboids, rounded cuboids, or cylinders; do not sculpt realistic shapes.

The visible product whitelist is as follows:

1. `rack.side_A`, `rack.side_B`: two narrow, tall primitives corresponding to the side supports at both ends. Each is a single cuboid, preserving the end positions, depth boundaries, and upper height. Do not create inverted-U curves or split them into front and rear uprights.
2. `rack.foot_A`, `rack.foot_B`: two base feet extending along the depth direction, each a single cuboid; because they join the side supports independently during 2.200-2.733 seconds, they cannot be merged into the side supports.
3. `rack.rail_group_low`, `rack.rail_group_mid`, `rack.rail_group_high`: three support groups, each a shallow cuboid, corresponding to the synchronized assembly group of the front and rear rods on each tier. The original product has six main ball-supporting rods in total. Record `constituent_count=2` for each group; do not create six slender rods. Each of the three groups separately preserves its tier height, front-to-back depth range, support height, and front-edge occlusion position. Maintain real gaps between groups; do not fill all three tiers with one solid box. The primitives do not imply that the original product has solid shelves. The actual openness between the front and rear rods and the independent contours of the two rods are listed as representation limitations.
4. `rack.top_basket`: a single shallow cuboid providing the top basket's independent descent, placement, support for the top load, and depth reference during the orbit; do not create mesh wires, holes, rims, or outward-flared side walls.
5. `rack.hook_group`: a single primitive corresponding to the three hooks and their mounting group at one end, with `constituent_count=3`; do not create three J-shaped hooks, coatings, or small connectors.
6. `rack.bat_support`: a single primitive at the other end, expressing independent bracket installation, bat-group ownership, and connection position; do not create repeated open fork slots.
7. `rack.caster_01` through `rack.caster_04`: four independent plain cylinders corresponding to the 2x2 mounting positions. They are the event subjects for individual movement to reachable mounting positions during 4.300-5.600 seconds and the final four-point support, so all four blocks must be retained. They do not roll anywhere in the video; do not add forks, swivel joints, connection dots, mounting axles, or locking pedals. Execute the caster close-up with the specified camera even so; do not treat the plain cylinder as evidence that pedal details are visible.

Joints, screws, and other fasteners have zero geometry. Do not supplement shape details with extra small blocks, and do not replace the specified primitives with a hidden detailed product.

### 3.2 Load and attachment counts

The total number of large balls is fixed at twelve: four basketballs on the upper tier, one basketball and three soccer balls on the middle tier, and one basketball and three volleyballs on the lower tier. They maintain fixed tier positions and relationships to the attachment ends throughout the video, without rolling, loading, or unloading.

Create five visible load blocks according to the rule for merging same-type objects in a row: merge the four upper-tier basketballs into one cuboid; on the middle tier, use one primitive for the basketball and merge the three soccer balls into one cuboid; on the lower tier, use one primitive for the basketball and merge the three volleyballs into one cuboid. For each group, the Manifest records the member count, each member's logical slot, and ball type. Do not create hidden detailed meshes of twelve balls. The single basketballs on the middle and lower tiers are at the hook end, with the other three balls at the bat end. Preserve the relative scale of basketballs versus other balls in the logical slots and group dimensions; do not create ball surface curvature, panels, or seams. Preserve the composition count of twelve, but do not claim, on the basis of five geometric blocks, that twelve balls have been individually displayed or that soccer-ball and volleyball surfaces can be identified.

The top-basket load has two editorial configurations:

- Opening: six small balls, without guessing their types, represented as one load primitive with six logical positions recorded; the overall occupied area and occlusion from the left half to the middle of the input image constrain this block. There are also two sports gloves, recorded at the other end of the basket, with no flexible geometry.
- From 10.033 seconds onward, in the top-basket close-up, porch, and final garage: six tennis balls, arranged approximately as three front-to-back adjacent groups, merged into one load primitive with six logical positions recorded; the two gloves still have only ownership and occupancy semantics recorded. Configuration changes occur only at the specified cuts. Do not animate ball-type changes, color changes, or glove movement.

Merge the four hanging bats into one vertical primitive, record `constituent_count=4`, and assign it to the bracket at the bat end; do not separate knobs, grips, bat bodies, or ring-like ridges. Use one cylinder for the water bottle, assigned to the hook end; do not separate the cap or neck ring, use transparency, or add objects inside the bottle.

The hat and two gloves are flexible attachments with zero geometry. Preserve the identity, ownership, shot windows, and stationary outcomes of the hat hanging at the hook end and the gloves placed at the other end of the top basket. Still record the intended action of the hat leaving the frame upward as the camera moves downward during 6.000-7.533 seconds, but the hat crown, brim, and contact with the hook cannot be observed in this representation, so this cannot be reported as a passed hat-function close-up.

The product, ball groups, bat group, water bottle, car, and environments are all stationary during display stages. Displacement, enlargement, and newly revealed surfaces in the image are produced by actual camera movement. Do not imitate camera movement with product translation, two-dimensional scaling, or background sliding.

### 3.3 Environment whitelist and openings

- Opening garage: flat ground, two main enclosing walls, a continuous large panel behind the rack, and a single partial-car primitive. Do not subdivide the panel. Use only one rounded cuboid for the car to create the large foreground occlusion; do not create a sunroof, side windows, seams, or roof curvature. Parking lines have zero geometry; retain only their semantic role as a ground reference in front of and to the right of the rack in the cinematography records. Do not reconstruct the wall lighting and shadows in the input image.
- Assembly studio: floor and continuous enclosing background, with no other furnishings. Preserve empty space on the left and the product position slightly right of center.
- Hook and ball-position display: only the floor and product. Distant ground marker bands and fine lines have zero geometry; do not add equipment or wall cabinets to fill the scene.
- Caster display on a court: only the ground and product. The two court regions, wide boundary lines, and angled markings are semantic records only; do not create surface patches, thick slabs, or line geometry.
- Porch: ground, necessary main wall, closed door surface, and large foreground railing occlusions. No person, object, or camera passes through the door, and no doorway leading to a hidden room is created. Use one solid primitive for the door surface; do not create glass, thin frames, or vertical divisions.
- For the porch railing, retain only one horizontal handrail primitive, at least three vertical occlusion blocks, and one right-side descending diagonal handrail primitive. The three vertical occlusion blocks are an implementation choice, with one serving the right-side square-post position; leave gaps between them through which the shot actually views the product. Do not reconstruct the entire row of thin bars individually here, and do not seal it into a completely opaque wall; a small number of continuous occlusions produce sequential occlusion and near-far parallax. Do not create stone boundaries, paving joints, or the repetitive rhythm of thin bars.
- Final garage: ground, main walls behind and to the right, a large door-panel volume on the left, and a low wall base. Shallow wall indentations, thin door edges, and paving joints have zero geometry. The wall base preserves only the main height difference and must not intrude into the support area beneath the wheels. The final segment also has one car-front-corner primitive, allowed to occupy only a very small area at the lower-left edge, without expanding into another main subject.

The synchronized product view within the door surface is a specified cinematographic effect, not a second physical entity, and does not form a passage. Implementation choice: use a synchronized Cycles render branch with the same time, product identity, and scene state to generate a simplified view with the corresponding orientation and occlusion; constrain this branch to the closed door surface using the per-frame projection of the door's four corners, and composite it into the actual three-dimensional render. Do not use the input image, external video, transparent materials, or reflective materials, and do not invent a room or furniture behind the door. Record the synchronized branch's camera, bounds, source frames, and product identity, and check cropping and parallax frame by frame; the door-surface effect must not be used as grounds for increasing the product count.

## 4. Sole cinematography and event timeline

Implementation choice: use perspective cameras throughout, with an initial focal length of 50 mm and depth of field disabled; solve the first-frame camera position from the input image's projection relationships. Determine the positions and orientations of the other shots from the image anchors below; do not change the product's position to accommodate framing. The total displacement of the slight drift during the assembly segment must not exceed 0.02W. No additional cuts, handheld movement, or self-moving product.

The execution table for times and frames is below. The right endpoint of each interval is the next stage boundary; frame ranges indicate actual output assignment. 2.733, 3.333, 3.633, 4.300, 5.600, and 8.700 seconds are only changes of stage within a shot, not cuts. Dissolves evaluate two actual three-dimensional render branches simultaneously, without geometry morphing or passage through scenes.

| Time interval (seconds) | Output frames | Shot and state |
|---|---:|---|
| 0.000-2.200 | 1-66 | A: Opening garage, move past the foreground car toward the fully loaded rack |
| 2.200-2.733 | 67-82 | B continuous shot: Side supports join the base feet |
| 2.733-3.333 | 83-100 | B: Three tier support groups move into place |
| 3.333-3.633 | 101-109 | B: Semantic window for joint fastening; basic rack stable |
| 3.633-4.300 | 110-129 | B: Top basket, three-hook group, and bat bracket installed |
| 4.300-5.600 | 130-168 | B: Four casters installed; empty rack lowered onto the ground |
| 5.600-6.000 | 169-180 | B: Brief hold on the completed empty rack |
| 6.000-7.533 | 181-226 | C: Hook-end close-up, move downward to the base foot |
| 7.533-8.700 | 227-261 | D continuous shot: Lower-tier four-ball groups, begin moving upward |
| 8.700-10.033 | 262-301 | D: Continue upward past the middle and upper tiers |
| 10.033-11.567 | 302-347 | E: High-angle close-up of the loaded top basket, rise and orbit around the bat end |
| 11.567-11.833 | 348-355 | Short dissolve between E and F |
| 11.833-14.200 | 356-426 | F: Approach the target caster from a low position with a small orbit |
| 14.200-16.400 | 427-492 | G: Slide along the outside of the porch with a small orbit |
| 16.400-16.933 | 493-508 | Short dissolve between G and H |
| 16.933-18.270 | 509-548 | H: Slow push-in and slight lateral move in the final garage, ending on the complete loaded rack |

Dissolve weights change continuously over the original time intervals; evaluate them at valid sampling times, without turning the nominal 18.270 seconds into frame 549. H's final composition and all final states must be reached at frame 548, approximately 18.233 seconds.

### A | 0.000-2.200 seconds: Move past the car roof toward the fully loaded rack

The first frame is the high, oblique downward-looking composition corresponding to the input image. The car primitive spans the bottom foreground, and the rack stands beside the wall on the right; both its top and bottom are within the frame. Preserve the logical ownership of the fully loaded rack, top-basket load, and attachments on both sides, as well as the initial support by four wheels. Do not add meshes for flexible attachments merely because their identities are recorded.

The camera moves slowly forward and slides slightly right, passing over the car roof while continuing to face the rack. The product gradually grows larger and moves from the right toward a more central position; the car roof recedes relatively toward the bottom and lower right of the image, with only a small amount of car body remaining on the right near the end. The walls, panel, and ground undergo actual perspective changes with the camera. The car primitive must actually occupy the foreground; do not replace its exit with a fixed mask. No sweeping lights, rolling balls, or title graphics.

### B | 2.200-6.000 seconds: Continuous automatic assembly without people

At 2.200 seconds, cut directly to an oblique downward studio view, with the product slightly right of center and empty space on the left. The camera is nearly stationary, with only very slight drift. Maintain the same shot throughout. The full rack width, base feet at both ends, and final top attachments and four casters must all be readable.

- 2.200-2.733 seconds: The precondition is that the side supports at both ends are separated above their respective base feet, with the other parts not yet installed. The two side supports descend smoothly in synchronization, each joining its corresponding base foot; they remain stable after joining. The rigid bodies must have continuous displacement and reachable joining positions, rather than directly showing an already completed state. The inverted-U appearance is not represented, but the counts and pairing of two supports and two base feet remain unchanged.
- 2.733-3.333 seconds: The three support groups move continuously from reachable outside positions into the space between the ends, forming the lower, middle, and upper tiers in sequence. Each group represents two long rods paired front-to-back; record the original requirement of six rods in the member records, while actually depicting installation through movement of three synchronized groups. Implementation choice: stagger the start times of the three groups within this window, with all in place before 3.333 seconds, and add no cut. Preserve the depth of the three tiers, the gaps between tiers, and end connections; do not overlap the three groups at the same height.
- 3.333-3.633 seconds: Preserve the full 0.300-second window for joint fastening. The process semantics are completion of fastening at the long-rod joints, and the result is a stable basic rack. Fasteners have zero geometry, so do not create unmotivated large bolts, tools, flashes, or substitute graphics; the observable content in this window is that parts stop after reaching their positions and remain joined. Screw placement itself is not observable.
- 3.633-4.300 seconds: The top basket descends from above into the space between the two end supports; the three-hook mounting group approaches from outside the hook end, and the bat bracket approaches from outside the other end. The three groups separately connect at their specified upper connection positions and stop, with the tops of the side supports still higher than the top basket. Actually execute the joining of three independent rigid blocks; do not substitute the mere appearance of a final state. There are no ball loads, hat, water bottle, bats, or casters at this point.
- 4.300-5.600 seconds: The precondition is that the empty rack's base feet are temporarily above the ground, with each of the four casters below its own mounting position. After the four casters continuously approach and join, the rack and already connected parts descend smoothly as a whole until all four cylindrical wheels are tangent to the ground and provide support. Implementation choice: complete installation before 5.000 seconds and complete lowering to the ground during 5.000-5.600 seconds. Do not slide after landing or add rolling, stepping, or automatic locking.
- 5.600-6.000 seconds: Hold the complete empty rack, with the three tier support groups, top basket, three-hook group, bat bracket, and four wheels all installed. The camera has only a small, smooth drift, providing a hold on the complete structure without inserting step markers.

Support groups, supports, base feet, and attachments must not interpenetrate or wobble in later stages. Use only the specified cuts between the empty rack and loaded displays; do not add a ball-loading process.

### C | 6.000-7.533 seconds: Hook-end close-up, move downward to the base foot

Cut directly to a hook-end close-up. The product body has an unloaded-rod configuration, the hat's logical position is near the hooks, and the water bottle actually hangs beside it; there is no hat-placing or bottle-hanging action. The start includes the upper side support, the side block of the top basket, and the hook-group position.

The camera moves slowly downward along the side frame. According to the original action intent, the hat position leaves the image upward, and the bottle enters the image center; continued descent reveals, in sequence, the lower support group, bottom of the side support, base foot, and the two casters at that end. The water bottle and other entities are fixed and do not swing. Use actual vertical camera movement to produce changes in ground perspective.

Do not represent the hat crown, brim, hanging loop, bottle transparency, bottle cap, or thickness of the lower edge; checks can verify only the water-bottle primitive, ownership position, and downward route, and must not list these details as implemented.

### D | 7.533-10.033 seconds: Continuous rise from the lower tier to the upper tier

At 7.533 seconds, cut to an oblique front close-up of the rack's lower tier. The opening viewing direction places the hook end on screen left, with one basketball slot at the left end and three volleyball slots on the right, represented by two load primitives, both supported by the lower-tier support group. The front casters and base feet are visible in the lower part of the image, with structure and background gaps retained above.

During 7.533-8.700 seconds, the camera rises slowly. The wheels and base feet leave the frame downward, the lower-tier load gradually approaches the bottom edge, and the support group and bottle on one side remain visible. Do not add ball-loading, throwing, or rolling actions.

During 8.700-10.033 seconds, do not cut. Maintain an oblique front angle close to the rack body and continue upward, first passing the two load blocks for one basketball and three soccer balls on the middle tier, then reaching the merged block of four basketballs on the upper tier. The front edges of the support groups pass through the image with fixed dimensions and credible perspective. Near the end, the upper tier occupies the main area, and the top basket and upper portions of both end supports enter the frame. The bottle may appear only partially at the edge; the appearance of the hat's edge is a semantic record only. Differences in ball-type surface panels are not observable; do not compensate with added patterns or identity colors.

### E | 10.033-11.567 seconds: Loaded top-basket close-up, rise and orbit around the bat end

Cut directly to a slightly elevated oblique side close-up. Switch the top basket to the editorial configuration of six tennis balls and two gloves; represent the tennis-ball group with one block, and give the two gloves zero geometry. The merged load of four upper-tier basketballs remains below the basket, with other tiers partially exposed. At the bat end, the four bats form a merged vertical block with fixed ownership by the bracket.

The camera rises smoothly and makes a small arc around the rack's bat end, gradually changing from a more frontal long-side view to an oblique end view. The top-basket depth and the bracket's connection position on the side support are gradually revealed, and the bat group becomes a prominent vertical structure close to the camera on the right. The product and attachments do not rotate. Do not create basket holes, ball seams, glove fingers, bat knobs, or fork slots, and do not equate close-up enlargement with readability of these details.

### 11.567-11.833 seconds: Short dissolve from the top-basket close-up to the court base foot

Use a short dissolve between the top-basket and bat-end close-up and the court caster close-up, using only the two actual three-dimensional render results. The outgoing branch maintains the loaded configuration and stationary bat group, while the incoming branch reveals the court base foot and casters. Implementation choice: both branches hold their respective transition-end camera positions during the transition; after the transition, F begins the specified approach. Defocus or blur is not required, and the product structure does not change.

### F | 11.833-14.200 seconds: Court caster close-up, approach with a small orbit

At the start, the base foot, part of the load block containing the lower-tier basketball, and adjacent casters are visible. The camera stays close to the ground, approaching one front caster smoothly along the base foot while making a small arc.

The target caster gradually moves to the center of the image and becomes noticeably larger, while the other wheels and loads are cropped out; the wheel remains in contact with the ground. End with a stable view of the same target wheel. The product does not slide, the wheel does not roll, and there is no stepping action. Actual geometry produces the ground relationships beneath and behind the wheel and the near-far parallax.

The originally required fork, swivel joint, side connection point, curved pedal, and ground boundary lines retain only their display purposes and relative-position semantics, with no added geometry. Having the pedal on the near side of the tire and unobscured is the original functional display target, but this representation does not contain that component. It must be recorded as unobservable; do not claim that the locking-function close-up passes.

### G | 14.200-16.400 seconds: Lateral slide and orbit outside the porch railing

At 14.200 seconds, cut directly to a wider oblique porch view. The fully loaded rack starts in the upper-left area of the image, in front of the main wall and closed door surface. The foreground horizontal handrail and minimum vertical occlusion blocks obscure the rack's middle and lower portions, with the diagonal handrail and square-post position visible at the lower right.

View the product from its other long side: the bat group is at the screen-left end, and the hook group and water bottle are at the right end; the middle-tier soccer-ball group is on the left and basketball on the right; the lower-tier volleyball group is on the left and basketball on the right; the logical position of the top-basket gloves is on the left, with the six-tennis-ball group extending rightward. The hat's logical position remains at the right-side hook end. These screen relationships must be achieved through camera orientation; swapping the positions of loads or attachments on the product is prohibited.

The camera slides smoothly along the outside of the railing with a small arc. The rack gradually moves from the left toward the center-right, revealing more of the complete frame, wheels, and synchronized simplified view within the door surface. Clear parallax occurs between the nearby railing and distant rack, and the vertical occlusion blocks obscure the loads in sequence as the camera moves. The camera does not pass through the railing or door surface, and the entities and attachments do not move.

The synchronized branch within the door surface updates at the same camera time and appears only within the door-surface bounds, without adding a product identity. The original count of fine vertical bars and dense occlusion rhythm are not reconstructed by the minimum three blocks; actual checks cover coarse occlusion, parallax, visible gaps, and the synchronized view, without claiming that the original railing details pass.

### 16.400-16.933 seconds: Dissolve from the porch to the final garage

The porch, railing, and synchronized view within the door surface gradually fade out, while the final garage's main walls, left-side door panel, wall base, and ground fade in. The brief overlap of two environments is a shot dissolve, not the product passing through a wall or moving by itself. Use only self-produced three-dimensional Cycles render branches.

The product uses the same loaded configuration and viewing relationship from the other side as on the porch, with the hat's logical position and water bottle on the right and the bat group on the left. Implementation choice: H holds its starting camera position during the transition and begins the slow push-in after 16.933 seconds. Only the final garage remains after the transition.

### H | 16.933-18.270 seconds: Slow push-in and slight lateral move in the final garage

The fully loaded rack starts left of center, with the main wall behind and to the right, the door panel on the left, the wall base at the bottom, and the ground establishing spatial relationships. The camera pushes in slowly while making a slight lateral move and framing adjustment, bringing the rack gradually from left of center to near the center and making it slightly larger overall.

The logical configuration remains unchanged: four basketballs on the upper tier, three soccer balls and one basketball on the middle tier, three volleyballs and one basketball on the lower tier, six tennis balls and two gloves in the top basket, four bats on the left, and the hat and bottle on the right. Visible loads use the specified merged blocks, with no geometry for gloves or hat. All four wheels continuously support the rack on the ground.

The car-front-corner primitive enters from the lower-left edge because of camera movement, occupying only a very small area without obscuring the product body. The last frame holds a medium-long shot of the complete fully loaded rack, without cropping the top arch frame or bottom wheels, and with no subtitles, text cards, or fade to black. In this representation, the top arch frame corresponds to the fixed upper boundaries of the supports at both ends; do not reconstruct the curved shape. Reach the final state at frame 548; do not render an additional frame 549 to complete it.

## 5. Events, representation limitations, and separate acceptance checks

Write the following into `SEMANTIC_ONLY`, `REPRESENTATION_LIMITS`, and the inspection records. Do not use semantic records as a substitute for visual success:

- Preserve the count of six ball-supporting rods and their front-to-back pairing in the member records of the three synchronized support groups; the independent shapes of the two rods, openness between them, and actual rod-to-ball contact are not observable. The actual displacement, tier positions, joining, and stable resulting states of the three support groups must be observable.
- Preserve the counts of twelve large balls, six top small balls or tennis balls, four bats, and three hooks in group-member records, but after merging rows, they cannot be individually counted clearly; ball-type surfaces, hook shapes, and bat contours are also not observable. Check geometric group counts, source member counts, tier positions, and screen-end relationships separately.
- The hat and gloves have zero geometry. Preserve their hanging or placement ownership, windows, and stationary outcomes; their visible contours, occlusion, and contact are not observable. Flexible-object contours in the input image must not be used as a reason to restore modeling.
- The fastener action during 3.333-3.633 seconds is not observable. Preserve the original duration, participating joints, sequence, and stable outcome. Do not remove this window or claim that screw movement has been shown.
- Individual installation of four casters and four-point support must actually be implemented; local structures such as forks and pedals have no geometry. The caster close-up can verify only the target wheel's approach, enlargement, ground contact, and fixed state, and cannot pass pedal acceptance checks.
- The car primitive preserves foreground occlusion and parallax, without expressing actual roof curvature, sunroof, or side windows. Ground markings, paving joints, wall indentations, panel subdivisions, and mesh-basket holes are outside the geometry acceptance scope. Record the impact of their absence on the original cinematographic references.
- The synchronized view within the closed door surface is a restricted cinematographic branch and must be separately checked for corresponding orientation, action, cropping, and occlusion; if it cannot be aligned, record a failure rather than deleting the branch and claiming the cinematography is complete.

Record each assembly event by participants and objects, preconditions, reachable positions or support conditions, trigger sequence, continuous transition, resulting state, and hold window. Descents, inward movements, joining, landing, and settling that can be expressed with rigid bodies must actually be completed. The absence of people or tools is not a reason to omit the assembly process.

Check cinematography, group-member counts, visible geometry, routes, event causality, and final states separately. Requirements that are unobservable because of missing representation at this level must be disclosed; if individual visibility of key counts, paired-rod support, hat function, pedal details, or fine-railing occlusion is determined to require visual verification, the representation must be upgraded. Do not secretly add details to this project or call it an acceptable final video.

## 6. Inspection, repair, and deliverable records

Use the fastest effective inspection method for each purpose: numerical and animation evaluation to check specifications, part positions, and contact; viewport, Workbench, or fast EEVEE to check structure, composition, occlusion, both sides of cuts, and movement. Before formal completion, necessary representative Cycles frames from the final project must confirm the first-frame primitive layout, three tier support groups, pre-, mid-, and post-assembly states, water-bottle boundaries, four-wheel installation and support, target caster close-up, synchronized view within the door surface, railing occlusion, and final state. Repair affected portions. Do not list removed thin rods, mesh wires, ball seams, pedals, or flexible objects as passed. Formally render the full video only after Cycles sample frames confirm S0 appearance and geometric readability.

Fast previews cannot replace the final Cycles video. Do not rerender the entire video after every adjustment.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record each check's purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs; record numerical checks separately from actual visual checks. There is no fixed number of inspection rounds. Do not repeat checks that add no new information, and do not compute or verify hashes. Verify the actual Blender version, device actually used, final Cycles engine, dimensions, output scale, frame rate, 548 frames, and duration. Save evidence of actual execution, rendering, and encoding, and the sources of self-created resources; GPU availability does not mean actual use has been confirmed. Truthfully record unknowns or failures, and do not write complete for unfinished work.

Inspection records must cover the first and last frames, both sides of every hard cut, the start, middle, and end of both dissolves, pre-, mid-, and post-states of each assembly stage, the foreground car's exit and final-segment entrance, upward and downward camera movement, orbit around the bat end, wheel ground contact, sequential porch occlusion, and synchronized view. For each cinematographic and spatial requirement, record pass / fail / unobservable and actual frame evidence; camera coordinates or file existence do not substitute for actual projection checks.

Before delivery, reopen `scene.blend` to check animation and resources, confirm that the source code can reconstruct independently, fully decode `scene.mp4`, and verify H.264, yuv420p, no audio track, dimensions, constant frame rate, frame count, timestamps, and duration. Use actual render records to confirm that the entire formal final video comes from Cycles.

During the reopening check, also verify: the visible mesh whitelist, person count of 0, fixed identities, actual output branches, group-member records, continuous rigid-body channels, joining and support, the door surface remaining closed throughout, no hidden detailed assets, and no missing frames or accidentally included frames from other engines. Run the independent source-code reconstruction test in a new empty scene, record its results and failures, and do not overwrite the delivered reopenable project.

`scene_manifest.json` contains five main fields:

- `SCENE_TITLE`: record the title of the target clay model video.
- `SCENE_SUMMARY`: record a summary of the actually implemented scenes and main actions.
- `SHOT_PLAN`: record the actual shot time intervals and cameras.
- `ENTITY_MANIFEST`: record the correspondence between entities and actual object names in the project.
- `KEY_EVENTS`: record key event times and contact and support relationships.

Within these five main fields, record product identity, scene instances, merged-group member counts and slots, configuration switches, synchronized-view branches, time mapping, and actual frame evidence; save `geometry_manifest` within `ENTITY_MANIFEST`, listing the retained primitive, time window, function, and removed details for each functional entity; save `SEMANTIC_ONLY`, `REPRESENTATION_LIMITS`, `UNRESOLVED`, and event acceptance results within `KEY_EVENTS`. Record the actual L1 representation, without entering unverified pass conclusions. After repairs, update the source code, project, video, Manifest, and inspection records together.
