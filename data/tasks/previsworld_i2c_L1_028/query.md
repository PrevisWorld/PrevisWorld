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

# Q0 | youtube_navWzVv_nPE_i2v | Continuous Summit Orbit Aerial Spatial Previsualization

## 1. Production Goal and Final Video Specifications

Independently produce a **25-second, 1280x720, constant 30 fps, 750-frame, single-shot, landscape, silent** aerial spatial previsualization of a mountain summit. Reconstruct the summit, nine hikers, a backpack, a fixed marker pole, and the mountain masses responsible for camera parallax using the minimum number of primitives; complete continuous animation, actual camera flight, inspection and repairs, and the final video. Human and non-human entities must use the same level of abstraction, without detailed human anatomy, clothing, rock strata, plants, or prop shapes. Appearance descriptions provide identity or contextual semantics only, not detailed modeling requirements. The video actually rendered for this task is the final video, with no subsequent appearance replacement or video processing stage.

Use **Blender 4.5.3 LTS**. **Cycles must be used to render and finally export the clay model video**. All three-dimensional scenes in the final video and the delivered project must use Cycles, with the output scale set to one hundred percent.

Fixed specifications: width 1280, height 720, landscape, fps=30.0, duration_seconds=25.0, frame_start=1, frame_end=750, shot_structure=single, codec=H.264, pixel format yuv420p, audio=silent. The entire video consists of one continuous shot with no cuts; the following segments are all phases within that shot.

The project runs from frame 1 through frame 750, with frame 1 corresponding to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The start time of the last frame is 24.967 seconds, and the required end state must be reached at frame 750; the total video duration is 25 seconds. Produce according to these times, without relabeling the encoded frame rate, changing the overall speed, stretching, or repeating still frames to fill the duration.

Actual evaluation uses t=(frame-1)/30; the exact time of frame 750 is 749/30 seconds, with 24.967 seconds being its three-decimal representation. Phase boundaries map as follows: 0 seconds -> frame 1, 2.5 seconds -> frame 76, 6.5 seconds -> frame 196, 10.5 seconds -> frame 316, 13 seconds -> frame 391, 15.5 seconds -> frame 466, 18.5 seconds -> frame 556, 21 seconds -> frame 631, 23 seconds -> frame 691, 25 seconds -> clamped to frame 750. Record each boundary only once; do not create duplicate frames or additional shots.

## 2. First Frame, Entity Identities, and Required Space

### 2.1 Composition at Second 0

Use the sole input image `/workspace/reference/input.png` as the composition and layout constraint at second 0, with the first frame actually rendered from the reconstructed three-dimensional scene. Do not require access to the original video or other source frames. Check the subjects' positions, scales, front-to-back depth, support surfaces, and occlusion against the image using primitives; do not reconstruct mottled surfaces, clothing, hair, grass blades, or gravel.

The required visible relationships in the image are: P01 is horizontally centered, with its full footprint extending across the image's horizontal midline; P02 and P03 are on a lower platform at the lower right; P04 and P05 are on the summit edge at the rear left; P06-P09 are loosely distributed on a more distant ridge crest at the rear right. The foreground slope occupies most of the lower half; the valley and multiple mountain layers occupy the background, with a large expanse of sky above. A broad, thick outcrop mass is nearby on the left, and diagonally arranged rock masses extend from the center to the lower right; do not replace them with a flat disc or randomly scattered small spheres.

Implementation choice for first-frame projection anchors, based on approximate measurements from the input image: the horizontal center of P01 is approximately 0.50 of the image width, and its body height is approximately 0.09 of the image height; the combined center of P02 and P03 is approximately (0.64,0.79); P04 and P05 are approximately at (0.30,0.47); the distant group's center is approximately at (0.80,0.38). These approximations support projection calibration and do not override the input image itself. The crouched/seated and bent-over poses of the two nearby people cannot be fully expressed by proxies at this level and must be recorded separately; do not describe the upright proxies in the first frame as a pose match.

### 2.2 Required Entities and Groups

Preserve nine independent person identities, each represented by a single fixed closed rigid body, without deleting or duplicating them when occluded, out of frame, or revealed again. Distinguish them by number, position, fixed dimensions, and orientation, not by identity colors or on-screen labels.

- P01: The central adult man, slim, standing in a fixed position on the central raised rock ridge. The same identity and support region throughout the video.
- P02: The nearby hiker wearing a hat, corresponding to the first nearby person in the original description. Starts in a low posture, rises in the middle-to-late portion, has a target action of bringing both arms near the head at 21-23 seconds, and lowers both arms in the final portion. Do not model the hat.
- P03: The nearby companion, corresponding to the second nearby person in the original description. Starts bent toward the ground, becomes more upright in the middle-to-late portion, and ends beside the backpack.
- P04, P05: The two standing hikers at the rear left in the opening, one tall and one slightly shorter. Preserve both identities; asynchronous short-distance steps and looking around are allowed.
- P06-P09: The four distant-group hikers at the rear right in the opening. P06 is the identifiable person described as leaving frame later and reappearing earlier. Each of the four has individual exit and entry timing and short-distance steps; do not merge them into a crowd strip or increase the headcount.
- B01: The sole backpack, one independent primitive. At the opening it is close against or overlapping P02's back; in the middle it moves to an adjacent rock edge and the ground; at the end it is beside P03's feet. Only one instance; straps, openings, fabric, and deformation have zero geometry.
- M01: The sole marker pole beside the trail, one fixed slender cylinder. Preserve it to accomplish the photographic anchor events of appearing on the right, passing through the foreground, and leaving on the left; do not add a sign face, text, flags, or a separate base model.

Fix each person's mesh and dimensions at creation and apply scale, with scale=(1,1,1) throughout the video. Each person has a fixed entity_id, entity_role='person', and representation_level='L0'. Local -Y is forward; front-back asymmetry comes only from different bevels on the body primitive. No heads, faces, limbs, skeletons, hidden human bodies, or cyclic walk animations. Normally animate only location and yaw. This case has no falling or lying-down events; do not add tipping around a horizontal axis.

### 2.3 Minimum Terrain and Background Masses

The visible geometry whitelist is as follows. Express the main terrain elevation differences only through primitive scale, position, and overall tilt; do not sculpt rock contours, cracks, or surface subdivisions.

- T01: The broad, gently sloping main ridge-top support, one large cuboid, slightly tilted overall, supporting the summit edge and distant group's positions. The surrounding descent is expressed through its height relationship with the foreground slope and background mountains.
- T02: A combined mass for the descending foreground slope and the broad, thick lower-left outcrop, one globally tilted cuboid. It provides coverage across the lower half of the first frame, near-field parallax, and mid-shot occlusion of the lower portions of the nearby people; do not separately create gravel, grass clumps, or cracks.
- T03: The raised rock ridge beneath P01's feet, one support block. Preserve its main elevation difference above the surrounding slope; do not split it into separate blocks for the left and right feet.
- T04: The combined diagonal rock-slab group from the center to the lower right, one diagonally placed cuboid. It provides the image's large diagonal mass and the occlusion changes at 6.5-18.5 seconds; merge all slabs, grooves, and small fragments, without preserving the individual slab count.
- T05: The low platform occupied by P02, P03, and B01, one support block, lower than P01's support surface and physically connected to the surrounding slope. The platform has sufficient clear space for the backpack to move continuously from the back to the ground.
- T06: The independent rock surface occupied by the lower-left person in the final portion, one support block, used for edge cropping, reappearance, and final support at 15.5-25 seconds. P04 occupies it in the project; this is only an internal continuity implementation choice to maintain nine people, not a claim that the source image's distant and nearby identities have been confirmed.
- N01: The near ridge that enters from the left during the middle of the orbit, passes behind P01, and exits to the right, one broad primitive. Its gently rounded top is recorded semantically only; do not sculpt separate domes, scree slopes, or shrub shapes.
- F01-F03: Three continuous distant mountain bands, each a single overall mass, staggered in height, distance, and orientation to create real parallax, a valley opening, and the reveal of broad, long ridges. Include the sharper distant peaks in the overall envelope of the farthest layer; do not create separate decorative peak blocks.

Ground support consists only of T01-T06 and any necessary continuous underlying surface. No person or camera crosses a closed boundary on the bare-earth trail; do not separately create a path strip, steps, or subdivision outlines. Express its walkable region through continuous clear space on the existing support surfaces. There are no buildings, caves, doors, windows, or holes requiring passage; do not invent hidden spaces.

Plants, dry grass, gravel, cracks, ground cover, narrow road strips, patches of earth, small ground markers, base details, settlement specks, and cloud surfaces all have zero geometry. Preserve brief contextual semantics of a rocky summit, interspersed vegetation, cloud cover, and valley roads, without adding small background objects based on them. Cloud cover is sky context; do not rewrite it as a clear-weather story. Leave a large expanse of sky empty above the subjects; do not create decorative cloud cards. Disclose any insufficient grass-blade occlusion, rock-crack legibility, or cloud thickness caused by removing these details.

All mountain masses remain fixed in world space, with sufficient three-dimensional continuation behind them for the camera to orbit; do not use distant-view images, backdrop cards, a mountain turntable, or two-dimensional translation.

### 2.4 Implementation Choices for Scale and Camera Framework

The following values are production implementation choices, not measured source coordinates. Units are meters; P01's support region is near the world origin, +Z is up, the first-frame camera is on the -Y side, and world +X roughly corresponds to screen right in the first frame.

P01's fixed body height is provisionally 1.8 meters; P04 and P05 are provisionally 1.75 meters and 1.60 meters tall. P02 and P03 use fixed shorter bodies that match their low-posture envelopes in the first frame, with initial candidate heights of 1.0 meters and 1.1 meters respectively; also check their final-portion screen coverage before creation, and do not change their dimensions anywhere in the video after selection. They cannot simultaneously reproduce the real height change between a low posture and normal standing and must be recorded as a representation limitation.

Initial candidate horizontal positions: P01=(0,0), P02=(6,-7), P03=(7,-7.8), P04=(-12,8), P05=(-10,9), P06=(15,17), P07=(16,16.5), P08=(17,16), P09=(19,19). Determine Z from each actual support surface; do not embed them in the terrain. The candidate main summit horizontal extent is approximately 45x35 meters, with the low platform approximately 2 meters below the central support surface. Adjust these three-dimensional values only during initial construction calibration to satisfy the input image projection; the final scene remains fixed, with no mountain movement or person scaling within the shot.

Use one perspective camera, with a candidate focal length of 50 millimeters and sensor width of 36 millimeters, fixed focal length, no roll, no handheld movement, and no obvious zoom. The candidate horizontal orbit radius is 40 meters, aimed near the middle of P01's body. Define a same-direction orbit by camera position C(t)=(R sin theta,-R cos theta,H), equivalent to an R cos formulation, with theta increasing from 0; the camera actually moves around the outside of the summit rather than rotating in place.

The camera framework node implementation choices are: 0 seconds (theta=0 degrees, height relative to target 24 meters), 2.5 seconds (10 degrees, 23 meters), 6.5 seconds (42 degrees, 16 meters), 10.5 seconds (84 degrees, 10 meters), 13 seconds (120 degrees, 8.5 meters), 15.5 seconds (160 degrees, 8.5 meters), 18.5 seconds (202 degrees, 10 meters), 21 seconds (235 degrees, 16 meters), 23 seconds (267 degrees, 20 meters), frame 750 (300 degrees, 24 meters). Connect them with continuous smooth curves without reversal or abrupt changes; maintain a relatively low height at 13-15.5 seconds, transition gently at 15.5-18.5 seconds, then continue rising. The radius, node angles, heights, and aim point may be corrected during initial projection calibration, but do not change the phase times, orbit direction, combined descending-then-rising movement, subjects' entry and exit order, or stable small screen coverage. Save the final actual nodes and curves, not only these candidate values.

## 3. Sole Camera and Action Timeline

### [00:00.000–00:02.500] Begin with a High Wide Shot, Establishing the Summit Distribution

The first frame of the high wide shot corresponds to the input image: P01 is fully visible on the central raised rock ridge, P02 and P03 are on the low platform at the lower right, P04 and P05 are on the rear-left summit edge, and P06-P09 are on the rear-right distant ridge crest. The foreground rock slope, valley, multiple distant mountain layers, and large expanse of sky form the aerial composition.

The camera immediately begins moving laterally around the summit in the same direction while descending slightly, continuously aiming near P01. Nearby terrain and the projections of P02 and P03 move toward the lower center of the image, while distant peaks slide right more slowly; these different parallaxes must arise from real depth. P03 makes one very small lift of the lower back and torso before bending down again, while P02 remains seated low or half-crouched; record only the semantics and windows of their posture actions, keeping the proxies' fixed upright shapes and adding no jitter to impersonate the actions.

### [00:02.500–00:06.500] Continue the Descending Orbit as the Distant Right Group Gradually Leaves Frame

Maintain the same-direction orbit and slow descent, without a cut or obvious zoom. P01 remains nearly fixed at the center of the image as the viewing angle gradually approaches a side view; the foreground diagonal rock mass moves left. P06-P09 move toward the right edge, taking asynchronous short steps and being cropped out in succession; P06 leaves later, and by 6.5 seconds the distant group has largely exited on the right. Do not delete instances.

The projections of P04 and P05 move closer and partially overlap, moving behind P01 while remaining two people. P02 and P03 move from the lower right to slightly left of the lower center. P03 continues bending over; P02's targets of adjusting the seated posture, shoulders, back, and legs remain semantic. B01 stays immediately beside them throughout and must not be duplicated on the ground early.

### [00:06.500–00:10.500] The Two Low-Posture People Shift to the Left as the Platform Is Revealed

Continue the same-direction descending orbit. P02, P03, and the platform project into the lower left, while P01 stands fully visible in the center. P02 first raises the upper body slightly, then bends low near a rock block; P03 remains bent at the waist. Adjustments to hand and foot support cannot be verified with limbless proxies.

P04 and P05 gradually emerge from behind P01 onto the rear-right ridge crest, first overlapping and then separating. The gentler trail region and M01 on the right begin to become clear, and the opening onto the valley and distant mountains widens. B01 becomes more visible by the rock edge at P02's back and leaves its against-the-back position along a continuous trajectory; no teleporting and no second backpack.

### [00:10.500–00:13.000] Lower Side View as the Near Ridge Enters from the Left

The camera reaches a lower aerial height, with a clearly shallower downward angle than at the opening, while the near support surfaces remain visible. P01 appears in side or rear three-quarter view, maintaining position and support. N01 enters from the left, the distant valley opens behind it, and P04 and P05 move gently along the summit edge while their projections continue right. The trail region and M01 on the right are clearly visible.

P02 and P03 are on the left slope, retaining their low-posture semantics; large rock masses such as T02 and T04 begin to occlude the lower portions of their bodies. Do not fill this in with grass-clump geometry. B01 actually settles onto a support surface near the adjacent rocks and ground, without passing through a body or rock surface.

### [00:13.000–00:15.500] Orbit to the Man's Back as the Two Standing People Leave the Right Edge

N01 moves from the left to behind P01, becoming the main midground occluding mass. The camera continues traveling in the same direction at a relatively low height, with P01 gradually appearing from the back; this results from the camera orbiting behind him, not P01 turning to follow the camera.

P04 and P05 are cropped out by the right edge in succession and are fully out of frame at approximately 15.5 seconds, while their instances still exist. M01 and the trail region slide from the front right to slightly left of the foreground center; the pole remains fixed to the ground.

P02 gradually extends the legs and raises the torso into a more upright posture; P03 remains lower, then slightly raises the upper body. Do not remove the action subjects, sequence, duration windows, or targets, but this level cannot display coordinated hip, knee, and ankle movement or the seated-to-standing height change. Both remain on the original platform, with their lower bodies intermittently occluded by large rock masses, and B01 remains on a nearby support surface.

### [00:15.500–00:18.500] Pass Low as the Near Ridge Moves Right

The camera continues orbiting in the same direction, passes beyond the low-height phase, and transitions gently into a climb. P01 gradually changes from a back view to the other side view, still standing on the same support block; slight head turns to look around remain semantic only, without rotating the entire person as a substitute.

N01 moves into the right half, opening the valley and distant mountain bands on the left. The trail region passes through the lower part of the image, M01 moves toward the left edge, and the foreground's overall slopes and rock masses create real interleaved occlusion.

P02 and P03 are lower and behind P01 to the left, heavily occluded by the rock ridge rather than vanishing. Near 18.5 seconds, a partial light-clothed hiker may briefly appear at one side of the bottom edge; use the existing P04 for this implementation, without expanding the person into a new protagonist or adding a tenth person. The cropping must arise from real rock surfaces and camera projection, not from partial hat or clothing models substituted for the person's body.

### [00:18.500–00:21.000] The Valley Opens as the Climb Begins

Slowly rise while orbiting, increasing the downward viewing angle again. N01 continues leaving on the right, and the broad valley and distant mountain bands become the background; P01 remains fully visible at a stable small scale as the surrounding rock surfaces occupy more of the image.

As the viewing side changes, P02 and P03 emerge from behind P01 toward screen right. P03 raises the upper body, and P02 is more upright; B01 is visible between them and near the rock edge. Preserve brief arm-raising or posture-adjustment targets as semantics, without adding photography equipment, definite grasping, or a retrieval storyline.

At approximately 21 seconds, P06 and P07-P09 begin reappearing from the upper left, retaining clear distance and terrain separation from P01; use the original four identity instances.

### [00:21.000–00:23.000] The Upper-Left Hiking Group Spreads Out as the Two Nearby People Become Fully Visible

The camera continues rising and traveling in the same direction. P06-P09 gradually enter the upper left in dispersed positions, not a neat line. Retain the semantics of a trail passage on the existing left-side support surface, without adding curved road geometry.

P01 remains standing in place, with the viewing angle gradually returning to a more square-on side view from the other side. P02 and P03 project onto the lower rock slope to his right, with their bodies more fully visible. After standing straight, P02 brings both arms near the head and spreads them slightly to the sides, with the purpose of adjusting the hat or looking into the distance; no held object is confirmed, so do not add a phone or camera. P03 is more upright, with occasional slight bending. B01 is on the platform by their feet.

Part of P04's body may briefly pass along the lower-left edge, maintaining real cropping continuous with the earlier edge reveal; do not arrange for P04 to cross P01. Arm lifting, elbow bending, palm and finger orientation, and standing posture cannot be observationally confirmed with proxies at this level.

### [00:23.000–00:25.000] Rise to a High Wide Shot from the Other Side to Finish

Continue orbiting in the original direction while rising, returning to a clearly downward-looking wide shot. P01 remains near the image center, standing fully visible on the same raised rock ridge; the foreground slope opens out more broadly, and the background retains real depth across multiple mountain layers and the valley.

P06-P09 gradually move from the upper left toward the upper center of the summit, with loose spacing. P02 and P03 on the right-side low platform are more fully visible; preserve P02's gradual lowering of both arms as a semantic event. B01 remains on the ground beside P03. P04 enters more fully on the independent lower-left rock surface, maintaining distance from P01; internal identity assignment does not establish the correspondence between distant and nearby people in the source image. Retain P05 in the project even if still out of frame.

Finish in a natural end state of continuous flight, without inserting a still frame, fade-out, subtitles, or logo. Reach the required wide-shot layout and final person states at frame 750. The entire video is silent; do not create any audio track.

## 4. Key Event Causality, Transitions, and Held States

### E01: Central Person and Camera Orbit

Participants are P01, T03, and the camera. The precondition is that P01 is already standing on the central support surface; the bottom of the fixed body contacts T03, without changing support regions throughout the video. Camera movement triggers the projected changes from front -> side/rear three-quarter -> back -> opposite side -> more square-on side view. P01 does not turn to follow the camera, run, wave, or jump. Preserve only the intent and full-video window for slight head movement, breathing, and weight shifts; do not substitute proxy jitter. The post-state is that P01 remains in the center of the same rock ridge at frame 750, held through the end.

### E02: Low Postures and Rising of the Two Nearby People

Participants are P02, P03, T05, and nearby occluding rock masses. The precondition is that both are on the lower-right platform, with P02 seated low or half-crouched and P03 bent over, neither walking a long distance along the slope. At 0-2.5 seconds P03 lifts slightly and bends down again; at 2.5-10.5 seconds both continue low-posture adjustments; at 13-15.5 seconds P02 gradually rises first, followed by P03 slightly raising the upper body; at 18.5-21 seconds P03 rises further, and at 21-25 seconds both are more upright. The original actions require transitions among foot, buttock, or hand support and coordinated hips, knees, ankles, and torso.

Geometry guarantees only that the two fixed proxies remain on the same platform, without penetrating the ground or migrating over large distances; the actual process and height changes of crouching/seating, bending, and standing cannot be shown. Do not move a body upward into the air to impersonate rising, and do not scale it or replace a short body with a long one. The final occupancy is on the lower platform to P01's right; the "stand straight" action item must be marked unobservable, not passed on the basis of occupancy.

### E03: The Sole Backpack Moves from the Back to the Ground

Participants are B01, P02, P03, T05, and adjacent occluding rock masses. The precondition is that at 0 seconds B01 is close to P02's back, with only one instance. At 6.5-10.5 seconds, during the two people's low-posture and rock-occlusion window, B01 continuously leaves the back, passes through accessible clear space, and settles on the ground by the adjacent rock edge at 10.5-13 seconds. The candidate implementation trajectory is: back position -> slight lateral movement toward the platform's clear side -> descent above the platform -> bottom contacting the support surface, without passing through people or rocks.

Do not turn the unclear removal from the back into a prominent retrieval, handover, or grasping storyline; hand unpacking and strap release are not observable. Actually execute B01's position and support transitions, retaining the same object after it reaches the ground, near the two people at 13-23 seconds and beside P03's feet at 23-25 seconds. The final state must result from its existing platform position and projection, not teleporting to follow a person.

### E04: Frame-Edge Exits, Occlusion, and Reappearance

P06-P09 exit the right side in succession at 2.5-6.5 seconds, with P06 later; they begin reappearing from the upper left at 18.5-21 seconds and continue spreading out at 21-25 seconds. After overlapping early on, P04 and P05 separate behind P01 to the right and exit the right edge in succession at 13-15.5 seconds. Their instances and support remain present throughout.

P04 provides the internal continuity solution for the bottom-edge appearance after 15.5 seconds, lower-left cropping at 21-23 seconds, and full lower-left occupancy at 23-25 seconds; do not claim that its identity has been confirmed against the person in the source's final portion. Prefer camera parallax and existing positions to explain reveals, allowing only slow short-distance steps; do not arrange a run across the summit to patch identity continuity. If this nine-person solution cannot simultaneously satisfy projection, distance, and short-distance movement, record the count/route conflict without adding people or deleting requirements.

### E05: Camera Passage of the Fixed Marker Pole

M01's precondition is that it is already fixed to the ground beside the trail. It begins to become clear at 6.5-10.5 seconds, is on the right at 10.5-13 seconds, passes from the front right to left of center at 13-15.5 seconds, and moves toward the left edge at 15.5-18.5 seconds. The camera orbit is the sole trigger; the pole's location, rotation, and scale remain fixed throughout. Its bottom contacts the ground; its base or ground marker remains semantic only, without additional geometry. Do not move the pole to manufacture parallax.

### E06: Raise Arms Near the Head and Lower Them

The participant is P02, with no confirmed held object. The precondition is that the more upright posture described in the original action has been completed before 21 seconds; at 21-23 seconds both arms rise near the head and spread slightly to the sides, for adjusting the hat or looking into the distance; at 23-25 seconds they gradually lower. Elbow bending, palm and finger directions, and contact with the hat are all SEMANTIC_ONLY. The proxy has no limbs, so this event cannot be counted as geometrically completed; do not add a phone, camera, hand blocks, or a hat block.

## 5. Specific Representation Limits

Register the following individually under SEMANTIC_ONLY and REPRESENTATION_LIMITS in the production records:

1. P01's separated feet, one foot higher than the other, relaxed knees, hanging arms, and subtle head movement, breathing, and weight shifts cannot be expressed by a single rigid body; T03 guarantees overall support only, not actual contact by both feet.
2. P02 and P03's low seating, half-crouching, bending, rising, coordinated hips/knees/ankles, and transitions among hand, foot, and buttock support are not observable. Fixed short bodies can approximate the first-frame envelopes but cannot produce normal standing height in the final portion.
3. P02's entire sequence of raising the arms, adjusting the hat or looking, and lowering both arms is not observable. Preserve the hat-wearing identity, but do not model the hat shape or fingers.
4. B01's object count, continuous position, ground support, and final state are observable; strap release, backpack-to-body contact, hand operations, and flexible deformation are not observable.
5. Check front-back person projections only through the fixed asymmetric bodies and established camera work; orientation may be unobservable when distant figures are too small or occluded. Do not change the camera position or add noses or arrows to improve identification.
6. Individual rock-slab thickness, cracks, overlapping gravel, interspersed vegetation, and local occlusion from grass clumps are omitted; acceptance checks cover only large masses, main elevation differences, major occlusion, and real parallax. Cloud thickness, clothing structure, and distant valley surface patches also cannot be claimed as geometrically reproduced at this level.
7. The final lower-left person has no confirmed source identity correspondence. P04 is an internal occupancy implementation choice; verify that it does not force long-distance movement, extra duplication, or incorrect entries and exits.

Check geometry, the nine-person count, camera work, routes, backpack states, and human action semantics separately. Unobservable key actions cannot be removed from acceptance checks, and retaining their descriptions cannot be treated as passing the actions.

## 6. Tools, Rendering, and Encoding

### 6.1 Tool and Resource Boundaries

If the execution environment provides Blender MCP (service name `blender`), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` for auxiliary viewport screenshots; full names, prefixes, and parameters follow runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene and workspace.

The MCP above is optional; the Blender version and final Cycles rendering are mandatory. The implementation choice is to use a self-contained Blender Python script, Blender CLI, and FFmpeg for construction, batch rendering, and encoding; if MCP is used for assistance, record the actual runtime interface. Do not import scene frameworks from old projects, old code, or other cases.

Do not read or request other cases, design observations, additional scene descriptions, or supplementary visual references. Use only procedural geometry, simple materials, general-purpose tools, and scripts, projects, resources, previews, and inspection records generated during this case's production. Do not call external asset search, download, or generation services; do not obtain models, textures, HDRIs, environment maps, material packs, or other images from the internet, including indirectly through webpage screenshots, caches, or other services. Save self-made resources and necessary caches with the project and accurately record their sources.

This case has no clear scene text that needs to be recreated; do not reproduce clothing patterns, brands, or ordinary labels. Ignore overlays unrelated to the filmed scene, including watermarks, account names, subtitles, scrolling comments, and stickers; do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound; do not use it to infer visual facts or off-screen events. The final video must have no audio track.

### 6.2 Rendering Configuration Implementation Choices

Produce using the minimum blocks and the pure plain specification, with lighting serving only ground contact, depth separation, and occlusion readability. Use broad, stable base lighting; do not change light direction or intensity throughout the video, or add sunset, light beams, weather changes, depth of field, motion blur, or silhouette enhancement. Do not convert appearance items into detailed modeling criteria.

The source does not specify the device, sampling, denoising, or output color space; this case selects the following compatible configuration, which must be explicitly set and recorded in the actual project:

- Final rendering: Cycles, CPU device, 64 samples, fixed seed=0, animated seed changes disabled, OpenImageDenoise denoising enabled, adaptive sampling disabled, motion blur and depth of field disabled.
- Cycles representative frames: the same scene, camera, timeline, 1280x720, 100% scale, and the final settings above; do not use a fast engine to represent final appearance.
- Fast composition previews: EEVEE, 640x360, 50% scale, 64 render samples; do not use this branch to output final frames. Numerical checks do not depend on preview rendering.
- Color management: Standard view transform, Look=None, Exposure=0, Gamma=1, PNG RGB 8-bit output, output color space sRGB. Verify the corresponding setting names and actual written values in Blender 4.5.3; if the version does not support a selected value, record it as a configuration blocker rather than silently substituting it.
- The final frame directory is `/workspace/work/final_frames/`, with files `frame_0001.png` through `frame_0750.png`. Put representative frames in `/workspace/work/cycles_review/` and fast previews in `/workspace/work/preview/`; do not mix them.
- FFmpeg reads the 750 final frames at an input rate of 30 fps and encodes using libx264 to H.264, yuv420p, constant 30 fps, with no audio track. Encoding implementation choices are CRF=18, preset=medium, BT.709 color tags, and MP4 faststart; perform an actual sRGB-to-BT.709 conversion, not just tagging. No frame interpolation, frame deletion, or speed changes.

Record the actual Blender version, evidence of actual CPU rendering execution, denoiser, sampling, color management, FFmpeg version, and full encoding command. CPU is an explicit implementation choice; do not infer or claim use of an unconfirmed GPU. If Blender 4.5.3 LTS is unavailable, a required encoder is missing, or a configuration value is unsupported, accurately list the blocker and preserve existing buildable artifacts.

## 7. Inspection, Records, and Final Saving

First establish three-dimensional terrain, people, and camera matching the input image's projection relationships, then complete continuous flight and event animation. Use actual camera projection to check person size, ridge height, occlusion, and entries and exits; do not fake the orbit by moving the entire mountain, sliding distant-view images, or scaling people in two dimensions.

Select effective methods according to the inspection purpose: first use numerical or API checks for specifications, animation evaluation, fixed dimensions, identity counts, support, camera trajectory, and clearances; viewport, Workbench, or fast EEVEE may be used to check silhouettes, composition, occlusion, entries and exits, and flight continuity. Finally, use the necessary Cycles representative frames to confirm massing, ground contact, and occlusion layering under the final configuration. Fast previews cannot prove that final Cycles appearance has been confirmed, and the full video need not be rerendered after every adjustment.

Focus checks on the opening projection, the low side view after N01 enters in the middle, M01 passing through the foreground, the original action windows and representation limitations for P02/P03 rising, B01's position changes, and the final high wide shot. Check fixed proxy bottoms against slope support, with no rock penetration or floating; check ridge-occlusion continuity. Do not require verification of omitted rock-crack, clothing-fold, finger, or grass-blade geometry, and do not consequently delete records of the corresponding action and local-occlusion limitations.

Evidence frames selected as an implementation choice must include at least: frame 1, valid frames before and after each phase boundary, B01 before leaving the back/during movement/after landing, M01 at right/foreground/left positions, P04/P05 exiting right, P06-P09 reappearing, P04 cropped at the lower left and fully revealed, and frame 750. For each item, record the actual frame number, purpose, scene version, numerical or visual inspection, pass/fail/unobservable, and findings; do not prewrite passing results.

Store previews separately from final frames, and do not let temporary engine or quality settings contaminate the final deliverables. Before final saving and rendering, restore and verify Cycles, one hundred percent scale, the correct camera, and complete animation; `scene.mp4` must not contain preview frames from other engines, and the viewport cannot substitute for the final video. Animation and necessary simulations must be baked or explicitly reconstructible from source code.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Inspection records must state actual purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs, distinguishing numerical from visual inspections; record the actual number of rounds, with no fixed round-count requirement. Do not repeatedly inspect the same result without new information, and do not calculate or verify hashes.

The environment record must accurately state the actual Blender version, confirmable device and rendering configuration, actual execution and encoding methods, random seed, self-made resource sources, and limitations, without guessing unconfirmed hardware. A device being available does not confirm that it was actually used for final rendering; fill this in based on execution records.

Before completion, reopen `scene.blend` and check the camera, animation, resources, and Cycles settings, and confirm that `generated.py` can independently reconstruct it. Fully decode `scene.mp4` and verify H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 750 frames, 25 seconds, and continuous timestamps, and confirm from actual rendering records that the entire final video came from Cycles. Also check the manifest against actual objects, shots, and events. Accurately record incomplete or unconfirmed items, without false completion claims.

Also review whether every visible mesh is on the geometry whitelist; joining fine parts does not count as minimum blocks. Verify that people have no hidden human bodies, attachments, or deformation, and that all nine exist throughout the video. Check that the camera actually travels around the outside of the summit without entering solid entities, and that distant mountains produce real parallax. Explicitly record fail results for key counts, routes, camera work, or rigid-body events; maintain disclosure of unobservable key human events, without claiming that all actions are complete.

## 8. Manifest and Deliverables

Deliver to `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the complete scene, animation, camera, materials, lighting, and necessary self-made resources and caches.
- `scene_manifest.json`: A scene manifest consistent with the actual project and final video.
- `generated.py`: Complete, independently executable Blender Python source code capable of rebuilding the delivered scene, without relying on the input image as a render resource or on temporary state existing only in the current session.

Store previews, temporary frames, logs, and inspection records together in `/workspace/work/`. Do not deliver only code, still frames, or production descriptions.

Maintain stable entity identities for each person, the backpack, major terrain regions, and the marker pole. The manifest's five main fields are:

- `SCENE_TITLE`: Record the clay model final video's title.
- `SCENE_SUMMARY`: Record the actual scene, the scope of L1 minimum-block representation, and an overview of major actions, distinguishing implemented rigid-body motion from unobservable human actions.
- `SHOT_PLAN`: Record the sole shot's time interval, absence of cuts, second-to-frame mapping, and final actual camera movement values.
- `ENTITY_MANIFEST`: Record the correspondence of P01-P09, B01, M01, T01-T06, N01, and F01-F03 to actual object names. Explicitly record zero-geometry semantic regions as empty object lists, without falsely reporting visible meshes.
- `KEY_EVENTS`: Record E01-E06's preconditions, triggers, transitions, post-states, hold windows, contact or support relationships, and actual evidence.

In the same `scene_manifest.json`, add `geometry_manifest`, `GEOMETRY_DECISIONS`, `SEMANTIC_ONLY`, `REPRESENTATION_LIMITS`, `UNRESOLVED`, and `render_spec`; do not add a separate appearance-description attachment. For each functional entity, `geometry_manifest` records retained blocks, actual object names, function, required time windows, and removed details; terrain support and occlusion blocks beyond a single body must correspond to specific camera or event consequences. `render_spec` records actual resolution, frame rate, frame range, duration, engine, device, sampling, denoising, color management, encoding, and file paths.

Keep the manifest synchronized with the final implementation; do not continue recording removed PBR, reflection, fog, or focus effects, and do not enter unverified "inspection passed" conclusions. After repairs, synchronously update the source code, project, final frames, video, manifest, and inspection records. If problems remain when the execution budget is reached, preserve the buildable project and existing frames, accurately record incomplete, fail, and unobservable items, and do not fake a complete final video using still frames or time stretching.
