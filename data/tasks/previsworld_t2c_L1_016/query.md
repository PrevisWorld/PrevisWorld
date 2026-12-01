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

# Q0｜case_0016｜Three-person woodland weapon clash, flying-stone causality, and an unresolved continued fight

## Case Specifications

CASE_ID: case_0016. Software Blender 4.5.3 LTS; formal render engine Cycles. Resolution 1280×720, output scale 100%; constant 24 fps, fps_base=1. Content duration T=30 seconds; N=max(1,round(T×24))=720, formal frames are 1–720; actual duration N/24=30 seconds, duration quantization difference N/24−T=0 seconds. The start time of frame k is (k−1)/24 seconds, and the start time of the final frame is 719/24 seconds; 30 seconds is the content end point, with no extra frame added, preserving the 1/24-second interval between the final frame and the end point.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

Required characters: H01 the independent sword-wielder and H02/H03 the same-side saber-wielders, each 1 fixed headless, limbless coarse body, for a total of 3 people; there is no fourth person. Implementation sizes are 0.54×0.38×1.80m, 0.46×0.32×1.74m, and 0.52×0.36×1.76m respectively, keeping their statures close, with H01 slightly taller; the values are unmeasured.

Independent rigid bodies: P01 long sword, P02 H02 saber, and P03 H03 saber, 1 slender low-poly convex body each; the long sword and the two sabers are never merged. P04 H03 the bow carried on the back is 1 coarse elongated convex body, and P05 the quiver arrow bundle is 1 coarse body; both occupy space on H03's back; no string, strap, individual arrows, or fletching are built; the number of arrows is unknown, so the bundle semantics are kept, and nothing is shot. The three weapons preserve their length differences, tip directions, and grip-area references, without building fine guard carvings or assembling hands from weapons.

P06 the loose stone pile is implemented as 1 low static pile base plus 3 separable coarse angular stones; the three stones differ in size, with an implemented maximum diameter of 0.12/0.18/0.23m; the source shows only a few visible main pieces, and this count is an implementation choice. They are already in the pile at 0–24.08 seconds and at 24.08–24.24 seconds detach and fly out from their real resting points; they cannot appear out of nowhere. P07 the fire ring is 1 low ring body that preserves an actual empty region at the center, and P08 the tree trunk is 1 fixed coarse column including the necessary root support volume. The site is 1 continuous ground with low height differences; other trees retain only merged boundaries where they genuinely occlude the frame, without leaf-by-leaf or root-by-root modeling.

The basis for more than one P06 is that at 24.08–25.92 seconds the sword first touches the pile, and different flying stones separate and sweep past H03 one after another; a single solid block could not express this causality. Brief sparks are implemented each time as 2 fixed-size tiny non-emissive convex bodies that appear only in the specified time window and quickly vanish; the dust kick-up is implemented as 3 fixed-size low-poly semi-transparent volume particles rising and dispersing, without cloth pieces, textures, or volumetric scattering. The flames retain only a small amount of orange state/patch semantics at the center of P07, without simulating combustion. Clothing pieces, hair, armor, crowns and hats, face masks, accessories, and bindings have zero geometry.

## Macro Path and Rigid-Body Execution Scope

The three people keep a shared ground and continuous relative positions; H02 first leaps in from in front of H03 toward H01, and H03 follows from another high/low line, the two attackers alternating rather than duplicating each other. H01 responds with short advances/retreats and direction changes; at 10.16–10.72 seconds leaps backward to the back/left edge of P07, and the cut at 10.52 seconds is still the same flight; H02/H03 circles around the fire ring from the right in pursuit. At 20.76–22.32 seconds H03 approaches H02, the left hand gripping the left wrist to assist her lateral flying sweep, released before 22.32; the center path of H03's ground-roll counterattack is preserved, but the proxy is not flipped over. H01 rises backward and upward at 23.24–24.64 seconds and then descends; the tip of P01 reaches P06 at 23.76–24.08, withdraws the tip at 24.08–24.24 bringing out 3 flying stones, which at 24.64–25.92 sweep past beside H03's head and shoulders. H02, at 27.24–28.48 seconds, moves backward and upward near P08 and then returns upright to take position, leaps forward toward the camera /H01 at 28.48–29.08, and continues fighting at close range at 29.08–30. Although H03 leaves the frame in the final segment, it remains upright with its equipment intact.

Each weapon separately records its rigid world position/orientation and control relationship; P01 is always H01 right-hand controlled, with a semantic two-handed joint grip on the hilt when necessary; P02/P03 are always each right-hand controlled, with no hand switching, no release, and no breaking. The source's blade lines in each segment, the moments of intersection, retraction, and separation must actually be executed, even though the human bodies have no hands. Sparks appear only at 3.20, 4.40, 5.40, 6.24, 7.04, 9.96 seconds and at the source's blade crossing within 12.16–12.40 seconds; for the latter, the implementation takes 12.32 seconds, with each spark lifetime of 1/12 seconds as an unmeasured short-duration choice; do not add sparks to every close approach. For the flying stones, the sword tip first reaches position and then the stones detach; this cannot be taken as injuring anyone or smashing them. Characters' inversion/leaning back/leg kicks/palm blocks, wrist grips, and boots braced against the tree are semantic and unobservable; only character location /yaw is allowed, with no toppling or scaling.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Subject Scope, Space, and Camera

The frame is 1280×720, retaining black letterbox bars of roughly 87 pixels at the top and roughly 88 pixels at the bottom; action stays in the middle active area, and the black bars are not treated as three-dimensional objects. Cinematography follows the timeline's close-ups, medium close shots, low wide shots, and sword-draw tracking; at 17.52 seconds switch to a lower, wider angle without changing the lighting style or character scale.

The explicit cut points are 0.120, 1.280, 1.880, 2.440, 2.960, 4.240, 8.120, 9.640, 10.520, 11.960, 13.440, 15.320, 17.520, 20.760, 21.560, 22.920, 24.640, 25.920, 27.240, 29.080, 29.880 seconds; the new shot size/direction at each time point follows the corresponding time window, and other time headings add no new cuts. The close reverse shot at about 14.08 seconds can only be located within 14.04–14.24 seconds; the implementation chooses to cut at 14.083333333333… seconds (frame 339) and records this as a choice, not falsely claiming it as an exact observation.

The 0–0.12 second H01 face close-up, the 0.12–1.28 second H02 face close shot, the 1.28–1.88 second boot insert, the 20.76–21.56 second close shot of the hand gripping the wrist, and the 22.92–23.24 second tight shot of abdomen/chest/boot/palm all keep their original framing; with no head/hand/boot proxies, this local evidence cannot be provided, and the whole human-body block is not forced into these local frames. The three characters' identities, sides, and established positions are not swapped by reverse shots; changes in character size are achieved with a real camera and forward movement.

The ground maintains its main uneven height differences, with the P06 loose-stone area, the P07 low fire ring, and the P08 tree trunk at three independent locations, plus necessary tree-trunk occlusion. Characters actually pass around all three; the fire ring and loose-stone area cannot be merged; do not expand with fallen-leaf, texture, or debris decoration or background tree arrays.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01 appears as an adult male, slightly taller, with a tall black crown/eye mask, black-gold and ivory-white long panels, and white gloves and boots; P01 belongs to his right hand. H02 appears as a slender woman with a round wide-brimmed hat, black-red armor and yellow long panels, a long braid, and black boots; P02 in her right hand. H03 is a sturdy adult with a lower black crown, red-gray-blue segmented panels, long black hair, and black boots; P03 in his right hand, carrying P04 bow and /P05 arrow bundle on the back. The necessary identity/clothing-hair color schemes and facial changes are all final-film brief only, with zero body/clothing/hair attachment geometry. The source has no fourth direct combatant, and no confirmable wounds or victory/defeat.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

The weapons each run as actual rigid bodies; real palm-and-finger wrapping of the hilt, two-handed joint grips, close-quarters blade evasion, H03's left hand gripping H02's left wrist, H01's left palm blocking the incoming boot, and so on keep their specific windows and control chains as SEMANTIC_ONLY, and are not replaced by weapons attached to human-body blocks. Side completion follows the source: at 1.28 seconds running is right first, left after; at 21.56 seconds H02 has the left leg extended and right knee bent; at 22.32 seconds H03 the left boot leads and the right follows; the brief brace near the tree at P08 is H02's left boot. None of these source choices are falsely claimed as measured. Leaps/inversions have wuxia hang-time rhythm; keep the macro flight but do not turn it into an ordinary jump or trim the time windows.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:00.120] H01's Opening Facial Pose

GEOMETRY: H01 in place, P01 right-hand controlled off-screen; keep the extreme close face framing; the headless body is not forced into frame; local evidence is missing.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

An extreme frontal close-up shows only the face, mesh veil, and the area under the crown of H01; the head is upright, the gaze is aimed at the opponent ahead, and the lips are slightly parted. The veil in front of the eyes preserves the face's visibility and clear thin-sheet boundaries. The neck and shoulders make only very small preparatory movements. The torso, feet, and sword are off-screen, leading into the later upright ready stance with the sword held low in the right hand; do not add a sword draw or a big stride. H02 and H03 do not yet enter this shot.

### [00:00.120–00:01.280] H02 reacts and starts moving

GEOMETRY: at 0.12 s cut to H02's face; the H02 center starts moving forward, P02 is off-screen and controlled by the right hand; do not add a blade draw.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a close-up of H02's face under the hat brim, the face turned toward where H01 is; the eyes gradually widen, and the lips first press together, then part slightly. The head juts slightly forward, and at the end the shoulders and chest start moving forward together. Strands of hair and the small braids at the side of the face first cling to the cheeks, then lag slightly backward. The right blade, below and off-screen, remains assigned to the right hand, and the left hand releases from its ready position in front of the waist; there is no confirmed process of drawing a blade from a scabbard. The feet are not in frame; the minimal bridge is both feet standing on the ground, with the pelvis moving forward into the running of the next segment.

### [00:01.280–00:01.880] H02 two alternating running supports

GEOMETRY: at 1.28 s keep the boot insert shot and the follow toward screen left; the H02 center advances over two steps; the feet are locally not visible and the proxy is insufficient.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a low position closely following the black boots; the boots advance quickly toward screen left, with the coat tail sweeping past the top edge of the frame. After the first boot swings forward, it contacts the ground and takes weight at about 1.44 s; the other leg bends at the knee and passes from behind, extends to the front at about 1.76 s, lands and takes weight at 1.84 s, and the previous foot then pushes off. The camera and motion blur hide the hip and heel roll, and the close-up by itself cannot identify which side is which; to connect to the frontal pose at 1.88 s, use the minimal mapping of right foot first, left foot second, and do not invent a clear toe/heel contact order. The chest and pelvis advance with the two steps; do not let both boots drag-slide on the ground at the same time.

### [00:01.880–00:02.440] H02 leaps up facing front, H03 follows

GEOMETRY: at 1.88 s a wider frontal shot; H02 truly moves up and forward toward the H01/ camera, H03 follows behind; P02/P03 each spread out to the right side.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a wider frontal shot, with H02 in front and H03 behind. H02 shifts the center of mass onto the just-landed left foot; the left knee briefly flexes, then extends to leave the ground, the right hip and knee lift forward and upward first, and after leaving the ground the left leg folds backward. The body leaps toward the camera/H01 direction, the chest opens, and the pelvis follows the advance. The right hand extends P02 from in front of the waist out to their own right side, the right elbow first bending, then opening; the empty left hand spreads to their own left side, palm and fingers loosely spread; the two arms must not remain clamped in front of the abdomen. The yellow panels and the black-and-red back panels flip open to both sides, and the long hair trails behind. H03, behind, simultaneously separates the right blade and the empty left hand from the front of the body and steps in to give chase; their feet are occluded by H02 and the garment hem, retaining only the short alternating steps needed to follow, and no extra kick is written in for them yet. Both figures' lines of sight point toward H01.

### [00:02.440–00:02.960] H01 raises the sword to meet the attack

GEOMETRY: at 2.44 s a H01 medium shot; P01 rises from the lower right along a diagonal arc into an upward diagonal block; H01 makes a small overall retreat.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a medium shot of H01 standing upright, with P01 initially on the right, pointing downward. Seeing the incoming attack, they raise the head, the chest and shoulders draw back, the right elbow bends, and the right hand carries the hilt up along the right side of the abdomen to the side of the chest, the sword tip tracing an upward diagonal arc; the left elbow lifts, and the white left palm rises from the side of the body to beside the chest/face, palm facing outward. The feet and the lower edge of the pelvis are occluded by the robes and the frame edge; only have the feet briefly spread for support, with knees slightly bent to absorb the backward lean, and do not treat the upper body as an independent hinge. By the end, an upward diagonal block has formed.

### [00:02.960–00:03.640] H02 flyby and first diagonal block

GEOMETRY: at 2.96 s cut to an oblique side view; H02 truly flies past H01's side and exits toward screen left; at 3.2 s P01/P02 meet with sparks, then separate; do not make a blade strike a body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a wider oblique side view; H02, back to the camera, flies past H01's side, both legs off the ground keeping their earlier bent fold, the right arm carrying P02 in a horizontal-diagonal sweep close to H01's head and chest. H01 leans far back, the pelvis staying near the support area of both feet, both knees appropriately bent, the right sword raised diagonally above the chest and face, the left palm still high. At about 3.20 s the two blades meet in front of H01's upper chest/head, with brief, short-lived warm-white small-particle sparks, then separate; H02's right hand continues past the point of intersection, and the body exits along the screen-left side rather than stopping to wait for the block. H01's head moves back out of the blade's line, the right wrist turns with the blade face, and the left hand does not grab the blade. H02's hair and coat tails trail past; the landing is off-screen and the specific order of the feet is unknown; only add a bent-knee landing on the nearest ground for the later re-entry, and it must not turn into continuous floating.

### [00:03.640–00:04.240] H01 squares back up, H03 enters high

GEOMETRY: H01 makes a small-range squaring-up/yaw adjustment, P01 rotates to near vertical; H03 enters from the upper right of the screen, P03 winds up by circling over the head, P04/P05 follows along.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 straightens the waist and back, the head still tracking the opponent; the right sword turns near vertical in front of the body, and the left palm guards the head in a high position. The white boots make small split-step adjustments at about 3.80–4.00 s, with the hem hiding where each foot lands; minimally, one foot bears weight while the other shifts briefly along the turning direction and then takes weight. H03 leaps/pounces in from the upper right of the screen, the right upper arm raised beside the head, elbow bent, P03 circling to above the head to wind up before slashing down, the left hand open for balance. The takeoff foot and the exact moment of leaving the ground are off-screen; keep the body's up-and-forward movement and the bent-leg silhouette. The quiver tilts with the back, and no additional bow-holder may appear; H02 completes the landing and turnaround from the previous flyby off-screen.

### [00:04.240–00:04.960] H03 blade falls, close low sweep past

GEOMETRY: at 4.24 s a close-up; P03 slashes down, /P01 rises to meet it, sparks at 4.4 s; H03 truly sweeps past low, but the fixed body does not fold at the hips; check the spacing.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut close to the exchange position. H03's right blade falls diagonally from overhead toward H01's chest and head, and H01's right sword rises to meet it; at about 4.40 s the blades meet with a very brief highlight/spark. H03 immediately bends the knees and folds at the hips, head and chest pressing down, turning sideways to sweep past very close to H01; the right blade returns to the side of the body with the right shoulder, and the left arm does not cross and lock with the right blade. H01's hilt returns to the side of the abdomen, the blade lowers from a high position to a horizontal-diagonal orientation in front of the waist, the chest and shoulders turn to follow H03, and the black-and-gold outer skirt spreads open. The two come close, but no blade striking a body is confirmed. H03's foot placement is hidden by the cut; bridge it by landing back on the ground into a low-stance turning step, and do not continue hanging in the air; H01 keeps a short ground transfer rather than locking both feet in place.

### [00:04.960–00:06.880] H02 consecutive high slashes and H01 turning block

GEOMETRY: H02 re-enters from screen left; P02 at 5.4 s diagonally downward and at 6.24 s horizontally-diagonally intersects P01, each time with a short spark; H03 moves along the periphery toward the left; do not add full jumps to the characters.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 turns past with their back and again faces H02, who is returning from screen left. At about 5.20 s H02 raises the right elbow high, drawing the blade overhead, and at 5.40 s slashes diagonally downward; H01 raises P01 to meet it diagonally, with a short spark at the blades, then immediately pulls away. H02 briefly bends one leg backward, the yellow skirt flaring outward; because of the foot occlusion, another full jump cannot be confirmed, so use the minimal action of one foot taking weight while the other is tucked up with the turning step and then lands back. At about 5.60 s H02's right hand drops past the front of the body, the chest turning back toward H01, the left hand open on the outside; H01 rotates the shoulders, with the sword following in front of the waist, and at 5.80 s temporarily blocks part of the other from view.

At 6.00–6.24 s H02 again cuts in horizontally-diagonally from a high position to face-chest height, and at 6.24 s the blades meet with a short flash; H01 bends the elbow, pulling the hilt toward the upper chest, the sword face pressing diagonally against the incoming blade, the pelvis turning with the direction rather than staying rigid. At 6.48 s H02's right hand returns beside the shoulder, and at 6.72 s it rises overhead again, the left arm balancing outside the chest. H01's left hand participates in guarding between a point near the right wrist/hilt and the front of the chest; when both hands are on the hilt, they must actually connect before separating again. The feet are hidden by the medium shot; both sides use short alternating supports to move with the advances and retreats, the specific footfalls are unknowable, and no series of big jumps should be added. H03 circles on the outside toward screen left, preparing to cut in again, with the items carried on the back retained on the person.

### [00:06.880–00:08.120] H03 low-line thrust forcing H01 to bend down

GEOMETRY: H03 moves forward from the left; at 7.04 s P03/P01 intersect on a low line with sparks; H02 exits toward the right; the posture of H01 as its center passes forward along a low line is partially unobservable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H03 quickly leaps/strides in from the far left of the screen, the right hand pointing P03 at H01; at about 7.04 s it intersects H01's downward-diagonal defensive line and bursts into a short spark. H01 holds the hilt with both hands, raised at the upper right beside the head, the sword tip slanting toward the lower left of the screen; this is explicitly a blade attack, the legs are mostly out of frame, and it must not be filled in as a kick hitting H01. H02 retreats toward screen right, the right blade withdrawn high, preserving her exit path.

At 7.12–7.68 s H03 lands close, then folds at the hips and turns the shoulders, the right blade sweeping from the side of the body across the chest, the left forearm guarding the other side; the quiver turns from fairly horizontal to near vertical as the body bends down. H01 first lets the right sword pass the waist to the outer shoulder, then bends the elbow to retract it, both knees bent, the head, neck, and upper chest pressing down together. At 7.92–8.08 s H03's blade passes horizontally above H01, and H01 lowers the body forward to pass through the blade's line, the left hand open for balance. The footfalls cannot be clearly counted because of the close-up; only add one short weight shift after H03 lands and one low forward step by H01, and do not let the two figures' chests and shoulders pass through each other.

### [00:08.120–00:09.640] H01 passes through low, the two attackers regroup

GEOMETRY: at 8.12 s cut to a tracking shot; H01 truly steps forward and passes through; H03 chases, turns, and takes a low position; at 9.28 s H02 joins at the side-front; the character count remains 3.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a side tracking shot; H01 keeps the hips folded and the body low while passing forward, the right sword extended low along their own right side, the empty left palm facing outward, then the chest lifts slightly; the root moves through with short forward steps rather than merely bending over while standing under the blade. H03 chases and turns, back to the camera at 8.56 s and turning to face front/side at 8.80 s, the blue lower hem and the bow case carried on the back swinging past around the waist and shoulders with a lag. By 9.04 s the boots land in a wider low stance, knees bent, pelvis low, the right blade lowered at their own right side, the left arm open; around contact, the order of the left and right feet is hidden by crossing garment panels, so production uses the minimal bridge of the right foot taking weight first and the left foot opening outward to fill in; once settled, both feet do not drift.

At about 9.28 s H02 joins from screen left, standing at H03's side-front; at 9.52–9.60 s both turn their heads and chests toward H01, each drawing the right blade back in front of the waist/shoulder, the left hand empty and ready to guard, with the feet making the necessary orientation adjustments. Do not mistakenly assemble H02's hat and yellow panels with H03's back-carried bow into a fourth person. H01 moves to the position for meeting the attack in the next close-up, still holding P01 in the right hand.

### [00:09.640–00:10.080] Three blades converge in front of H01's chest

GEOMETRY: at 9.64 s cut to a H01 medium close-up; P01 near vertical and P02/P03 from both sides meet at 9.96 s, then separate; the three blades must never weld together.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a medium close-up of H01, the right hand gripping the hilt high near the right temple, the P01 blade pointing down near vertical, the blade face standing in front of the face and chest. H02 and H03 push their respective right blades into this defensive line from both sides of the frame, their shoulders and elbows first spreading, then briefly retracting at contact; at about 9.96 s the incoming blades from both sides intersect P01, with very brief bright sparks. H01's chest and shoulders draw back slightly, the knees bent to bear weight; the left hand may briefly steady beside the hilt, then opens, ready to withdraw. The weapons press against each other, then separate; they must not penetrate the face, nor should the three weapons be welded into a single object.

### [00:10.080–00:11.040] H01 leaps backward over the edge of the ring of fire and lands

GEOMETRY: H01 genuinely moves backward and upward over the back/left edge of P07; at 10.52 seconds cut to a wide shot without restarting the jump; foot-landing order is recorded only as semantics: the right foot lands first before 10.92 seconds, and the left foot has subsequently landed by 11.04 seconds; H02/H03 circle around on the screen right in pursuit.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 releases the left hand and opens both arms to the sides; the right hand carries the sword toward the body's own right side, and the left palm turns outward; the pelvis moves backward and upward from a brief bent-knee support, the left hip flexes and the left knee lifts high, the right leg stays lower, and the right boot hangs. The exact push-off foot is occluded by the robe; at minimum, transition from two-footed preparation to leaving the ground, and do not add a kick at the opponents here. From 10.16–10.72 seconds the body floats backward over the back/left edge of P07; at 10.52 seconds cut to a wider oblique side view, keeping the same flight rather than starting another jump. The hem spreads outward, the torso leans slightly back, and the eyes remain on the two pursuers; the boots are not confirmed to step on the fire or kick the stone ring.

At about 10.80 seconds the right boot approaches the dirt surface; before 10.92 seconds the right foot lands first, the right knee absorbs and takes the weight, and the left foot lowers from the knee-lifted position, following down by 11.04 seconds to form the next support. H02 and H03 chase in from beside the stone ring on the screen right, right-hand sabers forward/down, ready to attack, each circling around the stone circle with alternating running steps without passing through the fire circle; for the short steps where the boots are hidden by the hems in the long shot, take only the shortest path. The flames remain inside the stone circle and do not set any clothing on fire.

### [00:11.040–00:11.960] H01 retreats in short steps while the two alternate front and back positions

GEOMETRY: H01 genuinely retreats along the screen left; H02 and H03 approach, alternating front and back; each of the three blades recovers, raises, and blocks, away from the fire circle.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

After landing, H01 retreats along the screen left, knees softly bent, the pelvis translating with short alternating steps; the right sword goes from a diagonal upper block to overhead, then back in front of the body; the left hand joins the hilt when needed. H02 is first between H01 and H03, the right saber attacking forward-upward and then withdrawing, the left arm opened outward; H03 then steps into the nearer foreground with the right saber raised, while H02 circles around to its rear side, looking to cut in from the other side. The three figures' steps are short and continuous; the feet are occluded by the hems, so no exact count of left/right steps is assigned; a step changes only after the foot has landed and taken weight, and the closing pursuit must be shown through genuine root displacement. The distance between the figures and the fire circle gradually widens, and the clothing and armor gain no new damage.

### [00:11.960–00:13.440] H01 changes direction continuously between blades coming from both sides

GEOMETRY: at 11.96 seconds a medium shot, H03 on the left and /H02 on the right flanking H01; P01 high-low direction changes, brief sparks at the blade clash within 12.16–12.4; the figures' small direction changes use genuine yaw.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a frontal medium shot, with H03's back and quiver on the left side of the frame and H02 on the right, closing in on H01 from both sides. H01 grips P01 with both hands: at 11.96 seconds the hilt is drawn in at the body's own right waist; during 12.16–12.40 seconds, as the pelvis, chest, and shoulders turn, it rises to the body's own upper left/beside the head, and the blades meet with brief sparks; at 12.64 seconds both elbows draw in again, bringing the hilt and blade line back to the lower right; at 12.88 seconds, meeting a saber coming in horizontally, the head and chest lower so that it passes overhead, with the sword still protecting in front of the body. H02's right saber moves in and out from high to horizontal with the right shoulder, the left hand open outside the chest; H03's right saber enters in turn from the opposite side and must not occupy the same body space as H02 at the same time.

At 13.12 seconds H01 turns to face away, both hands carrying the sword around the shoulder, the root following the pelvis's rotation with small step changes; at 13.36 seconds the knees bend and the hips fold more deeply, the head sinking below the blade line. Both shoulders turn with the chest; it must not be only a twist of the neck; the feet are not in the medium shot, so use the minimal ground transition in which, at each direction change, one foot takes the weight while the other makes a short shift; the specific order is unknown. The wide pauldrons do not penetrate the neck; the white and black hems keep sweeping after the turn and then drop down.

### [00:13.440–00:14.240] Ducking under H02's horizontal saber and meeting H03

GEOMETRY: at 13.44 seconds the reverse angle; H02's horizontal saber passes above H01, then exits toward the screen right; implement the cut to a closer reverse shot at 14.083333 seconds; H01's low posture from the source must not be represented by a toppling block.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to the reverse position. H01 still has the head lowered and the back bent; H02's right arm carries P02 sweeping horizontally above that figure's head and back; her chest and shoulders turn with the blade line, the left arm spread, and her body passes through toward the screen right via short steps, leaving the close-contact center of the two during 13.64–14.04 seconds. H03, behind, raises the right elbow overhead, preparing a downward cut, the left arm balancing. H01 does not suddenly stand upright with the cut; the low position is held first, with the right sword outside the body, then both knees extend slightly to raise the pelvis and chest, meeting H03's incoming saber by 14.24 seconds. At about 14.08 seconds turn to a closer reverse shot; because of the fast action, the cut point can only be constrained to within 14.04–14.24 seconds, and the nearest output frame within that range may be chosen. The footwork needs only short pivoting steps linking the low stance; do not add an airborne flip.

### [00:14.240–00:15.320] H01 and H03 trade high and low blocks at close range

GEOMETRY: P01 and P03 make close contact on the outside line at head height at 14.88 seconds, then separate; 15.12 P03 raises again; H02 continues along the periphery; no new jump/kick.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 raises the chest and shoulders to face H03, the right sword held diagonally across near the chest, the left hand assisting near the hilt. H03 presses forward, the right saber withdraws and then, at about 14.88 seconds, slashes horizontally at head height; H01 stands the flat of the sword upright to meet it, the wrist turning with the blade, the head moving slightly off the horizontal line. The two blades come close together and then each withdraws; at about 15.12 seconds H03 raises the right elbow again, the saber lifted high in preparation for the next downward cut, the left hand remaining outside. H01 turns the pelvis slightly, keeping the knees bendable, with minimal short weight shifts of both feet to maintain distance; the medium close-up contains no confirmable big jump or foot kick. H02 temporarily leaves the close-contact center and moves along the periphery to the foreground position of the next segment.

### [00:15.320–00:16.320] H02 attacks from the foreground, H03 follows with a horizontal sweep

GEOMETRY: at 15.32 seconds over H02's shoulder looking at H01; P02 15.52 attacks at close range; P01 drops back to the waist line; 16.16 P03 sweeps horizontally and the camera follows toward H03.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a view over H02's shoulder looking at H01. At about 15.52 seconds H02's right saber attacks at close range along a high/diagonal line; H01 turns the chest to meet P01 between the two, and they separate after coming close; at 15.76 seconds H01 lowers the two-handed sword to in front of the waist, and at 16.00 seconds bends the knees to go lower and slightly widens the support spacing. After the swing, H02 draws the right elbow back, the left hand open in front of and outside the body, the yellow sleeve and hair sweeping across in front of the camera. H03 closes in from behind her; at 16.16 seconds the right arm carries the saber in a horizontal sweeping strike, the left hand extended outward, the quiver on the back following the forward lean. The camera follows toward H03; when the ground is cropped out, bridge the transition with one foot landing firmly and the other adding a small step; H01's low posture must not consist only of a waist fold with the knees locked straight.

### [00:16.320–00:17.520] H03 ducks and turns, spreads the arms, then brings the saber back in front of the face

GEOMETRY: keep the close-up following H03; P03 in front of the face → side-rear → 17.28 back above the chest; the back bow/quiver attachment never breaks; the ducking and bared teeth are semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The close-up follows H03; at 16.32 seconds P03 crosses in front of their face, the right wrist keeping the blade horizontal; with the incoming force, during 16.56–16.80 seconds H03 bends the knees and folds the hips, the head and shoulders sinking and turning sideways, letting the oncoming horizontal blade line pass overhead. By 17.04 seconds the chest reaches forward, the torso very low, the left and right arms drawn apart to the sides, the right saber with the right arm at the side and toward the rear, the empty left palm open; at 17.28 seconds the right elbow bends again to bring the saber back above the lower face/chest, the left arm still extended for balance. At 17.48 seconds the mouth is visibly open with teeth bared, the hair sweeping across the face, and the quiver and bow recover with the back from tilted toward more upright. The feet are not in frame; use low, short pivoting steps to maintain the chest and back displacement; do not add a whirlwind kick; H01's opposing saber stays at the outer edge of H03's head and chest, and H02 continues the peripheral positioning off-screen.

### [00:17.520–00:18.400] High block in the low wide shot, then return to a horizontal guard

GEOMETRY: at 17.52 seconds low and wide, H01 on the left and H03 on the right; 17.76 P01/P03 clash in front above the head and then withdraw; 18.24 P01 horizontal guard at shoulder height; do not add sparks not described in the source.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a lower, wider shot, with H01 on the left of the frame and H03 on the right, keeping the background between the trees and the front/back layering of the two figures, with clear boundaries for the blades, hair, and pauldrons. H03 bends the knees moving forward, the right elbow raised high and then the saber coming down; H01 lifts the sword overhead, and at about 17.76 seconds the two blades cross in front above the head and then withdraw. At about 18.00 seconds H01 lowers the hilt back in front of the body; at 18.24 seconds the sword is held horizontally near shoulder height in guard, the chest facing H03; H03's body leans slightly back/turns away, the right saber withdrawn from the contact point, the left arm extended outward. The feet are partially visible amid the long garments and the low framing; each figure keeps one boot bearing weight while the other boot makes short repositioning steps, preserving the two figures' main colors, the geometry of the blue-and-white garment panels, and clear body silhouettes.

### [00:18.400–00:19.040] H01 completes one full turn toward its own left

GEOMETRY: H01 makes one continuous full-turn yaw toward its own left, 18.56 left side, /18.72 back, /18.88 front, /19.04 settles firmly; P01 follows the genuine turn around the outside of the chest and head.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

From a frontal posture, H01 turns continuously toward its own left: at about 18.56 seconds it shows its left side, at 18.72 seconds its back is to the camera, at 18.88 seconds it faces forward again, and by 19.04 seconds it settles firmly into a wide stance. This is a continued rotation in the same direction, not swaying back and forth between front and back. The left foot is the more stable pivot, and the boot is allowed to change orientation following the pelvis; the right foot moves around to the other side and plants firmly around 19.04 seconds; the robe covers part of the soles, so the exact foot placement is only minimally and coherently completed. The right sword/two-handed hilt passes around in front of the head and chest with the shoulders and must not stay fixed in a world direction, twisting the arms backward. The long black-and-gold hem and ivory-white panels swing open and keep chasing the turn; H03 bends and circles around on the periphery, keeping space between the right saber and the body, and the bow and quiver on the back do not penetrate H01.

### [00:19.040–00:20.760] H03 attacks again on a low line and turns toward the companion

GEOMETRY: H03 circles in close on a low line, P03 attacks at the waist line, /P01 intercepts it back; 20.16 pass each other, H01 exits the close shot to the left, H03 moves closer to H02.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H03 circles low beside H01; during 19.20–19.44 seconds the knees bend, the chest presses forward, and the right saber cuts horizontally at a lower waist line; H01 bends the elbow, moves the right sword down to block the outside path, then turns the wrist upward, restoring a shoulder-height horizontal guard line at 19.92 seconds. H03's right saber follows the momentum of the swing from the front back to its own right side, the left hand balancing on the other side; the bow on the back must not substitute for the saber in hand. At 20.16 seconds the two turn in succession and pass each other, passing with short steps rather than their bodies passing through each other; H01 exits the close shot toward the left side of the frame.

During 20.40–20.68 seconds the camera follows H03 down into a low, forward-leaning posture; he bends his knees, his pelvis lowers, his head turns toward where H02 is coming from, his left hand prepares to reach out, and the right saber stays on the outside. The legs and feet are partially blocked by garment panels and the frame edge; add only one ground weight shift moving closer to H02; H02 approaches from the side to within reach of his left hand, the right saber kept away from the wrist being grasped.

### [00:20.760–00:21.560] H03 grabs H02's wrist and lowers the pivot point

GEOMETRY: at 20.76 seconds cut to the hands, H03/H02 approaching and continuously holding a low position; the left-hand grip on the left wrist relies on a handless structure, and the two bodies must not be welded together or interpenetrate.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut close on the hands: H03's black-gloved hand wraps around H02's wrist at the outer end of the gold bracer, near the fingerless glove; this is a genuine wrist-grip contact. Following the continuity that both always hold their sabers in their right hands, this is specified as H03's left hand gripping H02's left wrist; the thumb's pressing surface and the local side are occluded, so this anatomical pairing is a minimal completion; do not interlace the fingers. Once contact is established, the fingers and palm encircle the wrist; during 20.92–21.44 seconds H03's left arm pulls apart and turns outward with the chest and pelvis, and H02's left shoulder opens accordingly; the wrist does not slip out of the grip zone, and both forearms keep reachable lengths.

H03 simultaneously squats into a wide support, the right knee more bent and the left leg extended outward; seen from behind, the left leg spreads toward the left of the frame; both boots stay on the ground providing support, the center of gravity turning low with the pelvis. H02 first bends its own legs to help push up, the body rising from the companion's side-rear, the right-hand saber pointing downward and placed on the outside; it must not simultaneously grab the companion or cut through the wrist-grip point. The positioning needed for the wider shot at the end is established continuously through this wrist grip and the footing.

### [00:21.560–00:22.320] Wrist-grip-assisted lateral flying sweep and release

GEOMETRY: at 21.56 seconds a wide shot, H01 on the left and H03 on the right front; H02 genuinely rises and sweeps laterally, then leaves toward the right; release before 22.32; the wrist-grip/kick-to-upper-chest contact is not proven by means of a fixed body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a wide shot: H01 on the left, H03 crouching low at front right, H02 leaping up from behind his side. At 21.68–21.80 seconds H02's pelvis rises, both knees tuck, and the chest turns toward H01, the left wrist still controlled by H03's left hand; H03 drives the arm via both feet and a low pelvic rotation, rather than stretching the arm indefinitely. At 21.92–22.16 seconds H02's body is nearly horizontal, one boot extended toward H01's upper chest/front of shoulder, the other leg bent high; the specific leg sides cannot be clearly seen in the perspective overlap, so it is executed as the minimal mapping of left leg extended, right knee bent. Her right-hand blade stays on the outside, pointing downward/away from the two, and her hair and yellow tail spread out behind the flight.

H01 leans back at the waist and chest, head withdrawn, left elbow bent and raised, left forearm and palm guarding the upper chest in front of the incoming boot, right-hand sword held low on the right side; the boot and forearm overlap, with no confirmation of injury or a kick to the head. H02 flies past in front of H01 along the original horizontal trajectory and exits screen right; H03's left hand then releases; the release is occluded by body and hair, limited to having completed by 22.32 seconds, without claiming any exact sub-frame. H01 and H03 still have feet on the ground; H02 is still in the air, and the landing is not within this shot's visible range.

### [00:22.320–00:22.920] H03 Turns from a Blade-Evading Ground Roll to an Upward Two-Leg Thrust

GEOMETRY: keep H03's real center path of moving low to the right and then countering upward; the proxy is not toppled, P03 circles outside the body and P04/P05 is retained, H02 exits the shot on the right.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 exits screen right, left wrist now free, right blade kept with the body; her subsequent landing uses only a brief off-screen landing to link to the next standing. H01's right hand sweeps the sword horizontally at waist/abdomen height, chest and pelvis turning with the blade direction, left palm returning in front of the body. H03 first ducks the head and hunches the shoulders to avoid the blade line, and at about 22.40–22.56 seconds rolls to the ground toward screen right; the minimal support chain is the just-released left palm briefly touching the ground, then the side of the hip and the shoulders/back contacting the ground in succession, the right-hand blade kept gripped and circling outside the body; the horizontal sword must not pass through H03 and then be explained as a knockdown.

At 22.64 seconds H03, supported on shoulders/back/back side, flexes both hips and tucks both knees to the chest, then thrusts both boots together upward toward H01's abdomen at screen left; at 22.76–22.88 seconds the torso is carried up with the legs, forming one continuous counterattack rolling and extending upward from the ground. One boot is slightly ahead, the other follows; the garment panels and the cut hide which foot is which; execution chooses left boot leading, right boot after, as the minimal side completion, not expanded into multiple independent kicks. The back bow and quiver tilt with the shoulders/back but stay attached, avoiding obvious penetration between quiver and ground.

### [00:22.920–00:23.240] H01 Blocks the Boot with the Left Palm and Prepares a Back Flip

GEOMETRY: 22.92 seconds low tight shot at abdomen/chest, H01 P01 right-hand controlled, near vertical; 23.00–23.08 left palm blocking the boot /23.16 separation/contact is semantic and unobservable; no false two-handed sword relation.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a low tight shot near H01's abdomen and chest; at about 23.00–23.08 seconds a black boot reaches the front of his abdomen, H01's white left palm/forearm actually blocks the boot face in front of the body, left elbow bent to receive it, chest and head continuing to move back and up. The right hand keeps gripping P01 throughout, hilt high, blade standing downward at the front side of the body; it must not be drawn as a two-handed sword grip while the left hand blocks the boot. H03's two legs pass this contact zone in succession, the specific leg sides following the previous segment's minimal choice; do not add a sword striking him. At 23.16 seconds the boot leaves the left hand, H01 the left palm opens and returns before the chest; at 23.24 seconds both arms rise together with the sword, knees and pelvis entering preparation for leaping back and upward. H03's subsequent recovery from the ground is cut away; at 24.64 seconds he is seen standing upright again; add only one shortest side roll, leg tuck, and weight-taking on both feet to rise, with no added injury pause or equipment falling off.

### [00:23.240–00:24.640] H01 Inverts, Points the Sword, Flicks Up Loose Stones, and Descends

GEOMETRY: H01 rises back and upward then descends, but the proxy is not inverted; P01 tip 23.76–24.08 presses P06 → 24.08–24.24 withdraws; 3 stones in the original pile detach in sequence, dust particles follow, P07 is not moved.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 changes from weight-bearing bent knees to a back-upward leap; the specific first foot to leave the ground is invisible under the clothing, so a short two-footed charge-and-takeoff is used as the minimal completion. At 23.40 seconds the torso leans back and flips over; at 23.56 seconds the white boots rise above the body, pelvis high, head low; garment panels unfurl with the flip and then hang downward; it must not be just the head and shoulders inverted while both feet still stand on the ground. The right hand keeps the same P01, arm extending downward, sword tip pointing toward P06; at about 23.76–24.08 seconds the sword tip presses against the loose stones/soil surface, the blade, right hand, elbow, shoulder, and inverted body forming a continuous support relation. The upper parts of the legs are cropped, which is no basis for adding extra somersault rotations; keep only the visible feet-high head-low pose and the pelvic path transitioning forward and back. The left arm balances outside the body; a left palm on the ground is not confirmed.

At 24.08–24.24 seconds the right arm and sword withdraw from the landing point, dragging the tip across the loose stones; the pile is locally disturbed, and a few angular stones and fine dust fly up, toward the camera and screen right; the sword tip must reach position first, then the stones detach and dust rises; stones do not appear out of thin air. After the sword leaves the ground H01 continues the same rotation descent; at 24.40–24.56 seconds both arms open and the hem falls. Foot contact occurs at the cut or off-screen, with side and exact landing point unknown; from the descending pose, take a two-footed successive weight-bearing on the nearest ground, linking to the later standing H01, with no added roll. P07 and P06 are not forcibly joined into the same destroyed fire ring.

### [00:24.640–00:25.920] Flying Stones Pass H03, H03 Leans Back to Evade and Looks Back

GEOMETRY: 24.64 seconds H03 close shot, 3 P06 stones skim past head and shoulders from front left and continue arcing out of frame; P03 raises face-side protection; do not claim a hit/smashing based on overlap; H01/H02 off-screen state continues.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a medium close shot of the already upright H03, P03 initially lower, left hand empty. A few gray-brown angular stones approach the head and shoulders one after another from the front left of the frame, some skimming past near the lens; at 24.88 seconds H03 raises the right elbow, bringing the blade up beside the face as cover, left arm away from the body for balance. At 25.04 seconds head and chest lean back to clear the path; at 25.20–25.36 seconds turns toward the back side following the stones to watch, hair and back quiver turning with the rotation, feet bearing weight with short front-back split steps; the detailed sequence of the feet, occluded by the frame, is unknown. The stones fly past beside/above the head; do not confirm the blade smashing a stone, tree impact, or a stone injuring the body.

At 25.52–25.84 seconds H03 turns back to face forward, eyes wide, mouth slightly open, right blade still in the right hand, bow, quiver, and arrows still intact. The flying stones each continue arcing out of frame, landing off-screen, with no additional returning attack created. H01 completes the previous segment's descent and landing off-screen; H02 has already recovered readiness near the tree; do not leave the two off-screen characters static and suspended waiting for the camera.

### [00:25.920–00:27.240] H02 Raises the Blade and Advances, H01 Forces Back with a Horizontal Sword

GEOMETRY: 25.92 seconds cut to H02 beside the tree, P02 raised high and pressing down; 26.8 H01 enters from right, P01 semantic two-handed horizontal sweep forcing back; H03 exits frame still upright with equipment intact.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a close shot of H02 beside the tree, mouth open showing teeth, brows and eyes tightened, head toward H01, long hair fluttering at the cheeks. The right wrist carries P02 past the forehead to above the head; at 26.12–26.32 seconds the right elbow is bent high; the empty left palm is open before the chest, palm and fingers facing outward. From 26.48 seconds the right blade falls from the high position and presses forward, shoulder leading the arm, pelvis following with a forward step, yellow panels lagging then catching up; the feet are outside the close shot, taking only the support needed for a short advancing step.

At 26.80 seconds H01 enters from screen right, both hands already jointly gripping P01; at 26.96–27.20 seconds, turning the chest to drive the hilt, sweeps horizontally at waist to chest height in front of H02; H02 withdraws the right blade to the body's side to keep space, chest and head preparing to give way backward, left hand still empty. The blade and sword in the two characters' hands keep their respective grip points; the close shot does not confirm any bodily injury. H03 does not enter the shot again after this, keeping the previous segment's upright, fully equipped state; do not arrange a fall off-screen.

### [00:27.240–00:28.480] H02 Leans Back into Inversion beside the Tree, Tucks Legs and Rights Herself

GEOMETRY: 27.24 seconds wider shot beside the tree, H02 center path back-upward/returning near the tree, P02 outside the body without switching hands; do not flip the single body upside down or use boot geometry, P08 fixed.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Cut to a wider position beside the tree; H01's horizontal sword line closes in in front of H02's chest and head. H02 first yields back with head and chest, arms spread, knees bent, pelvis moving back and upward; at 27.56 seconds both knees rise; at 27.72–28.16 seconds continues flipping backward to head-low feet-high. The right blade arcs on the outside with the right arm; it must not disappear or switch to the left hand; the hat strap holds the hat in place, hair hangs downward, the yellow cloth and black-red panels flip up with lag. Around the feet leaving the ground, they are partly occluded by the hem; use one short two-footed takeoff as the minimal link, without adding an extra action of a foot kicking the tree.

At 28.16–28.32 seconds both legs fold in close to the tree trunk, pelvis lowers, body turning from inverted to upright facing the camera; at 28.40 seconds head and hat appear, face toward forward-down; at 28.48 seconds forms a near-tree pose with both knees bent. The boots overlap the trunk, but a firmly pressed boot sole and the specific side cannot be independently seen clearly; to make the support executable, take only the minimal choice of the left boot briefly braced against the near-side tree surface and the right knee tucked high in front of the body, without claiming both boots push off the tree simultaneously. Neither hand grips the tree; the left hand balances, the right hand keeps the blade; the center-of-mass transfer connects from near the tree to the next segment's forward leap.

### [00:28.480–00:29.080] H02 leaps forward from beside the tree, blade tip approaching in strong perspective

GEOMETRY: H02 genuinely moves forward and upward from near P08 toward the camera /H01; the P02 tip points at the near lens and is foreshortened by perspective; over 28.8–29.04 it grows larger without scaling the blade/person.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

After the tucked-leg pose near the tree, H02 extends the supporting side during seconds 28.48–28.56 and leaves the vicinity of the tree, springing forward along the camera/H01 direction; the exact moment the aforementioned left boot leaves the tree is likewise occluded and is only constrained to lie between being near the tree and having clearly moved forward. The right knee stays tucked forward, the other leg bends up as it leaves, and neither foot slides along the ground. During seconds 28.64–28.72 the chest thrusts forward, the right shoulder drives out, and the right elbow extends; P02 is projected toward the camera along a forward, slightly transverse-diagonal path, the blade forming very strong perspective foreshortening; the left arm rises to the side, back, and up with the palm open, maintaining a task different from the sword hand. The hair and the long yellow strip trail backward, and the hat does not come off.

During seconds 28.80–29.04 the blade and upper body rapidly grow larger; the body still has a sense of moving forward off the ground, knees tucked below, and the landing is not within the visible range of this camera-approach segment. Do not widen the blade or directly scale the upper body to fill the frame; achieve this through real forward movement and camera perspective. H01 meets the attack in front, and H03 still does not enter the frame.

### [00:29.080–00:30.000] Close-quarters fighting continues, still undecided at the end

GEOMETRY: The 29.08 reverse shot and the over-the-back cut across 29.88 past H01 are retained; the real paths of P01/P02's low retract, upward lift, and return to a horizontal block continue; the attribution of the three people/three blades does not change; at second 30 there is no hit and no winner.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At second 29.08 cut to the reverse shot looking at H01; H02 sweeps in from the near foreground on the right, the right blade driving forward at H01's upper body in a combined sweep/thrust, the left arm continuously extended to the side, back, and up. H01 raises the sword with both hands from in front of the waist to chest/shoulder level to meet the outer blade line; between seconds 29.28, 29.48, 29.68, and 29.84 there are successive low retracts, upward lifts, and returns to a horizontal block; each is accomplished by a small pelvic turn with the chest and shoulders driving both elbows; the blades separate as soon as they come close, and H02's right wrist must not pass into H01's head. H02's chest stays facing H01, the right elbow switches between extending forward and bending back, and the right blade is not dropped; the feet are occluded in both close shots, and whether they touch the ground before second 30 cannot be confirmed. The root decelerates along the forward-sweeping trajectory as it approaches H01; only add, off-screen, the shortest support necessary for the near-ground continuation, and do not depict a confirmed two-footed landing stance.

At second 29.88 cut again past H01's back to look at H02; H02 faces him directly, the right weapon hand still in front, the left arm raised behind the body, while H01 keeps pressing forward and raising the defensive line. At second 29.96 it is still an intermediate pose mid-attack-and-defense; from the final output sample to second 30 only continue this brief momentum, without adding a hit, a victory or defeat, sheathing a blade, leaving, or striking a finishing pose. Clothing and hair still swing back with the advance and the arm swings, and the three weapons and H03's back-carried equipment each keep their last known attribution.

## END_STATE and REPRESENTATION_LIMITS

At second 30 it is still an intermediate pose in the close-quarters sweep/thrust and block between H01 and H02; whether H02 has landed is unknown, so no stable two-footed stance may be given. H03's last explicit state is upright with complete equipment; although no longer in frame, they still exist. P01/P02/P03 each keep their right-hand attribution, and P04/P05 still belongs to H03; add no wounds, victory or defeat, dropped equipment, sheathing, or departure.

REPRESENTATION_LIMITS: the face/boot/hand insert shots, the arm swing and hilt grip, ducking the head to dodge the blade, the wrist grab and transverse sweep in seconds 20.76–22.32, the left palm blocking the boot in seconds 22.92–23.24, the inverted sword-tip touch at H01, and the inverted bracing against the tree at H02 all require real anatomy; a fixed vertical body cannot prove the pose/contact/original occlusion; visible blade-sword intersection and the flying-stone trigger still need real implementation. For the source cut at second 14.08 only the 14.04–14.24 window is known, and the implementation frame has been explicitly chosen; in source P05 the single-arrow count, the number of main stones at P06, and several landing feet are unclear; do not fabricate measurements. Do not turn the wuxia hang time into realistic short hops, and do not make a full-body fall that violates S0.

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

Restore the three people's continuous wuxia weapon attack and defense in the dry woodland along with the established hang time, retaining the multi-shot-size editing, the flying-stone causality, and the unresolved continuing fight.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

3 people, 3 independent weapons, H03 back-carried bow and arrow bundle, P06/P07/P08 independent; the complete 30 seconds and all 32 windows/original cut points and letterboxing, the source right-hand attribution, release after the wrist grab, touching the stone first and then the stone flying, and no winner at the end.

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
