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

# Q0｜case_0012｜Two Acrobatic Partners' Rise, Suspended Swing, and One-Handed Balance

## Case Specifications

CASE_ID: case_0012. Blender 4.5.3 LTS; render engine CYCLES. Frame size 1280×720, output scale 100%; constant 24 fps, fps_base=1. Content duration T=15 seconds; N=max(1,round(T×24))=360, official frame range 1–360; final video duration N/24=15 seconds, with a duration quantization difference of 0. Frame 1 corresponds to t=0, and frame 360 starts at 359/24 seconds, i.e., 14.958333… seconds. The content end point of 15 seconds differs from the start of the last frame by 1/24 seconds; 15 seconds serves only as the end anchor of the action, with no separate independent sampled frame, and the timeline is not compressed to 359/24 seconds.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

The required entities are H01, the shorter, slender upper performer, 1 body; H02, the taller, sturdy supporter, 1 body; and a flat gymnastics mat, 1 piece; there is no independent handheld prop, and no audience or third person. H01 has a fixed placeholder size of 0.42×0.30×1.45 m, and H02 is 0.54×0.38×1.75 m; the absolute values are an implementation choice, but preserve the relative relationship in which H01 is clearly smaller and, when standing upright side by side, reaches roughly H02's shoulder-neck/jaw level. Both are headless, limbless coarse bodies with unequal width and depth and front-back asymmetry, and their dimensions remain unchanged throughout the film.

The mat is a continuous support surface; its white boundaries and seams are not built as geometry or debug meshes, and only non-rendered planning data for the original venue extent/orientation is retained. Clothing, thin mesh layers, skirt panels, hair buns, hair bands, powder-white wrist areas, shoes, and local body parts have zero geometry. Contact between the two must not be achieved by adding palms, leg holes, or auxiliary pillars.

## Macro Path and Rigid-Body Execution Scope

At 0 s, H01 is toward the front left and H02 toward the back right; the gap between their hips is about the shoulder width of the smaller character, and the two rear-support areas are close together. From 0–1.333 s, they respectively move from a seated turn and a half-kneeling position closer together into a side-by-side position; after 1.3 s, H02's chest faces nearly toward the camera, and H01 is on his own right side, i.e., screen left. From 3.167–5.25 s, H01 first brings her feet nearly together and bends forward, and H02 moves from the side-rear to directly behind her with short steps as in the source; the two must not slide together. After 5.75 s, H01 leaves the mat; at 6.208 s, a high piked position; from 6.708–7.25 s, a low swing toward between/behind H02's legs; from 7.25–8.542 s, swinging in the reverse direction back to the front and rising. After 8.542 s, a high balance largely in place; after 12.917 s, both hands are restored and the legs brought together; from 14.542–15 s, a controlled descent in front of H02, but without landing on the mat.

Only the independently preservable center positions, facing relationship, and yaw are placed into the two fixed bodies. H01 must not be attached to nonexistent hand bones, and scaling, toppling, or swapping in shorter bodies must not be used to represent sitting, kneeling, or handstands. The route from 6.708–7.25 s requires a real gap between two legs, which H02's solid single body cannot provide; do not route H01 around an irrelevant side or pass it through H02 and then call it a success; record this conflict between the macro route and the fixed representation.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Space, Left/Right, and Camera

"Left/right hand/foot" always refers to the character's own anatomical left and right; "screen left/right" refers only to the screen projection. From roughly 1.3 s onward, H02's chest basically faces the camera, and H01 stands on his own right side, i.e., screen left. After entering the lift, H02 roughly maintains this orientation, while H01 changes orientation with the pike and the handstand, without the sides being swapped. Distances use the characters' shoulder width, foot length, and torso height as relative references; three-dimensional depth is constrained only when it is clearly visible.

At the start, H01 sits toward the front left and H02 sits toward the back right; their hips are about one smaller character's shoulder width apart, and the two rear-support areas are close to each other. The two then approach each other; H01 first stands on H02's right side, then moves to directly in front of him. The main lift takes place at a nearly fixed standing position; whole-body sliding of the two characters' root nodes must not substitute for the center-of-gravity adjustments after they have stood steady.

A single continuous shot, with a sports-broadcast-style, slightly elevated camera position looking down at the mat surface; it opens with a fairly close full-body framing and follows smoothly as they rise. From roughly 5.8 s onward, to accommodate the stacked bodies, the camera continuously pulls back and adjusts upward, and H02's height in frame gradually shrinks. Around 8.125–8.333 s, when entering the high handstand, some toe tips briefly leave the frame at the top edge; preserve the continuous motion of the leg lines visible before and after. The whole group in high balance is then contained within the frame again. The second half maintains a fairly distant full-body framing with only slight follow corrections; there are no hard cuts, orbiting camera shots, or added close-ups.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01: female appearance, light warm skin tone, small and slender build; red/burgundy fitted leotard, short pointed-petal skirt panels, a skin-tight thin layer, and thin sleeves reaching near the elbow; black-brown tight bun with a short red-pink band; barefoot; a little smiling/showing teeth early on, looking at the palm during balancing. H02: male appearance, light warm skin tone, taller with sturdy shoulders and arms; burgundy short-sleeved V-neck top, pink narrow waistband, black trousers, white thin soft shoes, black-brown short hair; his gaze follows his partner and the grip points. Clothing, hair, and expressions are all SEMANTIC_ONLY. Each character's own left and right are fixed throughout the film: in the two-handed phase, left to left and right to right; in the one-handed phase, the sole weight-bearing contact is right to right, and both partners' left arms are free.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

The coordination chain is: seated turn and kneeling up → at about 1 s, a left-hand grip leading to standing up side by side → leaning sideways and extending the free arms → at about 3.75–3.88 s, a double grip, left to left/right to right → H02 moves directly behind → at 5.25 s, both sink together; at 5.75 s, H01 leaves the mat → high pike → low swing through H02's legs and change of direction → reverse pull and rise → at 8.542 s, the left begins to release; at 8.667 s, a clear right-to-right one-handed grip → from 9.417–12 s, a sustained hip-flexed, legs-open balance → at about 12.875 s, left-hand contact; at 12.917 s, its weight-bearing is restored → at 13.542 s, legs together in a vertical handstand → descend, push up again, pike and lower; at 15 s, not touching the mat. The grip is not a toss; palm/finger clasps, elbow and knee cushioning, step counts, and left/right all follow the semantic windows below and are not replaced by a passive whole-body trajectory for the sake of simplification.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:00.250] Leg Sweep in a Rear-Supported Seated Position

GEOMETRY: the two independent identities retain their front-left/back-right initial positions and small changes in orientation; the seated pose, leg sweep, and alternating rear support are unobservable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 starts facing sideways toward screen left, her right leg extended long along the mat toward screen left, her left hip and knee already flexed. Her right palm supports on the floor at a position fairly close behind the hip, while her left arm is sweeping toward a farther rear-support point on the side near H02; at about 0.04–0.08 s, both palms are visibly in rear support. The left knee lifts first, and the left foot arcs around from above the right leg and in front of the body; the chest gradually turns from sideways to nearly frontal, and the hips make a very small pivoting movement on the mat surface. The right leg then begins to bend and draw in; the hips are not lifted directly into a standing position.

H02 starts with his back partially toward the camera and his head toward screen right, his right leg extended along the mat toward screen right and his left knee beginning to lift; his left palm supports on the floor behind the hip, on the screen-left side, while his right arm sweeps from diagonally above, across the chest, and downward. At about 0.17–0.21 s, the right palm lands at a new support point beside the hip, and both palms briefly share the support. His raised left foot first passes in front of the body, then is sent toward his own left side, to the outer screen-right side, while the right leg folds from long extension to under the body. Head, chest, and pelvis turn together toward nearly frontal and toward H01; it must not be only the neck turning. Although the two partners' palm support points are close in projection, no hand-holding between them is established at this point.

### [00:00.250–00:00.667] Drawing in the Legs into Facing Single-Knee Support

GEOMETRY: retain the relatively close/facing positions; do not bury the fixed bodies in the mat or swap in shorter bodies to simulate half-kneeling; each one's support sequence is retained as semantics.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 folds her left leg under her hips, with the left knee, shin, and instep gradually coming to rest on the mat; the right leg arcs in from the outer screen-left side, the right knee rises, and the right foot lands in front of the body, in the direction of H02. The right foot first finds the ball of the foot and then presses the sole down firmly, until at about 0.5–0.6 s a low position is formed with the left knee behind and the right foot in front. The right hand first releases from rear support and swings back toward the rear side; the left palm stays briefly on the floor and then also leaves the mat; the chest leans slightly forward over the right foot, and the head turns toward H02. The short red skirt edge flips open with the leg sweep and then falls back.

H02 is supported by the newly placed right palm and the drawn-in right knee; the left palm releases, and the left arm opens out toward the rear side for balance. At about 0.33–0.42 s, the left leg, nearly straight, sweeps low to the outer screen-right side, with the foot covering clearly off the mat; then the left knee bends and the left foot is drawn back along a front arc, landing in front of the body at about 0.54–0.63 s and pressing down firmly. The right knee stays behind, forming a half-kneeling posture corresponding to H01. The right palm lifts off at about 0.54–0.58 s; the body takes weight jointly on the right knee and left foot, chest and shoulders facing H01, and neither free hand bears any floor weight anymore.

### [00:00.667–00:01.333] Left-Hand Grip Guides Standing Up Side by Side

GEOMETRY: positions follow each one's rising-and-approaching route into a side-by-side position; the left grip at about 1 s is semantic only; adding hands or merging the two bodies is prohibited.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 first shifts weight onto the right foot and extends the right knee; the rear left knee leaves the mat, and the left foot follows forward and inward close to the floor; the left arm lifts from a low position toward the front of H02's chest. H02 rises using the left foot as the front support point; the right knee leaves the mat, the right foot swings in slightly from behind, and the left arm crosses in front of the chest to meet her. At about 1 s, both partners' left hands establish a stable clasp and then lift upward together; this clasp does not replace each person's own leg-driven standing up.

At about 1.17–1.33 s, H01's left foot lands on the inner side near H02 and begins to take weight, while the right foot prepares to extend toward their own right side, screen left; the right arm draws in from behind toward the waist, elbow slightly outward. H02's right foot lands on their own right side, i.e., screen left near H01, while the left foot remains at screen right, with a stance about shoulder-width. H02's left elbow passes over the top of the forehead, the forearm bending into an overhead arch, with the grip point above the two of them, biased toward H01's side; H01's left arm stretches upward and the torso rises upright. The two roots draw close into a side-by-side relationship within arm's reach, with their heads turning toward each other.

### [00:01.333–00:01.833] Inner-Side Weight Bearing and Free-Arm Extension

GEOMETRY: H01 stays on H02's own right side, and H02 slightly enlarges the footprint support area as in the source; the non-synchronized free arms are not represented as mirrored proxy jitter.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 bears weight on the whole sole of the left foot, while the right foot is sent out toward the outer side of screen left, right knee nearly straight and right heel raised, with only the pointed toe tips lightly touching the mat; the pelvis stays above the left foot, and the chest extends slightly toward H02. The raised left arm and the left-hand hold are maintained; the right elbow first bends beside the waist, then the right arm opens via the side and back toward her own right, which is screen left, to near shoulder height, with the wrist and fingers extending naturally downward. Her head gradually turns toward the camera, the corners of her mouth lift, and the tail of the red hair ribbon swings slightly, trailing the head turn.

H02 keeps the right foot beside H01; at about 1.6 seconds the left foot moves a little further toward his own left, which is screen right, first finding the floor with the forefoot and then settling, widening the support base. The left elbow still maintains the arched hand-hold above the head, and the right arm opens from behind H01 toward screen left, palm open; the chest and shoulders lean slightly toward her. Preserve the differences in amplitude and timing of the two people's free-arm openings; do not make them a fully synchronized mirror image.

### [00:01.833–00:02.500] Side lean and long arc gesture in front of the waist

GEOMETRY: Preserve the relative positions and spacing of the close side lean; the support at the back ribs, the toe point, and the forward bend must not be replaced by proxy interpenetration.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's right arm circles from the outer side to in front of the chest and extends long toward screen right, in front of H02's waist and abdomen, the elbow gradually extending, the wrist and fingertips drooping slightly; at about 2.17–2.33 seconds it reaches a fairly long forward reach, then lightly retracts toward the front of her own abdomen. Her head, left shoulder, and upper chest lean toward H02's right chest side and bow downward; the pelvis is still supported by the left foot, the right leg continues to extend outward with the toe pointed on the mat, and no new step is added.

At the same time, H02's right arm retracts from its outward-extended position to behind H01; at about 1.9–2 seconds the right palm makes contact on her own right side, between the back ribs and the side of the waist, forming a light encircling support; the right elbow is bent, and the palm must not hover in the air in place of contact. He lowers his head to look at her, his chest and right shoulder following along to lean toward the lower left of the frame; the left elbow stays above the head and the left-hand hold does not release. H02 keeps both feet in a wide stance, and H01's right hand does not grab his clothing as it passes in front of his waist. The side lean creates small wrinkles in the close-fitting fabric, and the short skirt hem mostly falls back.

### [00:02.500–00:03.167] High hand-hold descending in a forward arc

GEOMETRY: The two subjects remain within the same wide-stance area; the falling arc of the overhead hand-hold is preserved, and no new macro-level travel is added.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 recovers a straighter chest from the side lean, her head lifting to face forward, her smile visible again, and her right arm gradually lowering to her own right side. H02 brings the two clasped left hands around from above the head to in front of the two people; at about 2.8–3 seconds they pass in front of H01's forehead and through the shoulder-height area, then descend toward the front of the chest; his left elbow opens from overhead toward the front and outer side, and his right palm still supports H01's back and moves toward her shoulder side. As the grip point passes in front of their faces, front-to-back spacing between their heads and faces is maintained.

H02's chest and shoulders follow the descending arc and lean toward H01's side, while both feet remain at the original wide-stance points. H01's left foot continues to take the weight, and the outstretched right foot still lightly touches; by the end of the segment the right knee begins to relax in preparation for drawing in the leg. H01's head may lean lightly toward H02, but the full forward bow of the previous segment is not repeated.

### [00:03.167–00:03.875] Feet together, forward bend, and transition into a two-hand grip

GEOMETRY: H01 keeps its position in front, and H02 moves closer to the side-rear, adjusted according to the source yaw relationship; the backward arm extension must not be achieved by forcing one body through the other.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 first draws the outer right foot in along a low arc toward the body's midline and plants it, then the left foot closes in with a small step; at about 3.67 seconds both feet are nearly together, toes pointing toward the front-left of the frame, knees nearly straight, waist and chest leaning forward, head hanging down. Under the continuous hand-hold, her left arm rotates past her side to behind her, and her right hand is also passed back from the right side to H02; this is not the two arms crossing in front of the chest.

H02's left hand keeps hold of H01's left hand, and his right palm moves from her back/shoulder side to her right hand, establishing separate two-hand grips at about 3.75–3.88 seconds. He follows from the side-rear, closing in slightly; the right foot keeps its original support point, and at about 3.5–3.67 seconds the left foot draws in toward the rear of H01 and plants; his waist and chest face H01's back, and he does not tow her into a whole-body slide. The precise finger-interlock transition is briefly occluded by the arms; fill it in continuously according to the end-state relationship described above. H01's shoulders are opened backward, and the upper arms turn, following the orientation, into a clearer side view.

### [00:03.875–00:04.625] Backward-extended arms raised, then slowly lowered

GEOMETRY: H02's center displacement of a small half step toward behind H01 is preserved; H01 stays in place, and the raising and then lowering of the backward-extended arms is semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 keeps her feet together, both knees nearly straight, and her torso bent forward; her two hands behind her are each held by H02. At about 3.88–4.13 seconds, the arms lift from back-and-low into a diagonal upward spread behind the shoulders, elbows nearly straight, the chest extending slightly forward, the head still facing down; the legs and soles stay in place. Then the grip points slowly lower to behind her at shoulder height, the shoulder girdle dropping back slightly with them, and the elbows do not fold abruptly.

H02's arms receive her hands in front of his chest and shoulders, first raising the shoulders and elbows and then lowering them; the left and right grip points are separate, symmetric, and reachable. At about 4 seconds the right foot unweights and takes a small half step toward the front-left of the frame, in the direction behind H01; at about 4.13 seconds it plants and takes weight, while the left foot maintains support on the other side. His head looks at her arms, his torso essentially upright, and he does not press his body weight forward onto her back.

### [00:04.625–00:05.250] The supporter moves directly behind

GEOMETRY: H02 gradually moves directly behind H01, shortening the distance; the two subjects do not slide in sync.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 remains with feet together and bent forward, both hands extended backward, and does not take off early. At about 4.75 seconds H02 lifts the right foot again, swinging it toward the front-left of the frame to the rear side of H01, and sets it down at about 5 seconds; the left foot then follows in the same direction, forming a two-foot stance wider than shoulder width directly behind her by about 5.17–5.25 seconds. The steps are shorter than a full walking segment, their purpose being to shorten the distance from the torso to the grip points; each foot moves first and then lands, and the two feet are not dragged simultaneously.

As he approaches, both elbows flex and draw in, bringing the grip points from the far-extended position behind the shoulders to the sides of H01's body, behind the waist and hips. H01's shoulders and arms retract as the distance changes; at about 5.25 seconds there is a very small heel raise and upward lift, immediately followed by the joint squat; the head stays low, and the chest does not suddenly turn toward the camera.

### [00:05.250–00:05.750] Both sink down, then lift off the mat

GEOMETRY: H01's overall rise as it leaves the mat at source 5.75 seconds may be recorded, and H02 stays within its original area; the knee/hip sinking and the palm-and-finger support depend on anatomy and must not be pretended to be verified.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 first flexes both knees and hips, the buttocks lowering and the two knees separating along the direction of the toes, while the chest stays relatively upright; the left and right feet stand apart and stable on the mat, the elbows bend at both sides of the body, and both palms still each grip one of H01's two hands. H01 then flexes both knees and sinks, feet together, the chest lifting slightly from the forward bend, the arms maintaining the connection behind and to the sides of the body.

At about 5.58–5.71 seconds H01 first extends the knees, raises the heels, and points the feet, while H02, from a lower position, receives the upward force and begins to extend the hips. Around 5.708 seconds is the last moment H01's toe tips are still near the mat; by 5.75 seconds both feet are visibly off the ground. Her legs are pressed together and extended long, her head facing forward and down; H02's palms provide support through her palms and fingers, and no additional waist-hugging or buttock-supporting contact is added.

### [00:05.750–00:06.208] Legs together lifting into a high pike

GEOMETRY: H01's center rises to roughly the level above H02's head, still as the same identity; the fixed body standing upright only expresses position and does not represent support of the pike.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 continuously extends the knees and hips to rise, the shoulder girdle lifting and both elbows kept bent, bringing the grip points from in front of the waist and chest to both sides of his own shoulders and face. The right foot and left foot continue their wide-spaced support, the root moving mainly upward, without taking a big step. H01 first leaves the mat and rises in a posture with arms nearly straight and body fairly vertical, then lifts the legs held together toward the front-left of the frame, the toes following an upward arc to a diagonally forward-extended position.

At about 6–6.208 seconds H01's chest folds close to the thighs, the hips rise to near the top of H02's head, and the head is at the lower front-left of the frame, forming a clear hip-flexed pike; the knees are largely straight and the feet together and pointed. Her two hands are still connected to H02 behind and to the sides of her hips; her buttocks must not sit pressing on his shoulders as a substitute support point. H02's eyes follow her, his elbow tips pointing outward to the left and right, his palms keeping a gap in front of his face. The red short skirt hem flips outward due to the pike and the rise.

### [00:06.208–00:06.708] The pike swings forward and down from high

GEOMETRY: H01 descends continuously from the high position in front of H02, and H02 adds no big step; the clearance between the two bodies must be checked, and real palm support must not be claimed after passing through.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 does not release the hands and continues to keep the hips folded, letting the head turn from the upper left of the frame toward forward and down; with the hips temporarily on top, the head and the feet of the joined legs gradually point downward, and the body performs a face-down downward swing about the two grip points. The legs are close to the chest and abdomen but do not pass through the head; the knees stay nearly extended or yield only minimally; there is no independent, hands-free flip.

At the start H02's two hands are near the sides of his face, elbows opened outward; then he continuously guides the grip points to in front of the chest and abdomen, the elbows adjusting their bend as they descend. The shoulders, chest, and pelvis coordinate to absorb the swing, the feet stay apart left and right, and the knees relax again from near-straight. H01's head passes in front of his body; the two people's necks and faces maintain a real gap, and the grip points do not instantly pass through H02's chest cavity.

### [00:06.708–00:07.250] Low pike passing between the legs and changing direction

GEOMETRY: Preserve the specified route in front of the body → between the legs → low point behind as the key unmet constraint; the solid H02 has no leg opening, which is explicitly unobservable/conflicting, and no detour is used as a fake fix.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 continues to flex the knees and hips and sink, bringing both hands to in front of the pelvis, the two feet apart to leave a body passage for H01; the right foot and left foot each keep their support points, and the knees must not clamp her between them. H01's folded torso and joined legs swing down from in front of him to between his legs and behind him, the hips and back descending below his knees, while the head and pointed feet move toward the right side of the frame, partly occluded by H02's left leg.

At about 7.08–7.25 seconds the lowest point and direction-change zone is reached: H01 still hangs in the pike from the hands, buttocks and back slightly above the mat, head and feet extending low toward the right of the frame, arms connecting upward to H02's hands; no mat support point is established by the head, buttocks, or feet. H02's chest leans slightly forward, the elbows drawn in near the front of the abdomen, the knees maintaining fairly deep flexion. The downswing first slows down and, after the low point, prepares to reverse; the upper and lower limbs do not all freeze.

### [00:07.250–00:07.875] Reverse lift from the low point back to the front of the body

GEOMETRY: H01 reverses from the source low point and rises back in front of the body; H02 keeps only minor center adjustments; do not jump to the high position at the lowest point.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 first extends the knees and hips, then lifts the shoulders and bends the elbows, bringing the grip points from in front of the pelvis back to the front of the chest and beside the face. H01's folded body reverses from the low position behind H02 back to the front of the body; the head returns from the lower right of the frame to the lower front, the hips rise noticeably, and the legs stay together with pointed feet; only toward the end of the segment do the hips gradually open, with no direct jump into a handstand at the lowest point.

During the rapid exertion, H02 clearly raises both heels, supporting mainly on the balls of the feet and the toe bases. At about 7.83 seconds the right foot briefly unloads and lifts slightly, making a small adjustment of no more than half a foot length toward his own right, which is screen left, while the left forefoot remains the main pivot; the right foot's settling continues into the next segment. The chest returns from leaning forward to nearly upright, then tilts slightly back, and the head lifts following the grip points. H01's bun stays compact, and the ribbon and small skirt panels lag behind the reverse acceleration.

### [00:07.875–00:08.542] Hip extension press and unfolding of the handstand leg line

GEOMETRY: H01 rises to the high position; the original shot should crop part of the toes during 8.125–8.333 seconds; the fixed body cannot provide evidence of the leg line, and the camera still retains the original follow/pull-back.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At about 7.92 seconds H02's right foot completes its adjustment and lands, after which both heels are gradually lowered; by about 8.08–8.13 seconds both feet return to fuller sole support, and the root stays stable between the two feet. Both sets of grip points are pushed up from beside the forehead to above the head, the elbows gradually extend, the chest leans slightly back and then draws back in, and the eyes always look upward.

H01 opens the hips along with the rise; the legs go from a downward-folded, close shape and rise along an upper arc on the right side of the frame. At about 8.04 seconds the legs point diagonally upward nearly together; at about 8.08–8.13 seconds they begin to split, abducting without waiting to come fully to rest. The shoulders, elbows, and palms form a nearly straight handstand load-bearing chain, with the head above the hands and below the shoulders, facing the grip points. At about 8.25–8.33 seconds the legs form a high, wide V and the torso tends toward vertical; during this short stretch part of the toes briefly leave the frame and are filled in with minimal continuity based on the lower-leg direction visible before and after. By 8.42–8.54 seconds, the right leg extends diagonally toward screen left while the left leg remains closer to straight up; both knees are basically straight, both feet pointed, and the skirt panels flip over with the inversion.

### [00:08.542–00:09.417] Releasing the left hands and establishing right-hand balance

GEOMETRY: The two identities' relative positions at the high position are maintained; the left-hand release at 8.542–8.667 seconds and the continuing right-to-right contact are semantic contact.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At about 8.542 seconds the two left hands begin to let go, and by 8.667 seconds the separation is visible; the load-bearing contact of H01's right palm on H02's right palm is maintained throughout. H01's left arm lifts away from its original downward support direction and extends outward toward screen right, elbow nearly straight, palm and fingers spread; H02's left arm also opens from above the head toward his own left, which is screen right, first fairly high and then lowering toward shoulder height. The two must not swap load-bearing hands at this instant.

H01 actively pushes out the right shoulder, right elbow nearly straight, with the chest and abdomen still connected to this supporting shoulder; the pelvis gradually folds and shifts toward screen left. The right leg lowers into a long, nearly horizontal extension toward screen left, and the previously higher left leg also slowly lowers and unfolds in the depth direction of the frame; its projection is slightly higher and shorter, kept in a separate layer from the right leg. Both feet are pointed and the leg lines are basically extended, not folded into a tuck. Monocular footage cannot determine the exact depth of the left leg; for an executable completion, the left leg may unfold diagonally toward the camera to obtain this slightly shorter projection, while keeping normal hip and knee shapes. H01's left arm extends diagonally on the other side of the body for balance, with the head facing the right-hand grip point. H02's right arm is nearly vertical with the right shoulder raised, and the left arm ends up nearly horizontal, palm facing down or slightly forward; the chest adjusts slightly toward beneath the supporting hand, and the feet do not change steps.

### [00:09.417–00:12.000] Sustained one-handed hip-folded split-leg balance

GEOMETRY: The high-position center is stable during 9.417–12 seconds; small real balance positions may be recorded, without adding cyclic bouncing or walking along the mat.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 maintains the complete shape from the previous segment: right hand load-bearing, left arm extended diagonally outward, both legs unfolded with folded hips. The right leg extends long and nearly horizontal on the left side of the frame, while the left leg separates in the depth direction with a shorter and slightly higher projection; the two feet remain separate throughout and must not be merged into a legs-together side raise. Using largely extended knees as the baseline, the shoulders, waist, and hips make tiny, continuous balance corrections, and the head faces the palm. The left fingertips adjust slightly, with no repeated arm waving.

H02 supports steadily with the right palm, right elbow nearly straight and shoulder raised; the feet are about shoulder width or wider with toes slightly turned out, and the sole support positions are maintained. The pelvis and chest make very small balance corrections, the left arm extends toward screen right at shoulder height with the elbow slightly relaxed and palm facing down, and the neck tilts back to look above the right hand. He does not repeatedly bend his knees and bounce, nor walk along the mat surface. This relatively stable hold continues until about 12 seconds; the bun and garment pieces have only small follow-through motion, and there are no new contact events.

### [00:12.000–00:12.917] Return of the left hands and recovery of two-handed support

GEOMETRY: Keep the right-side support region; at 12.875–12.917 seconds the left palms taking load retains its sequence at the semantic level; do not judge a grasp merely because the blocks are close together.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At 12 seconds it is still a one-handed balance. Between then and 12.5 seconds, H02's left arm begins lifting back along a lateral upper arc with the palm turning upward; H01's left arm reaches back downward from its diagonal outward extension toward the original grip point. The right-hand pair bears load throughout, and H02's two feet and right-shoulder support chain stay stable; the right hands are not released first because the other hands are returning.

H01's left leg lifts from its shorter front-to-back projection toward the upper right of the frame, while the right leg still extends nearly horizontally toward screen left; the leg shape gradually re-opens into a wide V, and the waist and hips adjust toward between the two pairs of hands. At about 12.875 seconds the two left hands approach and make contact, and by about 12.917 seconds a load-bearing palm-and-finger mating has been restored; the load transfer is gradual. H02's left elbow bends slightly outward to accommodate the height, then supports together with the right arm. H01's head looks between the two pairs of palms, without adding a head turn for a bow.

### [00:12.917–00:13.542] Wide V closes into a legs-together vertical handstand

GEOMETRY: The high-position center is continuous; the legs going from wide V to together is semantic; they close only after the double grip is restored.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Once the two-handed grip is stable, H01's right leg draws in toward the centerline along an upper arc from the left side of the frame, and the left leg moves toward the centerline from the upper right of the frame; the closing of the two legs is continuous with a readable amplitude, knees straight and toes extended. At about 13.2 seconds it is still a clear wide V; at about 13.5–13.542 seconds the legs press together, and the pelvis, chest and shoulders, and feet tend toward the same vertical line; it must not turn directly into legs-together at the moment of regripping.

From about 13.17 seconds, H02 slowly bends both elbows, the right elbow toward his own right outward side and the left elbow toward his own left outward side, lowering the grip points from the highest point above the head to above the forehead; the shoulders lower correspondingly, the chest continues to stay upright, and the head tilts back to look up. The feet do not change position, and the knees initially stay fairly straight; H01 lowers as a whole with the grip points but the arms still support, and does not fold at the hips on its own during this phase.

### [00:13.542–00:14.167] Legs-together handstand lowers as elbows and knees bend

GEOMETRY: H01 gradually lowers with the support height, and H02 keeps the ground stance; H02 must not be shortened to simulate knee bending, nor may H01 be dropped onto the shoulders.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 maintains the handstand with legs together, feet pointed, and knees and hips extended long; the shoulders push out, both elbows are nearly straight, and the head looks slightly down at the palms. H02 lowers the palms to beside his own head and above both shoulders, both elbows clearly bent and forearms pointing up, with the palm spacing still reachable for H01's shoulder width; from about 13.71 seconds he further bends the knees and hips, the pelvis sinks slightly, and the chest stays basically upright.

H02's right foot and left foot stay grounded with a wide spacing, each knee pointing toward the corresponding toe direction, and the pivot points on the mat do not slide as the body sinks. By about 14–14.167 seconds the lower lifting height is temporarily stabilized; H01 has not dropped onto the shoulders or the mat, nor folded into a tucked-knee posture. Both people's faces mainly face the contact region, and the fabric wrinkles deepen with H02's knee and hip bending.

### [00:14.167–00:14.542] Pushing up again, then initiating the legs-together folded lowering

GEOMETRY: After a small upward push, H01 begins lowering toward the front of the body; keep the same two people and the same positional relationship, with no hands-free flight.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 rises from the slight squat by extending the knees and hips, pushing the shoulders and palms slightly upward while the elbows still retain some bending margin; the right foot and left foot maintain the original wide pivot spacing. H01 is initially still in a legs-together handstand, then the whole leg line tilts from vertical toward the right side of the frame; from about 14.33 seconds both feet move along a lower-right arc, the hips gradually fold, and the chest and shoulders are still supported by the two pairs of palms.

H02's eyes follow her hips and legs, and the left and right forearms each adjust direction so the grip points are not pulled into a single crossed line. H01's legs are together, knees kept largely extended, and the foot motion precedes the large descent of the head and chest; the short skirt panels flip with the leg arc. This is the onset of a controlled, gripped lowering; no additional release-and-flight is added.

### [00:14.542–00:15.000] Unfinished folded descent with both hands held

GEOMETRY: H01 descends in front of H02's body and still has not landed on the mat by the end of the clip; if the fixed-body space cannot accommodate this, record the key limitation, and do not flatten or embed H02.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 continues folding the legs-together from the upper right of the frame along a forward-downward arc toward near the chest and head; the hips are still fairly high, both the head and the feet descend in front of H02's head and chest, and the body transitions from a straight handstand to a deep hip-flexed fold. The knees are largely extended and the feet pressed together and pointed, and the left and right arms still connect separately to H02's two hands; where they overlap, keep depth separation between the legs, head, and forearms, with no body interpenetration. The small skirt panels and hair ribbon swing back with the rapid lowering.

H02 keeps standing on both feet, with both elbows folded beside the head, the left forearm beside the forehead and the right forearm close to H01's head and body outline; the palms and fingers turn with her fold but do not suddenly slip off. The chest and shoulders follow the descent slightly, the head slowly shifts from looking up to looking in front of the body, and the ankles make small stabilizing adjustments. By 359/24 seconds, H01's hips are still higher than the head and chest, the head and the legs-together feet descend in front of H02's body, the feet have not touched the mat, and H02 is still supporting. Continue this unfinished lowering trend to the 15-second endpoint, without adding standing steady, landing, a finishing pose, or the next full round of movement.

## Semantic checkpoints, source uncertainty, and unknown boundaries

When this section checks human-body/soft-body details, it uses semantic retention in the final video rather than a L0 geometric pass; the source's unknowns, implementation-side choices, and off-screen completion boundaries are kept as they are. The retained camera/rigid-body states must still actually be executed.

### Contact and Visible Outcome Check

| Time range | Relationship the official camera must make readable |
| --- | --- |
| 0–0.667 s | H02 shifts from a rear support on the left palm to the right palm, tucks the right knee in, and swings the left foot around the outside and back before setting it down forward; H01 has the left knee behind and the right foot forward; the two do not stand up at the same time without a point of support. |
| About 1.33–2.5 s | An overhead arched hold, left hand to left hand; H01 bears weight on the left foot with the right toes pointed outward; during the side lean, H02's right palm steadies H01's back ribs/side of the waist. |
| 5.75–8.542 s | Both pairs of palms stay continuously connected; H01 first pikes in a high position, then swings low between the legs, then rises back in reverse; this must not be replaced with a free toss/flight; H02's knee and hip flexion/extension and small right-foot adjustments are visible. |
| 8.667–12 s | The only weight-bearing hand pair is right hand to right hand, and each person's left arm extends outward; H01's two legs fold and spread near horizontal, with long/short projections and depth separation. |
| About 12.875–13.542 s | The left palms gradually re-grip, then the large V closes into a straight handstand with the legs together; the two events occur in sequence. |
| 359/24 s | H01 pikes and lowers under a two-hand hold, not yet touching the mat; preserve the unfinished trend. |

### Uncertainty and Final State

The absolute three-dimensional height, the exact front-to-back distance between the left and right legs, the actual forces, the interior of the gripping fingers, and the occluded wrist angles cannot be measured directly. The initial rear-support palm placement and the finest ground-contact moments of several fast movements show motion blur; use the given front and rear support points and the continuous paths for minimal completion. From approximately 8.125–8.333 seconds, part of the toes is indeed beyond the top edge; maintain the direction of the preceding upward extension followed by the leg split; do not add a full turn of body rotation in the invisible region. The depth of the left leg during the one-handed balance is not unique; a leg split angled slightly toward the camera has been explicitly adopted as the production choice, giving priority to preserving the visible long and short projections, the separation of the two feet, and normal joints. During the H02 push-off, a very brief moment of both feet being airborne simultaneously cannot be reliably confirmed; adopt the continuous solution of the observed heel raise, left forefoot support, and one small right-foot adjustment.

The boundary of tape/chalk powder on the light-colored wrist areas and any thin-layer back connections are unknown; do not add invisible thick structures, text, or extra accessories. At 12–12.5 s, the finer starting moment of the free arm's return has not been independently and precisely located; keep the transition from stable balance to a single continuous return. There is no confirmable landing after the last frame; at the end of 15 s, only continue the pike descent that has already occurred, and do not complete it into a full ending.

## END_STATE and REPRESENTATION_LIMITS

At 15 s, H01 is still in the two-hand-held controlled lowering: the hips are high, and the head, chest, and together-legs foot end are descending in front of H02's body, with both feet not touching the mat; H02 continues providing support while standing on both feet. Preserve the unfinished trend up to 359/24 s and the 15 s endpoint; do not add standing steady, landing, or a next round. The two rigid bodies can only provide persistent identity and relative position; they cannot prove the pike or an actual two-hand hold.

REPRESENTATION_LIMITS: sit→kneel→stand, the side lean with waist support, the full two-hand suspended swing at 5.75–8.542 s, passing between the legs at 6.708–7.25 s, the one-/two-hand switch at 8.542–12.917 s, and the final pike descent all depend on limbs/deformable poses. Fixed solid bodies cannot simultaneously provide exact frame occupancy, a passage between the legs, and palm contact; in particular, do not fake the low swing passing through by having H01 pass through H02 or by adding a new gap. Real human support and joint checks are recorded as unobservable; skeleton checks are recorded as not_applicable. The source's out-of-frame toes at 8.125–8.333 s remain cropped; do not add a full turn based on unknowns.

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

Two acrobatic partners perform a continuous seated turn and rise, a joint lift-and-hold, one low-position swing, a right-hand balance, and a two-handed lowering, preserving the original single sports-broadcast shot.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

The identities and size difference of the two people, left-to-left/right-to-right, the sole right-to-right load bearing after the left is briefly released, H01 going first high then low to thread through the legs and then rising again, all 22 windows, the original out-of-frame toe tips, and not yet having landed on the mat at 15 seconds.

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
