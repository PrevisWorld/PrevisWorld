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

# Q0｜case_0018｜Solo Left-Foot Bowl Balancing, Three Leg Sweeps, and Table-Hugging Roll

## Case Specifications

CASE_ID: case_0018. Blender 4.5.3 LTS; final engine CYCLES. Frame size 960×720, output scale 100%; constant 24 fps, fps_base=1.0.

Content duration T=12 seconds; N=max(1,round(12×24))=288, official frame range 1–288. Frame 1 corresponds to t=0, and frame f samples t=(f−1)/24; finished duration N/24=12 seconds, duration quantization difference N/24−T=0. The start time of the last frame is 287/24 seconds, i.e., 11.958333… seconds; it differs from T by 1/24 seconds. Keep the 0–12 second action axis; T serves only as the anchor for the continuous trend at the end, and the whole film is not compressed into the last frame. Hard cuts occur on the original seconds axis, and official samples use the shot in which they fall; the first post-cut samples at 8.700 seconds and 10.700 seconds are frame 210 and frame 258 respectively, each later than the cut point by 1/120 seconds.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

Required entities H01: the sole performer as 1 fixed headless, limbless, asymmetric coarse body; P01 the fixed round table as 1 support coarse body; P02 the stacked bowls on the foot as 1 rigid-body group; plus ground 1 plane. H01 implementation size 0.44×0.31×1.60 m; P01 uses a single closed low-edged body that is wide at the top and tapers below, with a complete horizontal top surface, diameter 1.60 m, total height 0.72 m, including the stand/low-base support volume; the values are implementation choices within the source proportions. The deep teal table top and gray-white sides are only material zones on the same body. Table seams, edge trim, small rings of unknown function, and ring-foot subdivided parts are all omitted; the table surface must not actively rotate to stand in for human motion.

P02 one tightly stacked group coarse body, width 0.20 m and height 0.24 m as an implementation choice on the order of one foot length; stable simple bluish-white color, near-vertical axis, overall silhouette coarsened, without splitting out internal details such as the five or six horizontal rims or the small bottoms of inverted bowls. The exact original total number of individual bowls is unknown; there is only 1 group as a persistent entity, not dispersed into multiple bowls. Costume, waist panel/tassels, trouser cuffs, hair bun, flower ornaments, and hands and feet all have zero geometry.

## Macro Path and Rigid-Body Execution Scope

H01 always stays within the top surface of P01, never stepping on the ground or the low base. P01 is fixed throughout. P02 the actual independent rigid body varies continuously with small left-right/up-down changes in the high zone of H01's semantic left foot, with its axis roughly vertical and top facing up; its attachment does not change during 0–12 seconds; after the cut at 8.7 seconds it adjusts along the new shot's starting state, and after 10.7 seconds it keeps the same relation offscreen, without falsely adding a bowl placement or a fall onto the table. P02 must not be placed at the top of the human column and passed off as left-foot contact, nor may it rise and fall with the free right leg's large arc.

H01 records only the source's small overall displacement within the table area /yaw as geometry; the right leg's three large arcs and the table-hugging roll itself are not demonstrated by the coarse body's shape. The right foot's low positions are successively screen right, left, right, left on the table; the three complete large sweeps are 1.367–2.6 right→left, 3.8–5.2 left→right, 6.4–7.6 right→left, preserving each upward arc/crossing/descent. The hard cut to supine at 8.7 seconds needs no added falling transition; the subsequent shoulders/back→chest side→prone sequence and the table-hugging side roll after 10.7 are all kept semantically, without toppling or flattening the proxy.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Space, Left/Right, and Camera

Own left and right are defined by H01's body; "screen left/right" refers only to the current camera frame. Based on the clearer supine frontal view, the leg continuously supporting the bowls is fixed as the own left leg, and the other is fixed as the right leg; this identity is maintained during the early inversion, twisting, and projected crossings. The table surface is the height reference for all palm, foot, and shoulder-back contacts, and the performer does not step onto the ground or the low base. Distances and angles without a reliable scale are rough observational estimates; normal joints and specific contact relations take priority.

0–8.700 seconds is a single shot. It begins as a slightly downward-looking stage long shot, with the table surface and bowl-shaped stand both complete; H01's inverted silhouette and the bowl group on the foot occupy a small area in the center of the frame. From about 4.8 seconds it gradually pushes in or zooms, and after 6.4 seconds it is noticeably closer; during 7.0–7.5 seconds the top of the stacked bowls briefly crosses the top edge of the frame, and after 7.6 seconds the composition is slightly adjusted so the complete top circle is visible again, with most of what lies below the table surface out of frame. The body remains within the original table area; the magnification is not the performer walking toward the camera.

At 8.700 seconds there is a hard cut to an oblique, higher overhead view, with H01 already lying supine on the table surface. The teal circular surface occupies most of the frame; the head starts at the upper left, the hips at the lower center, and the bowl-supporting foot at the top. The camera adjusts slightly with the body, and when the hips curl, the top of the bowls or the free foot occasionally approaches or crosses the edge. This cut does not show the transition from the handstand down to supine; it directly resets the camera and the visible pose.

At 10.700 seconds there is another hard cut to a close-up of chest, head, and hands near the table surface; at the start the head is on the right side of the frame with the chest facing obliquely upward, and later the face rolls downward and crosses the frame. Only part of the hips and the white trousers shows at the top edge, and both feet and P02 are cropped out of frame. Maintain the relationship among the round table's arc edge, the table-surface contacts, the head and shoulders, and both hands, and use slight follow movement to keep the face and hands; at neither cut is there interpolation across shots, and no slow-motion transition is added.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01: female appearance, slender and long-limbed, warm light-brown skin, a tight black bun at the back of the head with small yellow flowers, red long sleeves with white cuffs, white-pink trousers, a pink waist panel with yellow-edged short tassels, and bare feet constitute a stable finished-film brief, with zero geometry. Based on the clearer supine frontal view, the left foot is fixed as continuously supporting P02, and the right foot is responsible for low table contact/large sweeps; the minimal source convention for the early palm changes is that the right stays as the pivot first, the left fills a new position, then the right follows; do not falsely claim to have measured which palm bears the weight.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

It starts already inverted with the right leg at the tail of its descent, the left foot continuously supporting the bowls. The right foot first lands on the table's right, then through three complete sweeps alternates to left, right, left; during each stable low-foot period the palm group changes position and the chest and shoulders change direction; do not reuse the same cycle. At 8.7 seconds cut to supine with the left foot balancing the bowls, right knee tucks/right leg extends upward, hips curl to shoulder-back support, turn to chest side, prone low extension; at 10.7 seconds cut to the chest-head-hands close-up: right palm lands on the table → left palm turns over to the table edge → right hand tucks under the chin and then circles over the top of the head → left palm presses flat; at 12 seconds still rolling against the table. P02 no foot change, no hand catch, no tossing/scattering/falling onto the table; finally offscreen, follow the minimal choice of the original left foot continuously supporting the bowls.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:00.233] Already Inverted, Right Foot Lowers Toward the Table

GEOMETRY: P01 fixed, P02 facing up in the left foot's semantic high zone; the right foot's table contact at 0.20–0.23 is semantic only; do not add a foot to the proxy.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's left foot and P02 are above the center of the table surface, the left knee has a slight natural curve, the sole faces up, and the bowl group does not wobble or scatter. The right leg has already swept down from its earlier high position; at the start the right foot is on the screen-right side of the body, lower than the pelvis but higher than the table surface, and it continues descending along an outer arc as the knee gradually extends. The head, chest, and shoulders are offset to the lower left of the vertical axis on screen; the right palm mainly bears the support while the left palm stays nearby to compensate, both wrists keeping the palms facing the table. At about 0.20–0.23 seconds the ball of the right foot reaches the table surface, landing about half a shoulder width to the screen right of the palm group, after which the heel presses down. The pelvis lowers slightly and the lower back arches to absorb the landing, while the left foot keeps supporting the bowls; the pink trouser cuffs hang down and gather.

### [00:00.233–00:01.367] Right Foot Stable, Chest/Shoulders and Both Palms Shift Slightly

GEOMETRY: P02 small adjustments, H01 only a small shift within the table area /yaw; the palm-group/chest-shoulder turns do not deform the proxy.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot takes weight on the screen-right side of the table, toes pointing slightly toward the outside of the table, knee kept slightly bent to nearly straight; the left leg is still raised high, and the left ankle makes fine adjustments to keep the bowl bottom level. The chest and shoulders move from the lower left of the vertical axis, through a more centered inverted silhouette, to the lower right, with the head turning along with the chest rather than only twisting the neck. At about 0.33–0.70 seconds the left palm, following the established convention, moves away in a small arc toward the screen front-left, then the right palm closes in and follows; the palm group stays at the center of the table, with only slight bending and extending of the elbows. By 0.8–1.3 seconds the contact of both palms is relatively stable, the back arch and low foot position are kept, and only the chest and shoulders adjust slowly. Around 1.33 seconds the right foot begins to unload weight and the pelvis rises above the palm group, preparing for the upward sweep; the whole body does not freeze at the segment boundary.

### [00:01.367–00:01.900] First Upward Sweep of the Right Leg Toward Screen Right

GEOMETRY: The first upward sweep of the right leg is semantically explicit; P02 only shifts slightly with the raised left foot and does not follow the right leg's large arc.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot unloads from its original footprint, has left the table by about 1.4 seconds, and rises quickly along an outer arc on the screen-right side away from the hand group. At 1.5–1.6 seconds the right leg is nearly extended sideways, the right foot reaching about pelvis height and roughly one leg length from the axis, knee almost straight; the foot then continues rising, and at 1.7–1.9 seconds the right leg and left leg form a gradually narrowing high V shape. The supporting palms stay compact, the shoulders press down toward the table, the chest and shoulders open slightly toward screen right, the hips actively drive the leg upward, and the left knee and ankle make small compensations. The head remains below the shoulders facing the table, and the toes of the right foot stay away from the stacked bowls. P02 only shifts slightly with the raised left foot, keeping the top circle facing up; the waist ornament and trouser cuffs lag slightly behind the leg.

### [00:01.900–00:02.167] Right Leg Closes In at Height and Crosses the Vertical Axis

GEOMETRY: P02 high and nearly vertical; the right leg crosses the axis without touching the bowls; the fixed body has no two-leg topology.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At height, the right foot closes in beside the left lower leg, still clearly below the bowl group; the knee bends slightly, and the right foot passes along an arc with front-back clearance from the left leg, not passing through the knee or the vessels. The hips and chest keep twisting, and the front-back layering makes the two trouser legs briefly overlap in projection; the supporting palms and pelvis keep adjusting, and the head stays roughly at the lower right of the vertical axis. About 2.0–2.1 seconds is the pass-through and change of direction, after which the right foot turns toward screen lower left while the left foot continues to support the bowls steadily; do not replace this pass-through with a pause in which both feet kick straight at the same time.

### [00:02.167–00:02.600] Right Leg Descends on the Screen-Left Side

GEOMETRY: P02 still makes small adjustments at height; the right foot landing on the table's left side at 2.43–2.6 is kept semantically.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg comes out of the overlap and extends from the abducted hip toward screen lower left, first lengthening the descending arc with the instep, then slowing as it nears the table surface and preparing the sole. At about 2.3–2.4 seconds the right foot is close to the table surface, and within 2.43–2.60 seconds it presses down from the ball to the full sole, settling in a region about half a shoulder width to one shoulder width to the screen left of the palm group, toes pointing out toward screen left. The right knee bends slightly to take weight, the pelvis leans slightly toward that foot, the chest and shoulders stay low, and the lower back arches again. The left leg stays pointing up throughout, and the bowl group at height makes only very small lateral shifts and tilt corrections. Both palms keep supporting, and the left palm begins bending its elbow in preparation for the next outward move.

### [00:02.600–00:03.800] Right Foot Fixed on the Left Side, Body Returns to the Other-Side Silhouette

GEOMETRY: H01 turns slowly within the table area, P02 follows the left-foot zone; do not add an extra full yaw rotation to stand in for hand and foot poses.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot stays on the left side of the table; the heel may adjust slightly around the ball of the foot with the body's turn, but the whole foot must not slide across the table surface. The left leg stays raised, with the left sole continuing to support the bowls. At about 2.8–3.1 seconds the left palm fills in toward the screen front-right on the other side of the head, then the right palm makes a small adjustment; the palm spacing temporarily widens and then returns to compact support. The chest, shoulders, and head shift from the lower right of the vertical axis to below the axis and then to the lower left, the pelvis changes its arc direction accordingly, and the lower back keeps a large arch; no extra full spin may be inserted. At 3.1–3.7 seconds the pose is relatively stable, the right knee gradually straightens and steadies, and the left ankle makes fine adjustments to keep the bowls level. At about 3.77–3.80 seconds the right foot releases, and the shoulder girdle again bears the main support.

### [00:03.800–00:04.367] Second Upward Sweep Toward Screen Left

GEOMETRY: The semantics of the second upward sweep of the right leg from screen left are preserved; P02 does not topple.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot leaves its footprint on the left side of the table, first abducting, then rising along a high arc on the screen-left side; it has clearly left the table by 3.9 seconds, at 4.0–4.1 seconds the right leg extends sideways to pelvis height, and at 4.2–4.367 seconds it rises into a high V shape. The right knee is nearly straight, the ankle extended, and the toes pointing outward along the arc; the left leg stays raised with the sole facing up, and P02 does not tilt or topple with the free leg. The hips open first, the chest and shoulders follow the turn with a slight lag, the head is at the lower left of the vertical axis, both palms hold steady, and the elbows maintain natural extension. The yellow tassels fan outward and then catch up with the hip turn, and the right trouser cuff briefly flares up.

### [00:04.367–00:04.700] The Two Legs Close In Projection, Transitioning into Descent on the Right Side

GEOMETRY: P02 identity/position continuous; the clearance with which the right foot stays below and passes around the bowls cannot be verified with the coarse body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg continues rising until it is near the left leg; at 4.4–4.6 seconds the projections of the two legs momentarily almost close together. The right foot remains lower than the bowl bottom and does not touch the raised left foot. The pelvis lifts slightly, the waist arc temporarily lessens, and the right knee bends slightly as the leg passes around beside the left leg; the body's center of gravity stays within the range the palm cluster can support. After about 4.6 seconds the right foot has begun separating toward screen right, and at 4.7 seconds a clear small arc of lateral extension appears. The hands, shoulders, and hips all keep moving continuously, with no full-body hold.

### [00:04.700–00:05.200] Second descent back to the right side of the platform

GEOMETRY: P02 keeps the high left-foot zone; at 5.1–5.2 the right foot lands on the right side of the platform; after 4.8 the camera genuinely zooms in rather than moving the person toward the lens.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg extends along an outward arc toward the lower right of the frame; at 4.8–4.9 seconds it descends from pelvis height to a low position, and at 5.0 seconds the foot is already close to the platform. At about 5.1–5.2 seconds the forefoot contacts the platform, and then the sole presses down steadily; the landing point returns to screen right of the hand cluster, close to the first low footprint. The right knee and hip cushion slightly, the left leg again bends slightly into a vertical curve that maintains balance, and the foot and bowl group keep a stable high point. The chest and shoulders remain to the lower left of the axis; once in place, the next palm change begins: the right palm remains as the pivot while the left palm begins moving slightly outward, and the motion is not a simultaneous jump-switch of both hands. The camera begins zooming in continuously, making the costume geometry and the platform structure more discernible.

### [00:05.200–00:06.400] The right foot takes the weight; gathering momentum after the palm change

GEOMETRY: the camera keeps pushing in and the stand gradually leaves the frame; P02 makes small adjustments in the high zone; the semantics of the third right-foot lift-off from the platform at 6.4 are preserved.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot steadies on the right side of the platform, toes splayed outward and the sole genuinely in contact with the platform; the left foot supports P02 upward, with the left knee and ankle making only slight adjustments. At about 5.2–5.6 seconds the left palm moves along the platform to fill in toward the front left of the frame, and the right palm follows; while shifting, the two arms are one bent and one bracing, then they return to a compact, nearly straight support. The head and chest gradually shift from the lower left of the axis to the lower right, the pelvis moves smoothly between the supports on either side, and the lower back forms a long arch without becoming upright. At 5.8–6.36 seconds the low foot, both palms, and the upper foot form a stable configuration; the right leg is fairly straight in its low position, the right trouser cuff hangs down, and the tassels gradually fall back. Around 6.366667 seconds the right foot is still on the platform; by 6.4 seconds it has unloaded its weight and left, leading into the next upward sweep. The camera continues pushing in, and the bowl-shaped stand beneath the platform gradually leaves the frame.

### [00:06.400–00:07.033] Third upward sweep from the right side to the high position

GEOMETRY: the top of P02 is cropped by the upper edge as in the original 7.0–7.5; the third leg sweep is semantic only; the bowls must not be shrunk to avoid leaving the frame.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot lifts outward from the right side of the platform; at 6.4–6.6 seconds it passes quickly through a low diagonal extension; at 6.7 seconds the right leg extends nearly horizontally toward screen right; at 6.8–6.9 seconds it becomes a high V opened against the left leg; and at about 7.0 seconds it draws in close to the left leg. The right knee goes from nearly straight to slightly bent, the instep lengthens, and the white-and-pink trouser cuff moves continuously with the leg. In this closer shot the supporting arms appear as long, nearly straight red silhouettes; the palm cluster overlaps beneath the shoulders and keeps contact according to the declared two-palm completion. The head extends to the lower right of the shoulder girdle without touching the platform. The pelvis rises from a lateral bend toward a straighter handstand, and the chest and shoulders follow the hip rotation. The left foot is slightly flexed to steady the bowl bottom; the upper part of P02 is briefly cropped off by the top edge of the frame, but the bowls' identity, nesting, and support are never broken.

### [00:07.033–00:07.600] The right leg bends and extends via the left side and lands back

GEOMETRY: at 7.6 seconds the right foot semantically lands steadily on the left side of the platform; the composition is fine-tuned so the complete top rim of P02 is visible again; the bowls remain the same group.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

After passing the high position, the right foot travels toward screen left; at 7.1–7.3 seconds the right knee is visibly bent, and the right shin first reaches out laterally, then lengthens into a diagonal line toward the lower left. At 7.4–7.53 seconds the right foot continues downward, the toes approach the platform, and the shoulders and hips begin returning to an arched bend; around 7.566667 seconds the contact area is partially occluded, and by 7.6 seconds the right sole is clearly seen in contact with the platform. The foot lands on screen left of the palm cluster, toes pointing outward to the left, pressing steadily from forefoot to sole, with the knee cushioning slightly. The head remains below the shoulders, and the left leg keeps the vertical axis that holds up the bowls. The right trouser cuff falls back from flaring out to hanging down, and the hip tassels drop afterward; after the camera composition is adjusted, the top of the bowls is revealed again.

### [00:07.600–00:08.700] Right foot fixed, outer palm added, then cut

GEOMETRY: P02 stays in the same high zone, P01 does not move; before 8.7 seconds keep the low-foot/palm-cluster semantics; adding a falling-down transition is forbidden.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right foot stays on the left side of the platform, and the right knee gradually becomes nearly straight; the left leg continues upward, the top rim of P02 faces up, and the contact between foot and bowl does not change. At 7.8–8.1 seconds the close shot shows the other hand, originally close beneath the head, lifting and moving: per the fixed completion, the left elbow bends first, and the left hand moves along the outside of the head toward screen right, the palm turning down and the fingers spreading, landing steadily to the front right of the original palm cluster; the right palm keeps bracing and follows slightly. The shoulders and chest turn from a side silhouette into a more open inverted silhouette, the head moves with the chest to below the axis, and the distance between the two palms temporarily approaches one shoulder width. At 8.2–8.666667 seconds the low support of both palms and the right foot is maintained, with the pelvis high, the back deeply arched, and the left foot raised high, with only tiny posture adjustments. At 8.700 seconds there is a direct hard cut to the supine shot; no falling-down process is to be produced.

### [00:08.700–00:08.933] Overhead-view cut-in; supine, drawing in the right knee

GEOMETRY: 8.7 hard cut to the overhead-view supine starting state; P02 is visible according to the raised left-foot position in the new shot; H01 toppling the proxy over to simulate lying supine is not allowed; flag as a conflict.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

After the cut, at H01 the upper back and head already rest on P01, face up, with the head at the upper left of the frame and the hips at lower center. The left leg is raised nearly vertical, the left sole horizontally pushing up P02, with the bowl group at the top; the right leg starts extending diagonally from the hip toward the bottom of the frame, then the knee bends and the right foot draws back above the platform toward the front of the buttocks, the knee opening outward to the body's right, not touching the vessels. The right arm spreads toward the lower left of the frame and the left arm toward the upper right, elbows slightly bent, with open hands near the platform maintaining balance. At 8.8–8.9 seconds the right hip drives the right knee from a low position in toward the chest, the pelvis begins to curl up, the shoulders and back still provide support, and the head does not leave the platform prematurely. The white trim on the chest of the red outfit, the pink waist panel, and the yellow edging are clearly exposed.

### [00:08.933–00:09.233] Right leg extends upward; hips curl into shoulder-back support

GEOMETRY: P02 moves slightly upward and approaches/crosses the upper edge; the body-block hip curl/shoulder-back support is not observable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right leg extends quickly from its bent, drawn-in position toward the upper left of the frame; at about 9.0 seconds it forms a fairly large V with the vertical left leg, the right instep extended; at 9.1–9.233 seconds it continues drawing inward, and the distance between the two legs in the high position decreases. At the same time the hips clearly leave the platform, the lower back curls into a round arc, the upper back/shoulders become the main platform contact, and the head and neck naturally shorten, without propping the body on the top of the head. The right arm bends at the elbow and lifts from its original position on the left side of the frame past the side of the head, the right palm open toward the platform it is about to reach; the left arm still extends toward screen right and gradually bends at the elbow, preparing for the rolling contact. As the left foot moves slightly upward, the top of P02 briefly approaches or crosses the top edge of the frame, and the axis of the stacked bowls stays close to vertical. The waist tassels spread downward as the curling hips leave the platform.

### [00:09.233–00:09.633] Raised leg held; shoulder-back support shifts to the chest side

GEOMETRY: P02 emerges from the semantic overlap region of the two legs and stays facing upward; H01 has a small center shift; a proxy roll is forbidden.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The pelvis keeps drawing in beneath the raised leg and turns; the head and shoulders, from the initial face-up silhouette at the upper left of the frame, pass through a side-shoulder-on-platform position and roll toward screen right; the face is gradually occluded by the shoulder and arm, and the back and yellow waist edging turn toward the camera. At 9.3–9.43 seconds the right leg's projection is very close to the left leg's, then it opens out again from the other side of the left leg toward the upper right of the frame, with both knees generally fairly straight. After the right hand passes the side of the head it first seeks a new position on the platform, and the left hand draws in its elbow to follow; by 9.5–9.63 seconds, on the right side of the frame, palm and fingers can be seen spread out providing support, with the elbows naturally bent. Contact transfers continuously between the shoulders/back and the palms, never both off the platform at once; the order hidden by the body uses the minimal completion that satisfies these two end poses, and it must not be claimed that which shoulder bears all the weight was precisely measured. The left ankle keeps the bowl bottom facing up throughout; P02 re-emerges from the overlap of the two feet and is not brushed by the right foot.

### [00:09.633–00:10.167] Entering prone; the right leg sweeps open from upper right down low

GEOMETRY: P02 is at upper center, left of center, following the left-foot zone; for H01 there is no anatomical evidence for the prone-on-platform contact or the right leg's descent.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At H01 the chest and shoulders descend toward the platform, the head gradually comes to the right side of the frame facing the platform, and the back faces the camera; the pelvis remains higher than the chest. The left leg continues upward from the hip, the foot and P02 at upper center, left of center in the frame, with the left knee only slightly bent. The right leg is fully extended from the upper right of the frame; at 9.7–9.9 seconds it passes from diagonally upward on the right side to nearly horizontal, then opens toward the bottom and lower left of the frame, the right knee allowed to loosen slightly to clear the torso. The palms meet the platform on both sides of the head, both elbows bending outward, the shoulders and chest lowering in sequence, and the support shifts from the shoulders/back to the front of the chest and the area around the elbows and palms. By about 10.1 seconds the right leg has approached platform height, and the end of the foot may cross the bottom edge of the frame; no new kicking of the floor or stepping on the base is added. The yellow tassels sweep past, lagging behind the hip rotation, the red sleeves stay correctly attached, and the chest approaches the platform continuously.

### [00:10.167–00:10.700] Chest and abdomen against the platform; arms preparing for the next side roll

GEOMETRY: P02 makes small adjustments under the same ownership; before the cut at 10.7 seconds the chest-and-abdomen-against-platform semantics are still in motion; do not simplify this into the event already being complete.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The head is on the right side of the frame, the chest and abdomen lie low against the platform, and the pelvis gradually sinks; the right leg extends toward the lower left of the frame, staying low and no longer drawing back into the high V. The left leg still supports P02 upward, the left foot and bowl group make small roll corrections, and the bowls stay fitted against one another. Both elbows splay outward, the hands slide outward and forward on both sides of the head, palms and fingers spread, the elbows bending and then extending slightly; parts of the body continue turning on the platform, and the upper body is not frozen into a still frame of lying face down. At 10.3–10.666667 seconds the hips approach the platform, the yellow edging on the back and waist hangs back down, the right leg lengthens in its low position, and the head and shoulders begin preparing for a sideways turn. At 10.700 seconds there is a hard cut to a close shot, adopting the chest and head orientation already seen after the cut.

### [00:10.700–00:10.933] Close-shot cut-in; the right arm circles down from above the face

GEOMETRY: 10.7 hard cut to the original local close shot of chest, head, and hands; at P02/ both feet are out of frame; do not cram the whole person into the close shot, and do not invent a setting-down for P02.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

After the cut, only the raised portion of the hips, the chest, the head, and both arms are visible. The head is on the right side of the frame, the face and chest angled upward, the body pressing near the left shoulder and arm; the left arm extends along the platform toward the outside of the head, the left palm near the lower right edge of the frame, the elbow naturally bent. The right elbow is bent up higher, and the right palm circles from above the face toward the near side of the frame, fingertips relaxed and spread, the forearm rotating so the palm gradually faces the platform. At 10.83–10.9 seconds the right hand passes in front of the face without touching it, the chest and shoulders roll toward the platform accordingly, and the head turns from tilted upward to its side, close to the left forearm. The waist panel and tassels in the upper left of the frame are lifted by the roll. The legs, feet, and bowls are not in the shot; the prior character identity and minimal continuity are maintained, and no new leg technique is added on the basis of this close-up.

### [00:10.933–00:11.133] Right palm lands on the platform; side of the face close to the forearm

GEOMETRY: P02 continues off-screen; the right palm's platform contact at 11–11.1 and its relation to the side of the face are semantic only; the P01 boundary is maintained.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right hand continues descending toward the front left of the frame, first the fingers approaching the platform, then at about 11.0–11.1 seconds the heel of the palm and the finger pads flatten out, the fingers spread apart; the right elbow stays higher than the palm and bends outward, not collapsing into a reverse bend of the wrist. The left arm stays beneath the head and cheek, extending along the platform toward screen right, the side of the face close to the sleeve, the chest kept very low, and the head only lifting and lowering slightly. The right palm takes weight to help the shoulders and chest continue rolling, and the torso changes from lying on its side toward facing the platform; the yellow tassels on the hips first spread out, then hang down. In the close shot the eyes look toward the platform or the hand, the mouth goes from lightly closed to slightly open, and there is no clear exaggerated change of expression.

### [00:11.133–00:11.367] The face turns past center; the left hand flips its palm over to the platform edge

GEOMETRY: P02 is not lost while off-screen; the contact surface where the left palm turns over onto the real table edge is only P01, and with the hand missing, the contact cannot be judged complete.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The head moves from the right side of the frame toward the center, and the chest and shoulders rotate together with the roll; the head and neck do not shift sideways on their own. The right palm keeps pressing on the table and slides closer to the front of the chin, with the elbow bent; the left forearm moves out from under the cheek, and on the right side of the frame the left palm turns from slightly upward/sideways-facing to downward-facing, with the fingers passing over the rounded table edge. At about 11.3–11.367 seconds the left elbow flares outward and the left hand lands on the rounded edge, the thumb staying near the top surface while the other fingertips droop slightly along the curved edge, forming a visible edge-holding relationship; the hand must not penetrate the thin tabletop. The chest is low and the chin is very close to the table; the two hands do not leave at the same time. The clothing and head geometry remain continuous as the shoulders rotate.

### [00:11.367–00:11.733] Low chest rolls sideways, right hand draws in toward the chin

GEOMETRY: The same close-up of the table edge; H01 allows only the small-amplitude position /yaw; the chest's side roll is not to be stood in for by a whole-body topple.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The left palm and finger pads lightly hold along the rounded table edge, the left elbow keeps a wide outward-flared bend, and the upper arm lies across the side of the chest; the right palm is drawn in front of the chin, fingers pointing toward the front-left of the frame, gradually relieving part of its support. The head continues moving toward the left side of the frame, the face moving downward toward the tabletop, and the chest and shoulders turn lower with it; the body is not translating as a whole. At about 11.5–11.7 seconds this low posture slows down; the right hand passes near the area below the mouth and nose but is not stuffed into the mouth or nose, and the left hand's contact with the table edge is maintained; the white-and-pink fabric exposed at the waist and the yellow tassels still swing with a slight lag. Both legs and the bowl set remain off-screen throughout; the invisible state must not be written as the bowls having already come down or the act having ended.

### [00:11.733–00:12.000] Right hand reaches the top of the hair, left palm presses flat, action unfinished

GEOMETRY: P02 is still semantically supported by the off-screen left foot; right hand 11.8 resting on the top of the hair / left palm 11.9–11.966667 pressed flat are semantic only; no finishing pose at 12 seconds.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

The right hand rises from the side of the chin and circles via the temple to the top of the head; at about 11.8 seconds the right palm and finger pads are already resting lightly on top of the black hair, and the right elbow is outside the left of the frame or occluded by the body. The left hand gradually turns flat onto the tabletop from holding the rounded edge, fingers spread; at 11.9–11.966667 seconds the left palm presses down at a spot a little more than one palm-width outside the side of the head, the left elbow still flared outward and the shoulder slightly raised, forming a new side-roll support. The head stays tilted sideways with the face close to the tabletop, the right hand moves together with the top of the hair, and the chest and shoulders are still continuing to roll; the yellow hair ornament follows the head's rotation, and the red sleeves follow along correctly. The end is still a partial close-up of rolling pressed against the table, with no getting up, retrieving the bowls, standing upright, or taking a bow. The very short interval from after the last frame up to 12 seconds is treated only as a continuation of the same trend, with no new action peak added.

## Semantic checkpoints, source uncertainty, and unknown boundaries

When this section checks human-body/soft-body details, it uses semantic retention in the final video rather than a L0 geometric pass; the source's unknowns, implementation-side choices, and off-screen completion boundaries are kept as they are. The retained camera/rigid-body states must still actually be executed.

### Visible checkpoints

- From the start the performer is already in a handstand, the left foot balancing the same set of P02, the right foot lowered onto the table; the three complete big leg sweeps go in the order frame right to left, left to right, right to left, each with its own upward arc, overlap between the legs, and descent, not reusing the same cycle.
- At 1.5–1.9, 4.0–4.367, and 6.7–7.033 seconds it should read as the right leg rising from a horizontal abduction into a high V, while the bowls on the left foot stay facing upward; when the legs approach, there is a depth gap between them.
- The right foot makes stable contact in four successive low phases at the right, left, right, and left of the tabletop; the small adjustment steps of the palm group and the chest/shoulder change of direction occur during the stable low-foot periods, and the tabletop is not allowed to rotate in place of the overhead leg work.
- At 8.700 seconds the shot goes straight into the supine position, followed by curling the hips, drawing both legs in at a high position, turning the shoulders and back to the side of the chest, then lying prone with the right leg extended; the person's own roll and the stability of P02 must both be visible at the same time.
- At 10.700 seconds it is a close-up of chest, head, and hands; keep this hand sequence: the right palm lands on the table, the left hand turns over to hold the edge, the right hand finally circles to the top of the hair, the left palm presses flat again; the action is not finished at the end of the clip.

### Uncertainty and Final State

In the early part, the wide shot, the overlapping of both palms, and partial occlusion limit the identification of exactly which palm unloads first; the order of moving the left and right palms has been explicitly marked as a production completion. The timing of the low foot touching the table is estimated from adjacent visible frames; the internal pressure from toes to full sole cannot be measured, so only the observed contact, landing points, cushioning, and stability are implemented. The alternation of chest, hips, and head on either side of the axis and the leg-swing paths are clear, but the front-back depth around the axis and the exact accumulated rotation angle are not reliable enough; connect them with the minimal continuous lateral turn, without adding extra full self-rotations.

The outer layer rims of the stacked bowls and the inverted shape at the top are visible; the exact total count inside the nesting and each bowl's inner wall are unknown; keep the visible group shape, without filling in hidden structure or text. Joint angles are not precise measured values.

After 10.700 seconds both feet and P02 are off-screen; only a small portion of the white trousers at the hips remains visible. The minimal production choice is to maintain the same left-foot bowl-supporting relationship, letting the hips and legs cooperate in a continuous posture that can accommodate the shoulder and chest roll in the close-up, with the right leg keeping its previous low position extended; do not claim to have observed hidden foot placements, the number of flexions/extensions, or release of the bowl set. The only confirmed final state at the end of the clip is the left palm supporting on the tabletop, the right palm resting on the top of the hair, and the head and chest tilted sideways, pressed low, and continuing to rotate. The transition to T follows this trend; the ending pose and the rest of the full performance are unknown.

## END_STATE and REPRESENTATION_LIMITS

At 12 seconds it is still a partial close-up of chest, head, and hands: the left palm presses on the table, the right palm rests on the top of the hair, and the head and chest tilt sideways, pressed low, continuing to roll; P02 and both feet are off-screen; the minimal choice is that the same left foot keeps supporting the bowls and the right leg extends low, without claiming the bowls have come down or the act has ended. There is no getting up, standing upright, retrieving the bowls, bowing, or new action peak. The geometry may keep the round table/bowl set state; the final human state in the close-up is unobservable.

REPRESENTATION_LIMITS: The handstand, the three leg sweeps/palm changes, the supine hip curl/shoulder-and-back roll after 8.7 seconds, and the table-hugging chest-head-hands close-up after 10.7 seconds depend on human posture and contact; a single fixed vertical body cannot simultaneously preserve the original low, table-hugging shape and the frame coverage. Do not compensate by burying a human column in the table, shortening it, toppling it, or changing the camera. The real path of P02 is retained, but the support under the sole and the foot-bowl clearance are unobservable; the final shot's P02 was originally off-screen and even less can be marked as observed.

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

Restore the single performer continuously balancing the bowls on the left foot, the three big leg sweeps alternating in direction, and the subsequent table-hugging roll, keeping the original wide-to-close push-in and the partial close-ups.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

One person, one table, one bowl set; the left foot always supporting; three complete leg sweeps; all 23 windows; two exact hard cuts/crops; at 12 seconds the right palm on the top of the hair and the left palm pressing on the table, with the action still unfinished.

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
