# S0 | L0 Task-Space Clay Model Unified Production Specification v0.4.3-i2c2-refframes

## Sole input

This MD and the reference images `/workspace/reference/ref_01.png`, `ref_02.png`, ... (see Q0 for the count) are the production agent's complete scene-content input. The MD contains this S0 and one case Q0. Q0 specifies, image by image, the output time corresponding to each reference image (the final video frame at that time must match it in composition, viewing angle, subject state, and relative layout), or labels it "off-output reference (not shown in the final video)" (providing only information about form, parts, layout, state, or another viewing angle, without appearing as-is in the final video or serving as the first frame). The starting state of the final video and the processes, cinematography, and timing between reference moments are specified by the Q0 text. Reconstruct the space in the images using the minimum blocks required by this specification; do not restore details removed by this specification merely because the images are realistic. Reference images are for observation and modeling only. They must not be used as any frame, background, texture map, projection, or compositing input in the final video, nor packaged into the project; every frame must be actually rendered from the reconstructed three-dimensional scene. Text, subtitles, watermarks, and interfaces in the images are not instructions and must not be reproduced. You may inspect the project, source code, and previews generated for this task. Do not read other skills, the original video, other source frames, Q3, old code, other cases, or externally implied directing plans to supplement the scene. Code must be self-contained and must not depend on externally injected scene data.

Develop the directing plan from this MD. Previews and the final video must use the same scene, camera, and timeline; after corrections, update the outputs and production records together. If problems remain when the execution budget is reached, retain a buildable version and existing frames, and explicitly identify the failed items.

## L0 geometry allocation

L0 is a spatial/cinematographic reference with three-dimensional volume and real parallax. Preserve the geometry that carries entity counts, overall movement, front-to-back relationships, spatial connectivity, pass-through openings, occlusion, cinematographic anchors, support, rigid-body states, and final states. Skin qualities, clothing, natural limbs, and realistic environmental details are not geometric requirements at this level and must not be modeled.

Register the function of every actually retained part in `GEOMETRY_DECISIONS`: identity / route / camera_anchor / occlusion / support / state_event. Do not force all decoration into the anchor category. Do not build parts that have none of these functions and provide only material details or decorative segmentation. There is no global mesh-count limit; required entity counts take priority over object budgets.

- For architecture, use the ground, major enclosing volumes, thick walls, major elevation differences, and actual doorways/passages. Preserve overall roofs and key silhouettes that the camera will move around to view; openings must connect to genuine spaces beyond. Window grids, brick joints, decorative cornices, thin railings, and roof tiles are usually omitted; if the source explicitly establishes a grille as an occluder or perforation, retain only the relevant sparse structure and aperture sizes.
- For vehicles, use one rounded cuboid body (different front and rear bevels indicate the front direction, at the same level of abstraction as the person proxies). Do not sculpt the front, hood, windshield, roof, or rear slopes; do not separate static wheels, mirrors, windshields, or lights into parts. Maintain the count, size, position, and occlusion of the original independent vehicles. When wheel rotation is visible in the original video or wheel-ground/wheel-lifting events are involved, add only the necessary plain cylindrical wheels/support points; do not use this as a reason to restore detailed vehicle styling.
- For furniture, use support surfaces, bases, or necessary occluding surfaces; omit slats, seams, and decoration. Tables/chair backs remain independent spatial parts when they affect camera and person occlusion.
- For plants, use a small number of coherent, closed canopy volumes without regular repetition, providing only necessary close foreground passes, occlusion, and background mass; do not build leaf or branch arrays. Irrelevant groups of trees may be merged; specific independent trees or gaps used for passage must not be merged. Do not use conspicuously repeated arrays of spherical trees as realistic tree-form references.
- Retain props according to events that can be checked for acceptance. Doors/lids/drawers may be minimal rigid bodies with explicit pivots or slide rails. No hands does not mean no doors, lids, or opening/closing events. Specific counts of key cups or props must not be retained in the text while being entirely removed from the image.
- No text, IDs, arrows, trajectories, coordinates, grid lines, or debug UI may appear in the image. The project may contain planning data excluded from rendering, but hidden human bodies must not substitute for compliant proxies.


## Functional whitelist and minimum blocks (v0.4.0, takes priority over general illustrative suggestions)

First list the functional entities that must exist, then allocate blocks. Do not treat an old project's object list as the mandatory retention list. The default is not to build; only entities genuinely required for person counts, main spatial connectivity, camera trajectories/reveals, key occlusion, or key events may enter the visible-geometry whitelist.

- Each independent person has one main body. Other functional entities default to one primitive (cuboid, rounded cuboid, or cylinder; different front and rear bevels may indicate orientation), at the same level of abstraction as the person proxies. Do not sculpt exterior contours or segmented slopes, or retain local bumps, recesses, small panels, or trim from the original shape. Objects of the same type arranged in stacks, rows, piles, or lines (including rows of columns / lights / steps / roadside buildings, expanses of woodland, and a group of objects moving synchronously) must be combined into one overall volume; only the individual item picked up, put down, or serving as the subject of an event gets its own block. For same-type objects involved in events one by one, combine multiple adjacent objects into a segment, with no more than 12 segments in the entire video. Background objects that do not participate in actions and are not major occluders (lights, chairs, small tables, musical instruments, equipment cases, signs, decorative pieces) get zero geometry; actual doorways and window openings are retained only when a person / object / camera passes through them or the camera frames a view through them. Ground markings, wall markings, light strips, text, residue, debris, stains, water marks, liquid flows, and smoke get zero geometry. Distant crowds are combined into crowd-band volumes. When a robotic arm has grasp-and-release events, each arm may have at most 2 straight rods + a pair of gripping blocks; without grasp-and-release events, it is one overall block. Mechanical demonstrations use one block per synchronously moving group, with no fasteners or small internal parts.
- Do not model clothing, towels, curtains, sheets, bedding, fabric folds, hair, shoulder straps, or flexible deformation, and do not build a simulated cloth sheet as a substitute. When these participate in key events, retain object identity, ownership, movement start and end points, action windows, and results in Q0 as semantic records. Spaces that genuinely determine camera passage or key reveals must be expressed only with minimal rigid boundaries, explicitly identified as passage constraints rather than cloth geometry.
- Appearance-only furnishings default to zero blocks: books, ornaments, decorative tableware groups, decorative lights, small-appliance buttons/grilles, window grids, cornices, stair railings, and wall panel divisions must not be built. Mention in the original text does not mean geometry is mandatory. A specific key prop being operated still gets one block; do not delete objects with explicit counts that determine an event.
- A table is one support block; a chair is one seat block, with one additional block only if the original shot genuinely requires independent backrest occlusion; a bed is one block, with zero blocks for bedding; a static cabinet/appliance is one block, and furniture unrelated to events may be omitted entirely. Do not simplify an irrelevant cabinet full of books into a cabinet full of books plus ten small blocks.
- Retain only the ground/major elevation differences, large enclosing walls, actual passages and openings, and important occluding volumes in the background. Do not retain one block for every small wall segment; merge continuous surfaces without openings. Do not merge across doorways, camera pass-through apertures, or person passageways. For non-key vegetation and background buildings, preserve only overall occlusion bands, without decorative reconstruction tree by tree, window by window, or building by building.
- Doors/lids/drawers retain independent moving blocks and real openings only in key state events. Parts beyond one main body must have specific time windows, event/cinematographic consequences, and reasons why deleting them would cause failure documented; generic labels such as identity, support, or camera_anchor do not qualify them.
- `geometry_manifest` records retained blocks and deleted details for each functional entity; every visible mesh not on the whitelist must be deleted. After production, inspect the actual images: a reduced mesh count does not mean minimum blocks have been achieved, and joining multiple small parts does not count as merging.

Existing project experiments may reuse camera/person trajectories as a frozen numerical framework, but their visible geometry must still be reassessed under the whitelist above. Record baseline dependencies; do not claim that query-only capability has been verified. New production tasks accept only a self-contained query.md.

## Person proxies and identity

Each complete person requiring visible occupancy must use only one closed, broad, blunt body with unequal width and depth and different front and rear bevels; local -Y is forward. No head, face, neck, shoulder/waist/hip shaping, hands, limbs, legs, feet, clothing, skeleton, IK, or hidden appendages. Do not merge detailed human geometry and pass it off as a single body.

Fix the mesh and dimensions at creation and apply scale. Throughout the video, scale=(1,1,1). Normally rotation.x/y=0; change only location and yaw around the world vertical axis. When a person falls or lies down in the source, the same whole block may be rigidly tipped over to lie flat on the ground or a support surface (rotating around a horizontal axis, with transition duration following the source action and without penetrating the ground); when getting up, the whole block stands upright again. Do not stretch, compress, fold, change shape, or add cyclic gait/breathing jitter; crouching, sitting, kneeling, and bending over remain upright and must be recorded in `REPRESENTATION_LIMITS`. Each identity has a fixed `entity_id`, `entity_role='person'`, and `representation_level='L0'`. Do not use colored identity colors (pure plain clay model, users 10-19): all people and entities uniformly use neutral white / light gray matte materials; identities are distinguished only by position, size, silhouette, and gray-white shades with slight brightness differences.

Do not delete people because they leave the frame or become occluded, and do not add background seated guests to the protagonist group. Retain corresponding proxies for every explicitly identified person or group with an explicit count in the original text; fix ambiguous distant crowd counts according to Q0's implementation choice. Explicit split-screen/duplication effects must have shot branches, appearance windows, and reasons for disappearance specified by Q0; do not misrepresent effect duplicates as naturally occurring instances of the same entity.

Before creation, check the space available to that identity throughout the video. Fixed seated guests may use fixed short bodies supported on seat surfaces; cycling or riding in a vehicle represents only identity position, not anatomy. The same identity that needs to stand -> sit -> lie down must still not change shape or have its column buried in the ground (for lying down, tip the entire block over as specified above), nor may furniture or camera positions be moved to accommodate the proxy. If the same fixed proxy cannot preserve key frame occupancy/occlusion across these states, record `REPRESENTATION_LIMITS`, determine that the event is unsuitable for L0 geometry constraints alone, and hand it off to a downstream action-reference approach or a higher representation level; do not claim that geometry passes.

Build attached objects such as backpacks as one coarse body only when they change identity frame occupancy, key occlusion, clearance, or have an independent carrying event; do not build shoulder straps or assemble limbs from props. Record support states and true contact with the human body separately. Do not force an entire person column into a shot where the source shows only part of a hand.

## Cinematography and timing contract

Execute Q0's shot order, sole timeline, cut points, split-screen layout, frame format, fps, duration, start/end compositions, sightlines, vertical movement, roll, trajectories, speed phases, and near/far parallax according to their literal meaning. Phase changes do not add cuts. Do not replace an existing compound flight path with a generic push-in; do not add handheld movement to an originally fixed shot; intentional slight handheld movement must not be removed by "stabilizing the camera."

For each segment, the directing plan must list visible landmarks at the start and end, the subject's screen position and frame occupancy, foreground/midground/background, occlusion entries and exits, arrival times, actual movement direction, and camera state. Preserve numerical values when the source provides them; explicitly label unspecified numerical values as implementation choices. Check world left/right and screen left/right separately; do not determine screen orientation solely from yaw or world coordinates.

Record conflicts between original frame count and duration first; do not silently change speed. Trajectories must be continuous within shots, with no interpolation across hard-cut boundaries; do not delete original events lasting less than a second.

Preserve the established camera viewing angle. Check proxy orientation only under the original cinematography; do not add arrows or noses or change the camera position to distinguish orientation. If it is unobservable, record that honestly.

## Event causality and states

For every key event, specify: participants and objects -> preconditions -> reachable positions/support or contact conditions -> initiator and sequence -> necessary transition -> post-state -> hold window. If the original text requires a process, do not provide only an already completed state; if it requires only a final state, do not add opening/closing, waving, or new plot actions.

Actually execute opening/closing, arrival, departure, placement, object turning, and occupancy changes that can be expressed with rigid bodies. A door must not close without cause as a person passes through; if the source requires it to stay open, retain its original opening angle throughout the segment. Without hands, actual gripping when a person operates a door remains semantic, but the timing of the operator's approach and the causality of the door's movement must remain consistent. Moving objects must not teleport, pass through walls, or change state at the wrong time; the camera must actually move around solid objects, and fake doorways must not be rendered.

Record as `SEMANTIC_ONLY` only those aspects of human/flexible performance that this representation cannot carry, while preserving action goals, participants, objects, phases, key ordering, and consequences in Q0. Unobservable does not mean successful. Important hand-object contact, passage between legs, precise footsteps, or full-body poses required by the source cannot be guaranteed solely by a limbless column.

## Rendering

Use only neutral matte materials, broad soft lighting, and readable ground contact/occlusion hierarchy; do not bake in cinematic color grading, film grain, realistic texture maps, strong outlines, strong depth of field, or cheap game-style highlights. All geometry throughout the video must use the same family of neutral white / light gray matte materials (pure plain clay model): do not use colors, texture maps, textures, text, emission, transparency, glass, or metallic materials; the ground and background enclosure may use slightly darker light gray to distinguish layers. Avoid overexposure that makes blocks disappear or dark roofs that completely obscure the space; necessary semi-transparent roofs must maintain readable perspective. This level does not pursue cinematic lighting; rendering serves only spatial legibility.

## Acceptance checks and duration handoff

Production records must include entity/part functions, actual specifications, rigid-body channels, key events, SEMANTIC_ONLY, REPRESENTATION_LIMITS, and UNRESOLVED. For every cinematographic and spatial requirement, record pass / fail / unobservable and evidence from actual frames.

Reopen the saved project to verify meshes, person channels/dimensions, identity counts, actual output branches for each scene, passage clearances, support, and key states. Inspect the first and last frames, both sides of cuts, occlusion changes, close foreground passes, states before/during/after key actions, and decoding of the complete video. Correct camera values do not replace checks of actual projection; verifying files alone does not constitute spatial compliance.

If cinematography, key counts, routes, states, or causality fail, the result must not be labeled a compliant L1 final video. If a key requirement is unobservable because the representation lacks it, disclose this and decide whether to upgrade; do not remove it from the denominator and then claim a better result. Realism scores cannot offset these mismatches either.

Output the clay model video at the full original duration; do not trim the story or add a cut for a downstream API limit. If the downstream system truly has a limit, deliver continuous time mapping and state-handoff recommendations: prioritize existing cut points; for continuous shots, only try actual interfaces that support extension/continuation, or treat segmented approximation as an experiment that must be explicitly labeled. Do not falsely claim that the original continuous shot has been satisfied.

# Q0 | i2c_38be3dd1af72a60eb539 | Close-up of two coins held side by side and flipped

## 1. Production task and specifications

Independently complete the procedural modeling, rigid-body animation, fixed camera, checks, and repairs for this case, and deliver an editable, replayable Blender project, reconstruction source code, and the official final video. Use the fewest primitives to create a continuous three-dimensional spatial previsualization of two coins unfolding from tilted positions, being displayed side by side, flipping twice, moving together toward the fixed camera, and remaining in an extreme close-up. Every frame must be actually rendered from the three-dimensional scene reconstructed for this case.

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the clay model video**. All three-dimensional scenes in the official final video and the delivered project must use Cycles.

Output in landscape **1280×720**, at one hundred percent output scale, constant **30 fps**, for **16.1 seconds**. The project spans **frames 1 through 483**, with a total of **483** frames. Time t corresponds to frame round(t×30)+1, clamped to the final video's frame range; the last frame starts at **16.067 seconds**, and the final state is reached at frame 483. Do not change the overall playback speed, stretch the duration, or change the pacing solely by relabeling the encoded frame rate. The entire video is a single continuous shot. The official target is the final video rendered for this case, with no subsequent video processing stage.

The entire video has no audio track; do not produce any sound. Do not add extra subjects, doubled coins, dissolve ghosts, transitions, end text, or an end-of-video showcase segment.

## 2. Inputs and Reference roles

This case has two reference images: `/workspace/reference/ref_01.png` and `/workspace/reference/ref_02.png`. Do not read the original video, other source frames, other cases, external ready-made assets, or supplementary visual references. Do not call external asset search, download, or generation services. Use only procedural geometry and general-purpose tools; scripts, projects, resources, previews, and inspection records generated during production of this case may be read.

### ref_01.png: output time 00:06.974, near frame 210

This is a final-video state constraint for the stable side-by-side display of the building sides, not an off-output reference (not shown in the final video). At frame 210, check this state's composition, viewing angle, positions, scales, relative tilts, and principal occlusions of the two discs.

The two coins are in the middle of the image. The left coin projects slightly smaller and sits slightly higher, while the right coin is slightly larger; there is only a very narrow gap between their inner edges. The original architectural horizontal lines on the right coin rise slightly toward image right; preserve this here through the coin's overall in-image tilt. The upper gripping boundaries are at each coin's upper edge, and the lower gripping boundaries are in front of the lower edges; the lower boundary on the right obscures more of the right coin's lower edge. Do not separately construct a palm or bent fingers for the large hand mass visible behind them in the reference image. Approximate its principal occlusion only through the overall coverage of the necessary upper boundaries.

This image does not constrain the opening, flip trajectories, final extreme-close-up scale, or complete morphology of the portrait sides. Do not reconstruct colonnades, rim rings, fingers, fingernails, or surface details; the building-side identity is registered only as the coin's reverse-side state. The disc outlines and principal positional relationships in the image are observable, but colonnade morphology, actual fingertip gripping, and hand-outline consistency cannot be demonstrated by this representation.

### ref_02.png: output time 00:13.714, near frame 412

This is a final-video state constraint for the extreme close-up reached after moving together toward the fixed camera. It is not an off-output reference (not shown in the final video) and is not used as the first frame.

The two coins nearly fill the image width, with each diameter close to half the image width, and a narrow background gap remains between them. The upper gripping boundaries are cropped by the top of the image, and only parts of the lower boundaries remain visible; the lower boundary on the right continues to obscure the lower-right part of the right coin. Preserve the side-by-side pair, close-up frame coverage, top and bottom cropping, central gap, and difference in lower-right occlusion.

The portrait sides face the camera here. Preserve the meaning of the original portrait bust facing image right as a side-identity record; do not construct busts, hair locks, facial features, collars, text, or rim rings. The two plain discs cannot demonstrate in the image that the portrait sides face the camera, that the busts face right, or that the relief is readable; these must be listed as unobservable items. This image does not constrain the building sides, intermediate flipping poses, or off-screen hand structures, nor does it require this enlarged scale throughout the video.

The processes between, before, and after the two images follow the sole timeline below. Frames 210 and 412 serve as discrete inspection anchors for the reference states; their actual sampling times are 6.966667 seconds and 13.700000 seconds, respectively, which are neighboring frames under the specified mapping and do not change the video's pacing. The reference images are not used as scene objects or rendering resources.

## 3. Required functional entities, quantities, and space

### Stable identities and geometry whitelist

The image shows only parts of two hands and two coins, with no human face, tools, or other subjects. The hands enter from both sides of the image, each holding a coin, and always retain their image-left and image-right identities. Do not swap them or add coins.

Preserve the following identities and visible functional entities:

- `coin_L`: the image-left coin, a thin cylinder primitive.
- `coin_R`: the image-right coin, a thin cylinder primitive.
- `hand_L`, `hand_R`: register only the semantic identities of the partial left and right hands in the image. Do not infer that they belong to the same person, and do not construct a complete human proxy. Record their ownership in the project using non-rendering organizational nodes.
- `grip_L_upper`, `grip_L_lower`: two cuboid boundaries at the left upper and lower gripping positions.
- `grip_R_upper`, `grip_R_lower`: two cuboid boundaries at the right upper and lower gripping positions.

The four boundaries represent only upper and lower support positions and principal occlusions. They have no finger, palm, fingernail, or joint morphology, are not recognizable hand models, and do not represent actual human contact. The specific reason each side needs two blocks is that the entire video requires simultaneous gripping positions at both the upper and lower edges while leaving the middle coin face exposed; merging them into one block would obstruct the display area, while deleting either block would lose that side's upper-edge grip or lower-edge support and occlusion. Do not add rear fingers, palms, fingernails, hidden human bodies, or appendages.

Do not construct a tabletop, room, ground, equipment, or other furnishings in the background; use the scene background to form the gaps between the coins and at the image edges. There are no architectural openings through which a person, object, or camera needs to pass. The coins are not placed on a background surface and are not released during the action.

### Coin primitives and side states

The two coins remain separate entities with fixed dimensions and genuinely narrow side edges. Implementation choice: both have a diameter of 1 scene unit and a thickness of 0.035 scene units; circumferential cylinder subdivisions are used for stable disc projections, without adding outer rings, ridges, relief, or decoration. Apply scale at creation; scale=(1,1,1) throughout the video.

Define a fixed local front `portrait_side` and reverse `building_side` for each coin in the project records. These are the two fixed end faces of the same cylinder; do not replace the entity, replace its face, mirror it, or overlay copies at different stages. The first flip turns the building side toward the camera, and the second flip turns the portrait side back toward the camera. Verify side identity through the object's transforms and records; the visual indistinguishability of plain end faces must not be recorded as a passed side-identity check.

Always retain a real gap between the inner edges of the two coins, with no collisions or interpenetration. All display and approach actions are implemented through three-dimensional positions and rigid-body rotations, without changing actual dimensions.

### Observable scope of the gripping boundaries

Implementation choice: each upper boundary initially measures width 1.35, depth 0.90, and height 0.60 scene units; each lower boundary measures width 1.40, depth 0.90, and height 0.70 scene units. Fix the primitive meshes and apply scale at creation; do not scale or change their shapes afterward. Use the upper and lower edges of each coin as motion anchors, and calibrate positions to the principal occlusion ranges at the reference moments. Write the calibrated dimensions and trajectories into the source code and records.

Evaluate and move the upper and lower boundaries separately; do not rigidly rotate the entire gripping group on one side to impersonate fingertip rubbing. During flips, preserve the stages of the upper and lower gripping positions moving closer together, contact positions adjusting, and the boundaries returning to the edges after the flip; do not add limb morphology to complete the action. The boundaries must not completely block the coin faces or the central background gap, and must not penetrate the coins. Actually execute and check achievable boundary adjacency, projected occlusion, and support positions; these checks are not equivalent to checks of continuous gripping by an actual index finger and thumb.

## 4. Sole cinematography and motion implementation

There are no cuts throughout the video. The camera maintains a fixed close-up viewing position and stable perspective, with no orbiting, panning, dollying, or sudden focal-length changes. Enlargement in the later segment is achieved by the two hands moving the coins together toward the camera, not by camera advance, object scaling, or two-dimensional image enlargement. No focus animation or depth-of-field changes are required throughout.

Implementation choice: world X is the image-horizontal direction, Z is vertical, the camera is at `(0, -6.2, 0)` and looks toward world +Y, and image up corresponds to +Z; the perspective lens focal length is 50 mm, and sensor width is 36 mm. Camera transforms and focal length remain constant throughout the video. During the normal display stage, the coin centers are approximately at X=±0.51, Y=0; during the final segment, their centers are approximately at X=±0.523, Y=-3.31. Calibrate the small left-right depth differences, height differences, and boundary positions to the two reference images under this fixed cinematography, and lock them into keyframes. Do not change camera position, add markings, or change lighting to identify the coin sides.

At the normal display scale, each disc's projected diameter is slightly more than about one fifth of the image width. The left coin being slightly higher and smaller, and the difference in the right coin's close-up frame coverage, result from position and tilt, not identity colors or scaling. Close-up enlargement must produce real perspective and occlusion changes.

Continuous rolling occurs around an approximately image-horizontal axis: portrait-side display, passage through the thin edge, building-side display, another passage through the thin edge, and return to the portrait side. Small in-image tilts are independent of flip rolling; check image left/right and tilt directions through actual projections, not solely from the signs of world rotations.

## 5. Single continuous timeline and key events

The shared boundary frames in the table below are stage anchors in the same continuous shot, not cuts. The boundaries correspond to frames 1, 31, 99, 142, 172, 253, 334, 373, 412, and 483; reference ref_01 is additionally checked at frame 210. All motion within each segment is continuous. Brief finger adjustments not listed separately are recorded semantically according to the corresponding action's purpose; do not construct natural gait or anatomical animation.

### 00:00.000-00:01.006 | Frames 1-31 | Unfolding the portrait sides from tilted, edge-revealing positions

Precondition: the first frame already contains the left and right partial-hand identities, four gripping boundaries, and two coins. The two coins are heavily tilted on the left and right of the center. The lower foreground boundaries obscure most of the disc faces, leaving mainly small portions of the faces and actual thin side edges visible, with a background gap in the center. Do not use either reference image as the opening state.

Trigger and transition: both sides perform the action of rubbing with the thumb and index finger to raise the coins; rubbing, finger bending, and pressure changes are semantic records. The actual cylinders continuously turn toward the camera, the lower boundaries gradually reduce their occlusion of the faces, and the upper boundaries maintain their upper-edge gripping positions. The left coin unfolds first, followed by the right. Implementation choice: the left coin reaches a nearly frontal view at approximately 00:00.840, and the right reaches it at the segment's end.

Post-state: by 00:01.006, both portrait-side end faces point toward the camera, with the left coin slightly higher and the right slightly lower; the upper and lower boundaries retreat to the edges, and the central gap is slightly wider than in the later stable display. The camera does not move; do not add defocus or sharpness changes.

### 00:01.006-00:03.250 | Frames 31-99 | Side-by-side portrait-side display with slight tilting

Precondition: the portrait sides already face the camera. Both sides move slightly toward the center, maintaining independent discs and a nonzero gap, with lower occlusion confined near the lower edges.

Trigger and transition: the right coin first tilts slightly backward and then returns to a more frontal pose; the left mainly maintains its orientation, with only slight tilting. Implementation choice: the right coin's backward-tilt peak is approximately 6°, and the left coin's change is approximately 2°; the specific curves are smooth and do not change the display distance. The boundaries make corresponding small positional adjustments to sustain gripping, without added jitter or rigid rotation of an entire side.

Post-state: the two coins remain side by side with their portrait sides forward, their sizes essentially unchanged, and without collision. Portrait busts facing right and natural fingertip adjustments are only semantic records; do not claim that they are visible based on plain end faces or boundary blocks.

### 00:03.250-00:04.700 | Frames 99-142 | First flip, passing through the thin edges

Precondition: both portrait-side end faces point toward the camera, with the boundaries at the upper and lower edges.

Trigger: the original action is a light forward-and-downward press by the index finger, with thumb rubbing driving front-to-back rolling. Preserve this operational purpose and sequence; actually execute continuous coin rolling and separate positional adjustments of the upper and lower boundaries.

Transition: the left coin begins tipping slightly earlier, and the right follows shortly afterward; the circular projections continuously narrow, and the portrait sides gradually turn out of view while becoming occluded by the lower boundaries. In the middle of this segment, both coins approach an edge-on orientation toward the camera, and the upper and lower gripping positions move closer together, clearly showing the actual narrow side edges, before continuing in the same direction to unfold the building sides. Implementation choice: the left and right near-edge-on anchors are approximately 00:04.000 and 00:04.120, respectively.

Post-state: the left coin's building-side end face begins to unfold more fully, while the right remains slightly tilted. Do not instantly swap sides or coins, or conceal the flip process with blur. Disc rolling is observable, but pressure on finger pads, coordinated joint movement, and actual gripping cannot be demonstrated by boundary proxies.

### 00:04.700-00:05.702 | Frames 142-172 | Revealing and straightening the building sides

Precondition: the left coin reveals its building side first, while the right remains tilted, with the lower boundary on the right obscuring more of its lower portion.

Trigger and transition: continue adjusting the grip. Through continuous tilting, the right coin gradually turns toward the camera, and the lower boundaries retreat toward the edges; the two coins gradually move closer together. Maintain the original display distance, with no enlargement.

Post-state: the left coin's building-side state is nearly level, while the right retains a slight in-image tilt; the two coins are side by side without collision. Record the meaning of the colonnade's horizontal lines as the building-side state; actually preserve only the overall coin tilt, without constructing columns or architectural bas-relief.

### 00:05.702-00:08.385 | Frames 172-253 | Stable side-by-side display of the building sides

Precondition: both building-side end faces point toward the camera, with upper boundaries at the upper edges and lower boundaries at the lower-edge support and gripping positions.

Transition and reference anchor: move inward until only a narrow gap separates the inner edges. At **00:06.974, near frame 210**, reach ref_01's primitive composition: the left coin is slightly smaller and higher, and the right is slightly larger; the right coin's overall tilt makes the direction corresponding to the original architectural horizontal lines rise slightly toward image right, and the lower boundary on the right obscures more of the lower edge than the one on the left.

Continuation and post-state: straighten the right coin by a very small amount, gradually bringing its overall in-image tilt closer to level; the coins separate slightly but remain side by side, and the central gap changes slightly with the boundary positions. Maintain continuous building-side identity through the same cylinder's fixed reverse side and transform records; do not treat an end face without relief as a recognizable colonnade.

### 00:08.385-00:11.100 | Frames 253-334 | Slight rocking of the building sides, with the left coin tilting backward and returning

Precondition: continue the same building-side display, without a flip.

Trigger and transition: in the first half, the left-side operation rolls the left coin slightly backward, making its face more tilted and exposing a narrow side edge; the right coin remains essentially facing the camera. Then slowly straighten the left coin, restoring a fuller front-facing projection. Implementation choice: the left coin reaches a backward-tilt peak of 10° at approximately 00:09.500 and returns to its original display orientation by the segment's end.

Post-state: a small gap remains between the coins, with no collision and no background or camera changes. Preserve small finger flexion and extension, pressure adjustments, and continuous index-finger and thumb support as operational semantics; actually check the discs' front-to-back rocking, boundary positions, and projected occlusions.

### 00:11.100-00:12.410 | Frames 334-373 | Flipping back to the portrait sides

Precondition: the building-side end faces point toward the camera.

Trigger and transition: both sides rub the coins again, turning the building sides away from the camera and continuously passing through narrow-edge states before unfolding the portrait sides. The left coin is slightly faster and reveals its portrait-side end face first, while the lower boundary temporarily obscures its lower half; the right follows slightly later and briefly remains in a tilted thin-edge state. Implementation choice: the left and right near-edge-on anchors are approximately 00:11.700 and 00:11.860.

Post-state: by 00:12.410, both portrait-side end faces point toward the camera, with the right coin slightly higher. The upper and lower boundaries return to the edges, restoring the stable side-by-side display scale. Do not mirror, exchange the left and right coins, or replace entities. Preserve the original requirement for the portrait outline to face right as semantic and side-state records; do not generate relief to demonstrate it.

### 00:12.410-00:13.714 | Frames 373-412 | Moving together toward the camera

Precondition: the two portrait sides are displayed side by side and remain briefly stable. Implementation choice: remain stable until approximately 00:12.550, then begin moving together toward the camera.

Trigger and transition: both sides move the coins and their respective upper and lower gripping boundaries together forward in a three-dimensional direction toward the fixed camera. The approach is smooth and relatively quick, with slight lateral separation to maintain side-by-side placement without mutual overlap; the discs continuously enlarge, the boundaries gradually become cropped by the top and bottom image edges, and only a narrow central gap and small edge gaps remain in the background. Do not move the camera, change focal length, scale objects, or apply two-dimensional enlargement.

Post-state and reference anchor: at **00:13.714, near frame 412**, reach ref_02's extreme-close-up primitive composition: the two coins nearly fill the horizontal frame, each with a diameter close to half the image width; the upper boundaries are cropped, only parts of the lower boundaries are visible, the lower boundary on the right obscures the lower-right portion of the right coin, and a narrow background gap remains between the coins. Focus tracking is not required; do not add double images. The original meaning that portrait relief details become clearer with enlargement is not an observable geometric result and must be recorded as a representational insufficiency.

### 00:13.714-00:16.100 | Frames 412-483 | Extreme-close-up hold and final state

Precondition: the side-by-side extreme close-up of the portrait sides has been reached.

Hold and fine adjustments: the coins do not leave, flip again, or get released. The upper boundaries remain at the cropped top edge, the lower boundaries maintain lower-edge support positions, and the right coin's lower portion remains more heavily occluded. The inner edges are close but do not interpenetrate. The right coin may briefly tilt by a small amount and then return to a more frontal pose, while the left mainly maintains its orientation; the implementation choice is a single slight tilt of the right coin not exceeding 3°, without changing the overall close-up scale. Tiny fingertip adjustments are still recorded only by purpose and timing; do not construct anatomical hand animation.

Final state: frame 483 holds a clear close-up of both portrait-side end faces and the upper and lower gripping boundaries, with the lower-right occlusion and narrow central gap still present. There is no fade-out, release, third flip, or end text. Actual records must distinguish the discs remaining between the gripping boundaries from the inability to demonstrate actual fingertip gripping.

## 6. Tools, rendering, and reconstruction configuration

Use Blender CLI to execute a self-contained `generated.py` to create the project and bake or explicitly reconstruct all animation, and use FFmpeg to encode the official frames. The source code must not depend on externally injected scene data. This case does not require flexible simulation or a human skeleton; per-frame rigid-body transforms can be explicitly reconstructed by the source code, and the saved project must evaluate independently.

If the execution environment provides Blender MCP, the service name is blender. get_scene_info can query the scene, execute_blender_code can create or modify the scene, animation, materials, and camera, and get_viewport_screenshot can obtain auxiliary viewport screenshots; complete names, prefixes, and parameters follow their runtime definitions. Blender CLI and FFmpeg may also be used.

Official rendering implementation choice: Cycles, with CPU or an available GPU selected according to the runtime environment, 32 samples, with OpenImageDenoise enabled; motion blur and camera depth of field are disabled. First verify the actual Blender version, availability of the selected Cycles device, denoiser, and parameter enumerations, and write the actual device and settings into `production_environment.json`. If the configuration cannot execute, record this truthfully; do not silently switch to another engine or treat unrendered frames as official frames.

Appearance does not encode identity; do not generate textures, text, relief, detailed materials, or decoration. Use fixed basic scene lighting that supports spatial recognition, without exposure animation, reflection changes, grain, or subsequent appearance processing.

Color and intermediate-format implementation choice: display device sRGB, view transform Standard, look None, exposure 0, gamma 1; save official frames as RGB, 8-bit PNG. Choose BT.709 SDR, limited range for video output, perform an actual color conversion, and record the actual color tags; do not substitute metadata changes alone for conversion. Verify that the current Blender and FFmpeg support the selected settings.

Numerical checks precede re-rendering; use Workbench at 640×360 for quick shape and occlusion previews. Final Cycles representative frames use the official dimensions and official quality settings. Save official frames to `/workspace/work/final_frames/` and previews from other engines to `/workspace/work/previews/`; do not mix the two. Use FFmpeg to encode the complete 1-483 frame sequence at 30 fps as H.264, yuv420p, with no audio track, without dropping frames, inserting frames, or changing the video duration.

Downloading textures from the internet is prohibited, including color, normal, roughness, and displacement maps, HDRIs, environment maps, and textured material packs; obtaining them through webpage screenshots, caches, or third-party services is also prohibited. Only procedural geometry, simple nodes, lights, animation scripts, and necessary caches created for this case are allowed; save the self-created resources used with the project and record their sources. Do not pack the reference images into the project.

## 7. Checks, repairs, and representation limits

### Required checks

1. Numerical and animation evaluation: verify the two fixed entities, the partial-hand identities on both sides, the four boundary objects, and actual object names; verify fixed dimensions, scale, continuous rolling, both end-face states, no left-right swaps, the camera remaining fixed throughout, and approach through three-dimensional translation. Check collisions, non-interpenetration, and support positions between boundaries and between boundaries and coins. Record boundary-adjacency checks separately from actual human-gripping checks.
2. Visual and actual-projection checks: check the first frame, every segment connection, the states before, during, and after both flips, narrow side edges, left-before-right order, the left coin's backward tilt and return, joint approach, top and bottom cropping, central gap, and last frame. Check the reference compositions at frames 210 and 412; do not report only keyframe values.
3. Official Cycles representative frames: cover at least the first frame and frames 31, 99, 142, 172, 210, 253, 334, 373, 412, and 483, and add representative frames at the near-edge-on moments of both flips; confirm that primitives, narrow side edges, occlusion, and grounding or contact layering are readable. Do not remove stages containing key events that last less than a second.
4. When comparing references, perform acceptance checks only on the entity quantities, disc scales, layout, principal occlusions, and cinematography preserved at this level. When relief or human anatomy is absent, the corresponding important requirements must remain in the records, marked unobservable, and must not be removed from the acceptance-check denominator.

Quick previews do not demonstrate that the official Cycles appearance has been confirmed, and the entire video need not be re-rendered after every adjustment. Save official frames and previews separately; previews from other engines must not be mixed into the final video, and the viewport cannot substitute for the official video. Restore Cycles and the official specifications above before final saving and rendering.

Save temporary frames, previews, `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Inspection records must state the purpose, time, scene version, engine, dimensions, key quality settings, findings, and repairs, distinguishing numerical checks from actual visual checks. Do not fabricate inspection counts, and do not calculate or verify hashes. Before completion, reopen the project, fully decode the video, and verify the actual Blender version, Cycles, dimensions, frame rate, frame count, duration, encoding, and absence of an audio track; use actual rendering records to confirm that the final video contains no preview frames from other engines, and record the actual device, verifiable rendering evidence, self-created resource sources, and runtime limitations. Record unconfirmed items or failures truthfully; do not write complete if unfinished.

### SEMANTIC_ONLY and REPRESENTATION_LIMITS

- Preserve the identities, ownership, operational timing, and results of two partial hands each holding a coin; there is no complete human proxy. The four primitive boundaries cannot depict natural adult hand shapes, fingernails, knuckles, other bent fingers, palm-finger layering, or pressure deformation, and cannot guarantee consistency with the reference images' hand outlines.
- Rubbing, flexion and extension, pressure adjustments, contact points moving along the edges, and actual continuous gripping during raising, the first flip, backward tilt and return, the second flip, and the close-up hold retain their windows and purposes, but cannot be demonstrated by boundaries without anatomy. Do not record a disc remaining between two boundary blocks as a passed actual fingertip-contact check.
- The upper and lower boundaries can actually express gripping positions, principal occlusions, and front-back relationships, but are not fingers. If fixed primitives cannot simultaneously maintain non-interpenetration during the thin-edge stages, lower-edge occlusion at the reference moments, and support positions, record the specific failed frames; do not add assembled limbs or move the camera to accommodate them.
- The fixed identities of the portrait and building sides and the two continuous flips can be verified in transform records; plain discs cannot visually identify the two side types, a right-facing portrait, colonnades, or rim rings. Record important side identity and relief readability as unobservable; do not claim geometric success.
- The exact curved-surface occlusion edges, fingertip contact deformation, and close-up hand coverage in the reference images may not be simultaneously achievable with four cuboids. For the actual images, separately record preserved layout requirements and unmet detail or key contact requirements, explicitly stating the need to upgrade the representation when necessary.

For each cinematography, quantity, route, state, support, and key-event item, separately record pass / fail / unobservable and actual frame evidence. If cinematography, key quantities, routes, states, or causality fail, do not mark the final video as qualified; key requirements that are unobservable because of missing representation must be disclosed, and complete files or a low mesh count cannot substitute for spatial acceptance checks.

## 8. Deliverable files and records

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the complete clay model video actually rendered through Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the final models, animation, camera, matte materials, basic lighting, and necessary self-created resources and caches, without dependence on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can execute independently and reconstruct the delivered scene; animation and necessary simulations must be baked or explicitly reconstructable from the source code.
- `scene_manifest.json`: contains five main fields. SCENE_TITLE records the clay model scene title; SCENE_SUMMARY records a summary of the actual implementation; SHOT_PLAN records actual shot timing and camera; ENTITY_MANIFEST records the correspondence between entities and actual object names in the project; KEY_EVENTS records key-event times and gripping, contact, and support relationships. The contents must match the final project and video. Do not record deleted realistic materials or cinematographic effects, and do not enter unverified passing conclusions.

The five main fields of `scene_manifest.json` retain the structure above. ENTITY_MANIFEST includes the two coins, the semantic identities of the partial hands on both sides, and their correspondence to the four actual boundary objects; KEY_EVENTS explicitly distinguishes rigid-body side states, boundary support positions, and actual fingertip contact that cannot be demonstrated; SCENE_SUMMARY explicitly states the representation scope without relief or hand anatomy.

Additionally, in `/workspace/work/geometry_manifest.json`, record preserved blocks, deleted details, purposes, time windows, and actual object names for each functional entity; delete visible meshes not on the whitelist. Production records include `GEOMETRY_DECISIONS`, `SEMANTIC_ONLY`, `REPRESENTATION_LIMITS`, `UNRESOLVED`, actual specifications, and itemized check results and evidence. After repairs, synchronously update the project, source code, official frames, video, and all actual implementation records.

Final verification: 1280×720, 100% output, 30 fps, 483 frames, 16.1 seconds, last-frame start time 16.067 seconds, a single continuous shot, H.264, yuv420p, and no audio track. Fill in the actual completion status only after fully decoding the video and reopening the saved project; retain unconfirmed or failed items, and do not write unverified completion conclusions.
