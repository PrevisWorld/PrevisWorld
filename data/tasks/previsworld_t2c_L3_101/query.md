# case_0013: A Detached Wheel on the Highway Sends a Small Black Car Airborne and Rolling (L3 Detailed-Geometry Clay Model)

## Boundaries of This Level

This level retains the L3 detailed geometry and the existing recognizable parts, still using simple matte materials and stable auxiliary colors; contact checks cover the actual part boundaries and the geometry after macroscopic deformation, without using coarse collision boxes that miss protruding parts, and without adding L4 realistic materials or photographic effects.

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

## Key Motion Corrections for This Example

The independent detached wheel is always the same entity. When it detaches from the pickup, it inherits the world position of the wheel location, the vehicle's forward velocity, and its existing spin, and then approaches the front of the black car; a second wheel must not be generated out of thin air outside the vehicle body. The pickup's sinking after losing support on one side must be expressed through that side's height and the body attitude, and the full underbody must still not be buried in the ground. After the wheel reaches the front of the black car, the black car first pitches its nose up and then leaves the ground; the contact region being occluded does not constitute permission for the wheel to penetrate the body.

The black car's going airborne, passing the apex, and descending form one continuous arc, with continuous rollover angle and angular velocity; there must be no pause at the apex. The first ground contact is determined by the actual roof or upper-side surface reaching the ground, preserving the uncertainty stated in the text about which face hits first; thereafter, the side roll, rebound, and return to a wheels-down attitude must not insert the body into the ground. The existing damage in this case does not change the vehicle's identity or suddenly shrink the whole vehicle.

Between the detached wheel exiting the frame at the lower left and re-entering the frame at about 6.8 seconds, a continuous world trajectory is maintained; its appearing first near and then far in the view must be consistent with the camera's forward travel, and a change in screen direction must not be directly interpreted as an instantaneous contactless reversal of world velocity. Before the high bounce beside the car at 9.767–10.700 seconds, make clear its non-penetrating approach near the surface of the vehicle body or existing debris; the hidden contact point remains an implementation assumption, and no new force-applying object is added. Subsequent low bounces decay overall, and the wheel keeps clearance from the stationary black car, passing traffic, and the median barrier.


## Production Scope and Content Conventions

Independently produce an editable L3 detailed-geometry clay-model scene, completing modeling, continuous animation, camera, simple materials, basic lighting, necessary checks and fixes, and the complete video, and save a project that can be replayed and independently rebuilt.

Preserve the vehicles' specific outlines, proportions, window and door boundaries, wheel arches, wheel hubs and spokes, body damage, road structure, lane markings, sign faces and their supports, and the layering of background vegetation, as well as all motion, contact, occlusion, and camera relationships. Do not uniformly reduce the vehicles and environment to a small number of coarse geometric proxies such as boxes and cylinders, and do not substitute category-level recognizability for structures already described in the text. The vehicle body's rolling, damage deformation, wheel spin and side-to-side wobble, debris scattering, and landing must remain continuously readable.

The scene is predominantly simple gray-white matte materials, using stable dark and light grays, gray-green, and small amounts of yellow and other auxiliary colors to distinguish vehicle identity, windows, tires, road markings, and sign-face zones. Auxiliary colors must be implemented in the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Do not reproduce paint gloss, realistic glass reflection and refraction, fine tire treads, road grain, cloud micro-texture, or other realistic micro-surfaces; volumetric scattering, depth of field, motion blur, or matching the source footage's shadows and photographic color grading are not required. Use basic lighting to make curved surfaces, component layering, ground contact, and occlusion clearly readable.

The only content input is this query. Do not read the source video, source frames, design observations, other cases, batch manifests, additional scene descriptions, or supplementary visual references, and do not ask the designer for visual supplements. Use only general-purpose tools, procedural geometry, simple material nodes, lights, and the scripts, scenes, self-made resources, renders, and inspection records generated during this case's own production stage. Do not add unfounded decoration, vehicle interior structures, or off-screen facts.

Do not download color, normal, roughness, or displacement maps, HDRIs, environment maps, or material packs containing these files from the internet, and do not obtain them indirectly via web screenshots, caches, or other services. Do not use source frames as materials, backgrounds, or projections, and do not call external asset search, download, or generation services to obtain models, images, or additional visual references. Key structures must be realized with geometry, not replaced with textures or external video. Self-made resources and necessary caches are saved with the project, and the generation sources for this case are truthfully recorded.

Ignore irrelevant platform watermarks, account text, news program title bars, station logos, added subtitles, bullet comments, and stickers; do not create, texture, or composite them, and do not replace these overlay elements with blank bars, color blocks, or other occluders. Existing sign faces and road-surface text within the scene are converted, as described below, into simple layouts and functional graphics; do not transcribe brands, place names, ordinary signage text, or unreadable characters.

Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not create or copy dialogue, music, or sound effects; the final video contains no audio track. There are no identifiable people in the frame; do not add drivers, occupants, or scenes of human injury.

## Exact Specifications and Timing Rules

Use Blender 4.5.3 LTS. Rendering and final export of the clay-model video must use the Cycles engine. All three-dimensional scenes in the formal final video and the delivered project use Cycles; in Blender 4.5.3 LTS, its actual engine identifier is `CYCLES`.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


The final output is 1280×720 pixels, 100% scale, constant 24 fps, with fps_base as 1.0. The project spans frame one through frame 344, 344 frames in total; both the video track duration and the finished clip length are 14.333333 seconds, and the last frame begins at 14.291667 seconds. Relative to the visual action segment of approximately 14.314300 seconds, there is only a whole-frame quantization difference of approximately 0.019033 seconds.

Seconds below are counted from the first frame, with the first frame corresponding to zero seconds; events take the nearest sampling instant at twenty-four frames per second, and the final state is reached at frame 344. Do not recompute frame counts from the rounded values in section headings, do not copy the original frame count, do not apply a global speed change, and do not merely relabel the encoded frame rate.

All segments are continuous action within the same driving shot, with no cuts or artificial zoom; do not turn action segments into cuts.

## Scene, entities, and persistent relationships

### Road Environment and Driving Camera

The scene is a wide highway during an overcast day. The dashcam looks forward, with a viewpoint slightly higher than the wheels of the vehicle ahead and a fairly wide field of view; the horizon sits slightly above the middle of the frame. The upper portion retains large expanses of layered gray-white thick clouds, expressed with simplified layered surfaces and large cloud shapes; do not create realistic volumetric clouds or fine cloud textures.

The camera moves forward along the highway with the vehicle, its direction roughly stable; there is slight vibration when the accident occurs, and after the accident it decelerates and continues forward, approaching the crashed vehicle. Lane markings and small debris flow toward the bottom of the frame, while road signs and streetlights gradually grow larger and move out toward the edges; this is achieved through actual camera forward motion and perspective change, not by scaling or translating scene subjects to fake the camera move. Basic lighting remains stable; do not add exposure jumps or photographic effects that substitute for action.

The road surface is dry, using a light gray matte surface, preserving the positions and extension of visible long seams and scattered dark patch-repair lines, expressed with simple linear structures conforming to the road surface; do not create fine-grain textures. The curved double dark tire skid marks newly appearing after the accident, extending from in front of the camera to the black car's final position, must be distinguishable from the existing road seams.

On the left is a continuous light gray concrete median barrier wall, preserving the wall thickness, vertical joints, and the outlines of scattered dark reflectors or small footings along its base; a reflective effect is not required. To the left of the barrier wall are multiple lanes of oncoming traffic, where white, gray, and black sedans, SUVs, small trucks, and white vans pass from far to near; distinguish them with stable auxiliary colors, and do not add new collisions.

Between the barrier wall and the regular lane where the accident occurs is a narrower dedicated lane. Its right side is separated by two adjacent sets of yellow double solid lines with a narrow gray strip between them, four yellow lines in total, curving into the distance and narrowing in perspective. The crashed black car and the driving camera are in the first regular lane to the right of the yellow lines. The adjacent right lane is separated by white dashed lines, and farther right there are several more regular lanes and a far-side concrete outer guardrail.

In the nearer latter part, a white diamond marking and an area of uppercase road-surface text appear in the dedicated lane. Preserve the complete geometric layout of the diamond; replace the text area with simple light-colored glyph placeholder blocks at the same position, footprint, and arrangement direction, without rewriting readable words. All markings lie flat on the road surface in perspective, not becoming floating panels or new obstacles.

### Background Terrain, Vegetation, and Road Facilities

In the far left distance is a low gray-brown rocky-earth hillside, preserving the outlines and distribution of its coarse blocky rock-layer undulations, scattered gray-green grass and shrubs, and dark low bushes. Behind the slope, preserve the small-scale outer outlines of low buildings and road facilities; do not fabricate invisible interiors or decorations.

On the right are continuous taller trees, rounded clumped shrubs, and a light grassy slope. The trees preserve thin trunks, layered canopies, and varied canopy foliage shapes, expressed with meaningful branch-and-canopy structures, plant clusters, and major leaf forms; do not model dense fine leaves one by one, and do not reduce all the vegetation to identical spheres.

Along the right side stand very tall, thin gray streetlights, whose tops bend out over the road as long narrow poles. Below hang white rectangular speed limit signs; the nearer signs in the latter part preserve a three-row layout structure, with the lower row larger, represented with simple dark block shapes, without rewriting specific text or numbers.

Elevated ahead to the right is a green horizontal exit sign, preserving its thin white border, the white up-right arrow on its right side, the small yellow box at its bottom, and the connecting structure of gray posts and triangular diagonal braces. The main sign text area and the small box text area are changed to simple layout blocks; do not transcribe place names or advisory text. The sign is initially very far away, then moves out toward the upper right edge as the camera advances.

On the left, the gray back of another road sign starts becoming visible, preserving its post and rear diagonal braces, and then exits on the left. Beside the dedicated lane is a thin-posted white sign topped with a white diamond inside a black square; the position and layout of the smaller text below are expressed with simple block shapes, without transcribing monetary amounts or adding undetermined characters. More distant small signs and buildings are modeled only according to their visible size and outline.

All the above simplifications apply to existing sign faces or road markings; do not additionally add masking bars, signboards, or occluders. License plates and vehicle model brands have no readable content; do not guess or fill them in.

### Accident Subject: Dark, Tall-Roofed, Boxy Hatchback

The accident subject is the same black or very dark gray small, tall-roofed, boxy hatchback. Use a dark matte auxiliary material, preserving the shorter, narrower body, nearly horizontal roofline, large upright rear window, square tailgate, narrow vertical taillights on the left and right, and a continuous dark side window band. It must not be changed into a rounded sedan silhouette.

In the initial state, the rear of the car faces the camera, with a lighter gray horizontal zone on the lower part of the rear bumper. The left and right side mirrors are small, and there are clear geometric boundaries between the doors, window frames, and body. Window surfaces are expressed as dark zones following the body's curved surfaces, not relying on realistic glass reflections, and do not fabricate unidentifiable occupants or interior trim.

The tires preserve the outer tire thickness, the wrapping relationship with the wheel arches, and light-colored multi-spoke wheel hubs. When airborne, the dark undercarriage, wheel arches, and light wheel hubs are visible; the underside retains only the visible overall structural relief, without inventing mechanical lines or precise drivetrain details.

After rolling and landing, the roof is visibly crumpled and tilted, the tailgate and rear window frame are severely deformed, and the rear window area becomes a dark opening with light, irregular broken edges. The rear panel is dented, the bumper is twisted and dragged low, and the plate position retains a small light rectangular carrier but with no content written on it. This damage must be realized through visible geometric deformation and boundaries, not merely by swapping textures.

In the end, the body leans slightly to one side and remains continuously damaged, never reverting to an intact body. The deformation of the rear, roof, window frames, and bumper maintains the same entity correspondence throughout continuous motion; do not substitute an instantaneous swap to a static damaged car for the rolling and landing process.

### White Pickup Truck Ahead to the Right

In the adjacent lane ahead to the right is a white high-clearance pickup truck, preserving its boxy cab, open cargo bed, wide rectangular tailgate, dark tailgate handle, vertically segmented taillights on both sides, dark rear window, large thick dark tires, and fairly large ground clearance. The rear bumper preserves dark and light gray zones; do not create metallic highlights.

The pickup's left-side wheel positions are close to the black car. After the wheel detaches, that side sinks noticeably, the body tilts, and gray-brown dust is kicked up near the underside. It is only required that one visible wheel separates from the side nearest the black car; whether that wheel is a front or rear wheel, and what the internal mechanical cause is, are not to be fabricated.

The pickup continues driving into the distance on the right, does not strike the black car's body, and does not become airborne as a whole. The wheel-position sinking, body tilt, and rightward drift are each implemented separately; do not substitute a lateral translation of the whole vehicle for the attitude change caused by losing support at the wheel position.

### The Same Detached Wheel, Accident Debris, and Dust

What detaches is the same complete tire together with its wheel hub, larger in diameter than the black car's tires. Preserve the thick dark outer tire ring, dark gray round hub, center hole, light-colored rim, and discernible spoke structure. The tread maintains a continuous curved surface and outer contour; dense light tread patterns or a rubber texture are not required.

It spins rapidly upright, rolls, and bounces, revealing its wide, thick sidewall and an oblique elliptical outline when it wobbles sideways. Throughout the entire process, from far to near, exiting the frame and re-entering, rolling far away again, and bouncing near once more, it is always the same wheel; do not substitute multiple wheels in rotation, and do not change its identity due to brief occlusion.

Manage the accident debris separately from the detached wheel. The fragments include irregular small dark or gray chunks, thin strips, and a small number of tiny light-colored specks; the larger piece is a fragment shaped like a curved, wide black bumper or body panel. Preserve its curvature, width, thickness, and rotational pose: earlier it spins in the air and then falls, finally lying flat near the ground behind the black car, and it is dragged slightly while the car body is still moving. The internal origin of each piece and its specific part attribution are indistinguishable; do not fabricate markings or mechanical explanations.

Represent the dust cloud with simplified gray-brown layered surfaces and a small number of particles, using functional simplified transparency to control occlusion where necessary. Preserve the extent and timing of it kicking up from the road surface, bursting outward on ground contact, spreading from left to right, thickening, and gradually dissipating; realistic volumetric scattering or dense fine particles are not required. The dust cloud must not be removed entirely, nor may it hide the key tumbling and contact relationships that should be clearly visible.

### Other normal traffic

Keep vehicles such as a light gray compact car in the far right distance; do not additionally fix the uncertain number of distant vehicles. At the far right, the outer side of a white high-box truck is visible at the start, and it then moves out past the frame edge.

In the middle-to-late portion, a white boxy SUV enters from the right side of the frame and passes toward the distance; preserve its rectangular rear window, white rear end, dark lower bumper, and vertical taillights. Another white box van passes from the right; preserve its long white box body, gray-black chassis, rear door dividing line, and frame edges.

At the very end, a closer light silver-gray large semi-trailer truck enters at the right edge; preserve its tall, long cab, dark mirror vertical post, side windows, gray cylindrical fuel tank, dark tires, and the outer side of the large box body. Parts at the frame edge are naturally cut off; do not change the composition to show it fully.

Different vehicles keep independent identities and their own paths. Normal traffic goes around the accident area or continues driving; do not add new collisions, and do not let all traffic stop at the end of the clip.

## Sole continuous timeline

### [00:00.000–00:00.533] The two vehicles travel side by side; the pickup's wheel on the black car's side begins to separate

The dark boxy small car is in the center-left of the frame, in the regular lane to the right of the yellow line; the white pickup is slightly ahead, in the lane to its right. The camera follows the two vehicles from behind, the white high-box truck is partially in frame at the far right, and oncoming traffic passes on the other side of the median barrier.

At about half a second, the pickup's dark wheel on the black car's side begins to separate from the body and lands upright between the two vehicles; that side of the pickup sinks slightly. Clearly show the separation between the tire and its original wheel position and the change in support; do not substitute a jump-shift of the entire pickup.

### [00:00.533–00:01.167] The detached wheel rolls upright laterally to near the front of the black car

The detached wheel moves laterally toward the left of the frame, into the black car's path of travel, still rolling rapidly upright along the road surface. The pickup veers right and tilts, kicking up a light gray-brown dust layer from beneath the vehicle.

The tire is briefly occluded by the car body near the front of the black car, and then the black car's front end rises abruptly. Preserve the continuous relationship of approach, occlusion, and the front end beginning to lift; do not let the wheel pass through the body out of nowhere, and do not substitute a translation of the entire pickup for the sinking of the wheel position.

### [00:01.167–00:02.167] The black car pitches nose-up, goes airborne, and rolls askew

After contact, the black car's front end lifts, the front and rear wheels leave the ground in succession, and the body takes on a steeply tilted pose, rising forward and upward while rolling askew.

First the roof and rear window sections are revealed, then the side and the chassis; the black car's own dark tires and light-colored multi-spoke wheel centers are clearly off the ground. A few small dark chunks fly out from near the car, and the dust layer spreads across the road surface.

At the highest point, the body is roughly more than its own height off the ground, with its long axis nearly vertical, and the underside and roof alternately face the camera as it rotates. The pickup continues driving toward the front right; the detached wheel is still rolling and bouncing toward the near side near the yellow line and does not rise to the same height as the black car.

### [00:02.167–00:02.767] The black car's roof turns toward the road surface and descends

The black car passes the highest point and continues flipping, with the four wheels and chassis facing up more and more and the roof turning toward the road surface as the body tilts and descends. Maintain continuous orientation changes of the wheel arches, chassis, sides, and top surface.

The detached wheel grows rapidly larger in the lower left of the frame, its thick sidewall and wheel center approaching the camera, and then it exits frame toward the lower left. Its change in scale results from actual approach and perspective; do not change the wheel's true size.

Dark fragments and a small number of tiny light-colored specks near the car body scatter onto the road, and the dust layer on the road surface gradually thickens.

### [00:02.767–00:04.433] First ground contact, continuous rollover, and gradual return to tires facing down

The black car's roof or upper side first contacts the road surface to the right of the yellow line; keep this visible uncertainty about the contact area and do not specify an unconfirmed facet. On ground contact, a gray-brown dust mass and many fragments spread outward, and visible geometric deformation appears on the roof and rear.

After ground contact, the body flips onto its side, then produces a brief rebound and slides and rolls forward near the yellow line; the four wheels turn from facing up to facing sideways, and then gradually face down. Do not switch instantly to a static damaged pose.

The curved, wide black panel piece spins in the air nearby and then falls onto the road surface, while thin pieces bounce and scatter. At around four seconds, the black car re-establishes a tires-down pose but is still askew and sliding.

The camera decelerates while continuing forward, the road-surface dust layer spreads from left to right, and some dark debris briefly passes through the near foreground. Preserve the onset and clearing of occlusion; do not use cuts to skip the ground contact or the rollover.

### [00:04.433–00:06.767] The damaged black car swings sideways in rotation, and twin skid marks form

In the tires-down pose, the black car continues sliding and swinging, its side gradually turning broadside to the camera, straddling the first regular lane to the right of the yellow line. The askew body undergoes brief bobbing and eventually comes toward a stop, but it must still continue into the slow swinging rotation of the later portion.

The gray-brown dust layer slowly fades, two dark skid marks curving toward the black car form on the road surface, and the fragments gradually settle. The skid marks conform to the road surface and form as the accident progresses; they must not be pre-mixed into the existing road joints.

The white pickup continues receding toward the front right, and the small cars and oncoming traffic are still moving. After passing off-frame at the lower left, the detached wheel bounces back in from the near left side at about six point eight seconds; it is still the same intact wheel; do not generate another one, and do not fabricate an off-frame collision cause.

### [00:06.767–00:09.767] The same wheel rolls and bounces forward along the yellow line, and the black car's rear gradually turns toward the camera

The wheel jumps upright on the near left, lands, then makes small bounces, rolling toward the distance near the yellow line as its on-screen size gradually shrinks. Maintain rapid spin, ground-contact landings, and lateral wobble; do not slide a non-spinning tire along the path.

The black car continues its slow swinging rotation, gradually turning from a broadside pose until its severely deformed rear faces the camera, finally stopping in its original regular lane, close to the yellow line. The curved, wide black debris piece remains near the ground behind the car.

After the dust layer dissipates, the dented rear, cracked rear window, crumpled roof frame, and skewed, lowered bumper are gradually revealed; these structures already exist on the damaged body and are not newly generated as the dust layer disappears.

A white boxy SUV enters from the right and passes toward the distance. The exit sign and speed limit sign on the right grow noticeably larger due to the camera pushing forward; preserve the sign bodies, supports, and simplified sign faces. There is no cut in this segment.

### [00:09.767–00:10.700] The wheel approaches the rear of the black car and bounces high

The vertically rolling wheel reaches a near-ground position behind the black car, at one point overlapping the car body and the low-hanging debris in the screen projection, while the solid bodies still keep surface clearance; it is briefly occluded. Immediately afterward, the tire visibly bounces up into the air from beside the car, rises above the car roof, and spins rapidly with its narrow side facing the camera at a position somewhat to the right.

The approach, occlusion and bounce must be continuous, but which specific small face is struck during the occlusion need not be fabricated, and no new force-applying object or explicit mechanical cause is added.

The black car remains in its stopped, damaged state, the bent wide black panel remains behind it, and no second whole-vehicle rollover occurs.

### [00:10.700–00:12.633] The wheel falls toward the right side of the black car and bounces repeatedly

The wheel falls from its high point toward the right side, and after touching the ground it rebounds again. As it sways sideways, the wheel center, the thick sidewall and the wide tread are alternately revealed; the bounce path gradually approaches the camera and lies on the right side of the black car.

The white box truck passes in the lane further to the right, its rear gradually receding, and the other traffic continues driving.

The driving camera still slowly approaches the black car, and the dark skid marks extend toward the bottom of the frame. The road-surface text placeholder blocks and the yellow line on the left become clearer, keeping a perspective relationship lying flat on the road surface; the damaged car rear slowly grows larger in the frame, and enlarging the car body is not used as a substitute for the camera advancing.

### [00:12.633–00:14.333] The wheel bounces low close to the right of the black car, and a near-right semi-trailer truck passes

The tire lands on the road surface to the right of the black car, still rolling vertically and tilting from side to side, repeatedly making gradually lower bounces. In the final segment it is about one car-body width of lateral distance from the black car, with the wheel center facing the camera or seen at an oblique angle. Maintain the continuity of road contact and low bouncing; do not forcibly freeze it in mid-air on the last frame.

The black car is stopped to the right of the yellow line; the collapsed roof, broken rear window and twisted rear are clearly discernible, and the bent wide panel lies flat behind and below it. The car body maintains a damaged state tilted slightly to one side.

A light silver-gray large semi-trailer truck enters from the near right edge and passes forward, with part of its cab and box cut off by the frame. The camera still slowly moves forward; at the end the wheel is still in low-amplitude motion, and normal traffic has not entirely stopped. Hold this final state continuously through frame 344, without adding a static display segment.

## Tool Conditions, Delivery and Checks

### Workspace and Tool Conditions

The workspace uses the logical path `/workspace/`; the actual working-directory mapping is provided by the execution context. Use an independent case workspace and scene, and do not mix in resources or results from other cases.

If the execution environment provides Blender MCP (service name `blender`), `get_scene_info` can be used to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes and parameters are as defined at runtime, and whether they are configured should be confirmed against the actual environment; Blender CLI and FFmpeg may also be used.

Choose Cycles CPU or GPU according to the actual devices and runtime conditions, and verify device participation using the run logs. A device being available, or the project having saved a certain device mode, does not equal proof that the device was actually used. Record the real environment and limitations, and do not infer unverified hardware facts.

### Final Four-Piece Deliverable Set

The final deliverables are saved as:

- `/workspace/exports/generated.py`: Complete Blender Python source code that can be executed independently and rebuilds the delivered scene, including this example's geometry, animation, camera, simple materials, basic lighting, and necessary output settings.
- `/workspace/exports/scene.blend`: A reopenable scene project that retains the final film's animation, camera, materials, lighting, self-made assets, and necessary caches, does not depend on temporary files that have already disappeared, and uses Cycles as the official engine for all three-dimensional scenes.
- `/workspace/exports/clay.mp4`: A complete L3 detailed-geometry clay-model animation actually rendered with Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track; delivering only still frames, previews, or descriptions is not acceptable.
- `/workspace/exports/scene_manifest.json`: Valid JSON containing the following five fields, kept in sync with the final project and video:
  - `SCENE_TITLE`: The title of this example's clay-model scene.
  - `SCENE_SUMMARY`: A summary of the actually implemented geometry, the continuous accident action, and the final state.
  - `SHOT_PLAN`: The actual shot timing, the single continuous camera, and its forward movement, deceleration, and slight vibration.
  - `ENTITY_MANIFEST`: The mapping of each persistent entity to its real project object name, explicitly specifying the identity of the same detached wheel, the different normal vehicles, and the independent accident debris.
  - `KEY_EVENTS`: Key moments: wheel detachment, contact, release of support, becoming airborne, first ground contact, tumbling, coming to rest, the tire bouncing up again, and the final-state relations.

The Manifest describes the actual clay-model implementation; it is not required to record the removed realistic materials, reflections or photographic effects, and unverified pass conclusions must not be filled in.

### Checking, Repair and Recording

Choose independently the fastest effective checking method according to the purpose of each check; not all previews are required to use Cycles:

- Use numerical or API animation evaluation to verify the version, specifications, animation, wheel identity, motion paths, contact and support relationships.
- According to purpose, choose viewport, Workbench, fast EEVEE or Cycles representative frames to check vehicle silhouettes, road layout, part correspondence, airborne phase and landing, flipping, occlusion and the driving camera.
- Material preview or EEVEE may be used to check auxiliary-color zoning, surface coverage and basic lighting trends; finally, use necessary Cycles sample frames to confirm the simple matte materials, the actual material Base Color auxiliary colors, the basic lighting, and the geometric legibility of the window/body zoning, the wheel center and spokes, the car-body damage, dust-layer occlusion, debris and background structures, and then render formally with Cycles. This is not to restore realistic materials or source-footage photographic matching requirements.
- For wheel detachment and occlusion, front-end lift, the highest point of the airborne phase, first ground contact, the posture after flipping back onto the wheels, the car body stopping, the tire bouncing up again, the final low bounces and the final state, use animation evaluation or necessary representative-frame checks according to purpose; L3 clay-model appearance involving material, basic lighting and engine effects is confirmed with necessary Cycles sample frames. Key details must be re-examined at a resolution sufficient for recognition; fast previews do not prove the Cycles appearance, and the viewport cannot substitute for the final film.
- This case has no cuts; verify that the boundaries of each time segment and before/after the occlusion remain the same continuous shot, and do not add cuts or use jumps to hide contact problems.

After consolidated fixes, recheck only the affected parts; do not re-render the whole film each time, do not set a fixed upper limit on the number of check rounds, and do not repeat checks that add no new information.

Temporary frames, previews and check records are placed in `/workspace/work/`. Keep previews separate from formal frames, do not mix them into the final film, and do not overwrite already-checked versions. Record for each check the purpose, the actual moments viewed, version, engine, resolution and quality settings, findings and repairs, and retain the history.

Before official saving and rendering, restore all final-film three-dimensional scenes and the delivered project to Cycles (`CYCLES`), and restore 1280×720, 100% scale, 24 fps, fps_base 1.0, frame one through frame 344, and the correct animation. Save the following existing records:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Record the real Blender version, engine, device, commands, directory mapping, sources of self-made assets, and limitations. Before completion, reopen the project and verify the version, the Cycles engine (`CYCLES`) for all final-film three-dimensional scenes, the camera, and the animation; fully decode the final film and check for no audio track, H.264/yuv420p, 1280×720, constant 24 fps, 344 frames, relative PTS, a duration of 14.333333 seconds, and a last-frame start time of 14.291667 seconds. Using the actual render records, confirm that all three-dimensional frames of the official video were rendered by Cycles, with no preview frames mixed in.

Verify that the source code can independently rebuild the scene, that the five Manifest fields correspond to the actual objects and events, and that the self-made resources and necessary caches exist. Checks are based only on this query and this case's generated results; failures and unconfirmed items are recorded truthfully, and textual conventions, viewport previews or results not actually viewed must not be written up as verified passes.
