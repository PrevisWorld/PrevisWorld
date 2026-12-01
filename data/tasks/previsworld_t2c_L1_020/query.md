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

# Q0｜case_0020｜Solo long-pole foot control, two independent throw-spins, and hand/shoulder takeover

## Case Specifications

CASE_ID: case_0020. Use Blender 4.5.3 LTS, final render engine CYCLES; 1280×720, output scale 100%, constant 24 fps, fps_base=1.

Content duration T=1001/50=20.020 seconds; N=max(1,round(T×24))=480, official frame range 1–480. The sampling time of frame k is (k−1)/24 seconds, the final video duration is N/24=20 seconds, and the sampling time of the last frame is 479/24=19.958333333… seconds. The quantization difference of the final video duration relative to T is −1/50=−0.020 seconds. Choreograph according to these original seconds; T may serve as the end anchor, and the whole timeline is not compressed onto the last frame. At a cut, the first official sample not earlier than the cut point enters the new shot, with no interpolation across the cut point. Time headings retain milliseconds, and non-integer-frame events within a segment are allowed to fall between samples.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

Required entities: H01 the sole long-pole technique demonstrator, 1 fixed headless, limbless, front-back asymmetric coarse body; P01 the sole complete long-pole weapon, 1 rigid body; a wide, flat, hard ground, 1 slab; no other people/furnishings are added. H01 implementation size 0.46×0.32×1.68m; P01 total length 2.52m (the implementation height of H01 times 1.5); the black shaft main diameter of 0.025m and gold end length of 0.34m are unmeasured implementation choices, preserving the source's total length of about 1.4–1.6 times body height and the forearm-scale gold end. P01 uses a single coarse, elongated, low-poly closed body; the head end has a coarse pointed face and a slightly wider volume, the tail end tapers bluntly, and the gold/black ends are not swapped; the pointed head's socket collar/small protrusions/ridge lines are not split into separate parts or modeled in detail; the whole is rigid, with no opening/closing, telescoping, bending, or streamers.

The ground provides the real range of motion, clearance for the long pole sweeping near the ground, and the original support height; the background keeps only the necessary large gray enclosing volumes, with no textured buildings added. Arm guards, inner/outer clothing layers/long hems, hair strands, face, boots, fasteners, and human limbs have zero geometry. P01, as an independent key prop, must actually exist; the pole in the foot-control phases cannot be deleted on the grounds that "feet are not modeled".

## Macro Path and Rigid-Body Execution Scope

In the first half, H01 turns, squats and rises, and goes airborne near the original spot; during 14.648–15.349 seconds it actually chases the pole toward screen right and then decelerates, and in the second half it is near the original standing area; camera motion/close-to-pole perspective is implemented independently, without scaling the person/pole. Only the overall body center position and the true vertical-axis orientation are written to location/yaw; inversion, back-bending, scissor legs, and single-leg balance are forbidden to be acted out by whole-body tipping, squashing, or shape changes.

P01, as a separate rigid body, truly executes each window's endpoints/axis and center path. During 0–1.368 seconds it is controlled in the left-boot semantic zone; 1.368–1.969 it switches to the right boot, and the same raised right leg peaks at 2 seconds and then drops to near the ground; 3.17–3.503 it follows the right foot in a large, near-horizontal sweep; 4.071 in the first scissor-leg jump it travels upward beside the left boot and then circles down; 5.405–7.007 again low/high pole rolling on the right boot; 7.007 in the second scissor-leg jump the right boot is adjacent to the pole; 8.275–9.843 the inverted segment maps to the left boot per the source, and the 8.809–9.476 near-hover rhythm is retained; 9.843–12.179 the left leg extends backward, then turns into a front lift/side kick to control the pole.

Around 12.25–12.31 seconds, the first independent end-over-end throw-spin leaves the left boot; 12.913–13.247 the right boot meets it, and after 13.247 follows its descent and circles behind; around 14.35–14.38 seconds, the second independent throw-spin leaves the right boot; after 14.648, H01 chases toward the right; 15.18–15.22 the right palm is still open, 15.25–15.32 it gradually closes around, and around 15.35 the right hand controls; 16.48 the right releases, 16.55 already open; 16.55–16.884 brief neck-shoulder support, then 16.72 left catch, /16.78 fingers close; 17.818–18.118 the right hand joins, 18.05–18.08 becoming the second grip point; 18.49–18.55 the left releases, and through to the end the right hand is the sole control. Control transfers occur only within these windows, and independent flight must not remain bound to the figure; actual hand/boot/neck-shoulder contacts are all unobservable.

During 0.767–0.834, around 11.345, and 12.212–12.246 seconds, the red-cyan edge misregistration and post-production scale shake are not produced, while the body/pole motion still continues; the real fast pull-out near 11.345 must be retained. The 8.809–9.476 inverted near-hover is an action timing effect and must not be deleted/shortened or turned into an ordinary quick jump.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Conventions for space, camera, and continuity

"Left/right hand and foot" always refer to H01's own anatomical side; screen directions are explicitly marked with "screen". When facing the camera, the figure's own left side projects to the screen right, and the same identity is kept after turning and after cuts. Use body references such as foot length, hip height, and shoulder height to describe distances and amplitudes; monocular depth and hidden pivots are not disguised as precise measurements.

Hard cuts occur at 0.434, 1.101, 1.602, 1.969, 3.170, 4.071, 5.939, 7.007, 8.275, 9.843, 10.644, 12.179, 13.247, 14.648, 15.516, 18.719 seconds; each cut point resets to the visible starting state of the new camera position. The other headings are event divisions of continuous action and must not cause extra pauses. Size changes from close-ups, low camera positions, and push-ins/pull-outs are implemented by the camera. Around 11.345 seconds there is a fast pull-out during the continuous side kick, and the body does not start a separate move; purely post-production scale shake is not produced.

Foot insert shots retain their composition showing only the lower body; full-body camera positions in the early segment should make support, lift-off, and landing readable. After 14.648 seconds, several camera positions crop at mid-leg so the sole landing points are not visible; production only makes the minimal continuous standing steps needed to support the visible pelvis and chest-shoulder motion. Close-ups of the spearhead requiring foreshortening, the back-bend around the pole, and the inverted segment must not be compensated for by changing the weapon's length or the figure's proportions.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01 young female appearance, slender and long-limbed, fair skin, a black half-up high ponytail with long loose hair; a pale ice-blue inner garment, a deep teal-blue outer garment with split long hems, a black waist sash/trousers, black-brown dark-bronze arm guards, and black flat short boots with light soles form the stable final-render brief, all with zero geometry. Most of the time the mouth is closed and the eyes follow the pole; the open mouth while chasing the pole, the light smile with head tilt after 19.52, and the open mouth around 19.8 are all retained semantically. When facing front, her own left projects to screen right; choosing the left boot as the pole-adjacent boot in the inversion, the left palm as the ground-support palm, and the left fist as the low forward-extended fist is the minimal mapping from the original monocular footage and must not be swapped based on routine conventions.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

Complete action chain: left foot circles the pole → right foot high swing → left palm brief support, right leg low sweep → first scissor-leg airborne jump with right-foot takeoff/right foot landing first → second scissor-leg airborne jump with left-foot takeoff/left foot landing first → back-bend inversion near-hover → standing on the right with the left extended back in balance → left side kick → first left-foot throw/right-boot catch → right foot hooks back for the second throw → chase to the right/right-hand catch → spearhead sent forward → neck-shoulder pole roll/left-hand catch → two-handed overhead pole circling → left release/right low hold → gold end raised again at the end. Each side assignment, count, and the establishment/hold/release of grip points follow the 51 windows below; hard cuts allow the specified starting-state resets, without forcing landings/hand changes that were not shown.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:00.300] Right foot supporting, left knee holding up the pole

GEOMETRY: P01 lies horizontally and diagonally in the left-boot semantic zone, gold end screen-right/black end left, H01 as a whole near the original position; do not model the left leg or fix the pole to the proxy center.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's right boot is on the ground bearing weight, the right knee slightly bent, the pelvis above the right support; the left thigh lifts forward to nearly hip height, the knee bent, with the left calf and upturned toe pointing toward screen front-right. P01 lies horizontally and diagonally near the front corner of the left boot's ankle, gold end to the right, black end to the left. The chest basically faces the camera, counter-leaning slightly toward her own right side, with the head turned toward the lifted-foot side. Both elbows are bent, the hands loose near the shoulders; the left arm gradually opens toward her own left side, while the right arm keeps a bent elbow for balance.

### [00:00.300–00:00.434] Left leg extends out to the side-front

GEOMETRY: P01 moves outward from the zone adjacent to the left boot, the gold end sweeps outward to the right, the axis goes from horizontal → upward diagonal, and the source's small overall turn is retained.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot continues to bear weight, with small forefoot pivoting allowed; the left knee gradually extends, and the left boot moves along a raised arc to the screen right, close to hip height. The chest and shoulders counter-lean toward screen left, the left arm opens outward, and the right hand remains outside the upper body for balance. The part of the pole adjacent to the shoe moves out with the left boot, the gold end sweeps outward to the right, and the pole axis turns from horizontal to an upward diagonal; the long garment panel on the left is carried open by the leg, revealing the light inner layer. Before the cut, the speed of the outward circling is retained.

### [00:00.434–00:00.734] Under a low camera, the left boot makes a high arc around the body

GEOMETRY: 0.434 hard cut to a low, wide rear-side full-body shot; P01 gold end left → upper left → above, the zone adjacent to the left boot follows a high arc; H01 does not substitute a whole-body forward lean for the leg.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a lower, wider full-body camera position from which the back side is visible. The right boot is the ground pivot, its toe grinding around as the pelvis turns; the raised left leg sweeps from screen left along a high arc around to the upper rear of the body, with the shoe reaching this high position at about 0.60–0.70 seconds. The chest gradually pitches forward to counterbalance the leg lift, the pelvis rotates, and the head follows the motion to look down and forward; one arm is raised high and the other extends outward, and since the exact palm orientation is blurred, only open-hand balance is maintained. The gold end of P01 sweeps from the left to the upper left and then overhead; the staff remains adjacent to the left boot, and neither hand grips the staff.

### [00:00.734–00:01.101] Bending over, carrying the staff around low, and drawing in the left knee

GEOMETRY: P01 gold end makes a large arc up → right → lower right; staff length unchanged, attachment to the left-boot region maintained; the post-production color fringing is not reproduced as geometry or as a post effect.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right supporting foot continues to grind around slightly, the chest and shoulders pitch forward to a lower position, and the left boot circles from high up toward behind the body and screen right, then retracts downward. The gold end of P01 passes overhead to the right side, then drops to the lower right, forming an arc larger than the foot's path; the staff's rigid length is maintained. The left and right arms spread from staggered high and low positions out to both sides of the body, the hands separate from the staff. At about 0.77–0.83 seconds the hair strands and multiple garment panels fling outward, and the body and staff keep circling. By around 1.03 seconds the left knee bends again and then lowers toward the ground, with no new leg lift inserted.

### [00:01.101–00:01.368] Left boot lands and takes weight in a foot close-up

GEOMETRY: 1.101 foot insert shot; P01 lowers with the left-boot semantic region, its gold end dipping toward the ground on the right and becoming low and flat; without a visible foot, landing cannot be proven.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a low insert shot of the shoes and staff; the head and chest are not in frame. The left boot moves down from its raised position, its light-colored sole briefly facing forward; the part of P01 adjacent to the front of the left boot's ankle lowers along with it, the gold end dips toward the ground on screen right, and the staff axis gradually becomes low and flat. At about 1.30–1.37 seconds the left sole lands and takes weight, and the knee bends accordingly. The right boot is still close by, preparing to go around the staff; the upper body receives only the continuous completion needed to sustain this change of support.

### [00:01.368–00:01.602] Right foot approaches the low staff

GEOMETRY: P01 lies low and horizontal near the ground, gold end still to the right; it may be lifted only after the right-boot semantic region approaches, and must not fly up early without cause.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left foot holds steady, and the newly taken weight is not released immediately. The right foot unloads and shifts forward beside the middle-to-rear section of the staff, going around or stepping close to the black staff at about 1.50–1.57 seconds; the trouser hems and long garment panels hide the exact inside/outside depth of the circling, so only the visible front/back layering of shoe and staff is maintained. P01 lies nearly horizontal on the ground, gold end still pointing right. Before the cut point the right foot is already preparing to lift from its position next to the staff; the staff must not fly up first for no reason.

### [00:01.602–00:01.969] Frontal foot insert, right boot lifts the staff

GEOMETRY: 1.602 frontal foot cut; P01 rises in the right-boot region, its black end crossing in front of the left shin's semantic region to screen right; part of the gold end leaves the frame as in the source.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a more frontal foot view. The left boot is planted on screen right as support; the right boot on screen left lifts forward, toe tipped up and light-colored sole facing the camera, the right knee rising with it. P01 rolls up near the corner of the right boot, its black end crossing in front of the left shin and extending toward screen right; the gold end travels up with the whole, partly exceeding the insert's frame. During 1.73–1.94 seconds the right foot and staff keep rising, and the upper body is not in frame; the next shot continues with a high swing of the same right leg.

### [00:01.969–00:02.169] Right leg reaches the peak of its high swing in front of the body

GEOMETRY: 1.969 frontal full body; while P01 is high and out of frame/occluded, it continues along the shortest arc between the preceding and following positions, still controlled by the right-boot region, with no added hand grip.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a frontal full-body shot. The left boot supports steadily with the left knee slightly soft, the right thigh lifts high, the right knee extends, and the right boot sweeps forward and up from the upper left of the frame, reaching face-to-head height at about 2.04–2.10 seconds. The left forearm bends and crosses in front of the forehead, the palm near the side of the forehead but not touching the face; the right arm opens out to the side. The pelvis turns toward the character's own left, the chest leans slightly the opposite way, and the head turns away from the high boot. The staff, while high, temporarily exceeds the frame or is occluded; keep the minimal arc connecting it to the staff positions visible before and after, and add no hand grip.

### [00:02.169–00:02.602] Same right leg crosses in front, lands, and turns

GEOMETRY: the same P01 returns from high to the right-boot region and descends near the ground, gold end swinging outward; the real yaw of H01 from front → screen-right-facing → back-facing is preserved.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Still the same right leg: the right boot crosses from its high position in front of the body to screen right and then descends, forming a crescent swing kick across in front of the face. The left foot remains the main support and grinds around; the pelvis and chest keep turning toward the character's own left, the facing passing through front, screen-right-facing, and back-facing. The right arm keeps opening outward, and the left arm gradually releases from in front of the forehead. At about 2.37–2.50 seconds the right boot drops forward, and during 2.53–2.60 seconds it lands and the right knee bends to take weight, while the left foot follows the turn and unloads. P01 returns from high up to beside the right boot and descends to near the ground, gold end swinging outward. No high kick by the second foot is inserted.

### [00:02.602–00:03.170] Turning to side-on, deep squat, reaching out a hand

GEOMETRY: P01 descends with the right-boot region to near the ground, gold end toward the outer front; H01 a small low center shift may be recorded; the deep squat must not shrink the figure.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The body continues turning in the same direction until facing screen left; the right foot becomes the front foot, the right knee bends deeply, and the pelvis drops quickly; the left leg folds back behind, partly hidden under the skirt hem. The chest pitches forward, the right hand lowers from the side toward the ground, the left arm reaches back and then swings forward, and the head is low, looking at the area near the ground. P01 lowers with the right boot, the staff lies close to the paved ground, and the gold end circles around the outside of the body and fans out toward the front. Whether the right palm already fully bears weight before the cut point is unclear; preserve the boundary of the hand reaching close to the ground and the deep low position, and do not presuppose a palm switch across the cut point.

### [00:03.170–00:03.503] Left palm on the ground, right leg low sweep

GEOMETRY: 3.17 low rear-side cut; P01 near-horizontal large arc of the gold end right-front → foreground → left; there is no geometric evidence of the left palm contacting the ground.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a low rear three-quarter shot. Use the left-palm support mapping discernible from this camera position: the left palm is planted on the ground on screen left, the left arm supports the upper body, and the left leg is bent under the pelvis; the right leg stretches out behind the body toward screen right. The left palm supports at least until about 3.30 seconds. The pelvis rotates around the low pivot, the right boot circles just above the ground into the foreground and then sweeps toward screen left; the right knee is fairly extended, and the right arm leaves the ground and opens upward with the chest and shoulders. P01, adjacent to the right foot, makes a larger near-horizontal arc over the ground, its gold end sweeping from right-front through the foreground to the left; the hands do not grab the staff. The left palm and the right hand reaching to the ground in the previous shot are different visible states before and after the hard cut.

### [00:03.503–00:04.071] Withdrawing the palm, drawing in the legs, opening up the upper body

GEOMETRY: P01 stays near the ground, gold end left/black end right; H01 overall position /yaw recovers continuously; withdrawing the palm leaves no false contact constraint.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg keeps sweeping toward screen left, the chest and pelvis shift from a sideways lean to a brief backward lean, and the right arm arcs from the side up to around overhead. The left palm releases its support amid the rotational occlusion, and by 3.50–3.64 seconds the left arm has opened freely; the exact moment of withdrawing the palm and the load sharing between the knee and shoe soles under the skirt are unknown, so use the poses at both ends of the low turn for minimal completion. At about 3.77 seconds the right leg draws back and both feet gather near the pelvis; during 3.97–4.04 seconds the chest and shoulders lift, the pelvis rises, and both arms open and then raise. P01 stays near the ground, gold end on the left and black end on the right; the garment hems first fling out and then fall toward the sides of the legs.

### [00:04.071–00:04.371] Right foot pushes off, left leg swings up

GEOMETRY: 4.071 low wide shot; H01 genuinely leaves the ground as a whole at about 4.1–4.14; P01 in the left-boot region goes lower right → steeply slanted → 4.37 nearly vertical.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a low-angle wide shot; H01 is nearly frontal, the right boot on screen left is the last ground pivot, and the left knee is already raised on screen right. The right knee and hip extend; at about 4.10 seconds the right boot begins to leave the ground, and at 4.14 seconds both feet are airborne. The pelvis rises, and the left knee extends, sending the left boot forward and up, then across toward screen left; the right leg initially stays lower and behind. The right arm opens toward screen left, the left arm is first bent and raised beside the head, and the head follows the body rather than whipping around independently. P01 near the left boot rises from lower right to a steep slant, approaching upright at about 4.37 seconds.

### [00:04.371–00:04.805] Mid-air scissor, staff end passing over the left side

GEOMETRY: keep the prolonged whole-body airborne arc; P01 gold end above → left side → below/behind the body; add no full-circle rotation of the character.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The pelvis holds this slower mid-air upward arc and then begins to descend, the left boot sweeping high toward screen left; the right leg bends in, forming with the left leg a scissor that first opens and then closes. The chest and shoulders follow the pelvis with a partial rotation, and the two arms extend in staggered positions for balance, with no extra full-circle body rotation added. The gold end of P01 passes from above over the left side and downward; the staff changes angle where it adjoins the left boot and then circles to below and behind the body. The long garment panels flip up in large sheets, the dark thin layer separating from the light layer, and the hair strands fling outward. By 4.77–4.80 seconds both legs gather in preparation for landing, preserving the prolonged airborne rhythm.

### [00:04.805–00:05.172] Right boot touches down first and cushions

GEOMETRY: H01 center descends back into the landing area; P01 returns low beside the feet and must not be left in the air; 4.87 the right foot touching down first is semantic.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg extends downward first; at about 4.87 seconds the toe or front sole of the right boot first contacts the paved ground, and during 4.90–4.97 seconds it gradually presses down and settles, the right knee bending deeply to absorb the pelvis's descent. The left leg is still bent behind and then descends; its exact sole landing point is hidden by flying garment panels. The torso turns toward screen left and lowers, with the right foot in front and the left leg behind forming a low recovery; both arms open from mid-air and pull apart forward and backward. P01 returns low beside the feet, the staff end circling to behind/the outer left; it must not be left in the air. By about 5.04 seconds weight is clearly being taken, and at 5.14 seconds the front foot is steady.

### [00:05.172–00:05.405] Low forward-extended punch

GEOMETRY: P01 remains low beside the foot; H01 makes no large displacement step; the left forward-extended punch has no human-body geometry; do not mistakenly put the staff into the hand.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

This is a continuous push-in within the same shot. The right boot stays steady in front, the right knee is deeply bent, and the left leg is folded behind and below and occluded by the long hem. H01 has more of the back facing the camera, the face turned toward screen left, and the chest pushing forward. Following the mapping for this rear camera position, the left arm punches toward screen left at around shoulder height with the elbow nearly straight, while the right elbow draws back behind the body and the right fist sits to the side and rear; the fists are separate from the staff. The pelvis stays low, and the supporting knee is not straightened during the punch. The hair strands and the long hems on both sides continue to swirl down, and P01 stays beside the low foot.

### [00:05.405–00:05.939] Rising, changing support, right knee lifting forward

GEOMETRY: H01 turns slightly back toward a more frontal orientation; P01 then rises with the right-boot semantic zone, with the gold end staying low, in front and to the outside; a single weight transfer is kept as semantic.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The chest and shoulders lift, the pelvis rises and turns back to a more frontal orientation, the forward-extended left fist releases, and both arms gradually open to the left and right. The weight shifts from the low right-front-foot state onto the left foot; the unloaded right foot bends at the knee and lifts forward, so that by 5.80–5.91 seconds the right knee is in front of the hip and the left leg has become the support. During the weight transfer, part of the soles is hidden by the hem; fill in only the single transfer necessary to connect the earlier and later support, and avoid both feet sliding together. The black staff of P01 then rises with the right boot, with the gold end staying lower, in front and to the outside. The camera moving closer crops part of the upper body out of the frame.

### [00:05.939–00:06.406] Close-up right boot rolling the staff

GEOMETRY: 5.939 lower-body close shot; P01 the middle section rolls in the right-boot zone; the gold end is genuinely enlarged by close-camera perspective; do not scale the weapon and do not add defocus.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a frontal, slightly side-on lower-body close shot. The left foot supports, the right knee is lifted high at screen front-left, and the right boot is in the air with the ankle angle repeatedly making small adjustments. The middle of the staff stays close to the corner of the right boot and rotates; the metal head appears very large in the screen-left foreground, with its left and right facets and base contour changing their visible faces as the angle changes; keep the near-staff perspective enlargement without adding defocus. The head and part of the upper body are outside the frame, and the visible hands remain off the staff for balance. The pelvis stabilizes slightly around the supporting leg, and the right boot does not step down early.

### [00:06.406–00:07.007] Right foot lowering, left foot going around the staff

GEOMETRY: P01 lowers to below the knee / ankle height, gold end to the lower left; only after the right foot descends at 6.77 does the left foot semantically go around the staff at 6.9–6.97; do not add extra steps.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right knee gradually lowers, the right boot descends along a forward-downward arc, and P01 simultaneously returns to a height below the knee, with the gold end toward screen lower left. At about 6.77 seconds the right boot is near the ground and shows a ground-contact, weight-bearing state; the left foot then lifts slightly and, at about 6.90–6.97 seconds, steps over or goes around beside the staff; the hem and blur make the exact direction in which the shoe crosses and the details of the brief support indiscernible. Keep only the order of the right foot descending and the left foot passing the staff, and the staff's continuous rolling near ankle height; do not add extra steps. The next hard cut re-establishes the starting state of left support with the right knee lifted.

### [00:07.007–00:07.274] Left-foot takeoff, right leg kicking forward

GEOMETRY: 7.007 cut to a low medium full shot; H01 the whole body leaves the ground at about 7.07–7.11; P01 adjacent to the right-boot zone, gold end to the left, axis from low → diagonal-horizontal.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a low-angle medium full shot. H01 is toward screen left, the right knee is raised in front on the screen-left side, and the left boot is the last support. At 7.04 seconds it is still close to the ground; at about 7.07 seconds the left boot lifts off, and at 7.11 seconds both feet are airborne. The right leg extends forward/to screen left, the left leg folds back after leaving the ground, and the pelvis rises; the right arm is bent in front of the chest to head, and the left arm opens backward. P01 unfolds between the legs adjacent to the right boot, with the gold end to the left and the axis turning from low to diagonal-horizontal along with the legs.

### [00:07.274–00:07.741] Midair split-leg turn, preparing the left-foot landing

GEOMETRY: H01 center continuously airborne then descending; P01 diagonal-horizontal in the semantic near zone of the legs, gold end to the left, hands not taking the staff; the scissor-leg silhouette is unobservable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg extends fairly straight toward the front-left, and the left leg spreads toward the back-right and then bends back; at about 7.41 seconds part of the back faces the camera, forming a midair front-back split-leg scissor silhouette. The chest, shoulders and pelvis make a partial turn in the same direction; the left and right arms change from bent-forward and spread-backward to opening on both sides, and the head follows the direction of travel. P01 still passes diagonally-horizontally through the space near the legs, with the gold end on the left, and the staff is not controlled by the hands. After 7.54 seconds the legs draw together; at 7.67–7.71 seconds the left shin tends toward pointing vertically downward, the right knee is still bent in front, and the pelvis descends. The hem spreads in suspension and then curls back downward.

### [00:07.741–00:08.275] Left foot landing, crouching and rising again

GEOMETRY: 7.74–7.81 semantically the left lands first; H01 center drop-back zone; P01 lowers to a near-horizontal low position, gold end to the left; do not add a new flip.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At about 7.74–7.77 seconds the left boot touches the ground first; at 7.77–7.81 seconds the sole presses down steadily and the left knee and hip cushion the landing; the right leg is still bent in front and above, then draws back down to near the pelvis. At 7.90–8.04 seconds a low crouch forms, the chest leans forward and both arms spread forward, and P01 lowers to a near-horizontal low position with the gold end on screen left. At 8.17–8.24 seconds the pelvis and chest rise upward; the left boot remains the pivot and is allowed to turn, and the right foot's hidden landing point is filled in with the minimal ground contact required for this crouch-and-rise. Do not complete an additional visible flip before entering the next shot.

### [00:08.275–00:08.809] Low wide-angle backward lean into inversion

GEOMETRY: 8.275 cut to lower and wider; H01 center already off the ground and moving back and up; P01 following the left-boot semantic mapping, sweeps up from low with the leg zone; the proxy does not flip upside down.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a lower, wider shot; the opening frame already has both boots slightly off the ground and the chest leaning back, and the final push-off pivot is not shown. Both forearms are raised in front of and above the face; the head and chest arc backward and downward from screen upper right, and the pelvis and legs flip upward from the lower left. Around 8.48 seconds the chest is nearly horizontal, and at 8.68 seconds the head is already pointing down. The staff first sweeps up from low with the legs; using the same anatomical mapping of the left boot adjacent to the staff and the right leg free, the raised left boot comes close to the staff in the overhead direction, the right knee bends and is offset, and both hands are open and off the staff. The hem and long hair fly downward and outward.

### [00:08.809–00:09.476] Prolonged inverted pose

GEOMETRY: 8.809–9.476 keep the full slow section; P01 runs diagonally from lower left → upper right, gold end at upper right, nearly steady; H01 center extremely slow while the camera moves slightly; the inverted pose is still unobservable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Keep the inverted silhouette markedly slowed to the point of nearly freezing: the head is below the pelvis, the chest faces the camera side, the left knee is bent with the left boot raised above the body and adjacent to the staff at the boot's ankle corner, the right knee is bent with the right boot toward screen right, and both hands are open, off the staff, and not touching the ground. P01 runs diagonally from lower left to upper right, with the gold end high at screen upper right. The anatomical side of the inverted boot is affected by the costume and the single viewpoint; the left-side mapping is the minimal production choice to connect to the subsequent balance, and it is not switched to the other leg in this section. The body pose is extremely slow, the camera moves slightly, and the background perspective still changes; the hanging hair strands and garment pieces show only visible small changes, and the body keeps a discernible gap above the ground.

### [00:09.476–00:09.843] Recovering from the flip, cutting away before landing

GEOMETRY: P01 upper-right diagonal lowers to near-horizontal pointing right; H01 center descends; 9.81 landing not confirmed; 9.843 do not fabricate a landing result before the cut.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The slow inverted hold ends; the pelvis, chest, shoulders and head resume faster rotation, the head moves toward screen lower left, and the chest turns toward the ground; the free right leg extends downward, while the left leg, still carrying the staff, stays higher behind. P01 gradually lowers from the upper-right diagonal to a near-horizontal line extending to the right, with the gold end toward the outside of screen right. The arms are apart, with one hand closer to below but no visible palm support. By 9.81 seconds the descending boot has still not clearly contacted the ground. At 9.843 seconds cut away directly; do not insert a seen landing action between the cut points.

### [00:09.843–00:10.411] Standing on the right foot, left leg balancing backward

GEOMETRY: 9.843 cut to a side-front full shot using the new starting state; P01 left-boot semantic rear-high zone, axis back and up with gold end to the right and outside; the character only holds position /yaw and does not fall sideways.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a closer side-front three-quarter full shot; the starting state is already supported by the right boot, with the right knee slightly soft, and the left leg extended backward/to screen right to nearly hip height, with the left knee roughly straightened. The chest leans forward toward screen front-left to nearly horizontal, the pelvis is above the right foot, and the head is raised looking front-left. The left arm opens backward and upward/to screen right with the palm facing outward, and the right arm extends forward and sideways/to screen left, forming a front-back spread wing-shaped balance. P01 rests against the ankle corner of the raised left boot, its axis extending backward and upward, with the gold end high to the right and outside. The left ankle and chest rise and fall slightly, the staff angle changes accordingly, and neither hand grips the staff.

### [00:10.411–00:10.644] Bending the rear leg back, raising the chest

GEOMETRY: P01 follows the left-boot semantic zone from rear-high → drawn in to the side-rear, the end lowering/turning; H01 slightly re-squares; the same controlling side continues.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right boot continues to support; the left knee changes from extended to bent, and the left boot draws in from the rear-high position toward the side-rear, causing the staff end to lower or change angle. The chest gradually rises from its forward lean, the pelvis slightly re-squares, the open arms draw back somewhat along the outside, and the head looks forward. The hair strands and the thin rear garment pieces fall back. At the end, keep the boundary of the left leg bent beside the body and the right leg bearing weight, leading into the next close shot.

### [00:10.644–00:11.145] Close shot, left knee lifted in front holding the staff

GEOMETRY: 10.644 close shot then pulling back; P01 left-boot semantics, extending horizontally in front of the ankle, gold end on screen right; H01 near the original support zone.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a close shot in which the left knee and upper body appear larger, then the camera begins to pull back. The right boot bears the weight, the left knee is lifted forward to around the hip, the left shin is bent down with the toe turned up, and the black staff lies in front of the left boot's ankle and extends horizontally, with the gold end on screen right. The left elbow is bent at the side of the chest, with the left hand resting in a loose-grip shape in front of the upper chest; the right arm opens toward screen lower left. The pelvis stays over the right leg, the chest leans slightly back toward screen left, and the head and eyes turn toward the side where the left leg extends. Hold this knee-lift form for about 11.01 seconds, with the staff and hem still showing slight residual motion.

### [00:11.145–00:11.745] Left side kick extends straight, camera rapidly pulls back

GEOMETRY: a genuine sudden pull-back near 11.345; P01 gold end right → upper right, 11.44 steep then leveling off; keep the semantics of one and the same left side kick, and remove the color-fringe shake.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left thigh opens out toward the character's own left side and the left knee straightens; at about 11.28 seconds the left boot has already reached roughly hip height on the right side of the frame, holding until about 11.68 seconds. The right foot provides stable support with the right knee slightly bent; the pelvis draws in above the pivot point, and the chest leans noticeably in counterbalance toward the left side of the frame. The left arm gradually extends out to the side and rear, the right arm reaches toward the lower left of the frame, and the head and face still look at the leg and the staff. The staff is adjacent to the left boot, its gold end rising from the right to the upper right; its axis is fairly steep at 11.44 seconds and then becomes flatter while the foot is still raised high, retaining a small rolling of the staff on the shoe. The sudden pull-back near 11.345 seconds does not interrupt the kick; do not create red-cyan fringes or post-production shake. The garment hem hangs on both sides of the supporting leg, and the slit on the side of the raised leg is spread open.

### [00:11.745–00:12.179] Left knee pulls back, then the foot is sent out again

GEOMETRY: P01 in the left-boot semantic zone first retracts, then at 12.08–12.15 is sent upward, flat → upper right; no new hand change is added.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left knee pulls back in front of the chest and abdomen, the chest lifts, and the right foot keeps providing support; at about 11.88 seconds the left boot returns to a bent-leg position below the knee, and the hair swings toward the left of the frame and then falls back. Both arms draw in slightly from their wide abduction, still away from the staff. Then the same left leg extends forward and to the side again; at 12.08–12.15 seconds the left boot is sent up to near hip height, the chest leans in counterbalance again, and both arms open out. P01 is still adjacent to the left boot, turning from fairly flat toward the upper right, continuing into the upward flick of the next segment.

### [00:12.179–00:12.312] Left foot flicks the staff up, establishing the first independent toss and spin

GEOMETRY: 12.179 low frontal cut; approximately vertical at about 12.25; at 12.25–12.31 it leaves the left-boot zone in an independent end-over-end toss that passes beyond the top frame edge; character control must be released.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a low, fairly frontal near-full-body shot; keep the change in camera composition, and do not create color-fringe effects. The right boot is still supporting; the left leg kicks out forward and to the side and flicks the staff upward with the shoe, the left ankle carrying the staff from lower right to steeply upright; at about 12.25 seconds the staff passes near vertical, moving upward. At about 12.25–12.31 seconds the staff leaves the left boot, then goes beyond the top of the frame, entering an independent end-over-end flip. The left and right arms stay open at the sides, with no hand catch. The chest lifts upward, the head tilts back to follow it with the eyes, mouth slightly open; the left leg has completed its extension and prepares to lower.

### [00:12.312–00:12.913] Head tilted back waiting for the staff, left foot lands

GEOMETRY: P01 continues its independent parabolic arc / end-orientation change off-screen; at 12.75 the gold end reappears at upper right; the invisible integer number of rotations must not be inferred; the camera gradually widens.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 flips independently above the head, part of its path going beyond the frame; by 12.75 seconds the gold end reappears at the upper right of the frame, with the black staff slanting across the top. Keep the visible changes in end orientation, and do not fill in an exact number of rotations for the invisible top portion. The right leg continues bearing weight while the left leg gradually lowers; at 12.58 seconds the left boot is still descending, at about 12.75 seconds the left toe/sole touches down, and before 12.91 seconds both feet are firmly planted, about one shoulder width apart in projected scale. The pelvis returns between the two feet, with chest and head still raised; the right arm is at the lower left of the frame and the left arm opens out toward the right rear, palms relaxed. The camera gradually widens, making the height relationship between staff and person clearer.

### [00:12.913–00:13.247] Right boot meets the falling staff

GEOMETRY: P01 gold end upper right → near vertical above → lower left; at about 13.21 it lies diagonally across in front of the right-foot semantic zone, gold left, black right; met by the right boot, not the left boot or the hands.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Weight shifts to the left foot and the right foot unloads; at about 13.05 seconds it begins lifting forward, and at 13.15 seconds the toe is upturned with the light-colored sole facing forward and the right knee moderately bent, bringing the boot's ankle corner beneath the staff's descending path. P01 gold end turns from upper right to above, passes near vertical, then tumbles toward the lower left of the frame; at about 13.21 seconds the staff lies diagonally across in front of the right foot, gold end toward the left, black end toward the right. The right arm balances low and to the outside, the left arm is still open to the side and rear, and the head turns from looking upward to looking down-left at the catch point. The catch is bounded by the right shoe surface being adjacent to the staff; contact depth is filled in minimally according to the visible states before and after.

### [00:13.247–00:13.614] Foot close-up: catching and lowering

GEOMETRY: 13.247 mid-to-lower-body close shot; P01 middle section rolls within the right-boot semantic zone and slowly lowers, gold left, black right; at 13.48–13.61 the shoe is near the ground, without asserting full-sole weight bearing.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a close shot of the mid-to-lower body. The left boot is the main pivot, the right knee is raised in front, and the light-colored right sole faces the camera directly; the middle section of P01 is held close to the boot's ankle corner and rolls, gold end outward on the left, black end on the right. The right hand reaches forward and down with fingers relaxed, the left arm is to the side and rear with the palm slightly down, and neither touches the staff. The right boot slowly lowers from mid-air, and the staff descends with it without falling off; at about 13.48–13.61 seconds the right heel or sole edge is very close to the ground with the toes still pointing up, and this must not be taken as grounds to fix full-sole weight bearing on the right foot.

### [00:13.614–00:14.081] Left foot pivots, right boot carries the staff low around the back

GEOMETRY: H01 yaws toward its own left until more back-facing; P01 near-horizontal at ankle height circling behind, gold end lower left near the ground / black end right; genuinely no ground interpenetration.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 turns toward its own left, from facing front, through facing screen right, to having more of its back toward the camera. The supporting left boot pivots slightly with the pelvis; the right boot stays low with the toe upturned, its heel or sole edge lightly near the ground as it circles toward the back of the body. The right foot's light touch and loading are occluded by the trouser fabric; keep the left leg as the main support, adding only small hidden adjustments. P01 is nearly horizontal at ankle height, the gold end sweeping toward the lower left of the frame close to the floor, the black end extending right. Both arms open outward with the chest's rotation, the head begins rising to follow the staff, and the long garment panels hang between the legs and are gradually swept aside by the new backward flick.

### [00:14.081–00:14.348] Right leg hooks back for a high flick

GEOMETRY: P01 is flicked upward in the right-boot semantic zone, gold end lower left → upper left in a large arc, black end lower right; at about 14.35 still adjacent, with no premature release.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left boot is still on the ground, left knee slightly bent. The right foot hooks up behind the body from a low position with the right knee sharply bent; at 14.15–14.25 seconds the right heel rises to near waist-hip height; then the right knee swings around toward the front of the body with the turn, and at 14.28–14.35 seconds the raised sole briefly faces the camera. The chest and shoulders twist and lean back slightly, the right arm opens toward the near side in front, the left arm opens back and outward, both palms relaxed, and the eyes follow the staff upward. P01 is carried up at the right boot, the gold end sweeping in a large arc from lower left to upper left and the black end turning toward lower right. At about 14.35 seconds the adjacency between shoe and staff is still visible; the hem is flung up, revealing the bent black trouser leg.

### [00:14.348–00:14.648] Second foot toss, right foot sent forward to chase the staff

GEOMETRY: at about 14.35–14.38 the second independent toss and spin leaves the right-boot zone; near vertical at 14.41, passing above the face at /14.48; at 14.61 the character's right foot swings forward, ground contact unknown.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right boot completes the upward flick, and the staff leaves the shoe at about 14.35–14.38 seconds; at 14.41 seconds the staff is near vertical with the black end clearly higher than the raised foot, and at 14.48 seconds it travels up above the face and gradually exits the frame. The left foot remains the last visible pivot; the right knee lowers from its high position and the right boot swings out forward toward the right side of the frame, preparing to chase. The chest recovers forward from its backward lean, both forearms lift toward the staff but the fingers are still spread, not yet catching. The head is tilted back looking up, mouth open, hair flung behind. By 14.61 seconds the right boot swings forward but its ground contact is cut off by the shot change; do not force a specific foot placement before the cut.

### [00:14.648–00:15.148] Chasing sideways after the independently spinning staff

GEOMETRY: 14.648 side medium shot following H01 genuinely chasing the staff to the right; P01 continues spinning independently off-screen, gold end skimming the top edge / black staff descending from upper left; no premature snapping.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a side medium shot that follows a rightward move across the frame. H01 chest leans forward and the pelvis travels right, both elbows bent in a front-back arm swing, the rear lower leg tucked and the front leg sent forward; most of the soles are cut off by the bottom edge of the frame, so the exact landing moments and total number of steps are unknown; make only minimal continuous chasing steps matching the visible leg alternation and root travel. The long hem and long hair trail noticeably toward the left of the frame. P01 continues spinning independently outside the frame above the head, the gold end skimming past the top edge, followed by the black staff approaching downward from the upper left. At about 15.05 seconds the head turns from looking forward to looking up-left, mouth still open; the chest begins rotating back from facing right to near frontal and the pelvis lowers, making room for the catch.

### [00:15.148–00:15.349] Right hand opens to meet the staff, then closes the fingers

GEOMETRY: at 15.18–15.22 the staff arrives at the open right-palm semantic zone, at 15.25–15.32 it gradually enters, and around 15.35 right-hand control is established; the rigid body continuously absorbs the fall, and the exact finger closure is not observable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The chasing steps shorten, and the chest and head turn toward the falling staff. The right elbow bends and lifts, the right palm opens toward the staff beside the face with fingers pointing up, and the left arm extends to the side. At 15.18–15.22 seconds the staff falls near the right palm but the fingers have not yet closed; at about 15.25–15.32 seconds the staff slides into the right palm while spinning, the right fingers gradually wrap around it, and by around 15.35 seconds a clear right-hand grip has formed. The gold end turns from the overhead direction toward upper right, the black end toward lower left. The right shoulder and elbow follow the staff's motion to absorb the fall; do not snap the weapon to the hand before the palm touches the staff; the left hand stays open throughout and does not take part in the catch early.

### [00:15.349–00:15.516] Staff gripped in the right hand, carried across shoulder and chest

GEOMETRY: P01 under right-hand control, guided near-horizontally across the front of the chest at face-to-shoulder height, gold right, black left, keeping a gap in front of the body; do not stop the staff in preparation for the cut.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

With the right hand already closed, it continues guiding the staff to near horizontal at face-to-shoulder height, gold end toward the right of the frame, black end toward the left. The right elbow stays bent; the staff passes over the upper chest with a slight gap in front of the face, the head turns to follow the gold end, and the chest and shoulders turn back toward the right of the frame. The left arm gradually lowers, and the long hair swings to the opposite side from the head turn; the pelvis continues settling after the short chasing steps, with the feet still out of frame. Before the cut, keep the trend of the staff being sent out laterally.

### [00:15.516–00:16.116] Close shot: right hand thrusts the spearhead forward

GEOMETRY: 15.516 near-frontal three-quarter view; P01 gold end extends right-forward toward the camera, reaching the forward thrust at about 15.8; the real depth increases, the length is unchanged.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a closer frontal three-quarter shot. The right grip point thrusts forward from around the upper waist and lower chest; the right shoulder extends forward and the right elbow opens, reaching a nearly straight forward thrust at about 15.80 seconds. The chest turns slightly toward the target side, and the body steadies with it. The P01 metal head extends toward the near camera at screen front-right, noticeably enlarged by perspective, while the black end extends toward the back-left of the body. The left hand is low at the side of the waist, freely relaxed. The head faces front-right, the eyes look along the staff, and the mouth is closed. Through about 16.10 seconds the arm and staff still show slight residual motion; the whole body must not freeze rigidly.

### [00:16.116–00:16.550] Right elbow draws back, staff passes around the left shoulder to behind the neck

GEOMETRY: P01 gold end front-right → upper-right → overhead → left, black end to the right; at 16.48 right-hand control begins releasing, by /16.55 it is released; not still locked to the character's right side.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right elbow bends and draws back, the right forearm crosses in front of the chest, and the right grip point moves past the front of the face toward the character's own left shoulder and behind the ear. The chest and shoulders twist slightly, and the head turns toward screen left to avoid the passing staff. P01 The gold end sweeps from front-right to upper-right, overhead, and then to the left side, while the black end swings out to the right; the axis gradually comes to lie across the area near the back of the neck and the shoulder girdle. The left forearm rises from beside the waist to in front of the abdomen, the left palm open and facing up, waiting. At about 16.48 seconds the right fingers begin to loosen; by 16.55 seconds the right palm is open and the staff rests against the back of the neck/shoulders; it must not still be fixed as an attachment of a clenched right hand.

### [00:16.550–00:16.884] Staff rolls across the neck and shoulders, left palm takes over

GEOMETRY: P01 short roll across the neck-shoulder semantic zone, gold left, black right; 16.72 left catch, 16.78 fingers close, 16.88 left control; must not add a toss arc away from the body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

P01 rolls along near the surface of the back of the neck and the shoulders, gold end at screen left and black end at right; the exact contact line hidden by the hair is unknown. Keep it close to the outer surface without penetrating the neck. The right hand leaves the staff and draws down toward the front of the chest, while the left palm reaches forward and up to support the descending side of the staff. The chest leans slightly toward the character's own right and then back; at about 16.72 seconds the left palm receives the staff, at 16.78 seconds the left fingers close, and by 16.88 seconds the left hand is clearly gripping the forward section of the staff. The gold end sweeps from lower-left past the front side of the face to upper-right, while the right hand is now free with the elbow bent beside the character's own right waist. The action is a brief neck-shoulder support followed by a hand change; do not add a toss through the air away from the body.

### [00:16.884–00:17.418] Left hand carries the staff overhead, leans back, then returns upright

GEOMETRY: P01 left control circles above the forehead, gold upper-right / black left, then steeply diagonal; 17.18 lowers in front of the body; 17.28–17.42 held diagonally outside the left chest; the character's backward lean is semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left elbow and forearm rise from beside the face to above the forehead, the left hand continuously gripping the staff; the gold end passes screen upper-right with the black end extending left, then turns steeply diagonal as the left forearm circles the head. From about 16.98 to 17.08 seconds the left elbow bends and lifts high, the chest leans back noticeably, the chin lifts, and the shoulder girdle participates to carry the staff past the side of the head; the right elbow stays beside the waist and the right hand is free. The chest and shoulders partly turn toward the character's own right, screen left; at 17.18 seconds the staff lowers to in front of the upper body, and the torso then returns upright. From 17.28 to 17.42 seconds the left hand holds the staff, stopping outside the left chest, with the gold end angled toward upper-right and the black end angled toward lower-left. The hair flings back and to the right and then falls back; the mouth is closed and the gaze returns to front-right.

### [00:17.418–00:17.818] Left hand holds alone, upper body briefly steadies

GEOMETRY: P01 left control, gold upper-right, black lower back-left; short hold that reduces speed rather than freezing; H01 near the original position.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 The body is nearly frontal, turned slightly sideways; the left elbow is moderately bent, and the left hand beside the chest grips the staff section on the gold-end side. P01 crosses diagonally in front of the body, gold end toward upper-right, black end toward lower back-left. The right arm hangs at the side of the waist, fingers relaxed, shoulders gradually relaxing, gaze front-right, lips closed. This short hold only reduces speed; the staff, hair, and garment hem continue to settle slowly. Both feet are out of frame, maintaining only a standing support compatible with the visible pelvis.

### [00:17.818–00:18.118] Right hand joins the grip from below

GEOMETRY: P01 left still controls the front section; 18.05–18.08 establish the state of a second right-hand grip on the middle-rear section; the gold end turns toward the camera, foreshortened by perspective but not lengthened.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right hand rises from the side of the waist along the front of the abdomen, the right elbow bends, and the palm approaches the middle-rear section of the black staff from below. The left hand continues gripping the front section and does not release early. At about 18.02 seconds the right palm comes close; from 18.05 to 18.08 seconds the right fingers curl to form a second grip point; then the two hands move slightly closer and make small sliding adjustments along the staff, the forearms preparing to cross. The chest leans slightly the opposite way, and the head keeps looking forward. The gold end turns from angled toward upper-right to the front toward the camera, forming a brief foreshortened and enlarged projection.

### [00:18.118–00:18.485] Hands cross, long staff circles to above the forehead

GEOMETRY: P01 semantic two-hand control, gold end near camera → screen left; 18.28–18.35 nearly horizontal above the forehead, gold left, black right, then lowers to the right front shoulder; the actual staff trajectory does not stop into multiple poses.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The two hands control the staff side by side and rotate the forearms, the gold end sweeping from near the front of the camera toward screen left. From 18.18 to 18.25 seconds the right forearm becomes nearly vertical in front of the face, the left forearm crosses in front of the forehead with the left elbow raised, and both hands remain on the staff; from 18.28 to 18.35 seconds the hands and staff rise above the forehead, the staff nearly horizontal, gold end on the left and the long black end on the right. The shoulders and elbows circle in coordination, the chest leans back slightly, and the neck does not bear the full rotation; the eyelids briefly narrow as the staff sweeps close past the face. The arms then carry the staff down from above the front of the head toward the right front shoulder side, continuing the same staff circle, without making each phase a paused pose.

### [00:18.485–00:18.719] Left hand releases, right hand lowers the staff to the waist

GEOMETRY: P01 lowers to the waist; 18.49–18.55 left control releases, right control continues, gold right, black back-left; the left must not release early, nor may both hands be without control at the same time.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Both elbows drop, P01 lowers past the chest to waist height, gold end toward screen right, black end extending horizontally to the back-left. The left hand releases at about 18.49–18.55 seconds; at 18.55 seconds the left palm is visibly off the staff, lowering toward the front of the abdomen; the right hand maintains its grip and carries on the staff's inertia. The chest returns from slightly leaning back to more upright, the head lifts slightly, and the hair tresses fall behind the back. From 18.62 to 18.69 seconds the right grip point is in front of the waist and the staff sweeps horizontally along the side of the waist; the lower limbs maintain minimal standing support.

### [00:18.719–00:19.019] Cut to frontal shot, low sweep to the character's own right

GEOMETRY: 18.719 cut to a wider frontal shot; P01 low arc from in front of the abdomen to the character's own right / screen left; 19.02 gold end low left, black end behind the body to upper-right; right control maintained.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Hard cut to a wider frontal medium-long shot, the soles still outside the bottom frame edge. In the starting state the right hand continues holding the staff in front of the abdomen, offset toward the character's own left, gold end at screen lower-right and black end at upper-left; the left forearm briefly lies across the chest, the palm near the right upper arm or the surface of the chest garment. The right arm sweeps the staff from in front of the body along a low arc to the character's own right side, screen left, and the chest returns upright with it; at about 18.82 seconds the left palm is still in front of the chest, then releases and drops. By 19.02 seconds the right hand is extended outward at the side of the hip, gold end low at screen left, black end extending from behind the body toward upper-right; the left arm hangs down, fingers spread. The hair sweeps past the side of the face from the return to upright.

### [00:19.019–00:19.520] Right hand holds low, garment and hair settle

GEOMETRY: P01 held low outside the right hip, diagonal from lower-left to upper-right; swing amplitude slowly decreases but is not fully still; H01 near the original position.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right grip point stays outside the right hip, the right elbow slightly bent; P01 runs diagonally from lower-left to behind the body at upper-right, the gold end resting low on the left and its swing gradually decreasing. The left arm hangs loosely, palm and fingers naturally extended, and the shoulders and chest return to a more balanced position. The head is slightly lowered, gaze forward, mouth still closed; the waist and legs make only the slight weight adjustments needed to maintain the visible stance. The long garment panels and black hair continue to settle slowly; do not make the frame a completely static still.

### [00:19.520–00:20.020] Slight head tilt, mouth opens, and staff end lifts

GEOMETRY: P01 gold end rises again from screen left low to upper-left near shoulder height, black end descends in the opposite direction; right control is the only control; at exact 20.020 the trend is still in progress.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The head tilts slightly toward the character's own left, screen right, and the corners of the mouth lift slightly; at about 19.80 seconds the mouth opens, the face keeps making small continuous changes, and the gaze remains forward. The right hand is still the only grip point; the right wrist, elbow, and shoulder work together to lift the gold end from the low position at screen left to an upper-left diagonal near shoulder height, while the black end descends or turns in the opposite direction; the left hand continues hanging low, fingers relaxed. The chest and pelvis follow only slightly, and the garment and hair sway slowly. The clip ends still within this small action of opening the mouth and lifting the staff; the very short final boundary before T only continuously extends the existing trend, without adding a bow, a turn, or completing a new set of moves.

## Semantic checkpoints, source uncertainty, and unknown boundaries

When this section checks human-body/soft-body details, it uses semantic retention in the final video rather than a L0 geometric pass; the source's unknowns, implementation-side choices, and off-screen completion boundaries are kept as they are. The retained camera/rigid-body states must still actually be executed.

### Key Checks and Unknown Boundaries

Prioritize viewing in continuity: the same right leg's high swing and landing at about 2 seconds; the palm support near the ground with the staff sweep; at 4.1 seconds the right foot kicking off with the right foot landing first; at 7.1 seconds the left foot kicking off with the left foot landing first; the inverted hover and not yet having landed before the cut; the right boot catching the staff between the two foot tosses; the right fingers closing to catch the staff at about 15.35 seconds; the neck-shoulder staff roll transferring to the left hand; the two-hand overhead staff circle followed by the left hand releasing; and the right hand continuing to lift the staff at the end of the clip. These distinctions must be clearly visible from the corresponding official camera positions; it is not enough to realize only a few isolated poses.

From a single viewpoint, the following are unknown: exact three-dimensional angles, the boot–staff contact surface/force mechanism at each instant, brief sole or knee support inside the skirt, the hidden contact line of the neck-shoulder staff roll, the complete number of ground-contact steps in the running close-up, and the complete number of rotations after the high toss exceeds the top frame edge. During the inversion, the boot adjacent to the staff uses a sustained left-leg mapping; the visible supporting palm in the ground spin uses a left-palm mapping; the low forward-extended fist uses the left-arm mapping corresponding to the rear camera position. All three retain the limitations of monocular left/right determination, and no extra hand or foot swaps are fabricated based on routine conventions. Use the visible poses before and after and the stated surface-proximity relations for minimal continuous completion. Different hard cuts may omit intermediate actions, but a landing or hand change that is not shown must not be forced in to smooth across cuts.

The purpose of the small fasteners, the invisible back of the pointed tip, and the internal structure of the shoes are unknown; retain the recognizable shape layering, positions, and main colors, and for unknown areas use minimal production choices that do not alter silhouette or interaction. The final phase does contain changes in expression and staff end; the final state must not be changed into a prematurely frozen standard closing pose.

## END_STATE and REPRESENTATION_LIMITS

At exact T=20.020 seconds it is still: after the slight head tilt/smile at H01, the mouth opens at about 19.8; the right hand is the only hand gripping the staff, and the gold end lifts from the low position at screen left to an upper-left diagonal near shoulder height, with the black end descending/turning in the opposite direction; the left hand hangs low and has not gripped again. Preserve this small action trend; do not freeze early into a standard closing pose, and do not add a bow, a turn, or a complete new move. The video's 480 frames only reach 20 seconds, last sample 479 /24; quantize by the source −0.020 second duration, without global time-scaling.

REPRESENTATION_LIMITS: the boot-ankle staff-control contact surfaces, the palm support on the ground, the scissor kicks with two different takeoff/landing feet, the inverted hover and the posture of standing on the right with the left extended backward, the neck-shoulder staff roll, and each successive palm opening and finger closing all require human body structure; a fixed vertical body can only provide overall path / camera / independent P01 motion and control timing. The weapon being near the proxy must not be treated as already grasped / already foot-supported, and local foot insert shots must not stuff in an entire human-body column. 8.809–9.476 the original inverted near-hover still keeps its full duration; insufficient projection of the original pose must not be compensated for by toppling or scaling the human body. Occlusion caused by the long garment/hair and the unknown off-frame soles of the lower limbs are retained; do not add unseen landings, rotation counts, or ground-contact step counts.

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

Restore a long-staff technique performer's foot control, two tosses with spins, chasing and catching the staff, and hand-shoulder takeovers, preserving the multi-camera editing and the explicit slow hover.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

One person and one complete long staff; 16 hard cuts; all 51 windows; gold/black ends and staff length stable; two scissor-kick leaps with different support sides; the controlling party of the two foot tosses; right-hand catch / left-hand catch / two-hand grip then right single-hand grip; at the end of 20.020 the staff is still raised.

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
