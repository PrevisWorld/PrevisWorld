# case_0015 — L2 Basic Geometric Proxy Clay Model of a Highway Motorhome Rollover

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

## Key Motion Corrections for This Example

The RV catching up from the right rear of the camera car, running alongside, overtaking to the front, and crossing toward the left road edge must arise jointly from the world positions and velocities of both vehicles. The camera car's check envelope includes the hood, the right mirror, and the front overhang; during 7.600–10.200 seconds, when the near vehicle body occludes the contact region, the mirror arm still must not penetrate into the complete vehicle shell. First arrange the full-length passage of the vehicle and the clearance between adjacent lanes, then begin the swing; do not translate a long cabin block sideways so that it encloses the camera.

During 10.800–12.400 seconds it rolls over from the left road edge toward the right side, transitioning from the wheel/shoulder supporting edge to side-wall ground contact, then continuously slides and rolls; gradually raise or lower the center of mass to match the actual lowest surface, and do not rotate 90 degrees in place and then bury half the vehicle in the road surface. The camera's deceleration and the RV's forward and rightward sliding are evaluated separately in world space; the transport truck ahead keeps moving away, and no definite collision between the RV and the transport truck is added.

During 14.600–15.600 seconds, the upside-down state on the right shoulder, with the chassis facing up and the shell against the ground, must be reached through continuous tumbling; after settling, the wreck stays fixed on the right shoulder and does not follow the camera's sliding. Debris originates from shell parts that have already detached, has continuous velocity, and does not pass through the ground on landing. The pinkish-red flexible sheet in the final segment only retains its original unidentified nature and approach path; when it exits frame near the hood it avoids the camera car's solid body, and no person is added.


Please independently produce an editable, replayable L2 three-dimensional animation built from basic geometric proxies: on an open highway, from a vehicle-mounted viewpoint at the front of a large vehicle, a motorhome proxy is seen catching up from the right side and gradually closing in laterally; the shell panel at the rear of the motorhome on the near side splits open; it then heads toward the left curb, loses stability and rolls over to the right, sliding and tumbling along the road while scattering a large amount of debris, and finally ends up as an upside-down wreck on the right shoulder. Complete the coarse proxy scene, animation, camera, simple materials and basic lighting, necessary checks and fixes, the fully rendered video, and a reopenable project file.

This case expresses the subjects with a small number of boxes, ellipsoids, cylinders, thin plates, and simple combinations of them. Preserve vehicle count and identities, coarse proportions, spatial layout, occlusion, motion, contact, rupture, and collapse stages; do not reproduce the vehicle instances' fine contours, lettering, decoration, materials, or photographic appearance. The RV uses a cab block, a tall long main-cabin block, a front overhang block, necessary wheel cylinders, a chassis plate, and breakable shell panels; the background uses a road surface, terrain blocks, building blocks, and a few tree-canopy blocks. Debris count and distribution serve the accident events; do not pile a fine model back up out of many tiny pieces of geometry. It is forbidden to add back window frames, curtains, ladder rungs, wheel-hub holes, shell seams, decorative stripes, logos, precise breach edges, or interior furniture because of close-ups, looks, or being "more like the real thing". Word count, face count, and fixed simplification ratios are not acceptance criteria; do not delete actions or change timing for the sake of simplification.

## Common Production Conventions

This query is the sole content input. The actual working-directory mapping is provided by the execution context. During production, do not read the source video, source frames, external screenshots, original observation notes, other cases, batch manifests, or supplementary scene descriptions; do not ask the designer for additional visual information, and do not search for the original material. Only general-purpose tools may be used, along with scripts, projects, procedural resources, renders, and check records generated in this case's own production stage; a successor continues based on the same query and these production records. If unexpected material-location information is found, record the anomaly and work only from the main text; do not guess content that is occluded and cannot be confirmed.

Use only procedural geometry, simple material nodes, environment, and basic lighting. Do not obtain models, textures, images, videos, or supplementary visual references from external asset libraries, search, downloads, or generation services; do not download color, normal, roughness, displacement, HDRI, environment maps, or material packs, nor obtain them indirectly through web screenshots, caches, or third-party services. Do not use source video frames for materials, backgrounds, or projections. Self-made resources and necessary caches are saved with the project with their in-case generation source recorded; do not claim provenance is verified merely because files exist or there are no external paths.

Delete ordinary body lettering, trademarks, decorative patterns, and unreadable markings, and do not create substitute lettering. Ignore all unrelated overlays such as platform watermarks, account text, news tickers, added subtitles, logo overlays, bullet comments, and stickers; do not model, texture, or composite them, and do not replace their occlusion with blank bars or color blocks of equal size. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, do not create or copy dialogue, music, or sound effects; the final video contains no audio track.

Rendering and the final export of the clay-rendering video must use the Cycles engine. Use Blender 4.5.3 LTS; the actual executing process and build records must confirm this release version. The actual engine identifier of Cycles in this version is `CYCLES`. All three-dimensional scenes and delivery projects of the final film use Cycles, and all frames of the complete animation are formally rendered by Cycles.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


Materials use only simple matte and stable auxiliary colors to distinguish forms, road boundaries, vehicle identities, shell panels, and chassis. Colors must be written into the Base Color of the materials actually used for Cycles rendering, not just set as viewport display colors. The RV and the camera car's front may use light colors; chassis, wheel cylinders, and window-position face blocks use dark colors; the transport truck uses stable gray-blue and earthy yellowish gray-brown auxiliary colors; these color blocks serve only coarse volume and identity distinction, and original-color reproduction is not required. Keep the necessary color blocks for road markings, accident skid marks, and flexible debris. Use basic uniform lighting; realistic metal, reflection/refraction, glass, complex textures, volumetric scattering, depth of field, motion blur, compression-image softening, or fine fluid and cloth simulation are not required. Delete pure imaging artifacts on the camera's front surface such as smudges and water-drop halos, and do not turn them into airborne objects.

## Exact Specifications and Timing Rules

- Final frame: 1280×720, output scale one hundred percent.
- Constant frame rate: 24 frames per second, frame rate base 1.0.
- Project frame range: frame one through frame 485, 485 frames in total.
- The visual action span is arranged according to the original pacing of 20.220200 seconds.
- Whole-frame output duration: 20.208333333333332 seconds.
- Start time of the last frame: 20.166666666666668 seconds.
- Duration quantization difference: negative 0.011866666666666248 seconds.
- The first frame corresponds to zero seconds, and each subsequent frame advances one twenty-fourth of a second. Events in the main text fall on the nearest twenty-four-frame sampling time; those beyond the range are clamped to the first or last frame, and the final state is reached at frame 485.
- Only the above whole-frame quantization difference is accepted; do not change overall speed, do not copy the input frame count, and do not make up duration by relabeling the encoded frame rate or duplicating frames.
- All the segments below are action stages of the same continuous vehicle-mounted shot and must not each be made into separate cuts. Preserve every interval, key event time, and final-state hold, and do not recompute the duration from the segments.

## Persistently Valid Scene and Entity Proxies

### Highway, Road Boundaries, and Distant View

The highway rises gently uphill and extends straight to a low, flat horizon; it is a divided two-way road. The current direction of travel has two wide lanes. Use a continuous road surface to express the slope and perspective; no fine asphalt texture, mottling, or seams are needed.

On the left is a continuous solid yellow line, immediately outside which is a rumble-strip zone, and further out a narrow gravel shoulder and a broad median. The rumble strip may be expressed by a coarse band and a few transverse face blocks indicating its position, without modeling each groove; the gravel shoulder and dry grass are represented by planes or low-relief large blocks respectively. On the right is a continuous white edge line, with a narrow shoulder and grass and soil outside it. Between the two lanes are long-spaced white dashed lines, wide and long nearby and compressed in the distance in perspective, continuously flowing from the front toward the bottom of the frame as the vehicle travels.

Preserve the positional trend of the existing longitudinal wheel tracks in the right lane, expressed with a few dark flat bands; after the accident, add clearly curved dark skid marks and continuous drag marks, which must not be mistaken for lane lines. No fine road-surface texture is needed.

Keep the opposing roadway on the other side of the median, where a white-gray small-car proxy and a white box-truck proxy pass one after another in the opposite direction. There are also very small silhouettes of same-direction vehicles in the distance. The small car uses a body block and necessary wheel cylinders; the box truck uses a cab block, a box block, and wheel cylinders; do not invent license plates, drivers, or vehicle counts that are not specified.

Both sides of the road are vast dry fields, expressed with low, flat large blocks. A few sparse tree clumps are represented by dry trunks and canopy blocks; upright thin poles and short roadside delineator posts are represented by coarse poles. Low roofs and long sheds near the horizon use simple low blocks, and a low horizontal line-like boundary is kept on the far right. Keep the background sparse and distant features very small; do not add conspicuous signboards, tall buildings, or dense vegetation.

### Camera Car and Continuous Vehicle-Mounted Camera

The camera is fixed at the front of the current large vehicle, facing forward, at a fairly high position but able to see the engine hood below. Only build the front proxy that remains continuously visible in frame; do not fabricate a driver or unseen body structure.

The light-colored hood is represented by a wide, shallow ellipsoidal-section block or a coarse curved-surface shell, and it continuously occupies the lower part of the frame. On each of the left and right sides there is a thin, elongated support rod and a vertical rectangular rearview-mirror proxy; the right mirror is clearer. The lower-right edge also retains a slanted, straight car-body block with thickness and a thin slanted rod. The mirrors on both sides and their supports, the hood, and the lower-right components are all three-dimensional geometry; fixed two-dimensional decals are not used. Remove the smudges on the hood, fine seams, small trim pieces, and unreadable markings. The mirror surfaces are represented as matte surfaces; blurry environmental reflections that play no role in event recognition are not reproduced, and no vehicles or people are added on the basis of the mirror surfaces.

The mirror arms and the hood are essentially fixed relative to the camera and shake in sync with the vehicle body during the accident. Keep the wide-angle perspective and the compositional relationship of a slightly curved horizon; the frame is usually tilted slightly toward the lower right; there is slight bumping while traveling, and roll and shaking increase during the approach and rollover, then slowly stabilize. The camera's travel and deceleration must be expressed by the actual spatial motion of the vehicle-mounted camera and the scene; they must not be replaced by scaling the RV, nor by a static camera combined with a wrong road layout.

### The Same Single RV Proxy

The RV is a self-propelled vehicle whose cab is integrated with a tall, long living cabin; there is only this one RV throughout, and the revealed other side and rear are not additional instances.

The body consists of a low cab block, a tall long main-cabin block, and a front overhang block extending over the top of the cab. The main cabin keeps the coarse proportions of a thick rectangular box, clearly taller than the cab; only simple coarse transitions are allowed, without pursuing the instance's rounded corners or category-specific fine contours. Below, set necessary wheel cylinders, a dark chassis plate, and a coarse lower skirt block, preserving tire thickness, wheel positions, rotation, ground contact, leaving the ground, and the state of being flipped to the top. Only express visible wheel positions and the parts needed for the action; do not guess hidden axle counts or internal machinery.

Window positions are only coarse dark rectangular face blocks attached to the body, used for body orientation, occlusion, and correspondence of states before and after collapse and rupture; do not build window frames, glass, curtains, or interior space:
- The front overhang block has one small horizontal window-position face block, and the near side of the cab has a slanted window-position face block.
- The initial near side of the main cabin has two adjacent medium window-position face blocks, and the rear section has one clearly larger window-position face block.
- The upper half of the wide rear has one fairly large horizontal window-position face block.
- On the other side revealed during rotation, there is a narrower vertical window-position face block toward the rear and a smaller dark face block toward the front. They remain consistent with the same main cabin, rear, and chassis.
- Window positions do not represent recognizable people, and no interior occupants are added.

Delete body lettering, decorative curves and fine stripes, door-panel and compartment-door seams, handles, wheel-hub holes, small body mirrors, the retracted awning roller and its brackets, ladders, miscellaneous roof equipment, fine lights, and license plates. During the corresponding periods, still preserve the revealing and occlusion of the coarse volumes of the main cabin, rear, other side, and roof; do not skip motion in the shot on the grounds of detail removal.

The near-side rear corner is an event-essential breakable boundary. Divide the main-cabin shell into a small number of movable, separable large panels, closed into a continuous vehicle shell during the intact stage; during the rupture stage, open a real gap along the rear corner from near the top edge to the lower part, with panels peeling and bending outward, revealing a few inner panels, crossbars, and a dark cavity. Keep a few coarse connecting strips only to show torn connections; do not make precise fracture edges or a full interior structure. Shell panels may use a few folded-plate segments to express macroscopic bending; the complete vehicle shell must not suddenly disappear.

After the rollover, keep the dark wide chassis face, wheel cylinders with changing orientation, compressed and collapsed main-cabin panels, and scattered shell pieces. When it tips over again onto the right shoulder, the original box-shaped main cabin and complete window-position relationships must be broken, forming a low upside-down wreck; it must not remain an intact RV lying on its side, nor return upright.

### Right-Lane Transport Truck Proxy

A long transport truck keeps traveling ahead in the right lane, composed of a dark gray-blue tractor block and two earthy yellowish gray-brown long box blocks connected in series front to back. Preserve the length of the two long boxes, their front-to-back connection, the fairly high upper edge, and coarse volume; the top or covering surface uses only a vague planar volume, without judging whether there is recognizable cargo.

The rear of the rear box stays wide and nearly rectangular. Delete repeated fine ribs, precise metal frames, lights, and wheel-hub structures; use necessary lower support volumes and visible individual wheel cylinders to express multi-axle travel; up close a row of wheel cylinders can still be distinguished, without guessing hidden axle counts.

The transport truck is initially small at the front right, then is occluded by the RV, and is revealed again after the RV turns. It always proceeds forward along the right lane and gradually moves away after the accident, with no stopping, rear-end collision, or rescue actions added. When the RV tips over, its front end at one point comes close to the transport truck's left rear side, with the specific contact location hidden by the vehicle body and dust; only keep the visible proximity and occlusion, and do not fabricate a clear additional collision or unconfirmable mechanical causation.

### Debris, Dust, and Road-Surface Marks

Debris is represented by light-colored rectangles or coarse irregular thin flakes, brown long strips, dark blocks, and a small number of bendable long ribbons. Preserve the extent and non-uniform distribution of the large amount of scattered material, as well as its ejection, landing, bouncing, rotation, sliding, and deceleration; do not make a uniform particle rain. Hard pieces may use two matte faces of different brightness to help show flipping, without adding thick, finely fragmented fracture surfaces. Longer light-colored strips use only a few joints or coarse curved-surface segments to accomplish whipping and bending.

Accident dust is expressed with a small number of matte gray-brown clumps or coarse curved-surface clusters, conveying continuous coverage and spreading. The dust emanates from under the vehicle and from where tires contact the shoulder or road surface; as the vehicle slides and rolls, it trails a low, diffuse cloud, partially occluding the vehicle body, and then gradually thins out. It must not be replaced by a few small spheres that do not occlude the vehicle body, nor may it completely cover all vehicle silhouettes. No volumetric materials, realistic smoke/dust particles, or detailed simulation are needed. There are no discernible flames; do not add flames.

The pink-to-red flexible sheet in the left lane in the later portion is a flexible fragment of indeterminable purpose, with a light-colored face; use one thin sheet that can be coarsely folded, or a few connected face patches, preserving its flattening, flipping up, folding, proximity, and occlusion relationships. Do not identify it as a person or a definite garment, and do not create detailed wrinkles. The small dark fragment beside it and the dark fragment blocks on the near-side left shoulder remain in correspondence.

## Sole continuous timeline

### [00:00.000–00:02.600] Continuing forward in the left lane

The camera vehicle travels forward along the left lane, with the white dashed line to the right front and the yellow solid line and rumble strip area to the left front; road wheel tracks and markings continuously flow toward the bottom of the frame. The transport truck proxy ahead in the right lane moves steadily forward, its distance gradually becoming slightly closer; in the distance there are also very small same-direction vehicle blocks. Oncoming vehicles pass in the opposite direction on the other side of the median, and distant tree-canopy blocks and roof blocks slowly shift in perspective.

The hood and the mirrors on both sides remain continuously visible, and the camera bumps slightly. The RV has not yet fully entered the frame; by the end of this segment, its front overhang block and part of its cab block begin to appear from the right edge of the frame.

### [00:02.600–00:05.600] The RV catches up from the right side and runs alongside

The RV continuously advances from the right rear of the camera vehicle, unfolding in the frame from the right edge toward the upper front. First the overhang block with its small window position, the cab block, and the slanted window position are revealed; then the two medium window positions and the lower block of the main cabin are gradually revealed. Do not add back door details, decorative stripes, or small body mirrors.

The front wheel cylinders are visibly rotating, and the vehicle body remains normally upright. The near-side vehicle body and the camera vehicle's right mirror occupy very close adjacent space; both travel at similar speeds, and the RV slowly pulls ahead. The transport truck remains ahead of the RV in the right lane; there is no cut. The approaching RV blocks part of the right-side grass blocks and the distant view.

### [00:05.600–00:07.600] The RV's long side moves forward close by

The RV continues to pull ahead, its long side occupying almost the right half of the frame. The two medium window positions, the larger rear window position, and the corresponding main cabin volume pass in sequence from the right rear in front of the right mirror. The cab gradually moves forward while the rear section remains close to the camera; the near-side large face, lower block, and coarse roof volume maintain clear relative proportions, and part of the roof may still be cropped by the frame.

The transport truck becomes increasingly occluded by the front half of the RV. The camera continues to travel with slight shaking; no new viewpoint is added. This segment checks only coarse volumes, the number of window positions, and their mutual positions; do not restore window frames, curtains, rollers, support bars, seams, or fine lines.

### [00:07.600–00:09.500] The RV closes in laterally; the camera vehicle approaches the left road edge

The RV's large rear side window position and rear main cabin volume become huge and close, the side wall pressing in from the right toward the center of the frame, blocking most of the right-front road and the transport truck. The gap between the near-side lower block and the camera vehicle's right mirror and the right front edge of the hood shrinks significantly; the mirror arm must not pass through the still-intact shell.

The camera vehicle's heading also drifts toward the left road edge; the yellow line moves from the left side toward a position closer to the middle of the frame, and the horizon tilt and frame shake increase. Preserve the visible relationship of closing in and squeezing; the actual contact point is occluded by the near vehicle body and the hood, so do not create an unoccluded contact close-up. At this time the large faces of the RV shell remain intact; changes are concentrated in relative lateral position, with no premature rupture.

### [00:09.500–00:10.200] The near-side rear corner splits open; the rear swings in front of the camera

At about 9.7 seconds, the vertical rear corner on the RV's camera-facing side suddenly splits open. Use the separation of a few coarse shell panels to form a ragged breach; the side shell and rear shell pull apart from near the top edge down to the lower part, the panels bend and peel outward, revealing inner panels, crossbars, a dark cavity, and a few coarse connecting bars. Small light-colored shell pieces and dark fragments begin to fall off.

As the breach widens, the RV swings forward and to the left; the side window positions recede toward the left front, the wide rear swings in from the right edge of the frame to the front, and the large rear window position begins to be fully revealed. The hood and right mirror still belong to the original camera vehicle, and the close-range occlusion between the two changes continuously. The damage must not be made as the intact shell suddenly vanishing, nor may whole-vehicle scaling replace the forward travel, swinging, and distance change.

### [00:10.200–00:10.800] The RV pulls ahead and crosses toward the yellow line

The RV's rear is briefly directly in front of the camera, with the large rear window position, wide rear shell, lower volume, and dark wheel cylinders all visible. The near-side rear corner continues to tear and drops a few thin flakes.

It quickly pulls away from the camera; the rear moves toward the left of the frame, the front swings toward the right front, and the whole vehicle straddles toward the yellow edge line and the outer gravel shoulder. The camera vehicle's heading also hugs the yellow line, still facing forward. On the right, the transport truck again reveals its front and rear long cargo-box blocks and cab block, continuing forward.

The RV's other side is revealed by the rotation; its rear narrow vertical window position, front smaller dark face block, and lower block connect to the same rear. Maintain the same vehicle proportions and continuous rotation; it must not be treated as a cut or a second RV.

### [00:10.800–00:11.600] The vehicle body on the left road edge tilts more and more

The RV travels diagonally forward near the yellow line, with the rear offset to the left and the front pointing toward the right lane. The wheel cylinders and lower body wobble, and the vehicle gradually rolls toward the right of the road. The yellow line crosses near beneath it, the relationship between the left wheel cylinders and the grass-and-dirt road edge is visible, and black curved tire marks extend behind it.

The main cabin gradually skews; the other side's window positions and the rear window position are all in changing perspective, and the dark undercarriage face begins to appear and enlarge. Scattered light-colored shell pieces, brown thin strips, and dark fragments are thrown backward and to both sides, and the dust proxy begins rising from where the lower part contacts the shoulder.

The transport truck keeps moving forward. The proximity between the RV's front end and the transport truck's left rear side is occluded for a time; do not fabricate unconfirmable mechanical causation or a definite collision point.

### [00:11.600–00:12.400] Toppling to the right and lying across the road ahead

The RV continues to overturn to the right along its body's long axis; the roof falls from above toward the right side of the road, the formerly upright long side wall rapidly tilts down, and the dark wide undercarriage face and wheel cylinders intermittently face the camera. The shell's outer edges, the broken corner, and some shell panels show obvious macroscopic bending or displacement, and detached debris flies up and then falls.

The vehicle body falls onto the asphalt; gray-brown dust clouds expand at the contact areas, and dark drag tracks appear. By 12.2–12.4 seconds, it has become a low, lateral long block lying diagonally across the road in front of the camera, with light-colored shell panel long edges wrapping a larger dark face, gradually sliding rightward across the white dashed line. The exact intermediate face orientations are obscured by the dust and fast motion; maintain a discernible coarse silhouette, the rolling trend, and contact, without inventing a clear part-by-part interior view.

The camera bumps and tilts sideways noticeably, still the original single vehicle-mounted shot.

### [00:12.400–00:14.600] The overturned vehicle body slides and rolls toward the right road edge; debris spreads out

The long vehicle body continues sliding along the direction of travel while crossing from the left front toward the right lane and the white solid-line road edge. The low dark face and the light-colored long shell edge alternately appear in the dust. It gradually pulls away from the camera, and the transport truck moves toward the horizon and becomes smaller.

Large numbers of light-colored small rectangles or coarse irregular face patches, brown long strips, and dark fragments bounce, rotate, slide, and scatter across the road, spreading from outside the left yellow line to the right lane; do not make a uniform particle rain. Longer light-colored strips bend and whip, other hard pieces flip to show their light and dark faces, and their motion gradually slows.

The dust proxy covers the accident track to the right front and drifts to both sides, and dark drag marks are continuously left on the road surface. The camera vehicle slows noticeably, the downward flow of markings slows, and the view gradually stabilizes.

### [00:14.600–00:15.600] Toppling over again and collapsing on the right shoulder

The RV's main body reaches the area between the right white line and the grass and dirt, and continues tumbling. The originally long, flat dark silhouette flips up into an irregular thick block, and then the main cabin further collapses and splits. Light-colored shell panels bend and tear as a few large folded panels, brown strips and dark structural blocks scatter outward, the wheel cylinders and dark undercarriage flip to the top, and the original intact window positions and box-like side walls no longer remain intact.

The dust haze briefly thickens, then gradually reveals the chassis block, the upward-facing wheel posts, and light-colored fragments lying flat on the ground. By the end of the segment, the main wreckage lies upside down on the right shoulder, pressed against the outside of the white edge line, with a few torn breach edges and long strips extending toward the road. The complete RV shape must not be retained, nor may it immediately return to upright.

### [00:15.600–00:18.600] The wreckage settles toward rest; the camera vehicle slowly approaches the scattered debris

The wreckage ahead to the right has basically come to a stop, with the dark chassis and wheel posts on top and the light-colored shell panels, brown thin panels, and broken side-wall chunks spread out beneath; there is still some slight local swaying and thin dust haze.

The camera vehicle continues to move slowly forward and decelerate, with the main body of the accident remaining on the right shoulder. Nearby scattered hard fragments pass slowly from the front and exit past the bottom edge of the frame, and long, thin dark scrape marks remain on the road surface.

In the middle-front of the left lane there is a pink-to-red flexible irregular sheet with a light-colored face; it initially lies fairly flat, then is flipped up by airflow or sliding into a rough folded form, approaching the front of the camera vehicle. Its purpose cannot be determined; it is not identified as a person or any specific article of clothing, and it is uncertain whether the change is caused by airflow or sliding. Beside it is a small dark fragment, and dark debris also remains on the near left shoulder.

The distant transport vehicle is still driving away, and oncoming vehicles are still passing normally.

### [00:18.600–00:20.208] Hold of the final state after deceleration

The pink-red flexible sheet passes near the front right of the camera vehicle's hood, is partly occluded by the hood surface and the mirror arm, and then slides to the bottom edge of the frame. The small black fragment and a few light-colored pieces remain on the road surface.

The camera's forward motion almost stops, the shaking of the hood and mirror is very small, and the horizon is basically stable. The upside-down wreckage on the right remains at its original shoulder position, keeping the upward-facing dark wheel posts, chassis panel, collapsed light-colored shell panels, and scattered brown-and-white strips, with the dust haze thinner.

The road ahead leads into empty distance, the transport vehicle is already far away, and there are no identifiable people or rescue vehicles nearby. Hold this ending state until frame 485; no rescue, people getting out of vehicles, flames, or additional cuts may be added.

## Workspace, Tools, and Deliverables

The working directory is uniformly `/workspace/`; the actual path mapping is configured by the execution environment at startup. File tools and the command line use the mapped directory of this case; do not switch between concurrent cases via a global symlink. This case's workspace and Blender session are independent.

The final actual deliverables are the following four items, not merely source code, still frames, or descriptions:

1. `/workspace/exports/generated.py`  
   Complete Blender Python source code that can be executed independently and can rebuild the delivered scene. The script interface and the organization of rendering and encoding are up to you, but must comply with the version, engine, and specifications of this query.

2. `/workspace/exports/scene.blend`  
   A reopenable final project saving the scene, animation, simple materials, basic lighting, camera, self-made assets, and necessary caches. Assets are packed, use valid relative paths, or have a clearly rebuildable source, and do not depend on temporary processes or files that have disappeared. Animation and simulation must be baked or clearly rebuildable from the source code.

3. `/workspace/exports/clay.mp4`  
   The complete L2 proxy clay-model animation actually rendered from this project via Cycles, with H.264 encoding, yuv420p pixel format, no audio track, conforming to all exact specifications.

4. `/workspace/exports/scene_manifest.json`  
   Valid JSON containing five main fields:
   - `SCENE_TITLE`: this case's L2 proxy title.
   - `SCENE_SUMMARY`: a summary of the proxy scene and accident as finally actually implemented.
   - `SHOT_PLAN`: all shot time ranges, the continuous vehicle-mounted camera, and motion relationships; action phases are not recorded as separate cuts.
   - `ENTITY_MANIFEST`: correspondence between entity proxies and real object names in the project, including the attribution of the same RV's shell panels, chassis, wheel posts, wreckage, and fragments.
   - `KEY_EVENTS`: key event times, rupture and collapse states, contact establishment or release, road support, and occlusion relationships.

Manifest content should be concise and consistent with the final project and video, using coarse proxies and necessary part descriptions; it does not require deleted appearance fields and must not state unverified pass conclusions; update it in sync after scene modifications.

If the execution environment provides Blender MCP, the service name is `blender`; you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene and animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are as defined at runtime. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and checking; when using MCP, connect only to this case, do not inspect other cases, and do not assume the tools are configured.

Final sampling and denoising follow this document's uniform requirements; the Cycles device backend, threads, and other unspecified settings are determined according to the actually available CPU or GPU and the needs of the proxy image, and the actual environment's support for the chosen backend must be verified; final sampling and denoising follow this document's uniform requirements; do not add fixed hardware quotas. Enumerate and verify real devices and render logs; do not guess hardware, do not use a saved GPU configuration as proof that a particular GPU actually participated, and do not substitute higher sampling for geometry, motion, occlusion, or material corrections. Non-overlapping frames may be processed in parallel according to resource throughput; one task per card is not mandatory.

## Checking, Repair, and Completion Records

Temporary frames, previews, logs, and check records are placed in `/workspace/work/`; save at least:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

First use numerical or API checks for output specifications, animation evaluation at multiple times, key contact distances, camera and occlusion relationships. The existence of animation curves does not mean the motion has taken effect; pay attention to animated object binding and multi-scene evaluation methods. Focus on confirming that shell-panel splitting, wheel posts leaving the ground, rollover contact, fragment detachment and landing, right-shoulder support, and the final state all hold in actual evaluation; do not judge solely by object names or the existence of keyframes.

According to the purpose of each check, independently choose numerical and animation evaluation, viewport, Workbench, EEVEE, or Cycles representative frames, using the fastest valid evidence to check specifications, coarse silhouettes, layout, motion, contact, camera shake, and occlusion, and to confirm coarse-proxy forms, necessary color blocks, visible counts, before and after rupture, dust-haze occlusion, and the final state. Finally, use the necessary Cycles sample frames to confirm the final project's L2 matte materials, auxiliary colors, basic lighting, and form readability, then do the formal Cycles render; quick previews cannot prove the final Cycles clay-model appearance, not all previews are required to use Cycles, and the whole film is not re-rendered for every adjustment. Viewport and technical checks cannot replace checks of the finished film; close-up checks must not be used as a reason to add back fine body structure or decoration, and reproducing L4 materials or photographic appearance is not required. Check resolution must be sufficient to judge coarse shell-panel gaps, wheel-post ground contact, occlusion, and fragment states; accuracy may not be claimed from thumbnails alone.

Checks rely only on the frozen query and this case's generated results, covering:
- the static road layout, lane boundaries, distant-view placeholders, and continuously visible camera-vehicle parts;
- the correspondence of the RV's newly revealed rear and other side to the same entity;
- running side by side, the close approach, the position relative to the yellow line, and the fact that the contact point is occluded;
- before and after the rupture at about 9.7 seconds, and shell-panel separation;
- wheel posts leaving the ground, rolling over to the right, road-surface contact, and the low, sideways-tilted state at 12.2–12.4 seconds;
- sliding and rolling, non-uniform fragment scattering, dust-haze extent, toppling again and collapsing/splitting on the right shoulder;
- the subsequent upside-down wreckage, the passage and occlusion of the flexible sheet, and the final state at frame 485;
- throughout, no added cuts, people, rescue, flames, or unconfirmed second collision.

This case has no cuts, and no cuts may be added for checking; the before and after of all key state transitions and the final state must be viewed. Each round, choose the fastest valid evidence for issues not yet confirmed, make concentrated repairs, then recheck only the affected parts. Do not re-render the whole film for every adjustment; when there are no new changes or unresolved issues, do not repeat checks that yield no new information; there is no fixed cap on the number of rounds.

One round consists of a set of views of the same scene and image version plus its concentrated repair record; after changing the scene, engine settings, lighting, or quality and regenerating and viewing, it counts as a new version. Truthfully record the purpose, viewed times, version, engine, resolution and quality settings, findings, repairs, and evidence-supported conclusions of each preview and check, keeping numerical and visual records separate. Images not viewed do not count as checks; do not delete history by switching agents, overwriting files, or resetting counts. When encountering image or context limits, truthfully preserve coverage and unconfirmed items; a successor still has only the same query and this case's production records. Each cell of a contact sheet keeps the original pixels needed for judgment; split or crop if too large.

Previews use a separate directory or recoverable temporary settings and must not overwrite checked versions or pollute the formal project. Before formal saving and rendering, restore and verify that all finished-film scenes use Cycles (engine identifier `CYCLES`), 1280×720, one hundred percent, 24 fps, frame-rate base 1.0, the correct timeline, and the final simple materials and lighting. Preview frames must not be mixed into the formal video, including Workbench, EEVEE, or Cycles preview frames; the complete video uses only formal Cycles render frames conforming to the formal settings. Keep records of the actual formal rendering and encoding, and use them to confirm that the finished film contains no frames from other engines or previews.

Before completion, actually reopen `scene.blend` and check the camera, animation, assets, Blender 4.5.3 LTS version, and final engine and settings; confirm that `generated.py` can execute the rebuild and that the five manifest fields are consistent with real objects and events. Fully decode `clay.mp4` and verify H.264, yuv420p, no audio track, 1280×720, constant 24 fps, 485 frames, relative PTS, and 20.208333333333332-second duration, confirming that no unrelated overlay content has been composited.

Save `/workspace/work/scene_technical.json` using a read-only technical check corresponding to the final version, without enabling auto-run scripts in the project. Technical packing checks cannot replace the necessary checks of actual Cycles clay-model images and the finished film, or evidence of asset sources.

`production_done.json` records the true completion status, release version, final engine, specifications, actual number of checks, the sole input `query.md`, unread source media, and limitations; `complete` must not be written if incomplete. `production_environment.json` records the real software, devices, the render and encoding commands run, directory mapping, actual random seeds, self-made asset sources, and confirmable run evidence; unknown information is not guessed.

After production is complete, report only the paths of the four deliverables, technical results, check history, and limitations; do not request the original video for comparison.
