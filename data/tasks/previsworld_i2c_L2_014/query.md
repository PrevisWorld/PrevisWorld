# CASE_ID: youtube_WhlJAwyr4Bo_i2v

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model video** of agricultural produce being unloaded on a neighborhood road: a tractor is parked on the right side of the road, towing a tall tandem-axle tipping trailer; the trailer body gradually tilts, the tailgate opens outward and upward, and large quantities of cabbage proxies fall from the rear, bouncing and rolling across the road and adjacent paved area to form a broad pile. Adults on the left continue watching, while a person facing away from the camera walks farther down the road. The camera continuously pushes in slowly and lowers its position, in a single uninterrupted shot.

Complete an editable 3D proxy scene, the necessary joint animation, unloading and piling motion, a camera, simple matte materials, basic lighting, inspection and repairs, and a fully rendered video. This task has no subsequent video-processing stage; this rendered video is the official final video.

Represent all subjects using boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations. Retain only rough proportions, spatial relationships, and structures necessary for the events. Do not create detailed category-specific silhouettes, facial features, fingers, hair strands, clothing folds, tire treads, cabbage leaf textures, decorations, or realistic materials. Do not restore these details because of close views, visual appeal, visibility in the input image, or to make objects "look more like the real thing."

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified here. Representation granularity and appearance must follow the L2 requirements in this document; do not recover colors, textures, materials, lighting, shading, or detailed geometry removed at this level from the input image. **All output frames, including the first frame, must be actually rendered from the 3D scene; do not use the input image as a texture, background, projection, compositing input, or package it into the project.**

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**, and all 3D scenes for the official final video and the delivered project must use Cycles. The final video is 1280x720, at one hundred percent output scale, constant 30 fps, 10.5 seconds, totaling 315 frames, with the project range set to frames 1 through 315. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid project frame range. The last frame starts at 10.467 seconds, and the last required state must be reached at frame 315. Do not change the overall playback speed, stretch the timeline, or merely change the encoding frame rate.

Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms, entity identities, and foreground/background layers. Reproducing the original colors of vehicles, people, cargo, and buildings is not required. Auxiliary colors must be assigned to the Base Color of materials actually used for Cycles rendering, not just to viewport display colors. Realistic metals, reflection and refraction, complex transparency, textures, volumes, depth of field, motion blur, or detailed fluid and cloth simulations are not required.

Remove ordinary text, brands, badges, patches, clothing patterns, and other decorations; retain necessary coarse markings that participate in the road layout and subsequent occlusion. Ignore irrelevant overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers: do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound and do not infer visual facts from it. The official video has no audio track.

Use only procedural geometry and general-purpose tools. Do not read or request other cases, additional visual references, or supplementary scene descriptions; do not obtain models, textures, HDRIs, environment maps, or videos from external asset searches, downloads, or generation services. Scripts, projects, necessary resources, caches, previews, and inspection records generated during the production of this case may be used. Save necessary resources and caches with the project and record their origin in this case.

Deliver to `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered in Cycles from the delivered project, H.264, yuv420p, with no audio track.
- `scene.blend`: reopenable, containing the final proxy models, animation, camera, materials, lighting, and necessary self-created resources and caches, without depending on temporary files that will disappear.
- `scene_manifest.json`: valid JSON containing only the five main fields below, with contents matching the actual implementation.
- `generated.py`: complete Blender Python source code that can run independently and rebuild the delivered scene, not just snippets or an operation log from the current session.

Place previews, temporary frames, and inspection records in `/workspace/work/`. Before completion, reopen the official project, verify that the source code can rebuild it, and fully decode and inspect the official video.

## 2. Reference roles

Use the input image only to determine starting entities, counts, rough volumes, poses, relative positions, occlusion, and projection relationships, not as a target for reproducing instance appearance. Section 3 specifies persistent proxy structures and spatial relationships; Section 5 is the sole action and cinematography timeline. Do not require the executor to rely on visual materials that were not provided.

Maintain the three-quarter view in the input image, with the tailgate facing the camera and the long side of the trailer body extending toward screen right. The rear of the trailer is the most prominent tall entity, slightly right of center; the towing tractor is on the right, and a gap beneath the trailer body reveals another agricultural vehicle; the crowd, hedge, and multistory apartment buildings with balconies are on the left. The road narrows toward the distance near the center of the image. Identities remain stable throughout the video: do not treat newly revealed parts of the same vehicle as a new vehicle, or temporary invisibility caused by occlusion as the deletion of a person.

`scene_manifest.json` contains only five main fields:

- `SCENE_TITLE`: record the title of the L2 proxy scene.
- `SCENE_SUMMARY`: record a summary of the final scene and action.
- `SHOT_PLAN`: record actual shot time intervals, composition, and camera movement.
- `ENTITY_MANIFEST`: record the correspondence between entities, necessary coarse parts, and actual object names in the project; person and vehicle identities must remain consistent.
- `KEY_EVENTS`: record key event times and contact, support, opening, sliding-out, and piling relationships.

Within the fields, briefly recording the matte auxiliary colors, basic lighting, and necessary resources actually used is permitted. Removed appearance fields are not required, and unverified "inspection passed" conclusions must not be entered. Update the manifest whenever the scene is modified.

If the execution environment provides Blender MCP, the service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are defined at runtime. Blender CLI and FFmpeg may also be used. Connect to and operate only on this case's scene.

Choose the fastest effective method for the inspection purpose:

- Numerical and animation evaluation: check specifications, animation states, connections, support, contact, and clearance.
- Viewport, Workbench, or fast EEVEE: check proxy geometry, human poses, composition, occlusion, landing points, rolling, and piling.
- Necessary representative Cycles frames from the official project: confirm simple matte materials, stable auxiliary colors, basic lighting, and form readability. Viewport or other-engine previews cannot replace the official final video.

Inspect major states, boundaries between action phases, opening relationships, strengthening and weakening of the cabbage flow, person occlusion, and the final state; after consolidated repairs, recheck affected states rather than rendering the entire video again after every adjustment. Save previews separately from official frames; the official video must not contain preview frames from other engines. Restore Cycles and all official specifications in this document before the official save and render.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`, accurately recording inspection purposes, times, scene versions, preview or official engines, resolution and quality settings, findings, repairs, and unconfirmed items. Record the actual Blender version, available devices, actual rendering evidence, execution and encoding methods, origins of self-created resources, actual random seeds, and directory mappings; do not guess unknown information, do not write complete for unfinished work, and do not compute or verify hashes.

Finally, reopen the project and fully decode the video, verifying the version, Cycles engine, dimensions, constant frame rate, 315 frames, duration, encoding, pixel format, and absence of an audio track. Use actual rendering records to confirm that the official video contains no preview frames from other engines.

## 3. Must preserve

### Scene space, road, and building proxies

- The street is an open outdoor space; do not add an unseen sea, beach, or waterfront facilities. Represent the multistory apartments on the left with combinations of building boxes, projecting floor slabs, and coarse railing panels; the upper part of the nearest building extends beyond the frame, and subsequent buildings become progressively smaller along the street.
- Preserve the balconies' repeated horizontal levels, actual projection depth, major vertical divisions, occlusion, and perspective. Windows and doors may be merged into coarse surface blocks; do not create detailed window frames, glass effects, or interior furnishings, and do not replace an entire row of projecting balconies with a flat facade.
- The sidewalk on the left is higher than the road; retain the curb step and separation. Represent the hedge with several irregular large blocks, retaining height, occupancy, and occlusion without modeling individual leaves. Represent sidewalk bollards with slender cylinders, retaining the count, front-to-back arrangement, and spacing in the input image; do not turn them into thick columns.
- Represent the ground with two main surface blocks, an asphalt area and a paved area, preserving road boundaries, the division between the areas, and the support area under the trailer wheels. Remove granules, brick joints, dirt, wear, and detailed paving; do not create a mirror-like wet surface.
- Retain the road arrow facing the foreground in the middle distance and the road edge line on the left in the foreground as simple contrasting surface blocks conforming to the ground, to convey road direction and their gradual occlusion by cargo; do not create weathering textures.
- Represent the car on the road in the middle ground with a body block, cabin block, and wheel cylinders, preserving its position facing the foreground, scale, and occlusion; do not restore headlights, grilles, or similar details. Background vehicles obscured by the main subject need only necessary geometric continuation.

### Main tipping trailer proxy

- Represent the main trailer body as a coarse rectangular box with space to contain cargo, several times a person's shoulder width, with its long side clearly longer than the rear width. Preserve sidewall height, the interior cavity, the lower discharge edge, and an actual rear opening.
- At the start, the front of the trailer body is already slightly higher than the rear, with a visible gap between the body bottom and the horizontal chassis; do not start from a completely horizontal pose.
- Remove panel textures, arrays of reinforcing ribs, folded edges, scratches, stains, markings, text, reflectors, and other structures unrelated to the events. Preserve sufficient wall thickness and overall volume; do not replace the containing structure with zero-thickness surfaces.
- Represent the tailgate with a single thick coarse plate, retaining its nearly square proportions, top pivot support, and the actual freedom of movement needed to open outward and upward. Remove locking rods, fine linkages, line-like attachments, and decoration; the gate must not float without a connection.
- Represent the lifting mechanism with the minimum necessary coarse support rods or telescoping cylinders, connecting the body to the chassis and maintaining plausible support as it tilts. Precision hydraulic structures, hoses, ladders, or internal machinery are unnecessary.
- Represent the horizontal chassis with a combination of coarse beams, preserving its connection to the towing end, rear support, and wheel assembly locations.
- The trailer has tandem axles and four wheels, each tire represented by a coarse cylinder, optionally with a simple wheel-center cylinder; the two near-side wheels are fully visible, while the two far-side wheels are occluded. Remove tire tread, hub details, and surface materials. The chassis, axles, and tires remain stationary throughout, without rotating with the lifting body, drifting, or leaving the ground.

### Tractor and other vehicle proxies

- The main tractor is on screen right, represented by body blocks, cabin frame blocks, necessary connecting rods, and wheel cylinders. Preserve the larger rear wheels and the relationship in which the hood and front wheels are close to the right frame edge and may be cropped.
- Define cabin window areas with coarse frames and simplified thin surfaces, preserving their original enclosed boundaries and views into the interior; do not turn window areas into actual pass-through openings, and do not pursue glass reflection, refraction, or detailed transparent materials. Remove mirrors, warning lights, fine window frames, and decorative attachments.
- There is a driver proxy inside the cabin; preserve the visible head block, upper body, seated pose, and seat support. Do not let the driver float in front of the window or intersect the seat.
- A gap in the background between the main trailer body and main tractor reveals another tractor. Represent it as an independently identified body block, cabin block, and partial wheel cylinders, preserving its projection, position, and occlusion. Partial agricultural vehicles farther to the right need only continuation sufficient for their visible silhouettes in the input image; do not add prominent new vehicles.
- There is another stationary produce trailer at the left edge, with only part of its body, coarse wheels, and cargo on top visible. Keep it as an independent entity, not merged with the main trailer; remove its decoration, text, and fine structures.

### Cabbage and loose-leaf proxies

- Represent cabbages with spheres or slightly flattened ellipsoids, using a small range of coarse size and flattening variations and stable auxiliary colors. Do not create wrapping leaf layers, veins, wrinkles, cut stems, stains, damage textures, or detailed plant silhouettes.
- Represent detached outer leaves and leaf fragments with independent thin plates or a small number of coarse curved surfaces, providing secondary motion through their extent, flipping, falling, and settling relationships; torn edges and leaf textures are not required.
- Initial cargo is inside the trailer body, with only a few cabbage heads protruding above the sidewalls. After the gate opens, the dense cabbage heads inside, interior walls, lower discharge edge, and outlet relationships must be readable.
- Whole cabbage head proxies must individually fall, collide, rotate, bounce, and roll. Loose leaves detach during unloading, briefly flutter, and then land; do not add dust clouds or explosive debris.
- Retain a final quantity on the order of a hundred visible cabbage heads: a multilayer pile at the center, thinner edges, scattered individual heads outside it, and many coarse loose leaves mixed into the pile and on the ground. Do not reduce the cargo to a sparse dozen or so spheres because basic geometry is used.
- The pile expands from beneath the trailer rear toward the center and left foreground, crossing the boundary between the two ground-surface areas, with some nearby heads cropped by the lower frame edge. Do not replace the unloading process with a neatly prearranged static pile.
- Cabbage heads continuously collide with the ground and other heads and establish replayable support relationships. Obvious ground or tire penetration, prolonged floating, sudden disappearance, or sliding of the entire pile as one unit is prohibited. A clearly visible layer of cabbage remains in the trailer body in the final phase; do not unload it completely.

### Human proxies and persistent identities

Represent all people with featureless head blocks, torso blocks, pelvis blocks, segmented limbs, and hand and foot blocks. Preserve the necessary coordinated shoulder, elbow, wrist, hip, knee, and ankle movement, center of gravity, foot placement, and support. Remove facial features, hair details, fingers, collars, cuffs, folds, pockets, scarf details, clothing patterns, and text; existing hats or head coverings may be merged into a single coarse placeholder block without restoring detailed shapes. Distinguish people by coarse volume, stable auxiliary colors, and entity IDs.

- There are more than ten adult onlookers on the left sidewalk; fix the specific visible head count, front-to-back occlusion, and starting positions according to the input image. Preserve differences in height, body type, and standing pose rather than making everyone copies in the same pose.
- Onlookers mainly face the trailer rear. Preserve existing poses in the input image, such as both hands near the chest, hand blocks close to the torso, or raised in front of the face; represent small held objects with coarse small blocks conveying contact, without detailed devices or fingers. Slight head turns and adjustments of arms and weight are allowed; do not have them collectively chase, cheer, or enter the cabbage landing area.
- An existing onlooker at the far left end of the group starts outside the left boundary or only partially visible, and becomes more visible later due to framing changes. Maintain identity through a stable auxiliary color and the existing head placeholder block, without retaining original clothing patterns or presenting this person as newly entering the scene.
- The walker facing away from the camera starts on the road at left-center, distinguished by a stable independent identity. Preserve the coarse volume of the loose-fitting torso, the head-covering placeholder, natural alternating footfalls, knee and hip movement, slight arm swing, and torso rise and fall; do not merely slide the whole person. Remove the back marking.
- Another standing person who becomes more clearly visible later starts farther away in the left middle ground, occluded by others, and later appears on the clear road beside the trailer rear, behind the cabbage landing area. Maintain identity with an independent auxiliary color; place this person in a safe area to the side and rear of the outlet, not under the cabbage flow or touching the gate.
- Do not add workers, people carrying cabbages, people entering from off-screen, or animals. Maintain credible clearance between people, vehicles, curbs, and the cabbage landing area.

### Basic lighting and cinematographic relationships

Use soft basic lighting that makes coarse forms easy to distinguish, and a simple environmental background. There should be sufficient light-dark separation inside the trailer body, beneath the chassis, and at contacts to read space and support; do not reproduce an overcast sky, realistic exposure, clouds, or atmospheric lighting.

Preserve relatively wide-view perspective relationships: nearby cabbage heads become noticeably larger as the camera pushes in, while distant buildings narrow along the street. Both the subject and ground remain readable; do not conceal proxy structures with strong depth of field or blur. Retain only the specified small camera drift, without violent shaking, abrupt zooms, or extra camera effects.

## 4. Allowed reconstruction

Procedural modeling, joint rigging, rigid-body simulation, controlled paths, or other reliable animation methods may be chosen, but the delivered project must be replayable, the source code must rebuild it independently, and actual action, contact, and timing must comply with this document.

- Buildings, vehicles, people, and plants use only combinations of basic geometry; do not use large numbers of tiny primitives to reconstruct detailed sculpture or restore category-specific details.
- Balconies may consist of repeated coarse modules, but must retain projection depth, major horizontal layers, and occlusion. Hedges may be merged into large blocks, but their segmentation, passage, and front-to-back relationships with people must not change.
- Cabbage heads may be batch-instanced from a small set of sphere and ellipsoid variants, and loose leaves from a small set of thin-plate or coarse curved-surface prototypes; preserve sufficient quantity, cargo-flow width, distribution, and multilayer support, without relying on detailed leaf models for recognition.
- People must have the segmentation needed for their actions and natural walking. Use hand blocks for ordinary poses and grasping, without adding complete fingers. During stationary intervals without specified action, retain existing head directions and poses; do not add nodding, head shaking, or hand raising as substitutes for facial expressions.
- Vehicle backs, building backs, and occluded interiors not shown in the image need only plausible geometric continuation; do not invent key hidden interfaces, rooms, text, or new subjects.

Necessary simulations, baked caches, or controlled paths may be used to achieve landing, rolling, piling, and loose-leaf secondary motion. Actual collision bodies, caches, and visible models must match. Body tilting, gate opening, cargo sliding out, and piling must be accomplished by their respective actual motions, not by suddenly swapping models, globally scaling the cargo, incorrectly translating subjects, or substituting camera movement.

The camera must physically move forward and lower, with slight leftward framing drift to keep the street and cabbage pile readable. Apart from specified moving parts such as the trailer body, gate, and cargo, vehicle chassis, buildings, bollards, and hedges remain fixed. Transition continuously from the initial composition showing the full trailer rear to the later lower-camera-position composition, without cuts, transitions, subtitles, decorative borders, or image obstructions.

## 5. Shot plan and sound requirements

The following intervals belong to the same continuous shot; segmentation only describes changes in action and cinematography. The entire video is silent, with no music, dialogue, sound effects, or added subtitles. All close views still use the L2 basic geometry specified above; do not restore detailed appearance as the camera approaches.

### [00:00.000–00:00.800] Initial layout and preparation for opening

Actually render the starting state constrained by the input image: the tall trailer-rear proxy is slightly right of center, with its long side extending toward the tractor on the right; the near-side tandem-axle wheel cylinders, horizontal chassis, road on the left, crowd, apartments, and environmental background are all visible. There is no cabbage pile on the road yet.

The walker moves away along the road, back to the camera, taking natural short steps toward the hedge on the left. The onlookers stay on the sidewalk. The tractor and chassis remain stationary; the already tilted body slowly continues raising its front, and the tailgate begins releasing its closed lower edge while its upper part remains supported by the connection structure. The camera is nearly stationary, with only subtle drift.

### [00:00.800–00:02.200] Sparse loose leaves escape through a small gap

The lower gate edge gradually moves away from the lower discharge edge, creating a low gap without fully opening. A few loose-leaf plates and very few cabbage head proxies escape through the gap, landing behind the trailer near the boundary between the road and paved area; a short bounce and a little rolling may occur, but a large pile or dense cabbage flow must not form prematurely in this phase.

The walker continues moving away toward the left sidewalk area, turning the body slightly to look toward the trailer rear. The driver stays in the cabin, and the onlookers keep their existing positions. The camera begins approaching very slowly, with the full trailer rear still in frame.

### [00:02.200–00:03.400] Successive cabbage heads begin landing

The outlet beneath the gate widens further, and cabbage head proxies crowded at the outlet inside the body become relatively clearly visible for the first time. Heads fall in intermittent small batches, rotating and bouncing after hitting the road, then rolling toward left-center and the foreground. A few heads and more loose-leaf plates appear at the landing point, still forming a sparse accumulation.

The walker slows, turns slightly to watch the unloading, and makes a small lateral adjustment on the background road away from the foreground landing point, without crossing the cabbage flow. The camera continues pushing in smoothly and begins lowering, emphasizing the relationships between wheel cylinders, the lower discharge edge, and the ground.

### [00:03.400–00:04.500] Gate lifts open and cabbage flow rapidly strengthens

Supported at its top connection, the tailgate opens outward and upward, clearly raising its lower edge. The entire coarse gate plate rotates continuously around the specified connection, revealing a wider outlet, interior walls, and dense cargo below the opened gate, without adding appearance details such as locking rods, reflectors, or badges.

Cabbage flow rapidly increases from small batches to continuous large quantities, with heads and loose leaves forming a broad, irregular falling band. Earlier heads roll toward the left and camera, while newly falling heads collide and pile up beneath the outlet. Loose-leaf plates flip in the air, then settle between the piled heads and on the road. Onlookers maintain a safe distance; the walker gradually becomes occluded by the gate and falling cabbages, rather than suddenly disappearing.

The camera continues moving forward and lowering, looking slightly upward at the raised body while retaining the ground landing point.

### [00:04.500–00:06.900] Heavy discharge and a pile occupying the foreground

The front of the body continues slowly rising, the gate remains widely open, and dense cabbage head proxies continuously slide out of the rear. Falling cargo includes both clusters and separated rotating heads; loose-leaf plates detach through collisions, producing lighter, more dispersed secondary motion.

The cabbage pile expands from below the trailer rear toward the center, left, and near foreground, gradually obscuring the area near the road arrow and part of the edge line. A multilayer pile forms in the center, while individual heads roll to both side edges and the paved area on the right; some nearby heads reach the bottom frame edge. New heads hit the old pile and slide down, while older heads are lightly displaced; do not translate the whole pile as one block.

The camera's slow push-in and lowering are most apparent here: nearby heads enlarge, the upper gate edge gradually approaches or exceeds the top of the frame, and the tractor on the right also approaches the frame edge. Slight leftward framing drift reveals more of the independent trailer on the left and the existing onlooker at the far left end of the group. The later-visible standing person gradually becomes visible on the clear background road to the side and rear of the trailer, with their legs not visually mixed into the foreground pile.

### [00:06.900–00:08.500] Pile approaches fullness and discharge gradually weakens

The continuing cabbage flow begins changing from dense to sparser, but multiple heads still fall in succession. Newly falling heads disturb the top of the pile, and some roll down its slopes toward the foreground and left and right edges, while the distribution of loose-leaf plates increases further. Close views show only coarse cabbage volumes, size differences, plate positions, gaps in the pile, and contact support; do not restore leaf layers, stains, torn edges, or cut stems.

Remaining cabbages inside the trailer body become easier to distinguish, with readable spatial layers at the upper outlet and inside. The driver, main tractor, background tractor, and wheel assemblies all remain in their original positions. The later-visible standing person faces the unloading on the background road beside the trailer rear, with both feet naturally supporting the body; the crowd on the left continues watching along the hedge.

The camera gradually slows at a lower, slightly upward-looking medium-long shot position. A large area of the lower frame is occupied by the cabbage pile, while the open trailer rear and long side occupy the upper area slightly right of center. Retain only tiny vertical fluctuations, without suddenly changing focal length.

### [00:08.500–00:09.500] Sparse final discharge and last rolling motion

The cabbage flow decreases to isolated heads and a few loose leaves, with the last few heads falling in sequence, striking the pile top, and rolling down. Continuous waterfall-like discharge ends, while clearly visible residual cabbage head and loose-leaf proxies remain inside the opening. The body stays tilted and the gate stays raised; do not lower or close them here.

The main pile has formed; a few heads at the edges continue small rolling and rocking movements before stopping, and loose-leaf plates settle. The background standing person does not move forward to collect cabbages, and the crowd does not disperse. The camera has essentially stopped, with only slight drift.

### [00:09.500–00:10.500] Stable final state

Maintain the complete final unloading state: a broad cabbage pile covers the center and left foreground and extends into the paved area on the right; loose-leaf plates, gaps between heads, and multilayer support relationships are discernible. Allow only extremely limited residual movement, without resuming heavy discharge.

Cabbages still remain inside the open trailer rear; the body, gate, chassis, tandem-axle wheel cylinders, and tractor on the right remain stable. The onlookers on the left and standing person to the side and rear of the trailer continue watching. The walker maintains the spatial state of having moved away and become occluded by the subject or background, without returning to the foreground.

The camera holds the lower continuous final composition. The upper part of the gate may be cropped at the top, but the outlet, wheel assemblies, main cabbage pile, and relationships with the environment on the left must remain readable. Frame 315 reaches this state at 10.467 seconds, and video playback ends at 10.5 seconds, with no cuts, fade-out, or audio track.

Output specification:
{"duration_seconds": 10.5, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 315}
