# case_0004: Two Robotic Hands Drape a Scarf Around a Mannequin's Neck (L3 Detailed-Geometry Clay Model)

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

## Key Motion Corrections for This Example

From start to finish, the two mechanical hands each remain associated with their own original scarf end, and the mannequin, neck post, and brown fixed arm do not move. During 10.500–14.400 seconds, as the left hand crosses over and wraps back around, the hand, forearm, and scarf pass along the outside of the neck post, with the front section in front of the neck and the rear section wrapped around to the back of the neck; crossing the neck post on screen does not mean passing straight through the neck in three dimensions. When the two hands approach each other, they still maintain a physical clearance and do not swap end identities.

The scarf first forms a U arc from the two grasp points and gravity, then establishes contact behind the neck/on the shoulder tops, and finally closes into a loose loop through continuous wrapping on the outside. The whole band has thickness and continuous length, and is not instantly replaced from a straight band with a finished ring; the clearance inside the loop exceeds the neck column's occupancy, and the front and back cloth layers do not interpenetrate. After the hands let go, the end constraints are released first, the ends drop and are supported by the neck and shoulders, and short swings gradually settle.


Independently produce an editable, replayable L3 detailed-geometry clay-model scene, completing the robotic-arm and palm-and-finger animation, soft scarf deformation, camera, simple matte materials, basic lighting, necessary checks and fixes, and the complete formal video. Preserve recognizable geometry for the mannequin's curved surfaces and covering panels, the segmented structure of the robotic arms, the palms, fingers, and grasps of the robotic hands, the thin edges and main folds of the scarf, and the equipment and folding screen. Do not compress the figure parts, robotic hands, or background into a few boxes, straight rods, closed fists, or two-finger grippers.

This document is the sole content input. Do not read the source video, source frames, design observations, other cases, batch lists, or additional scene descriptions; do not ask the designer for supplementary visual information; and do not call external asset search, download, or generation services. General-purpose tools and the scripts, scenes, resources, renders, and check records self-generated during this case's production stage are allowed; any handover of production still relies on this document and this case's production records, and must not fabricate occluded structures, unknown connections, or undescribed actions.

## Exact Specifications and Timing Rules

Use Blender 4.5.3 LTS. Rendering and final export of the clay-model video must use the Cycles engine. All three-dimensional scenes in the formal final video and the delivered project use Cycles; in Blender 4.5.3 LTS, its actual engine identifier is `CYCLES`.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


- Output width 1280, height 720, output scale 100%.
- Constant 24 fps, project frames 1 through 477, 477 frames in total.
- The video track duration and final video length are 19.875 seconds, with the last frame starting at 19.833333 seconds.
- The visual action duration is 19.866667 seconds, increased by about 0.008333 seconds after whole-frame quantization; keep the action seconds and pacing in the main text, allowing only this quantization difference.
- Zero seconds corresponds to the first frame; timed events take the nearest twenty-four-frame-rate sample, and the final state is reached at frame 477.
- Do not pad the duration by relabeling the encoded frame rate, applying an overall speed change, or repeating still frames; also do not recalculate the total frame count from the time-segment headings or round off the ending.

## Clay-Model Representation and Asset Conventions

The entire film uses simple matte materials, stable auxiliary colors, and basic lighting to read the geometry clearly. The light-colored robotic arms, the dark gray dress form, the yellow wrapping, the dress form's own brown arms, and the light-colored scarf remain stably distinguishable; the light pink and dark wide band at the scarf ends are kept as end-identification zones, without pursuing exact original colors. All auxiliary colors must be applied to the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors.

Retain curvature, thickness, seams, joints, grooves, openings, creases in thin sheets, cloth conforming under pressure, and the main folds during motion. Remove requirements for reproducing metallic reflections, the sheen of the wrapping material, fine fabric weave, printed patterns, microsurface detail, and photographic appearance; do not use real reflection/refraction, environmental reflections, volumetric effects, depth of field, or motion blur as representation goals. Basic lighting only needs to clearly present shape, occlusion, and contact, and does not match the source footage's shadows.

Small lettering on the back of the robotic hands that cannot be reliably read, and illegible, occluded labels on the column, are not transcribed, nor are they replaced with blank strips or post-production masks. The tailoring guide lines on the dress form surface serve a body-surface layout function and are kept as simple curves as described below; the small light-colored geometric mark at the center of the top cap is kept as a simple color zone, without inventing text. The fine loop-and-buckle and scissor-like crisscross printed patterns on the scarf body are removed and not converted into solid parts.

Ignore platform watermarks, account names, added subtitles, bullet comments, stickers, and post-production overlay layers unrelated to the filmed scene; do not model, texture, or composite them, nor replace them with blank strips or color blocks. Ignore sound: do not read or transcribe the audio track, do not supplement visual facts based on sound, and do not produce dialogue, music, or sound effects; the final video has no audio track.

Use only procedural geometry, nodes, lights, and general-purpose tools. Downloading any textures from the internet is forbidden, including color, normal, roughness, displacement, HDRI, environment maps, and textured material packs, nor may they be obtained via web screenshots, caches, or proxy downloads. Source frames must not be read as backgrounds, materials, or projections, and models, images, and supplementary visual references must not be obtained from external assets or generation services. If simple self-made auxiliary color-zone images are needed, they may only be drawn or generated within this case based on this document; do not use images, external videos, or detailed materials in place of key geometry, and do not restore the removed dense printed patterns. Self-made images and necessary caches are saved with the project with their sources truthfully recorded; do not add patterns, parts, or decorations without basis.

## Working Directory, Tools, and Deliverables

The logical working directory is uniformly `/workspace/`; the actual working directory mapping is provided by the execution context. The final four deliverables are written to `/workspace/exports/`:

- `generated.py`: Complete, independently executable Blender Python source code that can rebuild the delivered scene.
- `scene.blend`: Can be reopened, and saves the scene, animation, robotic arm and finger drivers, scarf deformation, camera, basic lighting, simple matte materials, self-made assets, and necessary caches used for the final film; the production engine is Cycles.
- `clay.mp4`: The complete clay-model animation actually rendered from this project by Cycles, using H.264 encoding and yuv420p pixel format, with no audio track.
- `scene_manifest.json`: Valid JSON containing the `SCENE_TITLE` title, `SCENE_SUMMARY` summary of the actual clay-model scene and actions, `SHOT_PLAN` actual shot timing and camera, `ENTITY_MANIFEST` mapping of entities to the project's real object names, and `KEY_EVENTS` key event times and contact or support relations. The five fields are consistent with the project and video and record the clay-model implementation determined by this document; recording the removed materials or photographic effects is not required, and unverified pass conclusions must not be filled in.

Temporary frames, previews, logs, and inspection records go in `/workspace/work/`. Necessary caches must be rebuildable or reliably saved with the project, avoiding dependence on temporary files that may disappear.

If the execution environment provides Blender MCP (service name `blender`), `get_scene_info` may be used to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are as defined at runtime. Blender CLI and FFmpeg may also be used. Verify tools, versions, devices, and directory mappings against the actual environment; do not guess hardware, do not write GPU availability as confirmed actual use, do not inspect other cases, and do not switch the global directory symlinks of concurrent cases.

## Inspection and Completion Conditions

Independently choose the fastest effective method for each inspection purpose: numerical and animation evaluation to check specifications, robotic arm joints, palm and finger animation, and timing; viewport, Workbench, EEVEE, or Cycles representative frames as needed to check geometry, composition, occlusion, grasping, scarf contact, and motion. Finally, use the necessary Cycles sample frames from the production project to confirm the L3 simple matte materials, auxiliary colors, basic lighting, as well as the outlines of thin sheets and cloth, palm-finger contact, support, and geometric readability, without restoring L4 material or photographic appearance reproduction requirements. Not all previews must use Cycles. The whole film is a fixed single shot with no added cuts; check both sides of action-phase boundaries to prevent jumps in joint, cloth, occlusion, or grasp states.

Make repairs in batches first, then recheck the affected parts; do not re-render the whole film after every adjustment, do not set a fixed cap on inspection rounds, and do not repeat inspections that yield no new information. Recheck finger segmentation, compression wrinkles at the cloth ends, the scarf's thin edges, occlusion as it wraps around the neck, and the final state at original size or sufficient resolution. Viewport and quick previews cannot substitute for inspection of the final film.

For every inspection and preview, record the purpose, the time examined, scene version, engine, resolution and quality settings, findings, and repairs; keep previews separate from production frames, preview frames must not be mixed into the final video, and temporary engines or settings must not contaminate the final project. Before the production save and render, restore Cycles and all production specifications prescribed in this document, verify Blender 4.5.3 LTS, Cycles, 100%, 1280×720, and 24 fps, then render the full film officially with Cycles.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`, recording the actual software, devices, directory mapping, run and render-encoding evidence, random seeds, sources of self-made assets, number of checks, and limitations. Reopen the final project to check animation evaluation, the engine, and assets; fully decode the video and verify H.264, yuv420p, no audio track, dimensions, 24 fps, 477 frames, relative PTS, a duration of 19.875 seconds, and the start time of the last frame, and use the actual render records to confirm that all three-dimensional frames of the final video were rendered by Cycles, with no preview frames from other engines mixed in. Check only on the basis of this document and the generated results, without reviewing the source media again. Unconfirmed items and failures must be truthfully retained; if incomplete, do not write `complete`. Delivering only code, still frames, or descriptions does not count as delivery.

## Persistent Scene, Entities, and Spatial Relations

### Fixed Camera and Overall Layout

This is a fixed single shot above an indoor lab bench, looking slightly down at the front of a tailor's dress form. The dress form is centered, with the neck in the upper-middle area; the shoulders are broad, the chest and waist narrow downward, and the lower edge of the torso and the lower ends of the dress form's own two forearms are cropped at the bottom of the frame. A light-colored tabletop spans the lower area, and behind the table is a set of bamboo-rattan woven screens enclosing to the left and right, with panels and frames distinguished by light beige or light wood auxiliary colors.

The shot is wide enough to see both robotic hands spread to either side along with most of their arm segments; a hand or cloth end raised extremely high may briefly cross the top edge; do not widen the frame to fully contain them. Throughout, the camera does not cut, dolly, or orbit, and its position, orientation, composition, and background perspective remain stable. The screens, hands, and torso remain discernible, and depth of field or motion blur is not used to obscure geometry or action.

Below, "left hand" and "right hand" consistently name the robotic hands initially located on the left and right of the frame; when the left hand crosses to the right side of the frame it is still the same left hand, and identities are not swapped. The dress form's own arms and the robotic arms are always distinct entities.

### Dress Form and Yellow Wrapping

The dress form has no head or face. Its upper end is a short, thick, upright cylindrical neck wrapped in a yellow auxiliary-color thin sheet, retaining a slightly wrinkled outer contour and main creases, without reproducing metallic or film sheen. On top is a flat round cap in dark gray to near-black auxiliary color, with a small light-colored geometric mark retained at the center, without inventing text.

The neck base and upper shoulders and chest are covered by a wide rectangular thin sheet of the same yellow. Retain the sheet's thickness, slightly uneven edges, and noticeable folded undulations; in front of the neck base at the center, a short dark horizontal edge is also exposed. The covering and occlusion relations between the sheet and the neck and shoulders/chest should be clear.

The torso uses a simple matte material in dark blue-gray or charcoal auxiliary color, retaining the specific shape of slightly sloped shoulder tops, curved shoulder-chest surfaces, and sides tapering in toward the waist. The central vertical line on the chest and several horizontal and lateral tailoring guide lines are expressed as simple light gray curves bending along the body surface, not written as text and not changed into a regular uniform grid sticker. Fabric fiber texture is not required.

### The Dress Form's Own Two Rigid Arms

The dress form has two rigid arms in brown auxiliary color, extending diagonally downward from below the left and right shoulders along the outer sides of the torso. Retain long, rounded upper arms, round elbow joints, and slimmer forearms; the forearms then angle inward and downward, in a fixed pose with both hands near the waist. Retain dark ring seams and small round connecting structures around the joints; they must not be replaced by jointless straight rods. Do not reproduce long copper-colored highlights.

The dress form and its own arms remain stationary throughout and must not move with the robotic hands' actions. When the robotic hands descend and move around, they should avoid these entities, maintain the original front-to-back layering, and not penetrate the dress form's own arms.

### Two Collaborative Robotic Arms and Two Robotic Hands

Two light-colored collaborative robotic arms are mounted on the central apparatus behind the dress form, extending toward the left and right of the frame respectively. Each retains multiple rounded cylindrical arm segments and spherical, bent joints; joint end faces have dark discs, and several arm segments retain two narrow dark ring lines near their ends. Arm segments rotate continuously through a real joint hierarchy and must not merely translate the whole arm.

At the wrist, retain a gray ring component, fine seams, and small teal or blue dot-shaped zones; the small dots are auxiliary colors only and are not required to glow or illuminate the environment. On the side of the wrist, retain a short light-colored bracket and a small dark rectangular panel.

Behind both arms are thicker black hoses and thin purple-black wires forming arcs and loops, changing curvature as the joints flex and extend while remaining actually connected. The cables must not be mistaken for an additional scarf, nor merge with the light-colored cloth.

Each robotic hand retains a light-colored domed back-of-hand shell, a palm, and gray multi-segment fingers: four long fingers arranged in front of the palm, with a side thumb participating in pinching. Each finger has bendable knuckles, retaining the thin rods, small block structures, and slightly darker fingertips used to identify joints and linkage, without relying on metallic reflections to show structure. When grasping, the palm, thumb, and the other four fingers jointly enclose the cloth end, with knuckle bending synchronized with compression of the cloth end; when releasing, the fingers spread, with fingertips finally pointing down; this must not be replaced by a fully closed fist or a two-finger gripper. Do not reproduce the tiny lettering on the back of the hand.

### Central Equipment

The central apparatus is a vertical gray guide-rail column extending from behind the dress form's neck to beyond the top of the frame. The column surface retains parallel grooves; near the top it retains a white-gray horizontal equipment block, black attachments, and bent-out wires; a gray mounting plate is visible behind the neck, with its round holes and bolt points expressed geometrically.

Do not guess internal connections partially hidden by the dress form, arms, or scarf. The column remains continuous and is not missing due to illegible labels or partial occlusion, and no post-production blur masks are made.

### The Same Soft Scarf

The scarf is a very long, narrow, and soft rectangular piece of thin cloth, its length clearly several times the shoulder width of the mannequin. Initially, each end is bunched up on one side of the tabletop, and the middle section crosses the tabletop behind the mannequin, with a stretch of it hidden by the torso. Throughout the entire process there is only this one scarf; the left and right robotic hands each continuously grasp their original end until release in the final segment.

The main body uses a cream-white or near-white auxiliary color; the dense interlocking-loop and scissor-like crossing-line print is not reproduced, nor is the original print interpreted as small metal parts. Both ends retain a fairly wide light-pink horizontal band and a dark navy-black horizontal band as simple auxiliary color zones, and the outermost edge remains light-colored. The zones stay attached as the cloth deforms and must not slide or become separate strips of cloth.

The thin cloth retains thin edges with readable thickness, main soft wrinkles, folds, roll-ups, and pressed conforming contact. The cloth bunch in the hand is thicker, the unfolded section is thinner, and the light-pink inner side that is flipped into view is distinguished by a simple auxiliary color. After being lifted, the scarf still bends into a sagging arc and must not become a rigid band or a single fixed U-shaped object.

The scarf needs to progressively establish, transfer, and release contact among the tabletop, palms and fingers, the back of the neck, the tops of the shoulders, and the front of the neck. When wrapping around the back of the neck, no extra cloth strip appears out of nowhere, it does not pass through the solid neck column, and no knot is formed without a motion basis.

### Tabletop and Enclosing Folding Screen

The tabletop uses a cool-toned light matte material with a flat surface; its back edge is partially occluded by the robotic arms, the mannequin, and the scarf. Retain its support relation to the initial cloth bunches and the middle section, use basic lighting to make contact readable, and do not reproduce photographic soft shadows.

The folding screen retains light-wood auxiliary-colored vertical frames, wider flat strip edges, thin gaps between panels, and angled panels that enclose toward the left and right. The panel surfaces are expressed with repeating geometry made of interlaced strips and real small holes: horizontal strips are thinner, vertical strips slightly wider, the repetition rhythm is discernible, and perspective compression arises from the panels' angled placement. Bamboo/rattan micro-texture is not required, but the screen must not be changed into a solid-color wall, a solid flat board, or merely a single woven-pattern image.

No extra people, furniture, or decorations appear behind the setup. Basic lighting is soft and stable, with clear form and occlusion layering between the light-colored arms and tabletop, the dark-gray torso, the yellow thin plate, and the gray fingers; all surfaces remain simple matte.

## Continuous Timeline

### [00:00.000–00:02.200] Robotic hands descend to the two ends of the scarf on the tabletop

The two arms begin to bend outward, with both hands hovering above the tabletop on either side, fingers pointing down. The left and right arms descend by bending and rotating joint by joint at the shoulder, elbow, and wrist; the left hand first approaches the bunched cloth end on the left side of the frame, and the right hand approaches the corresponding cloth end on the other side. The palms and each finger adjust orientation along with the wrists, and the grasp is not yet completed.

At about two seconds the fingers have entered the vicinity of the cloth bunches; the tabletop continues to support the cloth, and the middle section is still hidden behind the mannequin. Keep the mannequin fixed, and during the descent do not pass through the mannequin's own brown arms. The camera maintains a fixed composition.

### [00:02.200–00:03.100] Close fingers to grasp both ends and release the tabletop support

Both hands draw in their segmented fingers, each pinching a small bunch of cloth at an end carrying the light-pink and dark wide horizontal bands. The palm receives the cloth end, the thumb and the other fingers wrap it in an opposing grip, and the closing of the finger joints is synchronized with the wrinkling compression of the cloth end.

First complete the contact at the tabletop, then lift outward and upward. Both ends leave the tabletop, and the middle section briefly still lies close to the tabletop along the table's back edge, then gradually slides up. The cloth must not hover beside an open hand, nor may the tabletop support be canceled early before the grasp is established.

### [00:03.100–00:06.400] Arms spread and raise high; the scarf forms a long hanging arc

Both hands continuously spread upward toward the two sides, then rise above neck level; the left hand is at upper left and the right hand at upper right, the arm segments successively straighten and bend, and the black cables are pulled into larger arcs.

The two ends of the cloth rise with the hands while the middle sags under gravity, first crossing behind the mannequin's waist and then rising to behind the shoulders. At about five to six seconds the two hands approach the upper edge of the frame, and the middle section is still lower than the grasp points, forming a distinct U shape. The cloth surface twists locally, with the light main surface and the light-pink end bands alternately visible; retain the thin edges, folded corners, and the thickness difference between the cloth bunches and the unfolded sections, and do not restore the print.

Both hands maintain their respective end grasps throughout. When a hand or cloth end reaches an extremely high position, it may briefly cross the upper edge of the frame, without changing the frame or the camera.

### [00:06.400–00:08.800] Endpoints move forward and lower, placing the middle section behind the base of the neck

The two arms adjust within the raised posture: the left hand descends slightly toward the front left, while the right hand, still higher, moves forward. The middle of the hanging arc gradually passes behind the shoulders and comes to rest behind the yellow neck column and on the tops of the shoulders.

The two wings of the scarf extend toward the two sides, while the yellow neck column and the yellow rectangular thin plate on the chest remain exposed in front. At about seven to eight seconds the middle section of the cloth becomes flatter and forms actual support behind the base of the neck; the contact region is established as the cloth shape adjusts, and the entire scarf must not be translated all at once as a single fixed U-loop.

The black cables always follow the robotic arms in changing curvature, staying connected and distinguishable front-to-back from the white cloth; they must not merge with the white cloth.

### [00:08.800–00:10.500] Both ends descend; the initial draping forms

The left hand brings the left end down to the outer front of the left shoulder, and the right hand also brings the right end down toward the front of the right shoulder. The middle section of the scarf lies against the back of the mannequin's neck, the two side sections hang down along the front of the shoulders, and the light cloth bends into two soft, loose wings. The light-pink and dark wide bands on the cloth bunch grasped at the right end are more evident.

At about ten seconds the two hands are above the left and right of the neck column; the left cloth section is lower, forming an arc-shaped pocket, and the right end gathers outside the right shoulder. The middle section is supported by the back of the neck and the tops of the shoulders, and the front of the neck is not yet covered by a tight, complete loop. Retain the gathered wrinkles where the palm and fingers pinch, and the natural curvature of the hanging sections.

### [00:10.500–00:11.500] Left hand carries its cloth end across the front of the neck to the upper right side

The robotic hand on the left side of the frame lifts the left cloth end it has been holding all along and crosses over the upper front of the neck column to the right side of the frame; the other hand keeps the right end at the outer front of the right shoulder. The left end and its connected cloth section cross diagonally in front of the yellow neck column, and the scarf forms a loose, large arc above the chest.

The left hand comes close to the right hand, but their respective identities and end assignments are not swapped. The motion flips out the light-pink end band, the dark band, and the light back side; retain the geometric changes of the cloth band twisting and the wide bands folding. The left hand crosses over through robotic arm joint motion, not by a new hand suddenly appearing or by a cut.

### [00:11.500–00:14.400] The left hand wraps over and behind the neck; the loose arc gradually tightens into a loop

The left hand, still holding the original left end, lifts from the upper right and wraps back around over and behind the neck column; the hand and part of the cloth section will be occluded by the central post or the other arm. During the occlusion, continuously maintain the same hand, the same cloth end, and continuous motion, without guessing invisible internal connections.

The large cloth arc in front of the chest gradually rises from a lower, loose state to the front of the base of the neck, wrapping against the yellow neck column into a soft, loose loop. The right hand keeps the original right end in front of the right shoulder with very small movement; neither end is released.

At about fourteen seconds there is a clear light-colored scarf loop around the lower front of the neck column; the loop surface retains its main wrinkles and thickness undulations, and the upper half of the yellow column and the dark top cap remain exposed. Do not restore the cloth print; this is not a knot, and do not let the cloth band pass through the neck body.

### [00:14.400–00:18.800] The left hand returns to the left side and pulls down; the loop hugs the neck and both ends are adjusted

The left hand returns from behind the neck to the left side of the frame, pulling the same end outward to the left and slightly downward, then lowers it to in front of the left shoulder; the right hand continuously holds the right end. The loop in front of the neck tightens slightly, moves up, and settles as it is pulled, and the scarf establishes stable support on the shoulders.

The left end band gradually spreads horizontally and then drops, while the cloth end on the other side remains gathered under the right palm. The auxiliary-colored wide bands at the ends stay attached through the wrinkles; the compressed areas of the cloth bunches, the thin edges, and the hanging sections deform continuously, and no extra cloth strips are produced.

The two arms begin to lower, and the two hands come to the left and right in front of the shoulders. Ensure that where the light scarf contacts the yellow covering there is correct conforming contact and occlusion, using basic lighting to make the geometric layering readable, without relying on realistic materials or source-footage shadows. The mannequin does not rotate.

### [00:18.800–00:19.875] Release; both ends of the scarf drop naturally, and the sequence ends

The two robotic hands open their segmented fingers one after the other, releasing their grasps on the ends; the order of which hand goes first, which is unconfirmed in the input, is not specified. The palms, thumbs, and other fingers release their wrapping, and the hands stop above and in front of the shoulders with fingertips pointing down.

The ends slip from the hands onto the front of the mannequin and, after a brief swing, settle: the end on the left side of the frame is shorter and hangs diagonally over the upper left chest, with the light-pink and dark wide horizontal bands near its tip; the end on the right side of the frame is longer and extends down along the outer side of the right chest to the bottom of the frame, the long section being mainly the light-colored main fabric surface, without restoring the fine dense print.

A soft loop is retained around the neck base, exposed above the yellow neck post; the left and right ends are not knotted and are not lifted by the hands again. Finally the camera holds the original composition, both hands open, the mannequin still, the fabric settled; the final state is reached at frame 477, following the established action timing and whole-frame quantization rules.
