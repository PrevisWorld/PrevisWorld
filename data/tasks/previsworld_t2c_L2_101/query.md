# case_0013: A wheel detached on the highway causes a small car to go airborne and roll over｜L2 basic geometric proxy clay model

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

The independent detached wheel is always the same entity. When it detaches from the pickup, it inherits the world position of the wheel location, the vehicle's forward velocity, and its existing spin, and then approaches the front of the black car; a second wheel must not be generated out of thin air outside the vehicle body. The pickup's sinking after losing support on one side must be expressed through that side's height and the body attitude, and the full underbody must still not be buried in the ground. After the wheel reaches the front of the black car, the black car first pitches its nose up and then leaves the ground; the contact region being occluded does not constitute permission for the wheel to penetrate the body.

The black car's going airborne, passing the apex, and descending form one continuous arc, with continuous rollover angle and angular velocity; there must be no pause at the apex. The first ground contact is determined by the actual roof or upper-side surface reaching the ground, preserving the uncertainty stated in the text about which face hits first; thereafter, the side roll, rebound, and return to a wheels-down attitude must not insert the body into the ground. The existing damage in this case does not change the vehicle's identity or suddenly shrink the whole vehicle.

Between the detached wheel exiting the frame at the lower left and re-entering the frame at about 6.8 seconds, a continuous world trajectory is maintained; its appearing first near and then far in the view must be consistent with the camera's forward travel, and a change in screen direction must not be directly interpreted as an instantaneous contactless reversal of world velocity. Before the high bounce beside the car at 9.767–10.700 seconds, make clear its non-penetrating approach near the surface of the vehicle body or existing debris; the hidden contact point remains an implementation assumption, and no new force-applying object is added. Subsequent low bounces decay overall, and the wheel keeps clearance from the stationary black car, passing traffic, and the median barrier.


## Common production conventions

Independently complete this case's L2 basic geometric proxy scene, animation, camera, simple materials and basic lighting, necessary checks and fixes, and the complete video, and save an editable, replayable, independently rebuildable project. Use a small number of boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations to express the vehicles, road, environment, and crash; do not make detailed vehicle models. Preserve subject identities and quantity relationships, rough proportions, positions, orientations, motion, contact, occlusion, damage stages, and the camera; do not substitute a uniform bounding box or rigid translation of the whole vehicle for the structure and motion the events require.

This query is the only content input. Do not read the source video, source frames, design observations, other cases, batch lists, or additional scene descriptions, and do not ask the designer for visual supplements. The actual working directory mapping is provided by the execution context. Use only procedural geometry, simple material nodes, basic lighting, general-purpose tools, and the scripts, projects, renders, and check records generated by yourself during this case's production stage. Do not obtain models, textures, images, videos, or supplementary visual references from external asset search, download, or generation services; do not obtain them indirectly via web screenshots, caches, or other services. Downloading color, normal, roughness, or displacement maps, HDRIs, environment maps, and material packs is prohibited, and source frames must not be used as materials, backgrounds, or projections. Self-made resources and necessary caches must be saved with the project, and their sources recorded truthfully.

Rendering and the final export of the clay-model video must use the Cycles engine. Use Blender 4.5.3 LTS, whose actual engine identifier is `CYCLES`; all three-dimensional scenes and delivered project files for the final production use Cycles.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


Materials use only simple matte, stable auxiliary colors and basic light and shade to distinguish forms and persistent identities. Colors must be written into the Base Color of the materials actually used for Cycles rendering; setting only the viewport display color is not enough. The main small car may use a dark color, the pickup and the specified white vehicle may use light colors, and the detached wheel may use a dark outer ring with a lighter hub as identity aids; this is not a reproduction of the appearance of car paint, rubber, or metal. Road markings and crash skid marks use necessary coarse surface patches. Reflection, refraction, realistic glass, metal, complex textures, volumetric dust or fog, depth of field, motion blur, or fine physics simulation are not required.

Do not add back lamp interiors, thin door and window frames, small mirror parts, tire treads, spokes, license plates, brands, mechanical wiring, tree leaves, rock textures, road-surface grain, or decorations because of close-up shots, looks, or being "more like the real thing." Ordinary text, trademarks, and decorative patterns are not made; preserve their carriers, positions, orientations, and necessary coarse marks that serve spatial recognition, do not guess unreadable content, and do not write substitute text.

Ignore platform watermarks, account text, news program title bars, station logos, added subtitles, bullet comments, and stickers; do not make, texture, or composite them, and do not substitute blank bars or color blocks to cover them. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not make dialogue, music, or sound effects. The official video has no audio track. There are no identifiable people in the footage; do not add drivers, occupants, or human injury scenes.

## Exact Specifications and Timing Rules

- Blender version: **4.5.3 LTS**.
- Official engine: **Cycles**, actual identifier **`CYCLES`**.
- Output size: **1280×720 pixels**, resolution percentage **100%**.
- Constant frame rate: **24 fps**, `fps_base` is **1.0**.
- Project frame range: **frame one through frame 344**, totaling **344 frames**.
- Video track and final video duration: **14.333333 seconds**.
- The last frame starts at **14.291667 seconds**.
- Relative to the visual action segment of about **14.314300 seconds**, there is only a whole-frame quantization difference of about **0.019033 seconds**.
- Seconds below are counted from the first frame, with the first frame corresponding to zero seconds; events take the nearest sampling instant on the twenty-four-frame system. The final state is reached at frame **344**; do not copy the original frame count, do not retime the whole, and do not merely relabel the encoded frame rate.
- Preserve all time intervals, endpoints, and order below. All segments are continuous action in the same driving shot; do not turn action segments into cuts.
- The final state includes a wheel still moving at low amplitude and traffic that continues to drive; do not interpret "final state" as all objects frozen.

## Persistently valid camera, space, and entity proxies

### Continuous driving camera

The scene is a wide highway in overcast daytime. The camera looks forward, with the viewpoint slightly higher than the wheels of the vehicle ahead, using a fairly wide-angle field of view, with the horizon located slightly above the middle of the frame. The large expanse of layered thick clouds in the upper part only uses a few light-colored large blocks or coarse layered forms to summarize their occupancy, without reproducing cloud patterns or photographic lighting.

The camera travels forward with the vehicle along the highway, with a roughly stable direction; there is slight vibration when the crash occurs, and after the crash it slows down but still continues to approach the crashed car. There are no cuts and no artificial zoom in the entire video. Use real camera forward motion and scene perspective to express the lane markings and small debris flowing toward the bottom of the frame, and the road signs and streetlights gradually growing and moving out toward the edges; do not substitute erroneous scaling or translation of subjects for camera movement. Keep the basic lighting stable, and do not reproduce live-action exposure, low-saturation grading, reflections, or blur effects.

### Road and traffic relationships

The road is represented by a wide ground plane, keeping a dry road-surface state, without grain, fine cracks, patch textures, or small reflective items.

- On the left is a continuous central concrete median barrier, represented by long blocks, keeping its physical blocking, perspective, and occlusion roles. To the left of the barrier are multiple opposing lanes.
- Between the median barrier and the ordinary lane where the crash occurs there is also a narrower dedicated lane. Its right side is separated by **two adjacent sets of yellow double solid lines**, with a narrow gray band in between, i.e., **four yellow lines** in total. Represent them with continuous coarse strips laid flat on the road surface, keeping the route curving and narrowing into the distance and its perspective.
- The crashed small car and the driving camera are in the **first ordinary lane** to the right of the yellow lines. The adjacent right lane is separated by a white dashed line, and further right there are several more ordinary lanes and a far-side concrete outer guardrail. Do not compress this into a road with only two lanes.
- The white diamond markings in the dedicated lane in the latter half are kept as coarse surface patches laid flat on the road surface. Ordinary road-surface text is not made and is not replaced with invented symbols; keep the road-surface area where it lies and its spatial relationship with the yellow lines.
- After the crash, **two curved dark tire skid marks** are added, extending from the road surface in front of the camera to the small car's final position. The skid marks must form according to the events; they must not exist from the start of the video, and must not be confused with seams in the original road surface.

### Background masses and road facilities

The low rocky-earth hillside in the far left is represented by a few large undulating masses; scattered grass shrubs and low bushes are merged into sparse canopy blocks, and the low buildings and road facilities behind the slope are summarized with small distant masses. On the right, preserve the volume and layering of the continuous taller trees, round shrubs, and light grassy slope; trees use trunk poles and a few canopy blocks, without sculpting leaf by leaf, branch by branch, or layer by layer.

The streetlights along the right side keep their very tall thin poles and the long narrow arms at the top bending out toward the road, expressed with combinations of coarse poles. The speed limit signs below the light poles are kept as suspended rectangular plates, and the nearer signs in the later section grow larger as the camera advances; the text and numbers on the signs are not made.

The elevated transverse exit sign at the front right is represented by a long thin plate and necessary support posts, preserving its elevated position, orientation, and support relationship, without making thin border frames or connectors. Its upper-right pointer may be kept as a coarse arrow surface patch, and the small sign area at the bottom is only coarsely partitioned, without making place names or other text. The exit sign is initially very far away and then moves out toward the upper-right edge of the frame.

On the left at the start of the video, the back and post of another road sign are visible, represented by a thin plate facing away from the camera and a support pole, which then exits frame to the left. Beside the dedicated lane there is also a thin-post sign, keeping the plate body and the coarse diamond marking within the square area at the top, without making the fine text or amounts below. Farther small signs and buildings are only summarized by visible size and occupancy, without adding content. There is no need to make bracket screws, fine rear diagonal braces, brands, or license plate information.

### The crashed small car

The subject is the same persistently existing short, narrow, tall-roofed, boxy two-box small car, identified with a dark auxiliary material, hereafter referred to as the "black car."

Represent it with a short body block, a tall cabin block, a thin underbody block, and **four wheel cylinders**, keeping a near-horizontal roofline and a fairly upright rear end; do not change it into a rounded, low sedan. In the initial state, the rear of the car faces the camera. The underbody only needs a coarse structure that clearly distinguishes the top, sides, and bottom during the airborne rollover; do not fabricate mechanical internals.

The crash damage is macro-scale deformation that must be preserved; it must not be deleted, nor used as a pretext to make a finely shattered car model:

- In the initial state, the roof block and the rear of the car remain intact.
- After the rollover and landing, the roof block is clearly pressed lower and tilted, and the rear block is dented inward.
- At the upper rear, one coarse breach with a simple boundary expresses damage to the rear window area. This opening only conveys the difference between the pre-accident and post-accident states; do not create glass crack patterns or dense broken edges.
- Use one simple deformable rear bumper or rear panel strip to express the twisted, dragged-down rear structure.
- In the end, the car body leans slightly to one side and keeps its damage throughout; it must not revert to an intact body.

Do not create taillights, window-band materials, side mirrors, door seams, license plates, or wheel spokes. The alternating visibility of the roof, rear, sides, and underside is expressed through actual orientation and coarse block relationships, not through detail textures.

### Front-Right Pickup Truck

The pickup truck is in the adjacent lane ahead and to the right of the black car, identified with a light-colored auxiliary material. Represent it with a high-chassis body block, a boxy cab block, a lower rear cargo-bed placeholder block, and wheel cylinders, keeping a wide, square rear end, larger tires, and obvious ground clearance. The cargo bed does not take part in any loading/unloading or containment event; do not create a detailed interior, tailgate handle, lights, or rear bumper subdivisions.

On the side facing the black car, **one visible wheel** detaches; keep only this fact of a wheel coming off, and do not specify a front- or rear-wheel mechanical cause based on parts that are not visible. After the wheel comes off on that side, the body must actually sink and tilt, with a dust-cloud proxy appearing near the underside; do not merely shift the whole truck sideways as a substitute for the wheel position losing support. The pickup then keeps moving away toward the front right, does not collide with the black car's body, and does not become airborne as a whole.

### The Single Detached Wheel

The detached object is always **the same complete wheel, including tire and hub**. Represent it with one thick wheel cylinder plus a simple hub disc, with a diameter larger than the black car's own wheels, preserving the outer ring's thickness and lateral width. Two matte auxiliary colors, dark and light, may distinguish the outer ring from the hub; do not create tread patterns, spokes, a center hole, metallic reflections, or rubber materials.

The wheel spins rapidly while upright, rolling and bouncing; when it swings sideways it shows a broad side face or an oblique elliptical projection. Its motion passes in sequence through: moving from far to near, exiting frame at the lower left, re-entering frame from the near left side, rolling off into the distance, bouncing high beside the car, and then bouncing low toward the near side. Keep the same object identity; do not substitute multiple generated wheels for the exits and entries. The specific off-screen route and the cause of forces are not given; do not add any off-screen collision.

### Debris, Wide Panel, and Dust

Accident debris and the detached wheel are managed separately. Represent debris with irregular coarse chunks, short strips, and a few lighter small pieces; do not create part markings or internal structure. Preserve the quantity layering—a few pieces at first and many pieces scattering at ground contact—as well as passes through the near view, bouncing, and settling; do not collapse all debris into one motionless marker.

Among them, the larger object is **one bent, wide black bumper / body panel**, whose specific internal origin cannot be determined. Use an independent wide, curved thin-plate proxy to represent its spinning in the air, landing, and final state lying flat near the ground behind the black car, slightly dragged; do not use this to fabricate a definite part attribution or hidden connecting structure.

Dust is represented by a few overlapping matte coarse clumps or coarse planes. Preserve the emission location near the pickup's underside, the spread over the accident road surface, the thickening at ground contact, the spreading from left to right, the occlusion of car bodies and road, and the subsequent dissipation. Express density through changes in clump extent and coverage; translucency, volumetric scattering, or fine smoke simulation are not required.

### Other Ongoing Traffic

All normal traffic is represented with body blocks, cab blocks, cargo boxes where necessary, and wheel cylinders, keeping rough length, width, height, lane, heading, front-back layering, and driving relationships; do not add vehicle-model details.

- On the other side of the median barrier there is continuous opposing multi-lane traffic passing from far to near, including light, gray, and dark sedans, SUVs, small trucks, and white vans. The source does not give an exact total vehicle count; do not fabricate a definite count, but the state of multiple vehicles passing continuously must be kept.
- In the far right distance there are vehicles such as a light gray compact car.
- Partly entering the frame at the far right at the start is a white high-box truck, of which only the outer side is seen; it then moves out toward the frame edge.
- Entering on the right in the middle-to-late section and driving into the distance is another white boxy SUV, represented with a shorter, tall body and a cab block.
- Then, passing in a lane further right, is another white box van, keeping a longer box body and chassis volume.
- Entering near the right edge in the final section is a closer light silver-gray large semi-trailer truck, keeping a tall, long cab, the outer side of a large box body, and wheel cylinders, with the cab and box naturally cut off at the frame edge. Do not create mirror poles, fuel tanks, or fine frames.

The above vehicles keep independent identities; the opening high-box truck, the later box van, and the final semi-trailer truck must not be merged into the same vehicle. Other normal traffic goes around the accident area or continues driving; do not add new collisions, and do not make all vehicles stop together.

## Sole continuous timeline

### [00:00.000–00:00.533] The small car and pickup run side by side; a single wheel begins to detach

The black car is in the center-left of the frame, in the first ordinary lane to the right of the yellow line; the light-colored pickup is slightly ahead in the lane to its right. The camera follows both vehicles from behind. The white high-box truck partly enters the frame at the far right, and opposing traffic passes on the other side of the median barrier.

At about half a second, one wheel cylinder on the pickup's side facing the black car begins to separate from the body and drops, upright, between the two vehicles; that side of the pickup sinks slightly. The wheel cylinder before and after separation must be the same object.

### [00:00.533–00:01.167] The detached wheel rolls laterally toward the front of the black car

The detached wheel moves laterally toward the left of the frame, into the black car's path, still rolling rapidly upright along the road. The pickup veers right and tilts, with a faint dust-cloud proxy appearing near its underside.

Near the front of the black car, the wheel is briefly occluded by the car body block, and then the front of the black car lurches up. Preserve the continuous relationship of the tire approaching, the occlusion, and the black car lifting; do not let the wheel pass through the solid car body, and do not substitute a lateral shift of the whole pickup for that side sinking.

### [00:01.167–00:02.167] The black car abruptly pitches nose-up and becomes airborne, rotating

After contact, the black car's nose rises, and the front and rear wheels leave the ground in succession. The body takes on a steep tilt, rising forward and upward while yawing and rolling. It first shows the camera its roof and upper rear, then its side and underside; the airborne state of all four wheels must be clear.

A few coarse fragments fly out from near the car, and dust clouds spread on the road. At the highest point the body is roughly more than its own height off the ground, its long axis nearly vertical, with underside and roof alternately facing the camera as it rotates.

The pickup continues driving toward the front right. The detached wheel still rolls and bounces toward the near side near the yellow line and does not rise to the same height as the black car.

### [00:02.167–00:02.767] The black car falls toward the road roof-down

After passing the highest point the black car keeps flipping, with the four wheels and underside increasingly facing up and the roof turning toward the road; the body stays tilted as it descends.

The detached wheel quickly grows larger in the lower left of the frame, its thick wheel side and hub approaching the camera, then exits frame at the lower left. Coarse fragments, short strips, and a few lighter fragments scatter across the road, and the dust coverage gradually thickens. The wheel exiting frame does not mean its identity ends.

### [00:02.767–00:04.433] After first ground contact it keeps tumbling, gradually returning to wheels-down

The black car's roof or upper side first contacts the road to the right of the yellow line; keep the uncertainty as to whether it is the roof or the upper side that touches first. At ground contact a large dust cloud and many coarse fragments appear, and the roof block and rear begin to show obvious macro damage.

After ground contact the body rolls onto its side, rebounds briefly, and slides and tumbles forward near the yellow line. The four wheels turn from facing up to facing sideways, then gradually facing down. The wide curved black panel spins in the air fairly close by, then falls toward the road; other thin-strip proxies bounce and scatter.

At around four seconds, the black car again reaches a tires-down posture but is still skewed and sliding; it must not switch instantly to a stationary damaged car. The camera slows down and keeps moving forward. Road dust spreads from left to right, and some dark debris briefly passes through the near foreground.

### [00:04.433–00:06.767] The damaged black car swings sideways; two skid marks form

In the wheels-down posture, the black car keeps sliding and swinging around, its side gradually turning broadside to the camera, straddling the first ordinary lane to the right of the yellow line. The skewed body has brief bobs, and finally comes to a stop.

The dust coverage slowly weakens, two dark skid marks curving toward the black car form on the road, and debris settles bit by bit. The pickup continues moving away toward the front right, and the small car on the right and the opposing traffic are still moving.

After the detached wheel passes off-screen at the lower left, at about six point eight seconds it bounces back in from the near left side; it is still the same wheel column, no additional wheel is generated, and no specific collision that happened off-screen is fabricated.

### [00:06.767–00:09.767] The detached wheel rolls and bounces forward along the yellow line, and the black car turns so its rear faces the camera

The wheel jumps up vertically at the near left and lands, then makes a small hop, and rolls toward the distance near the yellow line, its size in frame gradually shrinking.

The black car continues to slowly swing and rotate by small amounts, gradually turning from a sideways-on profile to its severely deformed rear facing the camera, finally stopping in the original regular lane, close to the yellow line. The wide black panel piece remains near the ground behind the car.

After the dust cloud dissipates, the caved-in rear, the breach at the upper rear side, the lowered and tilted roof block, and the low-dragging rear bumper must be clearly readable from the coarse geometry; the damage is not expressed through fine textures.

A white boxy SUV enters from the right and passes into the distance. The exit sign and speed limit sign on the right become noticeably larger as the camera advances; maintain the relationship between their panels and posts, and do not restore the text on the signs. There is no cut in this segment.

### [00:09.767–00:10.700] The detached wheel approaches the damaged car body and bounces high

The vertically rolling wheel reaches a position near the ground behind the black car, for a moment overlapping in the screen projection with the car body and the low-hanging debris, while the solid objects still keep surface clearance; it is briefly occluded. Immediately afterward, the wheel bounces noticeably up from beside the car, rising above the car roof, appearing in narrow side profile toward the right and spinning rapidly.

The continuous relationship of approach, occlusion, and bounce must be preserved, but do not fabricate which specific small surface it hits while occluded. The black car stays in its stopped, damaged state, the wide black panel piece remains behind it, and no second whole-car rollover occurs.

### [00:10.700–00:12.633] The detached wheel crosses to the right side and bounces down multiple times beside the car

The wheel falls from its high point toward the right side, rebounding after touching the ground; the hub face and the thick outer ring are alternately revealed as it sways sideways. The bounce path gradually approaches the camera, always staying to the right of the black car.

A white box van passes in a lane further to the right, its rear gradually receding, while the other traffic keeps moving. The camera still slowly approaches the black car, the dark skid marks extend toward the bottom of the frame, and the area of the yellow line and the dedicated-lane road markings on the left becomes clearer as it advances; ordinary road-surface text is still not made. The damaged rear of the car slowly grows larger in frame.

### [00:12.633–00:14.333] The detached wheel bounces low near the right of the black car, and a semi-trailer truck passes at the near right

The wheel lands on the road surface to the right of the black car, still rolling upright and tilting left and right, repeatedly making progressively lower bounces. In the final segment it keeps a lateral gap of about one car-body width from the black car, with the hub facing the camera or at an oblique angle. Preserve the road contact and low-amplitude motion; do not force it to be fixed in midair in the last frame.

The black car stops to the right of the yellow line, with the lowered tilted roof block, the rear-side breach, and the twisted rear remaining visible, and the wide panel piece lying flat behind and below it.

A light silver-gray large semi-trailer truck enters from the near right edge and passes forward, its cab and box partly cut off by the frame. The camera still creeps forward; at the end the wheel is still in low-amplitude motion, and the traffic has not all stopped. Maintain this final-segment state through frame **344**; do not restore the car body and do not freeze all motion.

## Tool Conditions, Checks, and Fixes

If the execution environment provides Blender MCP, the service name is `blender`; `get_scene_info` can be used to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; the full names, prefixes, and parameters are as defined by the runtime tool definitions. Whether it is configured must be confirmed against the actual environment; Blender CLI and FFmpeg may also be used.

Use an independent case workspace and scene. Choose Cycles CPU or GPU according to the actual devices, verify support against the actual environment, and confirm device participation using the run logs; do not infer hardware facts from the saved device mode, and do not presume hardware quantities or capabilities that have not been given.

Independently choose the fastest effective checking method for each check's purpose; numeric and animation evaluation, the viewport, Workbench, EEVEE, or Cycles representative frames may be used, and not all previews are required to use Cycles:

- Use numeric or API evaluation to verify dimensions, frame rate, frame range, animation timings, the persistent identity of the wheel, vehicle poses, ground clearance, contact establishment and release, damage changes, and final positions.
- The viewport, Workbench, quick EEVEE, or Cycles representative frames can assist in checking coarse volumes, road layout, lane relationships, wheel-position sinking, airborne phases, rollover, landing, occlusion, debris paths, and the driving camera, but cannot replace the formal final-film check.
- Select among the above effective methods according to purpose, covering before and after the wheel detaches, the black car's airborne high point, the first ground contact of the roof or upper side, the flip back onto its wheels, the damaged car swinging and stopping, the detached wheel's two exits and entries in the close view, the occlusion behind the car and the high bounce, the final low bounces, and frame 344; not every state needs a Cycles preview.
- Check continuity on both sides of each action boundary; there is no cut in this case. Confirm there is no wheel passing through a solid car body, no teleporting of main objects, no erroneous substitution, and no unsupported second impact or rollover.
- Key contacts and occlusions must be rechecked at a resolution sufficient for recognition, but checking close views must not be used as a reason to add back detailed vehicle models, textures, or parts.
- Material preview or EEVEE can check auxiliary colors, surface coverage, and basic lighting trends; finally, use the necessary Cycles sample frames to confirm the simple matte look, auxiliary colors, basic lighting, dust-cloud coverage, and readability of forms and actions with the actual Cycles materials, and then do the formal render with Cycles. Quick previews do not prove the Cycles appearance and do not reinstate photographic appearance requirements.

After consolidated fixes, recheck only the affected parts; do not re-render the whole film each time, do not set a fixed upper limit on the number of check rounds, and do not repeat checks that add no new information.

Put temporary frames, previews, and records in `/workspace/work/`. Keep previews separate from formal frames and do not mix them into the final film; do not overwrite already checked versions, and keep the history. Each time, record the check purpose, the actual moments viewed, version, engine, resolution, quality settings, findings, and fixes; do not fill in unverified pass conclusions.

Before final saving and rendering, restore the Cycles engine (`CYCLES`) for all three-dimensional scenes in the finished film, the original size of 1280×720, 100% scale, 24 fps, `fps_base` 1.0, frames one through 344, and the correct animation.

Save the following production records:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

Record the actual Blender version, actual devices, commands, directory mappings, sources of self-made assets, and environment limitations. Checks are based only on this query and the results generated for this case; record failures and unconfirmed items truthfully.

## Final Deliverables

The workspace uses the logical path `/workspace/`. Save the final four-piece set as:

1. **`/workspace/exports/generated.py`**  
   Complete Blender Python source code that can be executed independently to rebuild the delivered scene, including the L2 proxy geometry, animation, camera, simple materials, basic lighting, and formal settings actually used.

2. **`/workspace/exports/scene.blend`**  
   A reopenable, editable project that retains the finished film's animation, cameras, materials, lighting, self-made assets, and necessary caches, and does not depend on temporary files that no longer exist. All final three-dimensional scenes use Cycles.

3. **`/workspace/exports/clay.mp4`**  
   The complete L2 proxy clay-model animation actually rendered with Cycles from the delivered project, using **H.264** encoding and the **yuv420p** pixel format, with **no audio track**. Delivering only stills, previews, or text descriptions is not acceptable.

4. **`/workspace/exports/scene_manifest.json`**  
   Valid JSON containing the following five fields, synchronized with the final project and video:
   - `SCENE_TITLE`: the title of this case's L2 proxy scene.
   - `SCENE_SUMMARY`: a summary of the proxy scene as actually implemented.
   - `SHOT_PLAN`: the single continuous shot, each time interval, and the actual camera relationships.
   - `ENTITY_MANIFEST`: the mapping of persistent entities to the actual project object names, including the black car, the pickup truck, the single detached wheel, the wide panel piece, other independent vehicles, and necessary road-environment proxies; describe only the coarse proxies and the parts required by the events.
   - `KEY_EVENTS`: key moments, action phases, contact, support, occlusion, damage, and final state.

Before delivery, reopen the project and verify the Blender version, the Cycles engine (`CYCLES`) for all final three-dimensional scenes, the cameras, and the animation, and use actual render logs to confirm that all three-dimensional frames of the finished film were rendered by Cycles with no preview frames mixed in. Fully decode the video and check for no audio track, H.264/yuv420p, 1280×720, a constant 24 fps, 344 frames, relative PTS, a duration of 14.333333 seconds, and a start time of 14.291667 seconds for the last frame. Verify that the source code can be rebuilt, that the five manifest fields correspond to the actual objects and events, and that self-made assets and caches exist. Keep the check records in the designated working directory, and do not add any extra review attachments.
