# S0｜L0 Unified Production Specification for Task-Space Clay Models v0.4.3

## Sole Input

This MD is the production agent's sole scene-content input and contains this S0 and one case Q0. The agent may inspect the project, source code, and previews it produces in this run. It must not read other skills, the original video, reference images, Q3, old code, other cases, or external implicit director plans to supplement the scene. The code should be self-contained and must not depend on externally injected scene data.

Draw up the director plan from this MD. Previews and the final film use the same scene, camera, and timeline; after corrections, update the outputs and the production record in sync. If problems remain when the execution budget is reached, keep a buildable version and the frames already produced, and clearly list the items that did not pass.

## Geometry Allocation for L0

L0 is a spatial/cinematographic reference with three-dimensional volume and real parallax. Retain geometry for the number of load-bearing entities, overall blocking, front-back relationships, spatial connectivity, passable openings, occlusion, cinematographic anchors, support, rigid-body states, and final states. Final skin texture, clothing, natural limbs, and realistic environmental detail are reconstructed by V2V.

Every part actually retained registers its function in `GEOMETRY_DECISIONS`: identity / route / camera_anchor / occlusion / support / state_event. Not all decorations may be forcibly classified as anchors. Parts that have none of the above functions and only provide material detail or decorative segmentation are not built. There is no global cap on mesh count; the number of necessary entities takes priority over the object budget.

- Buildings use the ground, the main enclosing volumes, thick walls, major elevation differences, and actual doorways/passages. Retain the overall roof and key silhouettes that the camera will orbit around and see; openings connect to genuine spaces beyond. Window panes, brick joints, decorative cornice lines, thin railings, and roof tiles are usually removed; if the source explicitly states that a certain grille forms occlusion or perforation, retain only the relevant sparse structure and aperture.
- Non-interactive vehicles are usually a single closed body volume; static wheels, mirrors, windshields, and lights are not split into separate parts. Keep the number, size, position, and occlusion of the original independent vehicles. When wheel-ground/wheel-lifting events are involved, list only the necessary rigid wheels/pivots as functional parts, without thereby restoring the vehicle's detailed modeling.
- Furniture uses support surfaces, bases, or necessary occluding surfaces; slats, seams, and decoration are removed. When a table/chair back affects the camera and occlusion of people, it remains an independent spatial part.
- Plants use a small number of coherent, non-regularly repeating closed canopy bodies that provide only the necessary close-up sweeps, occlusion, and background volume; do not build leaf or branch arrays. Unrelated tree groups may be merged; specific independent trees or passage gaps cannot be merged. Do not use an obviously repetitive array of ball trees as a realistic tree-shape reference.
- Props are retained according to verifiable events. Doors/lids/drawers may be minimal rigid bodies with an explicit rotation axis or slide rail. No hands does not mean no doors, no lids, or no opening/closing events. A specific number of key cups or props cannot be kept in the text yet all deleted from the frame.
- No text, IDs, arrows, trajectories, coordinates, grid lines, or debug UI appear in frame. The project may contain planning data that does not participate in rendering, but hidden human bodies cannot be used in place of compliant proxies.


## Functional Whitelist and Minimum Blocks (v0.4.0, takes priority over general illustrative suggestions)

First list the functional entities that must exist, then allocate blocks. Do not treat an old project's object list as a list of things that must be retained. Nothing is built by default; only entities genuinely required by the number of people, main spatial connectivity, camera trajectory/reveals, key occlusion, or key events enter the visible-geometry whitelist.

- Each independent person gets one main body. Every other functional entity defaults to one coarse box/low-sided prism/low-sided convex body; local bumps and recesses, small panels, or trim on the original shape are not retained.
- Clothes, towels, curtains, bed sheets, bedding, fabric folds, hair, shoulder straps, and soft deformation are not modeled, nor is a simulated cloth sheet built as a substitute. When they participate in a key event, retain in Q0 the object's identity, ownership, start and end points of movement, action window, and result for V2V to restore; space that genuinely determines camera passage or a key reveal is expressed only with minimal rigid boundaries, explicitly stated to be a passage constraint, not cloth geometry.
- Decorative furnishings default to zero blocks: books, ornaments, decorative tableware sets, decorative lamps, small-appliance buttons/grilles, window panes, cornice lines, stair railings, and wall panel divisions are not built. Being mentioned in the source does not mean it must be geometrized. A specific key prop currently being operated is still one block; objects with an explicit count that determine an event are not deleted.
- A table is one support block; a chair is one seat block, with one more block added only if the original shot genuinely requires independent backrest occlusion; a bed is one block, bedding zero blocks; a static cabinet/appliance is one block, and furniture unrelated to events may simply be omitted. An irrelevant cabinet of books must not be simplified into a cabinet plus ten small blocks of books.
- The background keeps only the ground/major elevation differences, large enclosing walls, actual passages and openings, and important occluders. Not every small wall segment keeps its own block; continuous unperforated surfaces are merged. Do not merge across doorways, camera passage holes, or people's passages. Non-key vegetation and background buildings keep only an overall occlusion band, not reconstructed tree by tree, window by window, or house by house with decoration.
- Doors/lids/drawers retain independent moving blocks and real openings only in key state events. Any part beyond one main body must state a specific time window, its event/cinematographic consequence, and why deleting it would fail; generic labels such as identity, support, or camera_anchor cannot grant approval.
- `geometry_manifest` records, per functional entity, the retained blocks, the deleted details, and the completion semantics for V2V; every visible mesh not on the whitelist must be deleted. After production, review the actual frames: a drop in mesh count does not equal reaching minimum blocks, and joining several small parts does not count as merging.

Existing project experiments may reuse camera/character trajectories as a frozen numerical skeleton, but their visible geometry is still decided anew according to the whitelist above. Record baseline dependencies and do not claim that query-only capability has been verified. New production tasks receive only a self-contained query.md.

## Character Proxies and Identity

Each complete person requiring a visible placeholder uses only one closed, wide blunt body of unequal width and depth with different front and back bevels, with local -Y as the front. There is no head, face, neck, shoulder-waist-hip shaping, hands, limbs, legs, feet, clothing, skeleton, IK, or hidden appendages. Detailed human bodies cannot be merged to pass off as a single body.

Fix the mesh and dimensions at creation and apply scale. Throughout the film scale=(1,1,1), rotation.x/y=0; only location and yaw about the world vertical axis may change. No stretching, folding, toppling, shape changes, or added looping gait/breathing jitter. Each identity has a fixed `entity_id`, `entity_role='person'`, and `representation_level='L0'`. Identity colors use only a few low-saturation stable colors and are not a mandatory input for costume colors in the finished film.

People are not deleted because they leave frame or are occluded, and background seated guests must not be added to the protagonist group. Every identity explicitly stated in the source, or group with an explicit headcount, keeps corresponding proxies; ambiguous distant headcounts are fixed according to the implementation choice in Q0. Explicit split-screen/duplication effects must have their shot branches, appearance windows, and reasons for disappearance given by Q0; effect duplicates cannot be passed off as the same natural entity.

Before creation, check the space that identity needs to occupy across the whole film. Fixed seated guests may use a fixed short body supported on the seat surface; riding or being in a vehicle indicates only the identity's position, not anatomy. The same identity that must go stand → sit → lie still does not change shape, does not have its prism buried in the ground, and neither furniture nor camera positions are moved to accommodate the proxy. If the same fixed proxy cannot simultaneously preserve the key frame occupancy/occlusion, record `REPRESENTATION_LIMITS`, judge that the event is unsuitable for relying solely on L0 geometric constraints, and hand it to a downstream motion-reference approach or a higher representation level; geometric pass must not be claimed.

Accessories such as backpacks are built as one coarse body only when they change the identity's frame occupancy, key occlusion, or clearance, or have an independent carrying event; do not build shoulder straps or assemble limbs from props. Record support states and true human contact separately. For shots where the source has only a partial hand, do not force a whole person prism into frame.

## Cinematography and Timing Contract

Execute literally the shot order, single timeline, cut points, split-screen, aspect ratio, fps, duration, start and end compositions, eyelines, crane rises/descents, roll, trajectories, speed phases, and near-far parallax in Q0. Phase changes do not add new cuts. Existing compound flights are not changed into a generic push-in; originally locked-off shots do not get handheld added; intentional slight handheld must also not be removed by "stabilize the camera".

The director plan lists for each segment the visible landmarks at start and end, the subject's screen position and frame occupancy, foreground/midground/background, occlusion entries and exits, arrival times, true direction of movement, and camera state. Where the source gives numbers, keep them; numbers not given are explicitly marked as implementation choices. Check world left/right and screen left/right separately; do not judge on-screen facing from yaw or world coordinates alone.

Record conflicts in original frame count/duration first; do not silently retime. Trajectories are continuous within a shot, hard-cut boundaries are not interpolated, and original events shorter than one second are not deleted.

Keep the established camera viewpoints. Check proxy facing only under the original cinematography; do not add arrows or noses or change camera positions to make facing discernible. If it is unobservable, record that truthfully.

## Event Causality and State

For each key event, list: participants and objects → precondition state → reachable position/support or contact conditions → trigger and order → necessary transition → post-state → hold window. If the source requires a process, do not provide only an already-completed state; if the source requires only an end state, do not arbitrarily add opening/closing, waving, or new plot.

Opening/closing, arrivals, departures, placements, object rotations, and occupancy changes that can be expressed with rigid bodies are actually executed. A door must not close for no reason because a person passes through; if the source requires it to stay open, keep its original opening throughout the segment. Without hands, real grasping of a door operated by a person remains semantic, but the timing of the operator's approach and the causality of the door's motion must be consistent. Moving objects must not teleport, pass through walls, or change state in the wrong period; the camera truly goes around solid objects, and fake doorways must not be rendered.

Only the parts of human/soft-body performance that this representation cannot carry are recorded as `SEMANTIC_ONLY`, while Q0 retains the action goal, participants, objects, phases, key ordering, and consequences. Unobservable does not equal success. Important hand-object contact, passing between legs, precise footsteps, or full-body poses required by the source cannot be guaranteed by a limbless prism alone.

## Rendering

Use only neutral matte surfaces, broad soft light, and readable grounding/occlusion layering; do not bake in cinematic grading, film grain, realistic textures, strong outlines, strong depth of field, or cheap game-style highlights. Avoid overexposure that makes blocks disappear and black ceilings that block out the space; where necessary, keep translucent roofs with readable perspective. Final cinematic lighting belongs to the V2V/ art reference; rendering here serves only spatial legibility.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.

## Acceptance and Duration Handoff

The production record includes entity/part functions, true specifications, rigid-body channels, key events, SEMANTIC_ONLY, REPRESENTATION_LIMITS, and UNRESOLVED. For each cinematographic and spatial requirement, record pass / fail / unobservable with actual frame evidence.

Reopen the saved project to verify meshes, character channels/dimensions, identity count, the actual output branches of each scene, passage clearance, support, and key states. Check the first and last frames, both sides of cut points, occlusion changes, close-up sweeps, before/during/after states of key actions, and decoding of the complete film. Correct camera numbers do not replace actual projection checks; verifying only the files does not count as spatially acceptable.

When cinematography, key counts, routes, states, or causality fail, it cannot be marked as a qualified V2V reference. When a key requirement is unobservable due to missing representation, it must be disclosed and a decision made on whether to escalate; it cannot be removed from the denominator and then claimed as better. Realism scores also cannot offset these mismatches.

Output a clay render of the complete original duration; do not trim the story or add cuts to fit downstream API limits. Where a downstream limit truly exists, hand over a continuous time mapping and state-handoff recommendations: prefer existing cut points; for continuous shots, only attempt actual interfaces that support extension/continuation, or treat segmented approximation as an experiment that must be explicitly labeled; do not falsely claim the original continuous shot has been satisfied.

# Q0｜case_0014｜Single-person basketball close-body palm circling, short tosses, and rolling along the arm and shoulder

## Case Specifications

- CASE_ID: case_0014.
- Blender 4.5.3 LTS; final render engine: CYCLES.
- Frame width 1280, height 720, output scale 100%; constant 24/1 fps, fps_base=1.
- Content duration T=15 seconds; N=max(1,round(T×24))=360, official frame range 1–360, final video duration N/24=15 seconds.
- Frame 1 corresponds to 0 seconds; the start time of the last frame is 359/24 seconds, i.e. 14.958333… seconds; the quantization difference of the final video duration relative to T is 0 seconds. T and the start of the last frame are separated by 1/24 seconds; 15 seconds serves only as the end motion anchor, and the whole timeline is not compressed to 359/24 seconds.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

The whitelist is: H01, the sole performer, as 1 fixed asymmetric coarse body without head or limbs; P01, the sole basketball, as 1 low-edge-count near-sphere; and 1 continuous ground piece. H01 implementation size 0.52×0.36×1.90m, ball diameter 0.24m; source 1.9m/0.24m are both only production starting points; the ball is about half a shoulder width, with a stable diameter. The main red/white/dark navy blue surface regions of the basketball may be material zones on the same single body, used to observe the solid's rotation; seams, grooves, panel edging, and textured lettering get zero geometry, and no extra balls are added.

The ground keeps the main extent relationship of a black near side and a blue rear area; the white boundary lines are not split into separate parts; no stands, basketball hoop, or other people. Fluffy hair, beard, sleeves/trousers, shoes, shoelaces, and patterns all get zero geometry. P01 must not be deleted as a clothing accessory; the body lacking hands does not mean there is no basketball.

## Macro Path and Rigid-Body Execution Scope

H01 stays near the original support area throughout; small overall displacement and genuine yaw are kept, and large lateral movement must not replace the camera pulling back/moving sideways at 0–3.5 seconds. P01 is a separate rigid body with real motion, choreographed by the ball center and discernible orientation in each window; its shape/ball diameter stay unchanged, and it rotates continuously, but no constant axis or integer number of spin revolutions is invented. In the first 4.267 seconds the ball center loops left/right and up/down within about one ball diameter in front of the chest; at 4.267–6.467 seconds it rises to in front of the face, then returns to the chest; at 6.9–7.767 seconds it goes from the left wrist toward the crook of the elbow and back to the palm; at 8.067–8.467 seconds it is tossed by the left, caught by the right, and handed back to the left; at 8.467–9.267 seconds it circles from behind the left waist to in front of the right shoulder and is caught by the right; at 9.267–9.667 seconds it is tossed by the right, caught by the left, and taken again by the right; at 9.667–10.367 seconds one ball path under the right leg and a toss to the left; at 10.367–11.2 seconds a short toss from behind the left waist to the left upper arm; at 11.2–12.733 seconds first along the left arm to the palm, raised toward the camera, then back along the left arm to the back of the neck; at 12.733–13.3 seconds via the right shoulder to the right palm; at 13.9–14.433 seconds a short toss by the right hand caught by the same hand, and at the end of the clip it is still in a high position transitioning toward the side of the head.

Independent parabolas and controlled rolling movements are choreographed separately, with control states recorded in KEY_EVENTS; P01 must not be permanently bound to the center of H01. Without arm/leg/head-and-neck surfaces, only the ball's macro route and flight can be verified; contact along the arm or under-leg topology cannot be proven. For windows where the original path intersects the solid body block, disclose the limitation; do not route around the body or pass through it and then claim it passes.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Space, camera, and visible boundaries

Left and right limbs always refer to H01's own; "screen left, screen right" refers specifically to image direction. When H01 faces the camera, his right side projects to screen left. The whole clip remains one continuous shot, with no visible cuts or segment replays; perform continuously according to the seconds below, without a freeze frame at the end. The camera is at the eye height of a standing person, around chest to eye level, using a medium wide-angle field of view with normal perspective (near objects larger, far objects smaller), looking slightly upward at the raised ball.

It begins as a fairly close medium-long shot, with the top of the hair, chest/abdomen, and thighs most prominent; at about 0–3.5 seconds the camera slowly pulls back and changes its lateral viewing position, H01 gradually settles in the right half of the frame, and more of the trouser legs come into the frame. After 3.5 seconds it is mainly slight handheld sway and following; H01 stays roughly in the right half, and both the close-to-body ball and the raised ball must be within the visible area. At 11.6–12.2 seconds the hand and ball reach toward the front-upper direction of the camera, and the ball's projection grows slightly larger; this is a perspective change and does not change the ball diameter. After 12.2 seconds the framing tilts up slightly to accommodate the raised arm; at the end the subject is still H01's side-back and the ball to the right front. Large lateral root movement must not be used to compensate for position changes caused by the camera.

The supporting soles are cropped by the bottom edge throughout the clip; a partially raised red shoe being visible does not mean its subsequent touchdown is also visible. The knee lifts, leg extensions, and under-leg ball path below are executed according to visible facts; for off-screen heels, toes, and exact footprints, an explicit minimal production choice is adopted: in normal standing, the feet are about shoulder-width apart with knees slightly bent, on the same plane; when shifting weight, keep the old pivot, unload weight before lifting a foot, and set it back down near the original spot, with the forefoot contacting first, then the whole foot pressing down steadily, cushioned by the knee and hip. When turning is needed, forefoot pivoting and very small follow-up steps are allowed; the feet must not be locked in place while the knees are forcibly twisted. This choice does not claim that every sole contact was observed, nor does it add walking, jumping, or large steps around the court.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01's appearance as the sole adult male, warm deep brown skin tone, tall and slender build; black fluffy curly hair, short beard, loose blue sportswear top and trousers with red-and-white side stripes, red shoes with white soles are a stable final-video brief, with zero geometry. The head, mouth shapes, eyebrow/eye changes, and the body sides of one left knee lift, two left lower-leg tucks, and one right leg lift are all preserved according to the semantic timeline. When facing front, his own right side is on screen left; turning around must not swap them.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

The first discernible loop of alternating palms around the ball in front of the chest is about 0.35–0.4 seconds; after that the pace is fast but not mechanically constant; the two palms swap above and below from the outside of the ball, without clapping together and without rolling the ball along the whole arm. One slow left knee lift is at 2.167–2.933 seconds, two left lower-leg tucks at 4.8–6.467 seconds; at about 9.667–10.367 seconds the only right leg lift passes over the ball, without kicking the ball. After 7.2 seconds, distinguish in sequence rolling along the left forearm, short free flight, palm support, and shoulder/neck support; at 12.233–12.733 seconds the chest and hips turn about half a turn toward his own right, back to the camera; at 13.3–13.9 seconds he turns back about a quarter turn to the left, returning to side-on, without continuing a full turn in the same direction. The soles are cropped throughout; the source footfall order is an explicit minimal choice, not regarded as a measured fact.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:00.433] Palms circling in front of the chest already in progress

GEOMETRY: P01's ball center keeps looping continuously within a small range in front of the right chest, with the ball surface rotating; it must not be tossed far; H01's center stays near its original position.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's chest faces slightly toward screen left, and his head also looks there, mouth open, pelvis cushioning slightly downward above both legs. The left forearm crosses in front of the chest from his own left shoulder side to the right side, with the left hand initially in front of and above P01; the right elbow is bent, the right palm near the underside of the ball. From 0 to about 0.10 seconds the left hand circles down along the front of the ball to the bottom, while the right hand rises from behind and above the ball; at about 0.13–0.23 seconds the right palm moves down along the outside and the left hand moves up, swapping; at about 0.27–0.40 seconds the left hand again crosses over the front-top of the ball, and the right hand returns to supporting from below. The ball stays in front of his own right chest and is not tossed far. Both elbows are open outward but not fully straightened, and the non-supporting hand must also circle with an open palm. The soles are not visible; fill in with a base support of both feet steady and both knees slightly bent. The sleeves and the ball alternate in front/behind each other.

### [00:00.433–00:01.300] Looking to the right side and moving the ball back to the center of the chest

GEOMETRY: P01 moves continuously from the right chest side back to the center of the chest, keeping ball diameter and rhythm; H01 has only the source's tiny genuine yaw/displacement.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The alternating palm circling continues; P01 gradually moves from his own right chest side to the center in front of the chest, its height mainly at the lower chest; each time the palms circle, they pass over the ball's outer edge rather than through the ball. The left and right elbows alternately rise and fall; the chest first turns slightly toward his own right side, then returns to front; the pelvis shifts slightly sideways and cushions with bent knees, without the whole body walking away from its original position. The head first looks toward screen left, then raises the chin and turns back to the front; the mouth keeps opening and closing. Both thighs point roughly downward, with no clear new leg lift seen; the off-screen feet share the weight in place. The mass of hair swings back with the head, and the folds in front of the abdomen gradually turn to face front.

### [00:01.300–00:02.167] The ball reaches the left chest side and preparation to lift the left knee

GEOMETRY: P01 center of chest → in front of his own left chest, screen right, with continuous turning; the character's left leg unloading weight is semantic.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The fast looping of both palms does not stop; the ball moves from the center of the chest toward the front of his own left chest, i.e. screen right. As the right palm circles over the top, the right elbow opens outward, and the left palm supports under the ball; during the swap the left hand passes over the front-top, and the right palm fills in underneath, the amplitude still about one ball diameter. The chest and head turn toward his own left side; at 1.4–1.8 seconds the chin lifts slightly, the eyes and mouth are both opened fairly noticeably, and the gaze is toward screen upper right; by 2.0 seconds the chest leans back slightly. The pelvis gradually shifts over the right leg, the left hip begins unloading weight, and the start of the left knee lift carries into the next segment. As the choice of the right foot being the off-screen stable pivot, the left foot no longer bears the main weight.

### [00:02.167–00:02.933] One left knee lift and leaning back for balance

GEOMETRY: the ball still loops continuously in front of the left chest, and does not stop because of the left knee lift; H01 does not do a full-body backward fall to stand in for balancing.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left thigh lifts toward his own front, angled to the left-outer side, projecting to screen lower right; at about 2.3–2.7 seconds the knee is clearly higher than the other knee, the thigh angled forward and upward, but it does not come near the ball and does not kick the ball. The left knee is bent, the lower leg and foot mostly beyond the bottom edge, and no pose is specified for the unseen toes; the right leg stays under the pelvis for support, knee slightly soft. The pelvis shifts toward the right pivot, the chest leans back slightly for balance, and the head still looks toward screen right. Both palms continue circling P01 in front of the left chest; the hand motion must not stop because of the leg lift. After 2.8 seconds the left thigh comes back down, the chest gradually straightens up, and the left foot is filled in only with a minimal path returning near the original footprint. The left side of the shirt hem is pushed up by the leg lift and then falls back.

### [00:02.933–00:04.267] The final continuous segment of returning to front and low palm circling

GEOMETRY: the ball returns to the center of the chest and keeps rotating; the camera pull-back/lateral move winds down; H01 is in the right half of the frame but with no large lateral movement.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left leg returns under the hip, the gap between the thighs increases slightly, the off-screen left foot takes weight again while the right foot remains in its original position; the specific order of sole contacts follows the declared minimal fill-in. The torso gradually returns from an oblique side angle facing screen right to facing front; at 3.5–3.7 seconds the chest squarely faces the camera, and after 3.8 seconds the head looks toward screen left again; the knees and pelvis have small springy rises and falls. The ball synchronously returns from the left chest side to the center of the chest; the open left and right palms still alternate between the over-the-top circling and under-support positions, with both elbows open at the sides of the chest. At 3.7–4.2 seconds the mouth shape is rounder and open; the hair first follows the head's turn, then sways lightly. The camera's pull-back and lateral change gradually wind down, and H01 is in the right half of the frame.

### [00:04.267–00:04.800] Gathering and supporting, then raising the loop to in front of the face

GEOMETRY: P01 goes from the lower chest to in front of the chin/mouth and nose; linked continuously as short gathering control → high loop, with no long wait.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At about 4.3 seconds the two palms fairly clearly gather P01, the left hand grasping and supporting it from the lower side, the right hand circling upward from the outside of the ball; the ball rises from the lower chest to in front of the chin. At 4.4–4.5 seconds the forearms temporarily do not keep the earlier same-height crossing; the left elbow is bent at the side of the ribs with the left palm facing up, and the right elbow is raised outward with the right palm above the ball. At 4.6–4.8 seconds higher left-right circling is re-engaged, the ball reaches the front side of the mouth and nose, and both elbows rise accordingly. Both legs stay under the hips for now, the pelvis shifting slightly toward his own right, preparing to lift the left leg; the head leans back slightly to clear the ball's path near the face, and the mouth still opens and closes.

### [00:04.800–00:05.500] Arm circling in front of the face and the first left lower-leg tuck

GEOMETRY: The ball moves continuously from chin height to in front of the eyes, with a gap from the character blocks checked; a single left-leg flexion-tuck cannot be expressed through proxy deformation.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 stays at chin-to-eye height; the left hand guides the upper side surface while the right forearm circles from below to above, after which they swap; in some passing poses a forearm crosses in front of the face, a visible gap is maintained between ball and face, and no header is performed. The left leg unloads and then lifts; at 4.9–5.1 seconds the left knee moves forward and slightly outward, the left lower leg flexes and tucks backward and inward, and the red left shoe comes near the back-inner side of the right lower leg; the right leg becomes the support. The chest leans toward the character's own right, the right shoulder is slightly lower, and the head moves aside behind the ball. At 5.2–5.5 seconds the left knee angle opens and the left leg extends diagonally downward, still preserving continuity with the next flexion-tuck that follows; the feet leave the frame, so a midway ground contact cannot be confirmed, and production uses the minimal completion in which the right foot bears weight continuously and the left foot does not extend too far. Folds on the right side of the top compress, the lower left hem lifts slightly, and the hair mass sways with the lean.

### [00:05.500–00:06.467] High arm-circling ends after the second flexion-tuck

GEOMETRY: The ball gradually lowers from in front of the face to in front of the chest, with the circling amplitude shrinking; the semantics of the second left-leg flexion-tuck are fully preserved.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left leg bends at the knee again at the front-outer side; at 5.7–5.9 seconds the left shoe hooks back toward the back-inner side, the second flexion-tuck clearly large in amplitude; the chest still leans toward the character's own right, and the right hip and knee bear weight stably. The hands and forearms continue alternating up and down in front of the face, the elbows taking turns reaching face height, one arm passing in front of the forehead while the other palm supplements support beneath the ball; the ball must not be locked hovering in front of the face. At 6.0–6.3 seconds the left leg is lowered back, and at 6.4 seconds both legs are directed downward again, the off-screen left foot landing near its original position to cushion and take the weight. Meanwhile the two hands gradually draw closer to P01, the arm-circling amplitude shrinks, and the ball lowers from in front of the face to in front of the chest; the mouth changes from open to slightly rounded, and the hem and hair fall back with a lag.

### [00:06.467–00:06.900] Both hands lower the ball and establish the left-arm ball path

GEOMETRY: P01 lowers to the upper abdomen, lowest at about 6.8 seconds, then flows into an upward send; the ball does not stop at the window boundary.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The two hands briefly gather control on both sides of the ball, lowering P01 to in front of the upper abdomen, lowest at about 6.8 seconds. The chest turns slightly toward the character's own right, screen left; the pelvis returns to the middle of the two-foot support, the right knee is slightly bent, and the left leg is no longer raised high. The left upper arm raises forward and crosses in front of the chest, the left elbow staying bent, ready to extend the forearm toward the character's own front-right; the left palm will turn into an upright palm. The right hand stays on the underside of the ball with the elbow close to the body, ready to send the ball upward. The head follows the ball, first lowering then lifting, and must not settle into a static long wait during this brief gathering of the ball.

### [00:06.900–00:07.200] The right hand delivers the ball to above the left wrist reaching across the chest

GEOMETRY: P01 rises to in front of the right face, then rests against the left-wrist semantic zone; during 7.0–7.1 s control transfers from the right hand to the left arm; no evidence of arm-surface contact.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right palm lifts P01 upward from in front of the abdomen, and the ball rises to in front of the character's own right face, on the screen-left side, at mouth-to-eye height. At the same time the left arm reaches forward across the chest, the left elbow slightly bent and the forearm nearly horizontal, the left fingers pointing upward in an upright palm, the palm surface angled toward the character's own right-front; the left wrist and distal forearm move beneath the ball. During 7.0–7.1 s the right hand withdraws from beneath the ball toward the right waist, and the left arm independently takes over the ball; at 7.2 s the ball begins resting against the area above the left wrist to the distal forearm. The head looks toward screen left at the ball, the chest leans back slightly, both knees are lightly bent, and both feet still keep stable in-place support.

### [00:07.200–00:07.767] The ball rolls along the left forearm into the crook of the elbow, then the wrist lifts

GEOMETRY: P01 follows a semantic route from the left-wrist zone along the forearm to the crook of the elbow, and after 7.67 s returns to the palm zone; the actual ball path and rolling are executed.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 rolls from the left-wrist end along the upper side of the left forearm toward the crook of the elbow, and during 7.33–7.60 s approaches the inner side of the left elbow and the front of the left chest; the left palm stays upright, the left elbow flexes further and draws in toward the side of the chest, and the ball must not be suspended inside the arm or pass through the sleeve surface. The left shoulder lifts slightly and the chest moves back to leave room; the right arm hangs at the right waist side, the right hand relaxed and open. After 7.67 s the left forearm lifts and the palm rotates, and the ball returns from the front-of-elbow zone to above and in front of the left palm, leading into the next fingertip/palm support segment. The pelvis makes only small backward and sideways adjustments, and the leg support relationship remains unchanged; the red primary panel of the left sleeve shows varying widths as the forearm rotates, and the bottom of the ball continuously rests against the sleeve surface.

### [00:07.767–00:08.067] The left hand briefly supports and spins the ball at a high position

GEOMETRY: P01 keeps spinning in front of the left chest/chin, and a short toss begins at the end of the window; non-geometric fingers must not be treated as already in contact.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left elbow returns to the side of the body, still bent; the left hand rises to in front of the left chest to chin, the palm surface angled upward, the extended fingertips beneath P01, and the ball continues spinning rapidly. During 7.9–8.03 s the bottom of the ball stays in close proximity to the left palm/fingertips; the right arm remains low, the chest returns to a more frontal orientation, the eyes watch the ball, and the mouth is slightly rounded. Exactly which fingertip it is cannot be reliably determined, so no fabricated finger name is fixed. At the end of the segment the left hand withdraws downward and gives the ball a short upward toss, and the ball is about to leave the hand independently; both feet remain stable within the same small area.

### [00:08.067–00:08.467] Left tosses to right, then hands back to left close to the body

GEOMETRY: release at 8.07 s, short left→right flight in front of the face during 8.10–8.20, right-hand catch and lowering during 8.23–8.33, handover to left again during 8.40–8.47; the real ball is continuous.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At around 8.07 s the left palm withdraws, and during 8.10–8.20 s P01 is in short free flight in front of the face, moving from the character's own left chest side toward the right chest side, with lateral travel no more than about one ball diameter. The right elbow bends up and the right palm faces upward, meeting the ball from below; during 8.23–8.33 s the right hand catches the bottom of the ball and follows through, lowering it to between the chest and abdomen; the left hand first lowers to the left waist and then comes back in from the outside. At 8.37 s the two hands briefly meet, and during 8.40–8.47 s the left palm takes over at the outer lower side of the ball while the right hand withdraws from in front of the abdomen. The ball retains its spin during the catch and does not jump to another position because of the hand change. The head follows the ball downward, the chest leans slightly forward, the knees soften, and the off-screen foot pivot makes only a small weight shift.

### [00:08.467–00:08.967] Left hip passes the ball around behind the waist

GEOMETRY: P01 circles from the left hip around behind the waist, is occluded by H01 during 8.7–8.85, and at about 8.9 emerges rising in front of the right shoulder; keep the source's short toss on the outside, without passing through the body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left hand carries P01 down to the outside of the left hip, the left elbow moves backward, and the left forearm and ball circle along the left side of the body toward behind the waist and back; the right hand stays in front of the abdomen, then opens toward the character's own right side, ready to catch. During 8.7–8.85 s the ball is partly or fully occluded by the torso, and the last visible controller is the left hand; at around 8.9 s the ball re-emerges from the direction in front of the character's own right shoulder, already rising. The exact release point during occlusion is not visible; use the minimal continuous completion in which the left hand, behind the waist, tosses the ball along a short arc toward the character's own right side, with the ball passing outside the body. The chest and hips turn toward the character's own right, screen left, and the head looks back to in front of the right shoulder. Off screen, choose the left foot as weighted, with the right forefoot slightly following the turn; do not invent long-distance repositioning.

### [00:08.967–00:09.267] The right palm catches the ball tossed from behind the waist

GEOMETRY: the ball reaches the arc apex in front of the right shoulder at about 9 s, descends to the right-palm semantic position during 9.17–9.23 and is cushioned; H01 actually turns to an oblique angle but does not make a full rotation.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 is in the air in front of the right shoulder to right face, nears the high point of this short arc at about 9.0 s, then descends toward the right palm. The right upper arm is forward and slightly outward, the right elbow bent, the palm surface facing up; during 9.17–9.23 s the right palm catches the ball in front of the lower chest and cushions slightly downward, while the left hand withdraws from behind the waist and opens low at the left waist side. The head watches the ball; the shoulders and hips keep turning into an oblique side view facing screen left, and the back starts turning toward the camera, but not a full rotation. The root stays in the original support area, knees slightly bent.

### [00:09.267–00:09.667] Short right-to-left toss and right hand catches back with an over-the-top wrap

GEOMETRY: P01 short right→left toss, left catch during 9.43–9.50, right over-the-top wrap catch back during 9.60–9.67; the ball must not jump positions.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right palm again gives P01 a brief upward push and releases it; the ball rises no more than about one ball diameter and moves in front of the chest and abdomen toward the left palm. The left elbow bends up from the waist side, left palm facing up, and catches the bottom of the ball during 9.43–9.50 s; the right hand returns above the ball, fingers spread, and from 9.53 s wraps downward. During 9.60–9.67 s the right palm/fingers regain control from the upper outer side of the ball, and the left palm releases and withdraws toward the left hip. This is a small right-to-left toss-and-catch, then the right hand retrieves it close to the body. The torso first shows a slight side-back view, then starts turning back toward the camera and bending down; off screen the center of gravity shifts to the left foot, setting up the conditions for lifting the right leg.

### [00:09.667–00:10.067] Lift the right leg and pass the ball under the leg

GEOMETRY: the specified path of the ball, outside-front of the right knee → under the right thigh → in front of the left supporting leg, is fully preserved, but the proxy has no leg opening, so the key topology is unobservable; do not alter the action by circling widely around the outside.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left leg bears weight under the pelvis, left knee slightly bent. The right foot unloads, the right hip flexes forward, and during 9.73–9.83 s the right knee rises to near hip height with the thigh nearly horizontal, the right shin initially folded downward; during 9.87–10.0 s the right knee opens moderately, and the red right shoe extends toward the character's own front, screen left, the sole angled downward and the toe slightly turned up; the knee must not hyperextend. The chest bends forward noticeably, the pelvis draws back slightly, and the head lowers to watch the ball's path under the leg.

The right hand wraps and controls from the top/side of the ball, lowering P01 from the outside-front of the right knee toward the outer underside of the right thigh; at about 9.87–10.03 s the right arm passes in under the raised right thigh, bringing the ball to the inner underside of the thigh, in front of the supporting left leg, and the right palm gradually turns upward to support the bottom of the ball. The right elbow keeps a natural bend, and real thickness must be allowed for the ball, the hand, and both trouser legs; the ball does not touch the red shoe and is not kicked up. The left arm lifts slightly outward on the left side for balance, and the left palm has not yet grabbed the ball. The right leg is lifted only this once; do not add another round of circling under the leg. Preserve the red shoe upper and thick white sole silhouette when the foot is raised; the fabric at the knee and the red primary panel bend with the knee flexion.

### [00:10.067–00:10.367] The right hand tosses from under the leg, the left palm catches, the right leg comes down

GEOMETRY: during 10.07–10.10 seconds, P01 is pushed upward from the right-hand zone; during 10.13–10.23 seconds, P01 is in independent flight; during 10.27–10.33 seconds, P01 is guided into a catch in the left-palm semantic zone; no ground contact is added.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

During 10.07–10.10 s the right palm pushes P01 upward from the inner underside of the right thigh, and the ball rises from in front of the inner edge of the raised leg to in front of the abdomen; during 10.13–10.23 s the ball separates from the right palm, and the right hand withdraws downward from between the legs. The left upper arm lifts forward and outward, the left elbow higher than the ball, the left forearm sweeps around from above to below, and the open left palm wraps the upper/outer side of the ball during 10.27–10.33 s, absorbing the speed of the short toss. The right knee simultaneously flexes back a little, and the right shoe retracts along its original forward-extension path and drops downward, with the right thigh not crossing the left leg. The chest begins to rise as the leg comes down, the left leg continuously takes weight, and at the end of the segment the right foot will return near its original off-screen support point; the exact touchdown frame is not visible, so only a continuous weight-acceptance completion is made.

### [00:10.367–00:10.800] Curl the ball behind the left waist and send it up toward the left shoulder

GEOMETRY: ball in front of abdomen → left hip → behind left waist; at 10.8 s it is already in an independent short toss toward the left shoulder; the subject does not jump.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg returns under the hip; off screen the right forefoot contacts and then presses down to stabilize, the right knee slightly bent, restoring double support with the left foot. The left hand lowers P01 from in front of the abdomen to the left hip, the left elbow opens back and outward, and the left wrist curls the ball to behind the left waist; during 10.6–10.7 s the ball is near the inner rear of the left elbow. The left shoulder and elbow then lift, and the left palm tosses the ball briefly from the lower rear to the upper outside of the left shoulder; at 10.8 s the ball has left the hand. The right hand hangs low in front of the right waist side to maintain balance, the chest recovers from the forward bend, the head turns toward the character's own left to track the ball, and the mouth closes into a round shape. This curl-and-send uses coordination of the shoulder, elbow, and forearm, not an extreme wrist bend.

### [00:10.800–00:11.200] The ball falls toward the raised left upper arm

GEOMETRY: during 10.9–11 s the ball is at the high point beside the left shoulder/face, during 11.1–11.2 it descends to the left-upper-arm semantic zone; the ball's actual path is preserved.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 moves freely for a short time above the left shoulder and the left side of the face, is high during 10.9–11.0 s, then descends toward the upper outer side of the left shoulder/left upper arm. H01 The left upper arm lifts to the left side, elbow outward, actively bringing the upper arm and forearm beneath the ball, establishing guidance along the arm during 11.1–11.2 s. The left hand is first lower than the ball and then opens out with the forearm; the right arm stays low and relaxed. The chest faces more frontally, the left shoulder is slightly higher, the head looks left at the ball, eyes open, mouth a small round shape; the root is between the feet, and the knees keep a slight springiness without jumping. The ball being close to the head does not mean the head strikes it.

### [00:11.200–00:11.767] Rolls out along the left arm toward the wrist and palm

GEOMETRY: ball goes left upper arm/elbow zone → forearm → wrist and palm, reaching the palm at about 11.6–11.7; the ball's growing larger toward the camera is achieved only through real depth.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left upper arm lifts to near shoulder height, the left elbow gradually extends, and the arm reaches forward and upward from the character's own left side; P01 rolls along the upper arm/elbow zone toward the distal left forearm. During 11.33–11.5 s the ball passes over the upper side of the forearm, the left palm turns from sideways to facing up, fingers spread to meet the ball; at about 11.6–11.7 s the ball reaches above the wrist and palm and is guided by the left palm. The right hand still hangs beside the right hip, the right shoulder and chest move slightly back to clear the left arm's path, and the feet only shift weight in place off screen. The farther the ball moves toward the front of the camera, the slightly larger its projection becomes; sleeve-surface contact and ball-panel rotation must be synchronized, and the ball must not be treated as flying in a straight line past the arm.

### [00:11.767–00:12.233] The left palm raises the ball toward the upper front of the camera

GEOMETRY: The ball rises along the left-front-upward direction to above and in front of the head, and 12.23 begins moving toward the back of the palm; do not scale the ball or enlarge the person to suit the camera position.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left palm opens near the bottom of the ball with a slight bend kept in the left elbow, gradually carrying P01 from in front of the eyes toward above and in front of the head. The left arm is higher, the shoulder girdle lifts, and the chest leans slightly toward the person's own right; the right arm spreads at a low position for balance. From 11.8–12.0 seconds the brows and eyes open noticeably wide and the mouth opens round, with the eyes following the ball upward; from 12.1–12.2 seconds the corners of the mouth turn slightly upward, the mouth shape changes, and the head also tilts slightly to the right to let the ball pass by on the side. The ball keeps spinning near the palm surface/fingertips; the ball near the camera appears larger while still keeping its own scale. By 12.23 seconds the left palm turns into an upright palm with fingertips pointing up, and the ball begins moving toward the back of the palm and the back-of-wrist side, preparing to roll back along the arm. Both legs remain in the original support area.

### [00:12.233–00:12.733] The ball rolls back along the raised left arm; the body turns and the ball enters the back of the neck

GEOMETRY: Ball: behind the left wrist → left elbow/shoulder → back of the neck; H01 turns about half a turn toward its own right; without neck/arm surfaces, the rolling support cannot be judged as having passed.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left palm faces forward toward the camera with fingers pointing up; the ball sits behind the palm/on the back-of-wrist side, and from 12.3–12.5 seconds it rolls back along the raised left forearm toward the elbow and shoulder. The left elbow gradually flexes and crosses in front of the forehead, and the left shoulder adjusts its slope to follow the ball; the head ducks downward and toward its own right to make way, and the ball must not pass through the back of the head. From 12.57–12.67 seconds P01 reaches the area near the left shoulder and the back of the neck, then transitions, via the outside of the lower rear edge of the hair bun, onto the shoulder-and-neck support area of the top.

The chest and hips simultaneously turn toward the person's own right, passing from facing front through a side-on stance facing screen left, until around 12.7 seconds the back faces the camera, about half a turn in total; the head bows down before the chest, the hair swings with a delay, and the left arm drops away afterward. The feet are out of frame, and this turn uses an explicit minimal production footwork sequence: the right forefoot first acts as the pivot, the left foot unloads, adjusts along a short arc to a support position facing backward, and takes weight, and the right foot follows to re-face backward; the root stays within a small area, the pelvis rotates continuously with the two weight transfers, and no single planted leg is made to bear the entire half-turn twist. This footwork sequence is a completion choice; the real foot sequence is unknown.

### [00:12.733–00:13.300] The ball rolls down from the back of the neck via the right shoulder and is guided into the right hand

GEOMETRY: P01 back of the neck → right shoulder → outer lower side of the right upper arm → 13.2–13.3 right-hand area; the actual route is continuous; the hair bun is not built, and the source's under-hair occlusion is semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 has the back to the camera with the head bowed forward, the chest and shoulders slightly flexed forward, and both arms spread out to the sides and downward. From 12.73–12.83 seconds P01 rolls in the area above the back of the neck/both shoulders, and from 12.87–13.03 seconds it gradually reaches the outside of the person's own right shoulder; the torso and shoulder line shift slightly to the left and the right shoulder adjusts its height, so the ball travels along the shoulder rather than through the back. From 13.07–13.17 seconds the ball continues moving outward and downward along the upper side of the right upper arm; the right elbow bends up, the right forearm and the upturned right palm come to meet it from below, and the guided catch is completed at about 13.2–13.3 seconds. The left arm stays abducted at a low position and is then drawn back in. The deep contact points between the ball and the hair ends and between the ball and the shoulders/neck are partially occluded; only complete a continuously rolling ball on the outer surface according to these visible boundaries, and do not invent a hidden clamp. Both feet, having completed the earlier turn, share the center of mass, and the back is fully exposed.

### [00:13.300–00:13.900] Gathering the ball in front of the abdomen and turning back the opposite way to a side-on stance

GEOMETRY: The ball descends in front of the abdomen, is occluded by the body, then reappears at the front side; H01 turns back about a quarter turn in the opposite direction toward its own left to a side-on stance, staying close to the original position.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right hand brings the ball back down to the front of the body, and both hands settle and steady P01 in front of the abdomen; from 13.3–13.4 seconds the ball is temporarily hidden by the back, and from 13.5–13.8 seconds it becomes visible again from the front side of the body. The left palm stays close to the side of the ball and the right palm is underneath/on the outer side; it is not handed to anyone else. The chest and hips turn back in the opposite direction toward the person's own left by about a quarter turn, returning from back-facing to a side-on stance facing screen left, with the head turning toward the front accordingly. The off-screen footwork uses the left forefoot as the pivot, with the right foot adjusting in a small arc and then taking weight, to avoid mistakenly making this segment continue in the same direction for a full turn. The root remains near its original position, and the shirt hem lags behind and sweeps past the waistband because of the reverse rotation. At 13.8 seconds both elbows are bent between the waist and chest, preparing for the right hand to send the ball upward.

### [00:13.900–00:14.433] A short toss from the right hand to the side of the head, caught back on the palm

GEOMETRY: At about 14 seconds the ball leaves the right-hand area, 14.1–14.2 is the apex of the arc, and at about 14.4 it is received in the right-palm area; perform independent flight and cushioning, with no added knee lift.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right palm sends P01 upward from in front of the abdomen and chest, while the left hand releases from beside the ball and lowers. At about 14.0 seconds the ball clearly leaves the hand; from 14.1–14.2 seconds the ball rises to a high position at the side of the head in front of the person's own right face, its upper edge near the top of the hair, and then falls back; the right upper arm raises forward, the right elbow extends to a natural margin, and the palm, facing up, chases to beneath the ball. At 14.3 seconds the palm still has a short gap from the ball; around 14.4 seconds the right palm supports it, cushions slightly downward, and then holds. The left arm hangs at the left side with the left hand open. The chest maintains the side-on stance facing screen left; the knees and pelvis adapt slightly to the toss and catch, with no airborne phase and no extra knee lift.

### [00:14.433–00:15.000] Unfinished trend of controlling the ball with the right arm held high

GEOMETRY: The ball keeps spinning at the raised right hand and moves closer toward the right wrist/side of the head, and is still in transition at 15 seconds; do not add a next complete back-of-neck roll.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right arm continues reaching toward the person's own front-upper direction, the right palm nearly horizontal, and P01 rotates above the palm and wrist; from 14.5–14.6 seconds the hand and ball are roughly at the side of the head. Then the right elbow and shoulder change their slope slightly, and the ball gradually moves from the palm end toward the wrist/forearm at the end closer to the head; H01 the head bows toward the ball side and the chest also turns slightly, and after 14.8 seconds part of the ball overlaps the edge of the hair bun. The left arm stays hanging down, with the left hand only swinging with the body; off screen it remains a near-original-position double support, with no added push-off or jump. In the final state the ball is still controlled by the raised right arm and is transitioning toward the side of the head; it cannot yet be confirmed that the next back-of-neck roll has been completed. Maintain this motion trend through 15 seconds, and do not add a completed ball gather, a landing dribble, or a curtain-call pause.

## Semantic checkpoints, source uncertainty, and unknown boundaries

When this section checks human-body/soft-body details, it uses semantic retention in the final video rather than a L0 geometric pass; the source's unknowns, implementation-side choices, and off-screen completion boundaries are kept as they are. The retained camera/rigid-body states must still actually be executed.

### Key continuous results

The following must be continuously readable: in the first half the ball always loops rapidly between the two palms, while the body has independent head turns, chest turns, one left knee lift, and two subsequent left lower-leg tucks; after 7.2 seconds the right hand drops and the left forearm guides the ball alone; after 8.07 seconds the left-hand toss and right-hand catch, and at 8.4 seconds the close-to-body handoff to the left; after the behind-the-waist occlusion at 8.8 seconds, the catch on the right side; at 9.27 seconds the small right-to-left toss and the right hand retrieving it again; from 9.7–10.37 seconds only one high right-leg lift and one pass of the ball under the leg, caught out by the left hand; from 11.2–12.7 seconds the ball first rolls out along the left arm toward the palm end, then rolls back along the raised left arm toward the back of the neck; from 12.7–13.3 seconds the guided catch via the right shoulder; after 13.3 seconds the reverse turn back to the side-on stance, and at the end of the clip the ball is still being controlled on the right arm. Free flight, palm support, rolling along the sleeve surface, and shoulder-neck support must be distinct control phases.

### Uncertainty and Final State

The timeline covers the full 15 seconds. Action timestamps are used for approximate positioning of visible events; there is no reliable basis for the ball's exact three-dimensional spin axis, the fingertip contact points of each loop around the palm, the total number of spin revolutions, monocular depth, forces, or precise joint angles. The supporting shoe soles and most of the ankles are continuously out of frame, so footprints, heel/forefoot order, number of turning steps, and touchdown frames are only executed according to the minimal continuous completion declared above, and must not be treated as measured facts. Whether the left shoe touches the ground midway during 4.9–6.4 seconds cannot be confirmed; adopt the minimal choice of the right leg continuously bearing the main weight with the left leg connecting through two tucks; do not invent two high jumps.

For the hand-ball relationship behind the waist at about 8.7–8.9 seconds and the deepest shoulder-neck contact point covered by the hair bun at 12.6–13.0 seconds, constrain the outer continuous path only by the last and next visible positions. Shoelace and supporting-sole details and small components at the side of the ear are unknown; do not add brands, accessories, or hidden structures. The short vertical line on the front placket retains only its visible form; no fictional opening/closing motion is required.

The last confirmable pose is H01, facing side-back, still raising the right arm to control P01, with the ball adjacent to the right forearm and the edge of the hair bun, and the left arm hanging low. The last visible moment is 449/30 seconds, with 1/30 seconds remaining until T; continue this unfinished trend up to T. Near the formal final frame at 359/24 seconds the action also remains in progress; do not add the next move, a catch/landing result, or a frozen pose.

## END_STATE and REPRESENTATION_LIMITS

At 15 seconds H01 faces side-back, P01 is still in the raised-right-arm control zone transitioning toward the side of the head/right forearm, and the left arm hangs low; the fact that the original ball overlaps the hair edge after 14.8 seconds is retained semantically, but the hair has zero geometry. There is no completed new back-of-neck roll, ground dribble, ball gather with curtain call, or freeze. P01's world position/orientation is observable; real contact with the palm/forearm is not observable.

REPRESENTATION_LIMITS: All loops around the palms, ball rolls along the sleeve surface, shoulder-neck support, the under-leg pass at 9.667–10.367 seconds, and the leg-lift beats depend on missing limbs. The ball must actually exist and execute every macro flight/rolling trajectory, but a ball hovering beside the human body must not be treated as already supported or as really rolling over the arm. The absence of the hair bun/head and neck results in insufficient local occlusion at 12.6–13 seconds and at the end; do not add hair blocks or change the cinematography. The supporting shoe soles and most of the ankles are cropped; whether there is a midway touchdown at 4.9–6.4 seconds is unknown; follow the source's two-tuck scheme with the right leg as main support.

## Technical, Checking, and Delivery Contract

### Inputs, Paths, and Environment Preparation

This query.md is the sole input for scene content. The read-only input directory is denoted /query/ and the independent production workspace is denoted /workspace/; both use the actual directory mapping given in the startup message; the host CLI and tools use the mapped paths. If no mapping is given at startup, use the directory containing this query.md as /query/, create an independent workspace for this case at the same level as /workspace/, and write this implementation choice into production_environment.json. Keep the inputs unchanged; write outputs, temporary files, software paths, and build results only to the workspace; do not use global symlinks to rotate cases.

This MD already embeds all scene, technical, checking, and delivery requirements; no README, resources, tools, external skills, old code, old clay models, other cases, the original video, extracted frames, or reference images are needed. The production code must be self-contained, and may inspect source code, projects, previews, and records produced in this run. Blender, FFmpeg, and drivers are provided by the actual environment; verify the executables, versions, CPU/available GPU backends, drivers, threads, concurrency isolation, and resource quotas, and write the actual commands, paths, and check results into /workspace/work/production_environment.json. Configuration fields must not substitute for evidence of real device usage.

### Tools and API

Blender CLI and FFmpeg may be used; if Blender MCP is provided, get_scene_info queries this case's scene, execute_blender_code creates or modifies the scene, and get_viewport_screenshot assists with checks. The runtime determines the full tool names and parameters. Viewport screenshots do not replace checking the actual final footage.

### Official Engine, Materials, and Run Settings

Use Blender 4.5.3 LTS at a constant 24 fps, fps_base=1.0; the final resolution and frame range follow this example's specifications, with an output scale of 100%. All three-dimensional scenes, the delivered project, and the actual rendering for the final film use Cycles, engine=CYCLES. Verify the CPU or supported GPU backend on the local machine; record the actual device, sampling, denoising, color management, output color space, exposure, threads, and engine version. Final sampling and denoising follow this document's uniform requirements; the source does not specify an output color space value: determine compatible implementation settings according to the clarity of this example's subject and key boundaries and record the actual values, without falsely claiming that the parameters come from the source.

Visible blocks use only neutral matte, low-saturation stable identity auxiliary colors, and broad soft base lighting. Colors are written into the Base Color of the official Cycles materials, not set only as viewport colors. Keep grounding, front/back occlusion, and required state color changes readable, avoiding overexposure and overly dark areas. Necessary functional transparency only indicates explicit spatial boundaries; do not do skin, clothing/hair, PBR, SSS, reflection/refraction reproduction, volumetric scattering, strong depth of field, motion blur, film grain, photographic light effects, or micro-geometry.

### Resources and Dependencies

Downloading or generating appearance textures, HDRIs/environment maps, or texture material packs is prohibited, and this must not be circumvented via web screenshots, caches, or third-party services. Do not use source frames as textures or projections, and do not obtain models or image references from external generation services. This case self-builds fixed coarse bodies and necessary rigid bodies per the whitelist, without building human skeletons, skinning, appendages, or flexible geometry; do not import actions, NLA, motion capture, prefab animations, or historical standard human bodies.

The self-built static geometry and simple material dependencies this case actually needs are saved in /workspace/exports/assets/, recording names, self-built source, license/author notes, selection rationale, geometry processing, and remaining differences. The project packs or relatively references these actually existing resources; generated.py rebuilding does not depend on networking, external standard packages, or machine-specific absolute paths, and no decorative textures are delivered. If there are no external assets, truthfully record self_created.

### Time Sampling

Time zero corresponds to frame 1. Content duration is T seconds; formal N=max(1,round(T×24)) frames, range 1–N, final film N/24 seconds, last-frame start time (N−1)/24 seconds. Actions are choreographed to the original seconds; only quantization differences from whole-frame sampling are accepted, with no overall speed change or copying of source frame counts. T may serve as the anchor for the end pose, while the rendered frame range remains 1–N; record boundaries not sampled by an independent frame, and do not compress the entire action timeline onto the last frame. Segments use hard cuts, with no interpolation across cut points.

### Coordinates, Identities, and Animation Channels

World Z is up, in meters; a person's local −Y is forward, with unequal width and depth and different front and back bevels. Each identity has only one closed rigid body without head or limbs; the mesh and dimensions are fixed at creation and scale is applied; throughout the film scale=(1,1,1), rotation.x=rotation.y=0, and only location and yaw about the world vertical axis are allowed. entity_id is constant, entity_role='person', representation_level='L0'. A person's own left/right is maintained as action semantics, while screen left/right is checked against the real camera projection; arrows, noses, text, or temporary cuts must not be used to help identify direction.

There is no skeleton, IK, hidden limbs, looping gait, breathing deformation, shape change, or toppling proxy. Multiple people are independent identities, and their respective motion data are not shared with one another; they continue to exist after leaving the frame or being occluded. Where three-dimensional values are not given by the source, use the implementation choices already written in this example, and record the actual values and their rationale.

### Continuous Motion and Event Records

Within the same shot, first establish continuous macro paths and real velocity phases, then bake. Pass-through points share continuous tangent velocity; only arrival/wait/reversal points decelerate according to the rhythm; do not apply an independent zero-end-velocity smoothstep to each pair of keyframes, and do not substitute dense keyframes or global smoothing for motion choreography. Full-turn yaw keeps accumulated angles, true reversals keep the change of direction, and hard-cut boundaries are not interpolated.

Entry, hold, release, independent flight, and recapture of rigid-body props are recorded separately; shape, scale, and owning object remain stable, and props are not permanently attached to nonexistent hands. Each key event records participants, body-side semantics, object, preceding state, position/reachability relationship, trigger order, necessary transition, subsequent state, and hold window. Human pose/palm and foot contact/flexible deformation are recorded as SEMANTIC_ONLY and must not be inferred as implemented from proxy overlap; achievable rigid-body position, orientation, opening/closing, and appearance/disappearance must still be done.

### Previews, Revisions, and Staged Rendering

Do not preset a number of preview or revision rounds, and do not aim to do fewer rounds. First make a low-cost preview covering the full duration, resolving the number of entities, camera, macro paths, rigid-body states, support, and occlusion that must be visible at this level, then make targeted changes for issues found. Checks may use numeric/animation evaluation, the viewport, Workbench, EEVEE, or Cycles representative frames as fits the purpose; previews and official frames go in separate directories, and Workbench/EEVEE frames must not be mixed into the official video.

Before completion, use necessary Cycles sample frames from the final project to check the neutral matte, identity colors, base lighting, transparent boundaries, block readability, and engine-affected fixes, then render the full film officially with Cycles. For local changes, first recheck the affected segments; when root paths, interpolation, camera, props, or multi-person timing change, recheck all affected processes, and check the final version in full. Before official saving/rendering, restore Cycles, the original size at 100%, the correct timeline, and this level's materials and lighting. Each round records the engine, actual settings, purpose, scene/image version, issues, and fixes; visible quality checking must not end just because technical validation passed.

### Continuous Viewing and Scope of Evidence

When tools support it, watch completely at normal speed; slow motion and frame-by-frame are used for locating. If only images can be read, check the complete continuous original pixel sequence at 24 fps and actual PTS, and truthfully record that the normal-speed video was not watched. Thumbnail contact sheets are only for navigation; a few keyframes must not replace continuous checking. Cover the first and last frames, both sides of every cut, section transitions, occlusion changes, pre/mid/post states of short events, and the complete film; correct camera values do not replace projection checks. Check props separately for the whole body, key endpoints/faces, path, orientation, state, approach, and separation; prop correctness must not be inferred from people's positions. When necessary, make original-pixel crops and side-view diagnostics, but do not change the official cinematography, and do not evade failures through cropping, occlusion, reducing motion, or changing timing.

Record pass/fail/unobservable and actual frame evidence separately for semantics, cinematography, space, and representation. Do not add back anatomical structures that have been omitted; when a key action cannot be constrained by fixed bodies, keep the complete semantics, limitations, and need for an upgraded reference, do not claim it passed geometrically, and do not remove unobservable items from the coverage denominator.

### Image Capacity and Handoff

This environment is known to display at most 50 images per session; count truthfully from the first display, and prioritize viewing frames that carry new information. view_image and image forwarding both retain original detail; each cell of a contact sheet keeps its original pixels, and if too large or likely to be downscaled, split into pages or crop, preserving contact boundaries and adjacent references. Thumbnails are for navigation only, not for judging key details, contact, interpenetration or missing entities. When capacity is insufficient to complete the checks, first save in this case's production record the version, frames viewed and their times, confirmed facts, issue status, anomalies and remaining check scope; then the scheduler launches a new agent that does not inherit old images or conversation. The successor receives only the same frozen query and directory mapping, and continues based on this case's production artifacts and records, without reading the original clip or design observations. Clearing context requires confirming that the tool supports it and that capacity is actually released; batching, switching turns or switching agents does not reset the true inspection history. Unviewed means unchecked; incomplete necessary coverage must not be marked complete; the image limit is not a limit on the number of inspection rounds.

### Per-Round Production Check Records

Each round saves in /workspace/work/review_rounds.json the subject/prop of specific issues, body-part semantics, time interval, continuous-frame basis, scene and image version, engine, resolution, quality settings, revision content, recheck conclusion, and unchecked scope. Numeric evidence records only the parts actually run; numeric passes must not substitute for judgment of the final film, and do not mechanically re-render the whole film for invisible tiny residuals. For this level's rigid-body collision, penetration, support, and insufficient passage, the specific issues must be kept; do not rewrite representation limitations as already fixed.

### Independent Production Quality Review Process

Before completion, there must be an independent production quality reviewer who did not take part in this case's modeling or motion choreography. The main production writes in /workspace/work/quality_review_request.json this case's render version and path to be reviewed, the actual frames /PTS, a writable new review directory, and the files currently being edited that must be avoided, then notifies the dispatcher. The dispatcher starts the reviewer in a fresh context, providing the same query.md and workspace mapping verbatim. The reviewer reads only that query, this case's production request, the corresponding render, and its original-pixel decoding, and does not read the original film, design observations, old batches, or other cases.

The reviewer independently checks the whole film's necessary blocks, number of identities, camera, macro motion, rigid-body props, interaction causality, representation limitations, and simple matte readability, saving actual coverage, visible issues, and limitations. After the main production makes revisions, it requests a review of the new version; the final review must correspond to the final project and official video. This independent review is part of the production process and does not replace the subsequent separate FindError audit.

### motion_quality_review.json schema

Independent review results are written to /workspace/work/motion_quality_review.json, containing at least: reviewer_id; status (accepted, needs_revision, or incomplete); reviewed_video (exports/clay.mp4); reviewed_artifacts (keyed by generated.py, scene.blend, clay.mp4, each recording the bytes and integer mtime_ns of the corresponding exports file, reading only actual file metadata); frame_count; fps (24); pts_seconds (two numbers, the first frame and last frame); observation_method; coverage_frame_ranges (a list of actually continuously observed 1-based frame intervals, inclusive at both ends); findings (specific issues and status=open/closed); limitations.

Write the review record after observing; do not pre-fill a pass. It may be accepted only when everything this query requires to be geometrically visible has been fully realized, all necessary processes across the whole film have been covered, and all obvious issues have been closed; SEMANTIC_ONLY is listed separately as not providing motion evidence. Insufficient key representation must still be disclosed and an escalation decided, and human-body contact must not be falsely reported as accepted. Not seeing clearly, not checking, or exhausting the image quota cannot count as a pass; if footage was not viewed at normal speed, the resulting limits on judgment must be disclosed. When images are insufficient, hand over the contiguous range; a change of reviewer does not reset the check history.

### Deliverable files and encoding

Deliver /workspace/exports/generated.py, /workspace/exports/scene.blend, /workspace/exports/clay.mp4, /workspace/exports/scene_manifest.json, and the necessary /workspace/exports/assets/. generated.py is an independently executable Blender Python script that rebuilds the final scene from the actual accompanying static assets; scene.blend retains this level's fixed geometry, simple materials, real animation, camera, and event timeline, and can be saved, reopened, and played back. clay.mp4 must be produced by an actual full Cycles render of the delivered project, H.264/yuv420p, constant 24 fps, no audio track, with dimensions, N frames, and duration consistent with this example's specification; stills or placeholder clips must not be substituted.

### scene_manifest.json five fields

scene_manifest.json contains five top-level fields: SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, KEY_EVENTS. SCENE_TITLE/SCENE_SUMMARY records this example's title and subject summary; SHOT_PLAN records the actual shots, time windows, cut points, frame mapping, and camera; ENTITY_MANIFEST records stable IDs, roles, independent counts, actual object names, fixed dimensions, source/license, basis for self-built items, necessary parts, and simple materials; KEY_EVENTS records each key event's participants, prior state, trigger, process, posterior state, support/contact semantic moments, actual rigid body state, and observable range.

Character entries record this example's actual fixed single bodies, location/yaw, and omitted items; rigid body prop entries record actual parts, scale, orientation, control phases, simple colors, and states. Flexible semantic objects retain their ID, count, ownership, and events, without fabricating renderable object references. Reference only objects that actually exist, and do not fill in unverified pass conclusions. Assets list only the geometry and simple materials actually retained.

### work records and production_done.json schema

Save render.log, review_rounds.json, production_done.json, production_environment.json, scene_technical.json, human_motion_validation.json, motion_quality_review.json, and quality_review_request.json in /workspace/work/. Also save geometry_manifest.json, registering for each functional entity the identity/route/camera_anchor/occlusion/support/state_event purpose, part count, removed details, SEMANTIC_ONLY, REPRESENTATION_LIMITS, and UNRESOLVED; separately count multi-scene copies, entities visible in a single frame, and internal parts; audit all renderable content such as Mesh/Curve/Surface/Font/Meta/ instances, and do not treat a join as minimal geometry.

production_done.json provides at least status, blender_version (4.5.3), engine (CYCLES), resolution (width-height array), resolution_percentage (100), fps (24), frame_count, duration (N/24), visual_review_rounds (actual number of rounds), quality_mode (visible_quality_convergence), and motion_quality_review (path to the independent review record). scene_technical.json records the actual software/engine, device, sampling, denoising, color space, dimensions, time mapping, camera, and asset dependencies; production_environment.json records the measured environment and executed commands. render.log proves that every formal frame was actually produced by Cycles.

### human_motion_validation.json applicability and evidence

human_motion_validation.json must actually write out this example's inspection scope and limits: for skeleton, IK/FK, pole, bone length, skinning, elbow/knee limits, and clothing/hair deformation checks, record not_applicable item by item, because this level has none of these structures; for palm/foot contacts, airborne poses, body flips, passages between the legs, precise hand gestures, and the like that this example explicitly requires, record unobservable event by event, citing this example's time windows and the missing structures, and do not write them up as human-body quality passes.

Fixed character dimensions/channels, independent counts, overall routes, actual support/occlusion, and rigid body prop events still need to be checked; record pass/fail/unobservable, observation method, frame evidence, and issues according to the actual results. Rigify environment/model selection entries are recorded with not_applicable and a fixed bold reason, without pretending that installation, metarig, control chains, or joint calibration were performed. Do not fill the verification record with anatomical numerical reports that were never run.

### Final verification and completion conditions

Formal delivery confirms from the actual render logs that all formal frames came from Cycles; reopen scene.blend to check Blender4.5.3, Cycles, original size 100%, 24 fps, camera, frame range, real animation, all scene branches, fixed character channels, and assets. Fully decode clay.mp4 and verify H.264/yuv420p, no audio track, N frames, and relative PTS i/24 (i=0…N−1). Record the actual environment, commands, decoding results, and the scope of the original-pixel inspection.

complete must simultaneously satisfy technical delivery, all of this level's observable quality requirements, and an independent accepted review consistent with the final version; it does not equal strict physical certification, nor does it prove that the SEMANTIC_ONLY motion has been achieved. When cinematography, headcount, routes, rigid body states, or causality fail, it cannot be labeled a qualified V2V reference; when key representations are missing and the result is unobservable, this must be disclosed and a stronger reference/representation plan decided, rather than claiming a pass by deleting events or changing the denominator. When necessary processes remain unchecked or obvious problems remain, keep needs_revision/incomplete, save the buildable version and existing frames, and continue fixing.

## V2V five-part Prompt (text handoff; do not call the generation interface in this task)

### Final film goal

Restore the continuous single-person freestyle basketball, preserving the original close-to-body fast rhythm, natural torso coordination, clear short tosses, and rolls along the arms and shoulders/neck.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

One person, one ball, no shooting/ground dribbling/passing to others; all 27 windows and hand and foot counts, the camera pulling back handheld, the ball diameter, every control transition, and the right arm continuing to control the ball at the end of the clip.

### Permitted reconstruction

Reconstruct natural human bodies, limb poses, gait, precise contacts, skin, clothing and hair, soft objects, scene materials, and physical lighting; do not inherit proxy shapes or gliding poses. Reconstruction must obey the established headcount, identities, macro paths, cinematography, and causality; it must not invent motions out of nothing or alter the final state; key events that require stronger motion references are verified separately.

### Single timeline and sound

Use all the precise windows, cut points, intra-segment beats, and final states of the single timeline above; do not write a second shotlist between segments, and do not delete short events or compress the story to fit API limits. Sound is ignored, and no facts are supplemented based on sound; the formal clay-model video has no audio track; this handoff adds no dialogue, music, or sound effects, and does not trigger upload/generation.

## Query Global Quality and Consistency Requirements

Take the level of detail, representation method, permitted range of motion, scene content, and timing currently specified by this query as authoritative; within the established scope of expression, maintain the plausibility and consistency of structure, space, motion, interaction, and state changes, and proactively find and correct unintended errors introduced during production.

**This guidance does not raise the target level of detail. The simplifications, merges, omissions, fixed shapes, and motion restrictions specified in the main text are all production boundaries; a model must not be judged unqualified for lacking structures, appearances, or local motions that are explicitly omitted, and these must not be added back in order to satisfy wording such as "complete, natural, realistic, physically plausible." Whether each requirement applies is determined by the content the current query needs to express; the scope of inspection must not be narrowed on one's own by failing to build structures that should exist or by omitting necessary motions.**

The specific cases below are all non-exhaustive, guiding examples meant to illustrate problem types and approaches to identifying them. The corresponding principles should be generalized to other related problems within the current scope of expression; do not check only the listed phenomena, and do not add objects, parts, motions, or simulation tasks in order to cover the examples.

Stylization, special physical effects, intentional jumps explicitly required by the main text, as well as content that retains only semantics without requiring geometric demonstration, are handled as specified. Simplification must not change the entity correspondences, spatial relationships, key events, timing, and final states that must be preserved; do not rewrite these on your own because of representation limitations.

### 1. Plausible Geometry and Spatial Relationships

Maintain the proportions, entity boundaries, connections, containment, support, passage, and occlusion relationships required by the current representation, and avoid unintended interpenetration, self-intersection, penetration, or geometric anomalies that break these relationships. For example, an object entering an entity that should block it, passing through a closed boundary during motion, or sinking into a support surface for no reason are all problems to be identified on this basis. Normal occlusion, passing through holes, container containment, and reasonable overlaps needed to compose the same model are not directly judged as interpenetration. Inspection centers on the spatial relationships the task requires and does not require filling in the full thickness, internal structure, or surface detail of the real object for this purpose.

### 2. Consistent Structure and Mode of Movement

The model's composition, connections, relative relationships, and mode of movement should conform to the main text, keeping the structures that need to be expressed self-consistent during motion. For joints, moving parts, or deformations that the task requires to be retained, check whether their direction, range, and coordination are reasonable. For example, an existing moving part bending backward at a joint incorrectly, twisting abnormally, or becoming disconnected are possible manifestations of this type of problem. The basis for judgment is the structure of the represented object and the current representation method; do not uniformly apply human-body rules, and do not infer from the complete construction of the real object which parts the model must have. Explicitly omitted parts and local motions need not be built.

### 3. Coherent Motion and Timing

Within the permitted range of overall or local motion, maintain the coherence of path, orientation, speed changes, arrival, dwelling, departure, and the order of actions, so that motion is consistent with the specified events and timing. For example, unintended teleporting, jitter, sudden flips, interpolation overshoot, or errors in joining multiple motion phases are only some of the manifestations to watch for. Local coordinated motion required by the main text should be completed; gaits, pose changes, or secondary motion that the main text permits to be omitted are not added for "lack of naturalness." Preserve the specified degrees of freedom of motion, shape restrictions, and intentional discontinuous changes.

### 4. Credible Contact, Support, and Interaction

Following the agreed method of expression, make the interaction participants, objects, preconditions, positions and reachability, trigger timing, process of change, and results mutually consistent. Contact, support, attachment, or separation relationships that need to be expressed should hold in the corresponding phases. For example, a consequence being triggered before an object reaches the point of action, an associated object drifting for no reason, or a state reversing on its own after an action is completed can all serve as clues for identifying interaction mismatches. When interaction is expressed through position, orientation, or object state changes, check these relationships and their causal order; omitted fine contact areas or force-applying structures are not required to be made into visible geometry. Necessary passages, support, and motion clearance must still hold.

### 5. Plausible Macro Motion and Physical Causality

In the motions and interactions the current representation needs to present, maintain macro physical logic consistent with the situation. Changes in motion state should match the existing actions, drives, or constraint relationships; the support, falling, sliding, rolling, collision, bouncing, or deformation expressed should be consistent throughout at the scale at which they are expressed. Gravity, inertia, friction, direction of force, energy changes, and so on can be used to judge whether the relevant motion is reasonable; this guidance does not additionally require precise reproduction of real mass distribution, material parameters, local forces, or the complete dynamic process.

For example, an object's motion clearly conflicting with established constraints, bouncing higher and higher repeatedly without a corresponding energy source, or rotation and forward motion mismatching during pure rolling are all guiding examples, and other applicable physical contradictions should be identified on this basis. A collision may cause rapid velocity changes accompanied by energy dissipation; the impact required by the event must not be eliminated for the sake of smoothness, nor are all collisions required to conserve mechanical energy.

The cause of an action may be expressed through the participants, events, and state relationships specified in the main text, without modeling every power source or force-application process. Abstract motion used to express layout, overall staging, or action results is not judged erroneous for lacking a real driving structure; it must still conform to the specified causality, path, timing, and state relationships. Do not equate the shape of a simplified model with the physical construction of the real entity, and do not add parts, degrees of freedom of motion, material details, or simulation tasks in pursuit of a complete physical explanation.

### 6. Stable Identity, Shape, and State

Before and after motion, turning, occlusion, entering/exiting the frame, and camera changes, objects should maintain the specified correspondences of identity, count, ownership, shape, and state; appearance attributes that need to be retained should also be stable, and justified changes occur as described. For example, entities appearing or disappearing for no reason, drift in shape or scale, confused attachment relationships, and unjustified state jumps are some of the manifestations of temporal consistency failure. Judge based on the attributes that should be retained in the current representation; do not require an appearance upgrade because simple shapes, uniform materials, or omitted textures are used. Distinguish changes in the object itself from on-screen changes caused by camera movement, perspective, or time handling explicitly specified in the main text.

### 7. Check the Complete Result According to the Principles

Apply the above principles to the complete animation and its transitional processes, checking the actual result against the relationships the current representation must achieve. For example, motion transitions, the moments before and after interaction triggers, occlusion changes, and shot transitions are situations that may need focused inspection, not a fixed or complete checklist. Passing must not be judged solely from a few key states or a single still frame; intermediate processes should be checked, and inspection should be extended to related segments based on the problems found.

Corrections should be completed within the established level of detail and permitted scope, and the affected parts should be rechecked. Problems must not be circumvented through additions beyond the target level of detail, unauthorized changes to specified content or shots, extra occlusion, or similar means. Record separately production errors, details explicitly not required to be expressed, content that the representation method itself cannot express, and parts not yet confirmed; do not count specified omissions as defects, and do not claim unexpressed or unchecked content as verified. Truthfully record necessary requirements that cannot be reconciled; do not resolve them by changing the level of detail or deleting events.
