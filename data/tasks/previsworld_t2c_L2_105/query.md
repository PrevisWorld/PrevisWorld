# case_0020: A single truck chain collision beside a scrapyard (15 seconds, L2 basic geometric proxy clay model)

## Boundaries of This Level

This level keeps the L2 primitive geometry proxy: a small number of boxes, cylinders, thin plates, and coarse curved surfaces, retaining the openings, moving parts, and macroscopic deformations required by the events. Increasing motion and contact precision does not raise modeling precision; no detailed car models, wheel hubs, faces, finger knuckles, fabric textures, or complex materials are added. Collision geometry must correspond to these actual coarse volumes.

## Continuous Motion, Solid Boundaries, and Production Verification

First establish a world-space layout that satisfies both composition and motion, then create the animation. The scene uses consistent length and time units, and specifies ground height, solid dimensions, local forward directions, rotation pivots, real openings, and fixed obstacles; where values are missing, choose compatible implementation values yourself and record them, without claiming they are measurements from the source media. Record screen left/right separately from world coordinates. Do not change solid dimensions, move the entire environment, or re-pose the camera frame by frame for the sake of a single frame's composition.

The same entity persists throughout occlusion, leaving the frame, and reappearing. Segment boundaries are only action phases; position, pose, and velocity (when not subject to impact) are continuous, and each segment must not mechanically stop and restart. Contact impulses may change velocity but must not make position or pose jump. Check intermediate states of the actual interpolation curves to prevent automatic Bezier overshoot; collisions must not be bypassed by teleporting, swapping models, shrinking the subject, adding cuts, or hiding objects early.

The outer surfaces of solids may touch, but they may not occupy each other's interior volume. Support must occur on real surfaces: the ground, a tabletop, a shelf, or an existing contacting object supports the corresponding solid; when rotation is involved, verify using the transformed lowest point, and do not merely set the object origin at ground height. Container interiors and doorways are usable cavities and must not be sealed with solid collision boxes that fill the cavity. Permitted assembly connections, cutting passages, and soft-object contacts must be explained pair by pair; an entire object category must not be excluded from checking. Effect proxies such as dust and rain/mist are listed separately as non-solid, and they must not be used to hide unrepaired solid penetrations.

Before contact, both parties first approach along continuous trajectories; only after contact is established do the results of being pushed, rotated, placed, or released occur. While contact is maintained, solve the positions and poses of the two solids jointly, avoiding mutual penetration caused by interpolating each independently; after contact is released, keep the departure direction and velocity continuous. Existing damage or flexible changes apply only to components permitted at this level; do not scale an entire vehicle, an entire person, or an entire object to fake compression.

Save motion_plan.json, collision_audit.json, and collision_samples.csv in the production working directory. The audit is based on the actual evaluated results after the final project is reopened and covers every output frame; add subframe checks near fast motion, contact, flipping, and thin obstacles. The adaptive step size constrains both translation distance and the edge distance swept by rotation, keeping it smaller than the minimum relevant thickness or clearance; record the actual step sizes and covered intervals, and do not treat a few representative frames as proof of continuous collision checking. First screen with bounding volumes, then apply oriented bounding box, convex hull, or mesh distance/intersection checks to candidate pairs, distinguishing projected overlap, open space, and true penetration. Hidden collision proxies must conservatively cover the visible solids; detection boxes must not be shrunk in order to obtain a passing conclusion.

Report, pair by pair, the minimum clearance, maximum penetration depth, the frame/subframe of occurrence, pre- and post-contact states, support error, and excluded assembly pairs with reasons. Numerical tolerances are stated explicitly based on scene units and geometric precision, while also reporting raw maximum values; tolerances must not be enlarged to mask visible interpenetration. Any untested components, soft-body self-intersection, or dynamics mechanisms are listed separately as limitations and are not written up as a whole-scene pass. After corrections, recompute affected paths and contacts; verify visible results using the final Cycles render and close-ups at contact points, and additionally keep overhead/side diagnostic images without dust occlusion. Diagnostic cameras are used only for checking and must not alter the official shot. Animation, constraints, and necessary caches must be saved or baked so that they can still be replayed after the project is reopened, without relying on callbacks that only take effect within the generating process.

The above requirements verify geometric feasibility, motion continuity, and event causality; they do not require claiming an artistic accident reconstruction to be a precise accident dynamics simulation. When real mass, friction, impulse, or hidden mechanical causes are unknown, record this truthfully. Correct technical packaging and absence of penetration are separate check conclusions.

## Autonomous driving motion and collision constraints

For each vehicle, first define the complete outer envelope, vehicle length/vehicle width/wheelbase, and front and rear overhangs. During normal driving, the heading of the vehicle front comes from the tangent of the travel trajectory, and steering matches the curvature; low-speed turns may use single-track kinematics or equivalent continuous arcs/transition curves. Determine the minimum turning radius from the wheelbase and a reasonable steering angle; do not rotate an entire moving vehicle in place, snap it laterally onto a lane, or turn only the cab. After the vehicle front passes, still check the inner wheel offtracking, rear-end swing-out, and the whole-vehicle swept volume; the entrance clear width and obstacle clearances must accommodate the entire process.

The cab, chassis, and cargo box/cargo bed remain fixedly connected as one vehicle; wheel steering and rolling are handled separately according to their mounting relationships; do not add hinges without explicit evidence of articulation. Post-collision sideslip, yaw, and roll are motions permitted in the crash phase, and the vehicle front must not continue to be forced to always follow the velocity direction; the sideslip phase must be recorded and must arise continuously from contact or from the described loss of stability. The avoiding vehicle and the camera vehicle follow their own continuous lane paths and must not jump a lane sideways within a single frame. When using a vehicle-mounted view, also keep a complete but non-rendered checking envelope for the camera vehicle, and include the clearances of the front overhang, camera boom, and camera from other vehicles, walls, and falling objects in the checks.

For the wheels described in this case: the rolling angle comes from each wheel's signed traveled arc length / wheel radius, rotating in reverse when backing up; during sideslip, only the longitudinal component drives rolling, and lateral slip is tracked separately. Tire ground contact must be satisfied jointly by the true radius and the suspension/body attitude; wheels must not be buried in the ground, the body must not float, and wheels must not stay static while translating at high speed.

During the airborne segment, the center of mass advances along a continuous gravity-driven descending trajectory, and the flipping varies continuously about the center of mass; at ground contact, use the actual rotated envelope to find the face/edge that contacts first, then transition into a rebound or sliding roll. A roll while still supported on the ground/road shoulder must not simply rotate about the body center until half of it is buried; the support edge, body height, and wheel–ground relationship should be updated. Subsequent rebounds without new energy input decay overall and must not bounce higher and higher; do not mistake clamping of the ground-contact position for a new upward impulse. Debris is released from existing detachment locations carrying the source part's velocity at that moment, and then lands, tumbles, or slides; it is not instantly generated from the ground, and it does not pass through the median barrier or the floor.

Existing crash contact pairs must also not overlap deeply; express crushing with non-penetrating contact, limited slip, and the local deformation permitted at this level. Non-crash traffic keeps clearance and does not collide with stopped vehicles or wreckage. When the precise contact point within occlusion is uncertain, choose only an implementation compatible with the existing surfaces and mark it as an implementation assumption; do not add hidden force-applying objects, vehicles, or crash causes.

## This example's 15-second expansion and three contacts

This version is one continuously occurring accident, 360 frames, 24 fps, 15.000 seconds, with the last frame starting at 14.958333 seconds. What is lengthened is the pre-accident approach, the whole-vehicle turn and the post-collision pushed process; there is no slow motion, replay, reverse reset or freeze-frame padding. Collision onset remains brief, then unfolds through continuous deceleration, yaw and squeeze-pushing; all vehicles must not be uniformly slowed into slow motion. The initial parking of V1/V2, the five vehicle identities, the single person, the fixed overhead composition and the unsettled final state remain consistent.

The world layout first reserves for V5 a continuous turning corridor from the road to the entrance, then reserves for the struck V2 lateral displacement space toward the edge of the right pile, and reserves for V1 a channel to back toward the lower right. The initial five vehicles, tree trunk, fence and piles must not intersect. The right tree only occludes passing vehicles; vehicle bodies pass under/beside the canopy rather than through the trunk; the fence genuinely retains the entrance gap. V2 being squeezed toward the pile means approaching or limited surface contact, not the whole cab burrowing into the fixed pile; if local scattering is needed, contact must occur first and then the corresponding small group moves continuously; the whole pile must not be moved.

The three contacts are established in order: first, on the road, V3 (the long gray-green tarp truck) with V4 (the red-orange high-load truck) near the cab; second, V5 (the dark-blue medium truck) with V2 (the parked blue-green vehicle); third, V5 with the front of V1 (the foreground SUV). Record separately the first-contact frame, the contacting surfaces of both parties and pre- and post-contact velocities; contact must not be triggered by a sudden distance change or coinciding object centers. V5 does not strike V3/V4, V1 does not move early, and V2 does not pass through V1 or V5.

The first contact of V3/V4 uses a limited offset contact near the front ends, after which both parties yaw/slide toward the far shoulder and decelerate; the two trajectories are arranged together with the vehicle lengths, and they must not pass through each other head-on in the middle of the road and then turn. The cab, chassis and cargo box of V3 remain connected; visible direction differences are expressed by overall swinging rotation, perspective and the macroscopic tarp/shell deformation allowed at this level, without inventing an articulated truck. The high cargo of V4 always stays within its own load-bearing area. The two vehicles subsequently rest in non-interpenetrating positions and do not return to the entrance.

When V5 turns into the entrance it continuously changes its trajectory tangent and front heading, with the longer cargo bed following and the rear gradually leaving the road; a whole-vehicle sweep check must be done first, and a long vehicle must not be rotated at one position. Only after striking V2 does V2 yaw and roll; V2 is supported by its wheels/low-side support edge, tilting without burying into the ground, and its front gradually turns to the right side/right rear of V5. V5 and V2 may separate after limited contact sliding; V2 must not be rigidly bound to V5 in sustained overlap, nor teleport to the final state after a single touch.

As V5 approaches V1, keep a discernible non-contact gap; the gap converges continuously to surface contact before the SUV is pushed. During the sustained push, solve the displacement of V1/V5 jointly from the actual front surfaces, orientations and full vehicle dimensions, maintaining contact along the common contact normal while allowing limited tangential sliding; two mutually crossing displacement curves must not be set independently. The SUV retreats along its own oblique direction, drifting slightly and swaying; V5 advances continuously and decelerates, still having a non-zero pushing speed at the end. The amplitude of sideways sway/forward pitch must be constrained by ground contact and contact constraints; wheels or the vehicle front must not sink into the ground for the sake of a dramatic impact. The SUV's wheel cylinders roll in reverse according to the arc length of its retreat.

Dust spreads from the road surface and vehicle sides after the corresponding sideslip/contact occurs; keep the occlusion of the person and V2, but the three collisions and persistent identities must still be recognizable in the final frames. For checking, use a separate dust-free view to show the collision surfaces; occlusion must not be recorded as evidence of no interpenetration. Windshield damage follows only the expression already established at this level; its time of appearance remains uncertain during the occlusion and do not add a cause of damage.


## Production Goals and Common Conventions

Independently complete this example's L2 basic geometric proxy scene, animation, camera, simple matte materials, basic lighting, necessary checks and fixes, and the complete video, and save an editable, replayable and independently rebuildable project.

The only content input is this query; the actual working directory mapping is provided by the execution context. Do not read the source video, source frames, design observations, other cases, batch lists or additional scene descriptions, and do not ask the designer for visual supplements. Only general-purpose tools may be used, along with scripts, procedural geometry, projects, renders, resources and check records generated by yourself during this example's production phase.

This example uses a small number of boxes, spheres or ellipsoids, cylinders, thin plates, thick rods and simple combinations to represent vehicles, the person, scrap piles and the environment. Preserve the number and identity of subjects, rough proportions, orientations, positions, passable space, contact, support, occlusion, macro deformation, action order, camera and timing relationships; do not reproduce detailed vehicle models, facial features, palms and fingers, clothing layers or instance surfaces. A single solid bounding box must not break the cargo bed containment relationship, cage-frame structure, wheel ground contact or pile occlusion; nor may large numbers of tiny geometric pieces be used to rebuild a detailed model. Adding details back because of close-ups, looking good, or being "more like the real thing" is prohibited.

Materials use only simple matte and stable auxiliary colors to distinguish vehicle identities, cargo, environment and necessary state changes. Colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Use basic lighting to keep the rough volumes and contacts readable; reproduction of the original-color photography, realistic car paint, metallic reflections, glass refraction, complex textures, volumetric scattering, depth of field, motion blur, compression noise, or detailed fluid or cloth simulation is not required. The dust cloud occlusion, macro deformation of the cargo cover, and windshield breakage event in the original text must be retained using coarse proxies.

Ordinary text, trademarks, decorative patterns and illegible characters are not produced. Ignore platform watermarks, accounts, surveillance corner timestamp overlays, news headlines, added subtitles, bullet comments and stickers; do not model, texture or composite them, and do not cover the original scene areas with blank bars or color blocks. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, do not produce dialogue, music or sound effects; the final video contains no audio track. The small person only expresses the given visible pose; do not add injuries, rescue or off-screen people.

Downloading textures from the internet is prohibited, including color, normal, roughness and displacement maps, HDRIs, environment maps and material packs containing these resources; they must not be obtained indirectly via web screenshots, caches or other services. Do not use source frames as backgrounds, materials or projections, and do not obtain models, images, videos or supplementary visual references from external asset search, download or generation services. Implement this example's proxies only with procedural geometry and simple materials; self-made resources and necessary caches are saved with the project, with their generation origin in this example truthfully recorded.

## Exact Specifications, Engine and Timing Rules

- Use **Blender 4.5.3 LTS**.
- **Rendering and final export of the clay-model video must use the Cycles engine**. All three-dimensional scenes of the final film and the delivered project use Cycles, and all three-dimensional frames of the final complete animation are actually rendered by Cycles; in Blender 4.5.3 LTS, its actual engine identifier is `CYCLES`.
- Output **640×368 pixels**, resolution percentage **100%**.
- Constant **24 fps**, `fps_base` is **1.0**.
- The project uses frames **1 through 360**, a total of **360 frames**.
- The video track and film duration are both **15.000 seconds**; the last frame begins at **359/24 seconds (approximately 14.958333 seconds)**, with no whole-frame quantization difference in film length.
- Seconds below are counted from zero seconds at the first frame; events take the nearest sampling instant at twenty-four frames per second, and the final state is reached at frame **360**.
- The whole film continuously shows the same single accident according to the expanded fifteen-second timeline, following the five new time windows below and the corresponding approach, turning and pushing rhythms; no overall speed change, and do not merely relabel the encoded frame rate.
- The fixed camera and scene state remain continuous; the five time windows are only action segments, and no cuts are added.
- The last frame is still an accident state with pushing and dust spreading still in progress; do not add a complete standstill, and do not append an ending or rescue plot.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


## Scene Layout and Fixed Camera

A fixed high surveillance camera looks obliquely down at the entrance of a roadside scrap yard, in landscape format; the frame retains a slight tilt, perspective and front-to-back layering. The original input does not give the tilt sign or camera matrix; the producer chooses a compatible fixed value and records it, unchanged throughout the film. The camera has no movement and no push/pull throughout, using exactly the same viewpoint and composition.

The highway crosses the back of the frame from upper left to upper right, represented by a light gray plane, with no clear lane markings. On the far side are, in order, a narrow dirt shoulder, a rough rock-and-earth slope and tree/shrub placeholders; represented respectively by a narrow earth-colored surface, a few irregular large chunks and green canopy blocks, without gravel textures or per-leaf structure. On the near side, the road and the yard are separated by a dark fence; the entrance extends obliquely from the road toward the bottom of the frame, represented by light yellow-gray ground, preserving the actual passable space for vehicles turning in and being pushed toward the lower right.

The fence consists of sparse thick vertical rods, horizontal rods and necessary supports, maintaining its position, spacing rhythm and boundary role near the collisions, without fine dense members. The tree trunk on the right extends upward out of frame, represented by a thick column; the tree canopy occupies the original extent with a few canopy blocks, continuously occluding part of the road and trucks. The canopy must not shrink into a small marker that produces no occlusion.

The large quantity of piled items in the left and right foreground and on the right inside the yard are represented by combinations of layered boxes, thin plates, thick frames and bag-like ellipsoids. Preserve the gaps between the entrance, vehicles and piles, as well as the relationship of the small person being occluded by the piles. Basic shadows serve only ground contact and volume, not reproducing strong sunlight, dappled tree shadows, high-contrast live footage or compressed imaging effects.

## Persistent Entities and Event-Required Proxy Structures

The scene involves **five vehicles with unchanging persistent identities**: one SUV, one initially parked blue-green cage-frame small truck, and three trucks moving on the road. The whole film keeps the same set of vehicle identities, with no added vehicle instances. There is also **one adult with only the upper body visible**; do not fabricate other people or human figures inside cabs.

### V1: Foreground SUV Coarse Proxy

Located at the center of the foreground, front pointing toward the entrance at upper left of the frame, rear pointing toward the lower right, with mainly the vehicle's left side and rear visible. Composed of a lower long body block, a longer front block, a cabin block and wheel cylinders, keeping its identity with a light gold or beige-gold matte auxiliary color. The cabin retains a rough raised and rear downward-sloping volume, without model-specific curved surfaces, spoiler edges, door seams, handles, wheel spokes, taillight shapes, bumper subdivisions or license plate characters. Necessary window areas are only stable dark surface blocks.

Wheels in ground contact, initially parked still. Only after the front of V5 contacts its front at the upper left is it pushed along the original oblique direction toward the lower right of the frame; the wheel cylinders roll, and the body drifts slightly and sways. It must not drive away on its own, and the pushing process must not be replaced by translating the whole vehicle without wheel motion.

### V2: Parked Blue-Green Cage-Frame Small Truck Coarse Proxy

Located at the near roadside, against the fence, initially separate from V1. The short cab faces the lower left of the frame, and the cargo box extends toward the upper right. Composed of a blue-green short cab block, small wheel cylinders and a cargo box slightly taller than the cab, with window areas as dark surface blocks.

The cargo box is represented by a brown-red or yellow-brown thick-rod frame, retaining horizontal and vertical divisions on the foreground-facing side, and the relationship that interior clutter blocks are visible; it must not be turned into a pure black solid box, nor replicate fine dense cage bars. Inside, a few dark and colored thick blocks represent stacked clutter. The top is a thick dark arched cover block, responsible for covering, occlusion and macro deformation of squeezing as the vehicle tilts, without cloth texture, fine folds or curled edges.

After being struck by V5, its front swings sideways from left to right and turns more toward the camera and the bottom of the frame; the body rolls noticeably, squeezing toward the fence and scrap pile. The thick cage frame, interior cargo blocks and cover follow the swing; in the later section it is to the right rear of V5 and heavily occluded by it and the dust cloud. It is always the same blue-green vehicle.

### V3: Light-Blue-Cab, Gray-Green Long Canopy-Box Moving Small Truck Coarse Proxy

Drives from the right of the frame on the highway toward the left, front facing left, long cargo box facing right. Composed of a light blue or cyan-blue short cab block, wheel cylinders, thick chassis strips and a longer gray-green cargo box block; the cab has dark window surfaces, and the canopy box top is slightly rounded. Use a coarse cover capable of slight macro deformation to represent the soft canopy, without tie ropes, weave texture or fine folds.

Its long gray-green canopy box volume and light blue cab auxiliary color must be distinguished from V2's blue-green short cab, brown thick cage frame and dark cover. After the accident the whole vehicle continuously swerves sharply and spins/swings; the cab and chassis remain connected, the macro deformation of the canopy surface produces directional differences, the wheels sideslip, the cover changes shape macroscopically with the twisting swing, and is partly hidden by dust. No clear complete rollover is seen; it must not be explicitly made to tip over onto the ground.

### V4: Blue Moving Truck Loaded with a Tall Red-Orange Cargo Pile Coarse Proxy

Drives from the left side of the highway toward the right. Composed of a blue cab block, frame, wheel cylinders, and the coarse floor and side plates of an open cargo bed. In the bed, a few uneven red-orange or brick-red thick blocks represent a very tall irregular cargo pile, interspersed with a few light-colored surface blocks, maintaining the overall uneven silhouette. The cargo composition cannot be clearly identified and is not named as any specific material.

It contacts V3 when they are close in the upper-middle part of the road near the cab, then veers. The cargo pile always stays on the vehicle as a whole, with no added cargo spilling. In the later section the rear and cargo face the camera more, staying around the far dirt shoulder and gradually hidden by dust; do not change it to a red cab, and do not let it drive into the accident scene again.

### V5: Dark Blue Large-Cab Medium Truck Coarse Proxy

Comes from the right side of the highway toward the left, with a cab larger than the previous two moving trucks. Composed of a taller, upright dark blue flat-nose cab block, wheel cylinders and a gray-blue high-sided cargo bed. The wide front windshield is a large dark panel, with a gray-white thick edge block retained at the top for identification of persistent identity and swaying state; do not make fine grilles, door frames, bumper layers or license plates. The cargo bed uses a coarse floor and high side plates to retain the containment volume; the top and the area behind the cab use dark thick blocks to represent the loading area, without replicating continuous fine vertical ribs.

After the accident behind it occurs, V5 changes direction, turning from the road into the yard entrance, passing along the fence, first hitting V2, then pushing V1. The cab, frame and cargo bed must complete the turn and sway as the same vehicle; the front must not merely be translated sideways.

The windshield breakage after driving in is represented by a few gray-white thick radial bands and broken surface blocks on the same windshield panel, appearing or increasing according to the timeline; this is a collision state change, without a fine crack network, realistic glass or large amounts of glass fragments. The front tilts, and the top thick edge block and cargo bed sway with the vehicle. Before and after damage it keeps the same vehicle's volume and object identity.

### S1: Left-Side Bales, Bag Piles and Signboard

The bundled load on the left is made of layered, stacked grayish-white rectangular coarse blocks; the edges may be slightly irregular, and the top row is lighter. On the right, keep a coarse-board area in green or teal-green divided into several segments. The black strap grid is surface detail and is not modeled.

The bag pile at the lower left uses a few white and light-gray ellipsoids or soft blocks to represent the extent of the pile, its support, and occlusion; do not model film transparency, wrinkles, or internal clutter details.

Beside the rear-left entrance, keep a tilted white rectangular signboard as a thin panel with a coarse support pole, leaning beside the bundled block. Remove the vertical handwritten characters and illegible strokes; do not guess the text, and do not invent other symbols. Keep the position and cropping relationship of the panel further left that is cut off by the frame, and remove its dense colored fine speckle pattern.

### S2: Pile of equipment casings on the right, box frames, and front-edge bag cluster

On the right, combine black-gray and dark-blue square boxes of varying heights and orientations, light-gray thin panels, and a few coarse open frames, preserving the rectangular stacking, the local hollows, and the main gaps and occlusions created by thickness. Do not turn it into a single round mound or one solid bounding box, and do not replicate the category silhouettes, ports, or bulging-back details of the old equipment.

Scattered gray boards, black line-like objects, mesh pieces, white lines, and fragments may be merged into a few thin panels, coarse rods, and debris blocks to express their original occupancy and the slight scattering during the collision; do not reconstruct the fine lines or metal mesh strand by strand.

Among them, the bright red, obliquely placed rectangular frame/basin is kept as one coarse frame or shallow box, and beside it keep the relative placement of the yellow-brown block, the dark-green basket/bundle block, and the gray-blue box block. The green, yellow-brown, red-purple, and light blue-white bag cluster at the lowest front edge is represented by a few coarse ellipsoid blocks, naturally cut off by the frame boundary.

When the collision approaches, the fence and nearby clutter only sway or scatter slightly and are partially obscured by dust; do not let the whole field of scrap fly apart.

### P1: Coarse proxy of an adult with only the upper body visible

Located to the rear right of V2, among the dark equipment casing pile on the right. Model only the featureless head and body needed for the visible upper body, a light off-white torso block, and the visible segmented arm sections; distinguish the head and forearms with stable auxiliary colors. The dark top of the head may be merged into one coarse placeholder block; do not model hair strands or hairstyle details.

The body leans slightly forward and is relatively steady in the early part. At impact, only per the given action, the upper body draws back slightly, then becomes increasingly obscured by the piles and dust. The lower body remains fully occluded by the scrap throughout; do not invent visible legs or feet, a full walking motion, precise fingers, facial expression, gender, or injuries. Keep the same person and the same position relative to the pile yard throughout the film. Do not add driver shots or unidentifiable human-figure details in the cabs.

### D1: Coarse proxies for dust clouds and locally scattered objects

The dust consists of a few opaque matte yellow-gray and gray clumps or coarse curved surfaces, which grow, move, rise, and spread continuously from the original emission areas such as the road-side skid, the wheel bottoms, and the vehicle sides. Preserve the actual occlusion extent over the road vehicles, V2, P1, and the piles; do not substitute a few unrelated small spheres for the occlusion.

In the later part, some of the dust becomes denser gray clouds; no flames are seen, so do not add fire, explosions, or other accident effects. Locally scattered objects are expressed with a few coarse blocks; fine particle simulation is not required.

## Single timeline: a chain collision that happens continuously, once

### [00:00.000–00:04.600] Entrance proxy vehicles stationary, long gray canopy truck passes from right to left

Expanded pacing: in the first half, clearly keep the two vehicles at the entrance stationary while V3 continuously approaches along the road; in the second half, V4 enters from the left and V5 gradually emerges from behind the trees on the right. Add a process that establishes real travel distance and front-to-back spacing; do not add waiting freeze frames or new vehicles. Only at the end of this window do the two sides enter the neighborhood of first contact.

V1 is parked at the foreground entrance and V2 is parked at the near roadside; the scrap piles, fence, and P1 remain stable in position.

In the background, V3 drives leftward from the upper right of the frame, passing behind V2; the wheel cylinders rotate, and the long gray-green canopy vibrates slightly with the vehicle. Near the end of this segment, V4 enters from the left and drives rightward, heading toward V3; at the same time V5 begins to emerge from behind the tree canopy on the right and drives leftward, not yet entering the pile yard. Preserve the occlusion layering among the tree canopy, the road vehicles, and the parked vehicles.

### [00:04.600–00:05.500] The two road trucks make contact; the long gray canopy truck begins to spin and swing

Expanded pacing: keep a clear approach before contact; the sharp swerve and dust rise come only after the initial touch. The contact is established briefly, and the ensuing sideslip transitions continuously into the next window; do not abruptly brake to a stop or reset at the end of this segment.

V4 moves rightward and V3 leftward; the two vehicles close in on each other near their cabs and make contact. The contact location is very small; do not fabricate in-cab conditions or mechanical causes.

V3 swerves sharply as a whole, with the cab, chassis, and long canopy box remaining connected; the wheel cylinders express sideslip rather than normal rolling along the vehicle body direction; the body of V4 also turns askew. Light yellow-gray dust clouds begin to appear on the road shoulder. The red-orange cargo pile of V4 remains on the vehicle, and the coarse canopy of V3 undergoes macro deformation with the twisting sway. V1 and V2 are still stationary at this point.

### [00:05.500–00:09.000] The two rear vehicles veer; the dark-blue truck turns into the entrance

Expanded pacing: first continue V3/V4 sliding, turning, and decelerating toward the far side, then have V5 fully turn into the entrance with a feasible turning radius. The cab of V5 enters first, with the cargo bed and rear sweeping through afterward; V1/V2 remains in its initial position until the second actual contact.

V3 and V4 continue spinning and swinging, decelerating, and veering toward the far dirt shoulder. The long gray-green canopy box of V3 changes orientation; V4 gradually settles into an oblique stopped pose with its rear and cargo facing the camera more, and the yellow-gray dust clouds grow.

V5 passes from right to left behind V2, its front turning toward the bottom of the frame and veering into the near entrance, while the rear of the gray-blue cargo bed is still on the road behind. The cab and the parked vehicles occlude each other. The body and cargo bed must fully change position and orientation along the turning path; this must not be replaced by the front alone translating sideways.

### [00:09.000–00:12.200] The dark-blue truck rams the cage-rack truck; both vehicles swing into the yard

Expanded pacing: first establish the V5/V2 contact, then have the blue-green vehicle continuously swing sideways, roll, and clear the space in front of the entrance; V5 advances while decelerating under the effect of the contact, gradually clearing the occlusion of its own front face. In the final part its front face approaches the SUV; V1 stays stationary and must not back up early to gain clearance.

V5 contacts V2 near its road side or rear; part of the actual contact is occluded by the cargo bed and the dark canopy; do not move the occluders away to show the collision.

V2 starts moving after the actual contact impulse, its position continuous while its speed changes rapidly; its front swings from the left of the frame to the right and points downward, and the whole vehicle visibly rolls and is pushed toward the fence and scrap pile. The cab of V5 turns out from the rear left of V2 and continues advancing toward the entrance at the bottom of the frame; the two vehicles press against each other, swaying and jostling together.

The coarse cage rack, internal cargo blocks, and canopy of V2 shake with the tilt, the dark canopy undergoes coarse volumetric compression, and a little clutter near the fence scatters. Dust clouds surge up from the wheel bottoms and vehicle sides. The upper body of P1 draws back slightly and is gradually obscured. As the occlusion of the front face of V5 gradually clears, the windshield may reveal existing or added grayish-white coarse damage marks; preserve the uncertainty of this state, and do not on your own specify the exact moment of cracking during occlusion or its cause. V1 remains in its original position, and the front face of V5 gradually closes in on its upper-left front end; in this segment V1 is not made to back up early.

### [00:12.200–00:15.000] The dark-blue vehicle pushes against the SUV, ending in an accident state still in motion

Expanded pacing: V5/V1 makes contact only near the start of the window, then pushes continuously until the end of the film. The distance the SUV is pushed backward toward the lower right is synchronized with the advance of V5; in the final part the push speed decreases but does not reach zero, and the rear gradually approaches and partly crosses the bottom edge of the frame; the dust continues to spread, and the occlusion of the person and V2 stays continuous. There is no extra tail segment after a complete stop.

The cab of V5 advances toward the bottom of the frame, its front face establishing contact with the upper-left front end of V1, pushing V1 along its original diagonal toward the lower right of the frame. The wheel cylinders of V1 rotate, the body veers and sways slightly under the push, and the rear gradually approaches the bottom edge of the frame and partly exits the frame. The contact must not interpenetrate and must not be depicted as V1 actively driving away.

V5 visibly pitches forward and sways sideways; the grayish-white coarse damage marks on the windshield, the grayish-white coarse edge blocks on top, and the dark-blue front face remain recognizable, and the cargo bed sways with the vehicle; the damage marks carry over the state after the occlusion cleared in the previous window, and their moment of formation is not locked to the instant of pushing V1. V2 is squeezed at the rear right of V5, against the scrap pile, its front and dark canopy partly occluded, and the coarse cage rack, canopy, and body keep moving along the existing tilt relationship.

Yellow-gray dust spreads to the left of and behind V5, locally forming denser dust clumps that rise and spread out; no flames appear. V4 remains on the shoulder behind, and V3 is occluded by the dust.

At the end, the pushing and the dust spread are still in progress; do not add a complete standstill, personnel rescue, or other off-screen outcomes. Maintain the actual contact, occlusion, partial exit from frame, and not-yet-settled relations through frame **360**.

## Tools and Actual Execution Environment

If the execution environment provides Blender MCP (service name `blender`), you may use `get_scene_info` to query this case's scene, `execute_blender_code` to create or modify the proxy scene and its animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime definitions; whether it is configured must be confirmed against the actual environment. Blender CLI and FFmpeg may also be used.

Use an independent case workspace and scene, select Cycles CPU/GPU according to the actual device, verify support against the actual environment, and verify actual operation and render participation from logs; do not infer hardware facts from the saved device mode. The device configuration itself must not be treated as evidence of actual rendering, and frames from other engines must not substitute for the official Cycles final video.

## Inspection, Repair, and Records

Choose the fastest effective method according to the purpose of the inspection:

- Use numerical or API evaluation to verify specifications, object identities, animation, vehicle orientations, wheel/pillar motion, ground contact, contact establishment and persistent relations, and the continuous states across the five time windows.
- Use the viewport, Workbench, or quick EEVEE to check the coarse proxy volumes, the identity distinctions among the five vehicles, layout, passage space, impact order, roll, macro deformation of the tarp cover, occlusion, and the fixed composition.
- According to the inspection purpose, independently choose numerical and animation evaluation, viewport, Workbench, EEVEE, or Cycles representative frames to check key states: first road contact, V5 turning into the entrance, V2 being struck and rolling, V5 pushing V1, the windshield damage marker, P1 retreating and occlusion, dust clump extent, the transitions between action windows, and the end state at frame 360. Not all previews are required to use Cycles; viewport and material previews cannot substitute for final-video verification.
- Check that the stable auxiliary colors come from the Base Color of the materials actually used for Cycles rendering; finally, use the necessary Cycles sample frames to confirm the readability of the L2 simple matte materials, auxiliary colors, basic lighting, and coarse forms, and then perform the official Cycles render. Quick previews do not prove Cycles appearance; fine materials, vehicle-model details, cloth folds, glass, or the realism of dust/fog are not acceptance targets.
- For L2 coarse volumes, collisions, and occlusion, use an inspection resolution sufficient for recognition; do not add back detail on the grounds of increasing resolution.

After a consolidated repair, recheck only the affected issues; do not re-render the full Cycles video for every adjustment, do not set a fixed upper limit on inspection rounds, and do not repeat inspections that yield no new information. Temporary frames, previews, and records are saved in `/workspace/work/`; previews must not overwrite inspected versions or be mixed into the official video. Truthfully record the purpose, actual viewed moments, version, engine, resolution and quality settings, discovered issues, and repairs for each preview and inspection, keeping the history. Record failed or unconfirmed items truthfully, and do not fill in unverified pass conclusions.

Before the official save and render, restore the Cycles engine (`CYCLES`), 640×368, 100%, 24 fps, `fps_base` 1.0, and the correct timeline for all three-dimensional scenes of the final video.

Keep the following records:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Record the real version, device, evidence of operation and render encoding, directory mapping, sources of self-made resources, and environment limitations. All inspections are based solely on this query and this case's production results.

## Final Deliverables

The workspace uses the logical path `/workspace/`; finally deliver the following four-piece set:

1. **`/workspace/exports/generated.py`**  
   Complete, independently executable source code capable of rebuilding the delivered L2 proxy scene, animation, camera, materials, lighting, and necessary resources.

2. **`/workspace/exports/scene.blend`**  
   A reopenable project that retains the final-video animation, camera, simple matte materials, basic lighting, self-made resources, and necessary caches, without depending on temporary files that will disappear. All three-dimensional scenes of the official project use Cycles, using `CYCLES` in Blender 4.5.3 LTS.

3. **`/workspace/exports/clay.mp4`**  
   A complete L2 basic-geometry proxy clay-model animation actually rendered with Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track. Code, still frames, or descriptions alone are not acceptable, and a non-clay final video must not be substituted.

4. **`/workspace/exports/scene_manifest.json`**  
   Valid JSON, with the following five fields synchronized with the final project and video:
   - `SCENE_TITLE`: the L2 title of this case.
   - `SCENE_SUMMARY`: a summary of the actually implemented coarse proxy scene and the single continuous accident.
   - `SHOT_PLAN`: the timing of the five action windows, the fixed camera, and the continuous, cut-free scene states.
   - `ENTITY_MANIFEST`: persistent entities mapped to the project's real object names, describing the coarse proxy composition and the parts necessary for the event; deleted fine-appearance fields are not required.
   - `KEY_EVENTS`: key moments, contact, support, occlusion, damage state changes, and the end state that is still in motion.

Before delivery, reopen the project and verify the Blender version, the Cycles engine (`CYCLES`) for all three-dimensional scenes, the camera, and the animation; fully decode the video and verify no audio track, H.264/yuv420p, 640×368, constant 24 fps, 360 frames, relative PTS, a duration of 15.000 seconds, and that the last frame begins at 359/24 seconds (approximately 14.958333 seconds). Use the actual render records to confirm that all three-dimensional frames of the official video were rendered by Cycles, with no frames from other engines or any preview frames mixed in. Verify that the source code can independently rebuild, that the manifest corresponds to the actual objects and events, and that self-made resources and caches are complete. Preview success, saved configuration, or unverified inferences must not be recorded as a final pass.
