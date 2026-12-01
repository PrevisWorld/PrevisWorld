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

# Q0｜case_0017｜Two-person palm support and stacked-bowl transfer from foot tip to top of head

## Case Specifications

CASE_ID: case_0017. Use Blender 4.5.3 LTS, engine CYCLES. Frame 1280×720, output scale 100%, official frame rate 24 fps, fps_base=1.0.

Content duration T=25 seconds. Official N=max(1,round(25×24))=600 frames, frame range 1–600, final film duration N/24=25 seconds, duration quantization difference N/24−T=0. Frame f corresponds to (f−1)/24 seconds; the start time of the last frame is 599/24 seconds, i.e., 24.958333333333… seconds, differing from the content end point by 1/24 seconds. The observation time base is 25/1 fps, 625 frames, first frame at 0 seconds, and last visible sample at 624/25=24.96 seconds; this last sample is 1/600 seconds later than the official last frame. The action keeps its original timing in seconds; 25 seconds serves only as an end-continuation anchor, and the whole segment is not compressed into the last frame. Cuts take effect at the first official sample not earlier than the specified boundary, with no interpolation across cut points.

## Required Functional Entity Whitelist and GEOMETRY_DECISIONS

Required entities: H01 lower supporter, 1 fixed coarse body; H02 upper inverted performer, 1 fixed coarse body; P01 stacked bowls, 1 rigid-body group; S01 round platform, 1 support coarse body. H01/H02 implementation sizes are 0.50×0.35×1.70m and 0.44×0.31×1.64m; both are headless, limbless, front-back asymmetric bodies, fixed throughout the film, preserving the relationship that the upper person is slightly smaller. The round platform uses a diameter of 3.8m and a top height of 0.7m as an implementation choice, satisfying the source's approximate circular support area of 2–2.5 times the lower person's height; a single low cylinder is sufficient to represent the tabletop, the support height, and the visible arc, without separate parts such as petals or thin rims. P01 is one coarse frustum-shaped closed body, with an implementation diameter of 0.15m and height of 0.11m, representing only a persistent bowl group about one palm wide and about half a head tall; simple blue-and-white zoning may be retained. The source's approximately five visible stacked rims and the unknown exact number of individual bowls are both retained as semantics; do not split out five bowls or fine meshes for layered rims. There are no bowl-throwing/bowl-scattering events in the entire film, and layer lines must not be used to increase the number of independent objects. Gauze clothing, hair bun, headwear, shoes, and limbs all have zero geometry.

## Macro Path and Rigid-Body Execution Scope

H01 stays near the center of the round platform, initially in a low position; at 1.16–3.6 seconds its center rises continuously to a standing-pose occupancy, and at 2.24–2.48 seconds only the semantic beat of the right rear foot drawing in is held; after 3.6 seconds the standing area/footprints take no further steps. H02 rises as a whole with H01's support, and afterward only changes position within a small range within the same high-position group; at 16.4–17.76 seconds the body-shape change from the high position to horizontal must not be replaced by the vertical coarse body toppling over as a whole.

P01, as an independent rigid body, actually executes the continuous trajectory from the high foot-tip position → the head-top position. At 0–8.04 seconds it is high at H02's semantic left foot tip; at 5.24–5.36 seconds the right foot approaching does not change holding ownership; at 8.04–13.08 seconds it exits frame as in the original shot, and within this entire window it is slowly and continuously lowered to the head-crown semantic region, establishing that position first before the foot withdraws, without disappearing/teleporting and without adding tossing-and-catching or picking up by hand. The exact moments of the foot releasing it/it touching the head are not visible and must not be falsely claimed as measured. After 13.08 seconds it stays near the head crown; at 13.68–14.48 seconds, when the feet move away, P01 does not follow the feet; afterward the bowl mouth is nearly horizontal, only translating slightly/tilting to a limited extent with the semantic position of the source head. Non-rendered planning anchors may mark the foot-tip/head-crown targets but are not hidden human bodies. The absence of hand, foot, and head-top surfaces means all real contacts remain unobservable. After 23.36 seconds, the camera slowly orbiting to the front is an implementation choice declared by the source, and H01 does not move its footprints for this.

## Cinematography, Space, and Off-Screen Conventions

In this section, the cinematography, shots/cut points, framing boundaries, and main spatial relationships are executed directly. Body parts are used to indicate the original framing targets and action semantics, and do not authorize building heads/limbs or altering the fixed body blocks. Preserve all original cropping; do not change the camera to make the proxies easier to demonstrate. When the fixed bodies cannot maintain the original pose's frame coverage/occlusion, record REPRESENTATION_LIMITS and unobservable per window.

### Space and Camera

A character's own left/right always follows the character's anatomical convention; screen left/right refers only to the current camera's projection. Use the platform surface to establish the ground reference; H01's initial left foot is in front of it and the right foot behind; this foot arrangement is not changed by reverse shots. H02's head protrudes on the front side of its hand pivot, while the back-bent pelvis and extended legs form a counterbalance on the other side. The hands, shoulders, pelvis, and head must keep their front-back layering; overlap in projection does not equal physical penetration.

0–1.16 seconds is a close shot from a front-side two-thirds view; H02's entire bowl-bearing leg, horizontally extended leg, head, and hand contact are clear, while H01's lowest legs and feet are occluded by the lower edge of the frame and the platform rim. At 1.16 seconds, hard cut to a farther rear two-thirds view on the other side, showing H01's back, the round platform, and the complete rise; neither person suddenly turns for the cut. At 8.04 seconds, hard cut back to a closer front-side camera position, with the camera reframing downward from a higher position; attention shifts to H01's raised arms, face, torso, and feet, while H02's foot tip and P01 remain beyond the upper edge throughout; in between, even H02's head and body are mostly out of frame, and around 13.04 seconds part of the head and shoulders re-enters at the upper edge.

At 13.08 seconds, hard cut back to the wider rear camera position; the round platform and H01's two feet are clear, and at the peak when the upper leg is fully straightened, the toe tip extends past the top edge of the frame. At 17.76 seconds, hard cut to a front-side close shot, focusing mainly on H02's head, the bowls, torso, extended legs, and both hands, as well as H01's upper body; H01's legs and feet are off-screen. Around 21.48–22.16 seconds, the raised toe tip is again cropped slightly by the upper edge; a larger leg amplitude must not be fabricated on the basis of the cropping.

After 23.36 seconds, the relative viewpoint can be seen gradually shifting from a two-thirds front-side view to a near-frontal view; at around 24.4 seconds it is closest to frontal, and at the end of the clip it goes slightly past frontal. The dark surroundings and the cropping of H01's feet are insufficient to determine whether the camera is orbiting or the stacked pair is rotating as a whole. For execution, uniformly choose to have the camera slowly orbit the subjects to change bearing, keeping H01's already established footprints and the contact between the two people; this is the minimal production choice for the unknown part, and no turntable rotation mechanism or invisible steps are to be invented. Within the rest of the shot, perform only slow following, pitch, and framing corrections; do not compensate for camera movement by suddenly moving the characters' roots.

Use a simple deep black and dark blue background with basic lighting so that the subjects' silhouettes, the front-back layering of the two people, hand contacts, sole support, and the rims of the stacked bowls are readable. Costumes, headpieces, and bowls retain only simple main colors and necessary geometry; do not match colored stage lighting, fine bright reflections, self-shadow shapes, depth of field, or motion blur; all declared composition, cropping, and unknown-motion boundaries are maintained.

## Stable Character Identity and Final-Video Appearance Semantics (SEMANTIC_ONLY)

H01/H02 both have an adult female appearance, light skin, and dark hair in small buns; H01 below is broader and sturdier, H02 above is narrower and slender, with long legs; the matching teal/skin-tone/orange-red form-fitting outfits, blue sleeve on the left arm and thin skin-toned sleeve on the right arm, teal soft shoes, and teal-blue leaf ornament on the left side are a stable final-render brief, all with zero geometry. Hand sides are determined by two continuous support contacts, left to left and right to right. At the start, the bowl-bearing leg is specified as H02's own left leg, and the horizontally extended free leg is the right leg; this leg-side assignment is an explicit production convention made where the original was unknown, and it is not swapped across cuts.

## Continuous Action Semantics and Causal Baseline (SEMANTIC_ONLY)

The following text describes the body/soft-material performance required for the downstream live-action final video, and preserves all original participants, sides, beats, counts, contact establishment–maintenance–release, and outcomes; the local shapes, poses, cloth, hair, facial expressions, and mechanical weight-bearing described therein are not proven by L0 geometry. Geometric execution uses only the aforementioned whitelist, the macro path, and the GEOMETRY of each window below.

Continuous two-hand support chain: initially H01 is low, H02 is in an inverted split with one leg high and one horizontal, balancing the bowls on the left foot; H01 stands up and supports with straight arms by 3.6 seconds; at 4.56–5.36 seconds the free right leg rises and closes in, at 5.36–8.04 seconds the legs are together with the feet stabilizing the bowls; at 8.04–13.08 seconds, outside the original framing, the bowls are passed from the feet to the head; 13.08 deeply folded legs with the bowls seen on the crown, after 13.68 the feet withdraw, at 14.48–15.4 seconds the legs first open and then close into a high handstand; at 16.4–17.76 seconds slowly lower to a legs-together horizontal position, at 21.12 seconds one quick leg split with a hip lift, then at 22.16–22.64 seconds fold toward the front of the head into a deep backbend; at the end of the clip the wide-V deep backbend continues. The two pairs of left and right hand contacts persist from before 0 seconds through 25 seconds: no hand switching, no releasing, no throwing the person, and H02's feet do not land on the platform or step on H01.

## Single Timeline

Time windows are arranged on the original seconds axis, and all source level-three time headings are retained. GEOMETRY lists what is executed directly at this level or the explicit observable boundaries; the SEMANTIC_ONLY original action segments are the downstream final-video action contract, and the rigid-body paths within a segment also constrain GEOMETRY, but human/soft-body verbs must not become proxy deformation instructions. Windows within a shot are continuous; only an explicit hard cut resets the camera or the prescribed state.

### [00:00.000–00:01.160] Inverted split during low-position support

GEOMETRY: Two independent human bodies occupy the original low/high positions on the round platform; P01 makes small adjustments in the semantic high zone at H02's left foot; do not make the lower body shorter or the upper body inverted.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 is in a very low front-back split stance with bent knees: the left knee is raised in front of the body, with the left foot supporting in front; the pelvis is very low, the right leg folds backward, and the right knee is close to the platform surface, but whether it actually touches the platform is occluded, so knee loading must not be forcibly assumed. The rear right foot uses the minimal pose that connects to the later-visible forefoot pressing on the ground. The chest stays lifted, and the head tilts up toward H02. The left and right upper arms are at the sides of the chest, elbows deeply bent and slightly flared outward, both palms positioned from beside the head to above the shoulders, continuously receiving H02's left and right hands.

H02's arms extend downward, nearly straight, with the shoulders slightly forward of the hand support points, the head reaching forward and downward, and the chest and waist forming a pronounced backbend. The left leg extends upward from the high-raised pelvis, knee nearly straight, left ankle flexed so the sole faces up and supports P01; the right leg extends horizontally forward from the hip, projecting to the left side of the frame from this camera position, knee nearly straight, toes pointed, at roughly her own hip height, forming an asymmetric split with one leg high and one horizontal. The bowl group makes very small angular corrections with the left foot, staying nested. Around 0.32–0.64 seconds the two people sink slightly and adjust shoulders and wrists, then rise back; after 0.96 seconds H01 begins pushing the pelvis upward, still keeping the deep knee bend and the original hand contact. No foot jumps off the platform and no hand re-grips.

### [00:01.160–00:01.760] Rising from a deep lunge in the reverse shot

GEOMETRY: The 1.16-second reverse shot is wider; H01/H02 rises continuously as a whole, P01 rises with the high zone; no sudden turning because of the cut.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At 1.16 seconds, cut immediately to a wider rear view. At this moment H01's left foot projects to the front-left of the frame, full sole stable, left knee deeply bent; the right foot is at the rear-right of the frame, heel raised fairly high, forefoot pressing on the platform, right knee still bent and low. H01 uses the left foot as the main load-bearing end, assisted by the right forefoot, moving the pelvis upward and slightly forward, first extending the left knee, then gradually opening the right hip and knee. The chest and shoulders do not collapse forward, the head continues tilting up, and the two bent-elbow support positions rise with the body.

H02's hands, shoulders, arched back, high left leg, and horizontal right leg maintain the relationships from the previous segment, and the whole person is lifted continuously; it is not a separate leg kick performed while H01 rises. The left foot moves up together with P01; the bowl rims tilt slightly but face upward; the headpiece and bodysuit follow tightly against the body, with no noticeable swaying. At the end of the segment H01 is still in the front-back split, and the right foot has not been brought next to the left foot early.

### [00:01.760–00:02.240] Extending the legs and beginning to raise the hands overhead

GEOMETRY: H01's center keeps rising, H02 and P01 rise together; the source's hands-overhead/backbend are semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's left knee continues extending from a clearly bent state, the right leg lengthens backward, and the pelvis rises to near normal standing height; the left full sole does not slip, the right forefoot is still at the rear, and the right heel keeps lifting. The chest lifts, both shoulders push upward, and both elbows gradually open, moving H02's hand support points from beside the head to above the top of the head. Elbows and shoulders participate continuously; the two wrists must not merely be moved straight up in a line.

H02 maintains the split backbend with the left leg high and the right leg extended horizontally; the left and right elbows are nearly straight but allow very small load-bearing flexion and extension, and the head's forward reach relative to the hand support points is basically maintained. P01 rises with the height of the whole group, and the left sole and the bowl bottom do not separate. During 2.16–2.24 seconds H01 shifts weight more clearly onto the left leg, preparing for the right rear foot to leave its original position.

### [00:02.240–00:02.480] Right rear foot swings low, draws in, and lands stably

GEOMETRY: H01's center rises steadily, P01 gets no added bounce from the right rear foot's short step; the single rear-foot adjustment at 2.24–2.48 is semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01's right foot first unloads, the right knee bends, the right forefoot leaves from the rear, and the shoe swings forward and inward along a short arc close to the platform surface; it is not raised into a high knee lift. Around 2.28–2.32 seconds the right foot is already close to beneath the pelvis, and the forefoot begins to come down toward a new contact position to the right-rear of the left foot; at 2.32–2.40 seconds the forefoot settles, and around 2.48 seconds the heel follows and presses down stably. This landing point is about one to two of her own foot lengths forward of the original right footprint, which is a rough visual estimate; the left foot remains at its original front support position. The right knee softly takes the weight, and the distance between the feet shrinks from a long lunge to a standing stance width.

H01's pelvis rises steadily over the left support, with no sudden drop when the right foot settles; the two-hand support continues upward, with the elbows not yet fully in place. H02 maintains the original split shape, the hands do not release, and the left foot and P01 make only small balance adjustments; the bowls must not be given a bounce as the right foot below lands.

### [00:02.480–00:03.600] Completing straight-arm support after both feet are stable

GEOMETRY: The two people rise to the high standing zone, P01 stable in the left-foot high zone; the straight arms must not be achieved by stretching the human column.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Both of H01's feet, left and right, bear weight; the left foot is still slightly forward, and the right foot is now beneath the pelvis. During 2.48–3.28 seconds small ankle, knee, and foot-direction adjustments are visible, which must not be expanded into another traveling step. The pelvis fine-tunes between the two feet, and the knees go from slightly bent toward straight; both shoulders keep rising, the right arm approaches straight up earlier, while the blue-sleeved left elbow is still fairly noticeably bent outward around 2.56 seconds, after which the left shoulder continues pushing up and the left elbow extends; around 3.6 seconds both arms form the standing support. The distance between the hands is maintained, and the head stays between the arms looking up, without squeezing H02's face.

H02 rises as a whole as the two hand support points rise; the shoulders, chest, and lower back retain their curvature, and the shape of the left leg straight up and the right leg extended horizontally remains unchanged. The two wrists make only the small rotations needed for bearing load, with the palms continuously facing down. P01 stays on the upward-facing sole of the left foot throughout; the fabric folds at the hips change with the slight backbend, and the thin costume layer remains correctly attached.

### [00:03.600–00:04.560] Stable high-low split in the standing position

GEOMETRY: Position and bowl group are stable; the high and low legs do not become two visible rods; still continuous at the end of the window.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H01 maintains the full standing support, both feet in place, both knees with slight springiness, chest and shoulders continuously supporting beneath the hands, with only very small balance corrections visible. H02 keeps the arms downward, head reaching forward, and back arched, with the left leg nearly vertical and the right leg extended horizontally toward its front side, toes slightly below the hip. The flexed-foot platform of the left ankle keeps the bowl rims facing up; the right foot remains separate from the bowls. Neither person's mouth shape nor tightly bound hair changes much. At the end the right leg begins preparing to close in toward the left leg, with no extra one-beat pause.

### [00:04.560–00:05.360] Free right leg rises to beside the bowl-bearing foot

GEOMETRY: P01 remains in the left-foot end zone; the right foot's approach is semantic only; no added bowls or fixtures.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02's left leg continues as the high bowl-bearing leg, left knee nearly straight, left ankle keeping the bowls supported. The right leg arcs upward from the horizontally extended position; at 4.68 seconds it has left the original horizontal line, at 4.92 seconds it passes through diagonally upward, and at 5.04–5.20 seconds the right ankle gradually comes against the left lower leg and beside the left foot. The right knee is largely extended and may bend slightly when approaching to avoid collision; it must not pass through the body. Around 5.24–5.36 seconds the right foot reaches beside the lower part of the bowl group, and the right toes are discernible side by side with the flexed-foot outline of the left foot.

H02's pelvis adjusts slightly as the right leg draws in; the chest, head, and two-hand support points do not shift significantly, the left and right shoulders stay balanced, and both palm heels continue bearing pressure. P01 remains mainly on the left foot end; the approaching right foot has a visible relationship of assisting in stabilizing the bowls, but the fine contact area between the toe tip and the bowl wall is not clear enough, so only the minimal closeness that satisfies the adjacent shapes is made. H01's feet do not change position and the arms stay overhead, responding to the weight shift of the legs above with small shoulder and wrist corrections.

### [00:05.360–00:08.040] Legs-together fine adjustment at height and foot-end bowl stabilization

GEOMETRY: P01 makes small high-position movements/tilts; the whole group does not come apart or get tossed; 8.04 the pre-cut state persists.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02's two legs gradually come together, knees kept extended, but the hips and waist still have an inverted backbend, not becoming a completely straight rod from shoulders to feet. During 5.52–6.0 seconds the two feet are already adjacent up high, one flexed foot supporting the bowl bottom and the other foot beside it. During 6.4–8.0 seconds the ankle, toe, and leg angles are slowly fine-tuned, and P01 tilts slightly with the foot end, with changes in the projection of the sides and rims, while the whole remains in the high position, with no visible airborne toss.

H02's left and right elbows are nearly straight, the shoulders and chest make very small front-back balance shifts, and the head still reaches forward; H01 maintains the two-footed, straight-arm standing pose, head up, with the paired hand grip continuing. Costumes and headpieces keep the same geometry and main color blocks, with no costume change. The cut at 8.04 seconds leads directly into the next segment; no turning of the two people or swapping of the bowls' position may be inserted at the cut point.

### [00:08.040–00:13.080] Support in the lowered close shot and off-screen bowl transfer

GEOMETRY: In the 8.04-second close shot, the original foot end and P01 exit past the top edge; P01 is continuously and slowly transferred off-screen to the head-crown target, having reached the subsequent state before 13.08; no teleporting under cover of occlusion, and no falsely specifying the moment of contact with the head.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At 8.04 seconds, cut to a front-side close shot in which H02's head and shoulders, the lower part of the inverted torso, and one pair of hand contacts are visible, but its foot end and the bowls already extend beyond the top edge. H01's blue-sleeved left arm projects to the right side of the frame from this viewpoint, and the sheer right arm to the left side of the frame; both arms are nearly straight, shoulders raised, face upward, lips slightly parted, chest kept lifted, and pelvis and both feet continuing the standing pose. At 9.2 seconds H02's forward-reaching head and shoulders are still visible; the camera then moves further down, and during 10.8–12.4 seconds what mainly reads is H01's body, the edges of the feet, and the two forearms above. The two-hand support is present throughout; no hand is lowered to pick up an object.

H01's feet sometimes overlap in perspective, and the soles are also occluded by the foreground stage edge; this must not be used as a reason to change to a single-foot stance or to add a feet-together action. Preserve the earlier left and right footprints, the two-foot support, and the very small ankle and knee adjustments; the on-screen displacement caused by the camera moving down is not to be achieved by a sudden sinking of the character's root. After 12.4 seconds, the composition again brings H02's head and shoulders gradually closer to the top edge, and part of them can be seen at 13.04 seconds.

Throughout this entire window, there is no visible evidence of how H02's legs bend, or of when P01 leaves the feet and when it exactly contacts the top of the head. Only constrain the prior state as the bowls held steady on the feet of the high, closed-together legs, and the subsequent state as the deeply folded legs and crown bowl set seen at 13.08 seconds. Production uses a minimal process: beyond the top edge, continuously draw in the hips and bend the knees, slowly lower P01 with the feet onto the crown of the head, steady it, and then prepare to withdraw the feet; do not falsely claim that the specific contact moment is measurable, and do not arrange any additional toss-and-catch. Within the shot, H02's shoulders and elbows, both palms, and H01's response must be continuous; the bowl transfer must not be accomplished by disappearing for one frame and then reappearing on the head.

### [00:13.080–00:13.680] Wide shot again shows the bowls on the head and the deeply folded legs

GEOMETRY: After 13.08 seconds, in the wide shot P01 is visible again in H02's head-crown semantic region, kept near-horizontal; without a head surface, support cannot be proven.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At 13.08 seconds, cut back to the rear wide shot. H01 stands steady with both feet apart at the center of the stage surface, left and right arms held nearly straight above the head, back lifted, neck tilted back, with no stepping seen. H02 still supports on both hands, shoulders above the support points, pelvis high and arched backward, both knees bent and opened, both feet drawn down near the crown of the head, forming a compact folded handstand. P01 is visible between the crown and the nearby feet, and afterward stays with the head; the interior of the small contact between feet and bowl cannot be discerned, and no fixture may be added on that basis.

This segment mainly stabilizes the new head-top bowl support relationship: H02 lifts the head forward, keeping the bowl mouths near-horizontal, with both elbows kept fairly straight; H01 corrects the support through very small shoulder-girdle and wrist adjustments, with both feet not slipping. The legs do not first return to high straight legs; the prior state of knees on top and feet near the head must be retained, so that the foot withdrawal in the next segment has a continuous starting point.

### [00:13.680–00:14.480] Both feet leave the crown and the legs open out

GEOMETRY: P01 stays on the head crown and does not follow the withdrawing feet, with the main body position continuous; the feet leaving at 13.84–14.16 and the V-legs at 14.32–14.48 are semantic only.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02, following the established side of the bowl-supporting leg, first unfolds the left leg from beside the head, the left lower leg extending toward its front-outer side, which from this camera position projects to the left side of the frame; at 13.84–14.16 seconds the feet clearly leave the crown, and the knees gradually open from folded. The right leg then opens upward and toward a different depth direction, and at 14.32–14.48 seconds the two legs form an open V that is not yet vertical. Both feet pass above and to the side of the head and bowls, keeping clearance, and must not kick the bowl rims or pass through P01.

P01 remains on top of H02's head; its position changes only with the head's small balance changes and must not travel along with the withdrawing feet. H02's pelvis is still high, the back is still arched, and both hands and the nearly straight elbows are stable; H01 continues supporting with both feet and straight arms, head up. The fabric at the tops of the thighs and the sides of the abdomen transitions from compressed to extended; the garment geometry and main regions change continuously with the body.

### [00:14.480–00:15.400] From open legs, gathering into a high handstand with bowls on the head

GEOMETRY: P01 stable at the head crown; at the high-leg peak the source crop does not change the cinematography; do not stretch the human column taller or merge shapes to simulate legs together.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 continues raising the left leg from the diagonal-transverse direction, while the right leg simultaneously extends upward, and both knees gradually open. At 15.0 seconds the two feet are still clearly apart, forming an upward V; then the left and right legs close toward the midline, and by around 15.4 seconds they are nearly together and straight up. The toes extend, the feet no longer clamp the bowls, and at the highest point part of the toe tips passes beyond the top edge of the frame.

As the legs close, the pelvis returns to the region above and slightly behind the hand support points, and the back still retains the backward extension adapted to supporting the bowls on the head; H02's head must not hang upside down along with the whole torso, and the crown and P01 stay steadily facing up. Both shoulders and both elbows continuously bear weight, and the hand contact is unchanged. H01's stance is unchanged, the left and right knees do not hyperextend, and the arm height is only very slightly corrected. The motion decelerates into the high hold, without pausing as the legs pass through each intermediate direction.

### [00:15.400–00:16.400] High hold with legs together and bowls on the head

GEOMETRY: P01 continuous small adjustments at the head crown; H01 standing zone fixed, no dropped or separated bowls.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02's legs are nearly together above the pelvis, knees extended, feet pointed, with the high toe tips partially cropped; do not fill in a split just because they are not fully visible. Both arms are nearly straight downward, the shoulders and chest and the pelvis form a handstand line with a backward arch, the head is lifted forward, and P01 is steady on the crown with the white stacked rims readable. H01's left and right feet stay in place, both arms extended beside the head, with the body making only subtle balance adjustments. This high position continues until around 16.4 seconds; the subsequent lowering should start continuously from the legs-together high position.

### [00:16.400–00:17.760] Legs together slowly lowered into a horizontal balance

GEOMETRY: H02's center moves slowly forward/down from the source high position; P01 moves slightly with the head semantically but does not topple with the hips; the fixed body must not fall sideways into a horizontal human body.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02, around 16.6 seconds, begins lowering the closed legs and pelvis backward and downward in a continuous long arc, which from this rear camera position projects toward the right side of the frame. At 16.8 seconds the leg line is already clearly tilted; at 17.0–17.2 seconds it passes through the diagonally upward direction; at 17.4–17.68 seconds it gradually approaches horizontal. The left and right knees remain extended, the toes stay side by side and extended, and there is no alternating leg swing.

While lowering, H02's shoulders move forward of the hand support points, and the chest and head reach forward; both elbows gradually bend, the upper arms open backward and outward, and the forearms still draw in toward the palm support points. The pelvis descends from the high position to slightly above the chest and shoulders; the whole person must not simply rotate around the two wrists like a rigid board. The head and neck share the adjustment with the chest and back so that P01 continues to face up, and the front-to-back distance between head and hands increases. H01's feet stay in place with the pelvis between the feet, the shoulder girdle makes small adjustments, the height of both hands is basically stable, and the left and right arms are nearly straight but allow a little load-bearing cushioning. By the end of the segment it is already a near-horizontal balance with legs together and extended and chest forward, connecting to the next shot.

### [00:17.760–00:21.120] Front-side close shot holding the horizontal pose with bowls on the head

GEOMETRY: 17.76 front-side close shot, P01 still on the head crown, H02's horizontal legs-together semantics held until 21.12; the lower performer's feet are off-screen, and no walking steps are added.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

At 17.76 seconds, cut to the front-side close shot. H02's head is on the left side of the frame, P01 is on top of the head, the chest, abdomen and pelvis extend toward the right side of the frame, and both legs stretch straight to the right side by side, with the toes slightly higher than the buttocks, forming a long line that is near-horizontal and slightly upturned. Both elbows are clearly bent, the upper arms are abducted backward, and the left and right forearms slant downward to meet the hand support points; the left blue-sleeved arm is on the nearer side and the right sheer-gauze arm is on the farther side, both continuously pressing onto H01's palm surfaces. The chest, shoulders and head extend in front of the hands, and the bowls and head are not dragged along the direction of the backward-extended legs.

Only H01's upper body is clearly visible, with both shoulders raised, the left arm and right arm holding the support height on both sides of the face, the head looking up to the left at H02, and the mouth slightly open. The feet are out of frame and keep the established two-foot stance; do not add single-foot or tiptoe performance. 18.4, 19.2, and 20.0–20.8 seconds are all the same horizontal hold, allowing very small corrections of the wrists, shoulders and pelvis; the P01 stack is stable, with no dropped bowls. At 20.88–21.0 seconds the two legs are still basically together, and only around 21.12 seconds does a clear leg-splitting onset begin.

### [00:21.120–00:21.560] Quick leg split and hip lift into high-low open legs

GEOMETRY: P01 does not follow the high left foot; the single quick leg opening/hip lift at 21.12–21.56 is retained semantically, and a small upward shift of the center is executable.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 first opens the right leg from the closed horizontal leg position, sweeping it in an arc toward its own front-upper and outer side, which in the current camera position projects to the upper left of the frame; the left leg simultaneously rises backward and upward, quickly approaching vertical on the right side of the frame. At 21.24 seconds the separation is already clear, at 21.28–21.40 seconds the opening continues to widen, and at 21.48–21.56 seconds the left foot approaches the top border with part of the toes cropped, while the right leg keeps a long line slanting forward and upward. Both knees stay fairly extended during the onset; do not first tuck both legs into a knee-hugging ball.

The pelvis curls upward with the leg opening, the backward extension of the back increases, the chest lifts from the horizontal position, and both elbows gradually lessen their bend but are not yet fully straight; both palms remain fixed in the support position. The head stays forward with the bowl mouths facing up, and P01 moves only slightly with the head and must not follow the left foot. H01's arms and shoulder girdle make small balance responses, synchronized with the leg opening without withdrawing the hands early. The fast foot motion preserves its path and timing, the fabric still clings to the body, and the headdress does not swing exaggeratedly.

### [00:21.560–00:22.160] Brief stabilization of the high-low open legs

GEOMETRY: Bowls face up, in the same high spatial position; legs not closed early; the fixed body does not jitter to represent wrist corrections.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02's left leg is nearly vertical and the right leg slants forward and upward, the two legs having clearly different directions and depths; the pelvis is higher than the chest, the curvature of the back increases, the knees are still fairly extended, and the two legs must not be brought together early. Both elbows are still slightly bent, the chest and shoulders keep lifting, and the head reaches forward supporting the bowls. P01 keeps the bowl mouths near-horizontal on the crown, and the left and right palm surfaces keep the same paired grip. H01's raised arms do not drop, the tilted-back head and slightly open mouth continue, and the hidden feet keep the stance. At the end of the segment the raised leg begins to turn down toward the front side of the head, connecting to the deeply folded form of the next segment.

### [00:22.160–00:22.640] Legs fold down in front of the head, both elbows extend

GEOMETRY: P01 still on the head crown; the source feet fold down from the high position without touching the bowls; no human-column folding or x/y rotation.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02's left leg arcs forward and downward from the high position, the hip continues to arch backward and open outward, and the knee gradually bends; the right leg stays open to the front-outer side while also descending slightly. At 22.28 seconds the left foot is still seen higher, at 22.40 seconds both legs tend toward the front above the head, and at 22.52–22.64 seconds they form a deep backbend silhouette with the pelvis high and back and both legs passing over above the head crown. The two lower legs are at different depths, not merged into one, and the feet are not pressed onto P01; the soles and bowl rims keep a visible or minimal safe clearance.

Meanwhile, H02's left and right elbows continuously extend, the shoulders push up, the chest rises from the forward-low position to closer above the heels of the palms, the head is still lifted forward, and the neck, chest and lower back together form a C-shaped back arch. The hands must not slide along H01's palm surfaces to another position. H01's left and right arms remain raised, the shoulders and wrists adjust slightly, and the two people do not interpenetrate each other. P01 is still on the head crown, and the upward-facing orientation of the bowls does not flip with the curling pelvis. Around 22.64 seconds it enters a more stable deeply folded leg posture, and the clothing shows body-hugging compression folds at the sides of the abdomen and the hip roots.

### [00:22.640–00:23.360] Deep backbend with bowls on the head, visible from the side

GEOMETRY: The two people and P01 remain the same occupancy group; the deep backbend is semantic only, with no second kick or foot touching the bowls.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

H02 keeps the weight on both hands, with both elbows nearly straight and the head forward, and the pelvis above and behind the head. Both hips are turned outward and the knees are bent. Both lower legs extend forward past the head and, from this viewpoint, partially overlap, one in front of the other. The right leg's projection extends farther toward the left side of the frame, while the light skin-toned side of the left leg and the teal-green shoe are closer to the camera. The angles of the toes and soles receive subtle corrections. Maintain the three-dimensional depth of this wide leg split; do not misrender the sideways overlap as the two legs stuck together.

H01 maintains the upper-body relationship of the full standing support, with the head tilted up and the fingers interlocked without loosening. P01 does not change position on top of the head, and the headdress and hair bun remain steady with the head. There is no further kick and no foot contact with the bowls. This hold continues directly into the segment where the relative viewpoint changes.

### [00:23.360–00:25.000] Transition to a near-frontal view during the deep backbend; final state not concluded

GEOMETRY: after 23.36 the camera slowly orbits, reaching near-frontal at 24.4 and slightly past frontal at 24.96; H01 footprints do not move; P01 keeps the crown of the head nearly level until 25 seconds.

SEMANTIC_ONLY (final-video requirements for local character actions, clothing/hair/soft materials, contact, and pose; not proven by the fixed bodies):

Following the spatial convention, have the camera slowly orbit to a more frontal viewing angle on the two performers: at 23.6 seconds it is still toward the side-front; at 24.0 seconds it gradually becomes frontal; around 24.4 seconds the left-right separation of the two arms and the two legs is clearest; at 24.96 seconds it goes slightly past frontal. H02 continues the deep backbend and wide leg split, and the two legs that overlap in side view appear in the frontal view as a wide V shape above the crown of the head; do not invent an additional open-close cycle. Both knees remain slightly bent to somewhat different degrees, the soles of both shoes partly face the camera, and the left and right feet are at slightly asymmetric heights. The shoulders and nearly straight arms keep pressing downward, and the head faces forward with slight balancing adjustments; P01 closely follows the crown of the head, with its rim nearly level.

H01 keeps both hands above the head at all times, with small corrections of differing amplitude in the left and right shoulders and elbows. As the viewing relationship changes, the direction of the upturned head becomes nearly straight up; the corners of the mouth lift slightly and the mouth opens slightly, showing a little tooth color, with no exaggerated smile or shout. H02's lips part slightly in the later part, the brow and eye shapes remain stable, and the change in expression is very small. The thin clothing layers follow the motion correctly, and the hair bun does not loosen.

At the last actually visible moment, 24.96 seconds, the balance still has the two performers with hands joined, H02 with both legs split wide and folded back, and P01 on top of the head. Continue this state and its slight directional tendencies to 25 seconds; there is no drawing in of the legs to stand up, no landing, no bow, no dropped bowls, and no fade-out, and do not add a complete ending pose for the end of the clip.

## Semantic checkpoints, source uncertainty, and unknown boundaries

When this section checks human-body/soft-body details, it uses semantic retention in the final video rather than a L0 geometric pass; the source's unknowns, implementation-side choices, and off-screen completion boundaries are kept as they are. The retained camera/rigid-body states must still actually be executed.

### Key Contacts and Checkpoints

| Time or window | Relationship that must be readable |
| --- | --- |
| 0–25 seconds | H01's left hand supports H02's left hand and right hand supports right hand, blue sleeve against blue sleeve; both contacts are continuous from beginning to end, and H02 never steps on H01 with a foot. |
| 0–2.24 seconds | H01's left foot is in front, stably bearing weight; the right foot is behind, supported on the ball of the foot with the heel raised higher; whether the rear knee initially touches the platform remains unknown. |
| 2.24–2.48 seconds | Only the right rear foot swings low and draws in, landing first on the ball of the foot and then settling on the sole; the left supporting foot does not slide along with the root. |
| 4.56–5.36 seconds | The right sideways leg arcs toward the left bowl-bearing leg and closes against it, with the foot ends already near each other at about 5.24 seconds; it does not jump directly to both legs together. |
| 8.04–13.08 seconds | The key foot-to-head bowl transfer is beyond the upper frame edge; in frame, the palms, shoulders, elbows, and the lower performer's support are uninterrupted, and off-screen only the declared minimal continuous completion is performed. |
| 13.68–15.4 seconds | The foot leaves the crown of the head, and the legs first open and then close upward; P01 stays on top of the head and must not follow the foot. |
| 16.4–17.76 seconds | The joined legs descend in a long arc, coordinated with the shoulders moving forward, elbows bending, and pelvis lowering; the bowls on top of the head stay facing upward. |
| 21.12–22.64 seconds | One quick leg split with the hips lifting, then the high leg folds down forward past the head while both elbows extend; the intermediate high-low leg pose must not be omitted. |
| 24.96 seconds | The wide-split deep backbend, two-hand support, and stacked bowls on top of the head are still held; the final movement has not completed its finish. |

### Uncertainty and Minimal Completion Boundaries

There is no precise scale reference; the performers' scale, the platform proportions, and the stride lengths are all visible relative proportions, and projected angles must not be treated as precise three-dimensional joint angles. For H02, the anatomical side of the initial bowl-bearing leg follows the declared left-leg convention and must not be secretly switched where the inverted legs overlap. Whether the right knee initially rests on the platform, the off-screen sole details of H01, the finger interlocking inside the palms, the number of individual bowls, and the internal structure cannot be confirmed; only satisfy the observed silhouettes, support, and before/after poses, without adding straps, clamps, or hidden performers.

The details of the foot-to-head transfer during 8.04–13.08 seconds are hidden by the original composition; preserve this unknown and the camera cropping. The minimal completion process must not be described as a precisely observed toss-and-catch or head-contact moment. The cropping of the toes at the high position does not authorize increasing the leg amplitude. The physical cause of the relative orientation in the final segment is unknown; a camera orbit has been chosen to preserve the visible relationships and the existing footprints. Fine facial expressions that cannot be read are kept minimal; do not invent lettering or psychological states.

## END_STATE and REPRESENTATION_LIMITS

At 25 seconds there is still H01/H02's continuous two-palm support, left to left and right to right, H02's wide-V deep backbend, and P01 on top of the head with its rim nearly level; there is no drawing in of the legs, no getting down, no bow, no dropped bowls, and no fade-out. The fixed bodies retain only the two identity placeholders and the world position of the bowls in the head-crown semantic region; the palm/head-top contacts and the deep-backbend shape have no geometric evidence.

REPRESENTATION_LIMITS: the two performers' continuous palm-to-palm contact, standing up and flexing/extending, handstand/joined-leg horizontal/deep backbend, and bowl support on the crown of the head all depend on missing human body structure. P01 cannot be directly bound to the top of the coarse body and claimed as real head-top contact; the world path must still be executed. The foot-to-head process during 8.04–13.08 seconds was originally off-screen, and the precise moments of head contact and foot release are unknown; the details cannot be confirmed from video at this level. The fixed bodies cannot simultaneously preserve the full original high/low-leg extents and the close-up cropping; this is not resolved by changing the cinematography or the body dimensions.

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

Two acrobats on a round platform maintain continuous two-hand support; the upper performer keeps a stack of bowls balanced, transfers it from the foot to the top of the head, and fully performs the progression from handstand to deep backbend.

### Reference responsibilities

Only after actual production acceptance does the clay-model video constrain the accepted cinematography, cut points, timing, identity placeholders, macro routes, occlusion, and rigid body events. This document has no actually bound character images, scene images, or prop images, and provides only the stable identity and scene brief above; do not fabricate media labels, upload slots, or interface capabilities. SEMANTIC_ONLY and REPRESENTATION_LIMITS are not treated as motion evidence already provided by the clay model.

### Must preserve

Two performers and one bowl set, four hard cuts, all 20 windows, continuous two-palm contact, unknown boundary of the originally off-screen bowl transfer, bowls remaining on the head after 13.68, camera orbit in the final segment, balance still held at 25 seconds.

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
