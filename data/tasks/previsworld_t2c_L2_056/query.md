# case_0026｜L2｜Industrial palletizing, conveying, and single-sheet separator suction pickup

Independently complete, for this case, the editable scene, models, animation, cameras, necessary inspection and fixes, and complete video of the L2 basic geometric proxy clay model. Build it from boxes, ellipsoids, cylinders, thin plates, and the minimum necessary movable structures; people use featureless head bodies, torso and pelvis blocks, segmented limbs, and hand and foot blocks. Ordinary grasping uses hand blocks; use minimal finger segments only when the event requires it. Do not add back facial features, clothing folds, hair strands, fine decorations, or category-specific detailed sculpting because of close-ups, aesthetics, or resembling the real object more. This query is the only content input; the actual directory mapping is provided by the execution context. Use only procedural geometry, simple materials, and general tools; do not read the source video, source frames, screenshots, observation notes, other cases, batch lists, or supplementary visual material; do not call external asset search, download, or generation services; and do not use source frames as textures, backgrounds, or projections. You may continue from scripts, projects, resources, and inspection records you generated yourself while producing this case; if you unexpectedly encounter material-location information, only record it as an anomaly and do not look for the material. Remove ordinary brands, readable text, and non-functional patterns; retain the functional zones and carriers specified in this text. Ignore watermarks, account names, added subtitles, bullet comments, and stickers, and do not turn them into blank occlusions; ignore sound, do not infer events from the audio track, and the final video has no audio track.

Use Blender 4.5.3 LTS; all final-footage three-dimensional scenes and the complete final video of the production project use Cycles, and the final engine is CYCLES. The native resolution is 1280×720, landscape sixteen by nine, with an output scale of 100%. The project and video are fixed at 24 fps, with fps_base set to 1.0; the frame range is 1–673, totaling 673 frames. The exact visual duration of the source video track is 28.028 seconds; after rounding to the nearest whole frame under the twenty-four-frame system, the final footage duration is 28.041666666666668 seconds, the start time of the last frame is 28.000 seconds, and it is 0.013666666666668 seconds longer than the source video track, approximately 13.667 milliseconds; only this whole-frame quantization difference is permitted. The first frame corresponds to zero seconds, and each subsequent frame advances by one twenty-fourth of a second; events in the main text are positioned at the nearest whole frame according to their original seconds and constrained within this example's frame range, the final state is reached at frame 673, and cuts fall on whole-frame boundaries. Do not copy the source frame count, do not apply an overall speed change, and do not rely on relabeling the encoded frame rate or duplicating frames to make up the duration.

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


Rendering and the final export of the clay-rendering video must use the Cycles engine. All final-cut three-dimensional scenes and delivered project files use Cycles, with the engine identifier CYCLES. Use simple matte materials, stable auxiliary colors, and basic lighting so that forms, identities, and contact relations are readable; auxiliary colors must be written into the Base Color of the materials actually used by Cycles, not merely changed as viewport colors. There is no need for realistic metal, skin, paper or wood grain, glass refraction, microsurfaces, depth of field, motion blur, bloom, or reproduction of source-footage shadows. On/off lighting events explicitly stated in the source are retained as local color-block states. Necessary internal visibility and synchronized in-mirror views are implemented as specified in the main text, and enclosed boundaries must not become passable holes. Online textures, HDRIs, material packs, web screenshots, and repurposed caches are prohibited; any necessary self-made assets and caches must be saved via relative paths, packed, or as rebuildable sources, and their sources must be recorded truthfully.

This environment is known to display at most 50 images per session; count truthfully from the first display, and prioritize viewing frames that carry new information. view_image and image forwarding both retain original detail; each cell of a contact sheet keeps its original pixels, and if too large or likely to be downscaled, split into pages or crop, preserving contact boundaries and adjacent references. Thumbnails are for navigation only, not for judging key details, contact, interpenetration or missing entities. When capacity is insufficient to complete the checks, first save in this case's production record the version, frames viewed and their times, confirmed facts, issue status, anomalies and remaining check scope; then the scheduler launches a new agent that does not inherit old images or conversation. The successor receives only the same frozen query and directory mapping, and continues based on this case's production artifacts and records, without reading the original clip or design observations. Clearing context requires confirming that the tool supports it and that capacity is actually released; batching, switching turns or switching agents does not reset the true inspection history. Unviewed means unchecked; incomplete necessary coverage must not be marked complete; the image limit is not a limit on the number of inspection rounds.

The working directory is the logical path /workspace/, with the actual mapping provided by the launch environment; host file tools and CLI use this example's mapped independent path, and the directory is accessed directly only when an exclusive mount already exists. Each example's workspace, output directory, and Blender session are independent; do not switch global symlinks, and do not connect to or inspect other examples. If the runtime provides Blender MCP (service name blender), you may use get_scene_info to query, execute_blender_code to create or modify scenes/animation/materials/cameras, and get_viewport_screenshot to help view the viewport; full names, prefixes, and parameters follow the runtime definitions. You may also use Blender CLI and FFmpeg for modeling, rendering, encoding, and checking, with the actual configuration confirmed on site. Schedule resources after probing the real CPU/GPU, memory, thread quota, and device backends; do not presume CUDA, GPU model, or count. A saved GPU mode is not evidence of use; device enumeration and actual render logs are required; final sampling and denoising follow this document's uniform requirements; bounces are decided as needed and cannot substitute for fixing geometry and motion.

Deliver only the final four-piece set: /workspace/exports/generated.py is complete, self-contained Blender Python source code that can run independently to rebuild the scene; /workspace/exports/scene.blend is a project that can be reopened, edited, and replayed, retaining the final animation, materials, lighting, cameras, self-made resources, and necessary caches; /workspace/exports/clay.mp4 is the complete H.264 / yuv420p video without audio track, actually rendered via Cycles from the delivered project and encoded; /workspace/exports/scene_manifest.json is valid JSON. Do not deliver only code, still frames, or explanations. Animation and simulation must be baked or explicitly reconstructible from the source code, not relying on process-temporary callbacks, unsaved manual steps, or temporary files that will disappear.

scene_manifest.json retains the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, KEY_EVENTS, recording in order this example's title, a summary of the actual clay scene and actions, actual shot timing and cameras, the correspondence between entities and real object names in the project, and key event times with contact/support. Contents within fields are organized by actual results and updated synchronously after project changes; do not count action segments as new cuts, do not fill in unverified pass conclusions, and do not submit separate appearance attachments.

Place temporary frames, previews, logs, and inspection records in /workspace/work/. Choose the fastest effective check for each issue: numerical /API and multi-time animation evaluation check specifications, timing, bindings, cameras, and contacts; representative frames from the viewport, Workbench, EEVEE, or Cycles check silhouettes, composition, occlusion, support, and motion; EEVEE may first check color-block coverage and lighting trends. Finally, use the Cycles sample frames or partial renders needed for the delivered project to confirm the matte materials, accent colors, basic lighting, and geometric readability of the L2 basic geometric proxy clay model, then render all frames officially with Cycles. Quick previews do not prove final Cycles appearance, and the viewport cannot substitute for the final film; not all previews are required to use Cycles, nor may preview frames from other engines be mixed into the final video. Inspection resolution should be sufficient to discern the boundaries and contacts necessary at this level.

Check based only on this query and this example's self-generated results, covering persistent structures, newly revealed faces, key contacts, both sides of cut points, camera movement turns, and the final state. Fix issues in batches, then recheck the affected parts; do not re-render the whole film for every change, do not set a fixed cap on check rounds, and do not repeat checks that yield no new information. Each round truthfully records the purpose, the moments actually viewed, scene/image version, engine, resolution, key quality settings, numerical results, visual findings, fixes, and supportable conclusions; keep numerical and visual separate, and images not actually viewed do not count as done. Regenerating and viewing after changing the scene, engine, lighting, or quality must be recorded as a new version; do not overwrite evidence, and do not delete history by switching agents, resetting counts, or rebuilding directories. When hitting image/context limits, keep what has been checked, unchecked, and pending; contact sheets used for discernment keep original pixels and are split into pages or cropped as needed.

Focus inspection on the linkage of the coarse mechanical joints, four clamp bars, and dual suction cups; the eight-box support chain, the mixed arrangement of twenty-six boxes, and the separation of the single thin sheet; the segmented gait of the background human figures should be valid. Before formal saving and full-film rendering, restore and verify for all final scenes Cycles, the original width and height, 100% output scale, 24 fps, fps_base 1.0, the specified frame range, time mapping, and final materials and lighting. Isolate preview/final frames by version and purpose; do not mix in other engines, resolutions, or old versions. Verify that Blender 4.5.3 LTS Action slots are correctly bound, and read the actual evaluated values at multiple times; for multiple scenes, check in the dependency graph of each scene/view layer; do not judge animation valid merely because curves exist. When the camera is close to objects, verify clipping, real gaps, and intentional occlusion, without mistakenly passing through solid structures.

Save render.log, review_rounds.json, production_done.json, production_environment.json in /workspace/work/, as well as the scene_technical.json corresponding to the final saved version. The log retains the actual render and encoding commands and evidence; the environment record notes the real software version, the available and actually used devices, threads/backend, modeling or reconstruction commands, directory mappings, the actual random seeds, and the confirmable sources of self-made assets, without guessing unknown items. The completion record truthfully states the status, version, final CYCLES, dimensions, 100% scale, fps/fps_base, frame count, exact duration, the real number of checks, the sole query input, the boundaries of unread source media, and limitations; if not finished, do not write complete.

Before finishing, reopen the formal /workspace/exports/scene.blend and verify the real Blender 4.5.3 LTS, all final-cut scenes/cameras/animations/engine/specifications, and assets; confirm that generated.py can independently rebuild. Read-only technical verification does not render, does not view images, and does not enable auto-run scripts embedded in the project; the release version is evidenced by the executor, build, or checking process, and the project file format sub-version must not be taken as the release patch number. Fully decode clay.mp4 and check H.264, yuv420p, no audio track, 1280×720, constant 24 fps, the specified total frame count, relative PTS, and the exact duration of this case, with no missing frames, mixed frames, or unrelated overlays; confirm through the real render log that the formal video contains no preview frames from other engines, and check that the Manifest objects and events match the actual project/video. Passing technical packaging, numerical, and media checks does not mean visual or asset-source checks pass; the final report states only the actual paths, technical results, check history, and unconfirmed limitations.

## Scene, entities, and persistent relationships

The factory building is composed of the floor, wall blocks, main beams and columns, large roof surfaces, and coarse light-strip bodies; the fencing uses posts, bars, and readable mesh surfaces to preserve boundaries, and low baffles and actual openings are not blocked off. Distant conveyors, tables, blue cabinets, material racks, and boxes are merged into layered large blocks, preserving occlusion across camera-position changes. The narrow belt is a belt surface with edge bars; the transfer table keeps the support surface for direction change and a few coarse wheels/stops; the transverse wide line and the narrow infeed line keep rows of coarse rollers, spacing, side guards on both sides, legs, and necessary stopping positions, and are not drawn as floating flat plates. Cables and motors keep only the large blocks and coarse lines that affect the silhouette.

The only robotic arm is a combination of a fixed elevated mount, rotating base, coarse joint cylinders, double-bar main arm with the necessary middle gap, forearm, long black bar, and wrist block; each segment is linked at its corresponding joint, and whole-machine translation must not substitute for this. The gripper is a flat rectangular frame, black base plate, blue mounting blocks, necessary cylinder posts, and four swingable coarse clamp bars; small contact blocks at the clamp-bar ends and minimal push rods handle opening/closing and box clamping. The two coarse green suction cups are responsible for picking up only one separator sheet, and when picking paper the four bars flip upward and outward. Remove hole rows, cooling fins, hinge details, nameplates, and decorations; hoses use coarse arc tubes preserving bends, U-shaped occupancy, and occlusion.

All boxes are independent low rectangular boxes with light-colored upper / brown lower accent colors; remove top slots, paper creases, and residual paper spots. Incoming material comes in pairs of two boxes; the picked boxes are eight, in two rows of four, not fused into one big box. In the overhead view, preserve the top layer of twenty-six boxes: the right-side sixteen boxes in four columns and four rows, the left-side structure of four horizontal boxes each above and below plus two vertical boxes in the middle, the narrow empty slot, and visibility of the lower layer. Close-ups already have multiple layers, with one locally higher layer; in the final shot the tall stack's top exceeds the frame, with at least six layers of two-color bands. All bottom faces are supported by the roller conveyor, gripper, or lower boxes and must not float.

Pallets consist of coarse slats and support blocks, keeping see-through gaps. The material table is a light-gray guide plate/black baffle with a containment area; the paper stack is stacked thin sheets, and the single separator sheet is a coarse thin sheet that can bend slightly at the macro level, preserving single-sheet separation without simulating paper fibers. The fixed sensor is a black box, two round blocks of different sizes above and below, a support plate, and a downward-bending coarse cable; the orange-red and small green dots use stable color blocks and emit no light beam. The gripper's cylinders, clamp bars, suction cups, stops, and the paper-table openings all have event functions; other fine structures are removed.

In close-ups, keep outside the fencing one adult in a dark-blue top and two light-clothed adults behind; the person briefly holding a box receives it with hand blocks; human figures are featureless head bodies, torso/pelvis blocks, segmented limbs, and hand and foot blocks, preserving walking, turning, and weight bearing, without adding faces, clothing folds, hair tufts, or isolated fine fingers. The final shot additionally has two dark-clothed people plus a blue cart and an orange container; identities across shots are unknown, and no additional total headcount is to be inferred. Preserve all nine shots of the film and the original high and low viewpoints, wide-angle perspective, real occlusion, and tracking moves; under basic lighting, do not reproduce blur, reflections, or focus shifts.

## Sole continuous timeline

### [00:00.000–00:02.403] Oblique overhead view of conveying and station entry

Camera: oblique, near-vertical overhead view; the narrow belt runs from the lower edge up toward the transfer table, and the wide roller conveyor cuts diagonally across the upper half; the camera slides slowly along the discharge direction, keeping the equipment running diagonally through the composition.

Two low boxes advance side by side, close together, along the belt surface; at upper right there is also incoming stock on the roller conveyor. At about two seconds, the front of this box pair moves onto the transfer table, and then the whole pair is handed over flat to the new support; the boxes neither scatter nor get thrown.

### [00:02.403–00:03.971] Lateral transfer of the box pair

Camera: continue the same overhead view; the camera tracks slightly toward the upper right, gradually revealing the accumulated box queue on the right and the long run of roller conveyor.

The two boxes shift laterally to the right while keeping their original orientation, crossing flat over the seam between the table surface and the roller conveyor and merging into the two-column queue; new boxes are still entering below.

### [00:03.971–00:04.750] Hard cut to a wide shot of the palletizing station

Camera: hard cut to a farther, high-position oblique overhead wide shot; the robotic arm sits on the black elevated frame, the near-side narrow line extends to the box stack on the right, and the empty pallet, paper platform and fencing at front-left/rear are all visible together.

The gripper frame plate pauses briefly above the top of the box stack and then begins to leave; the low boxes already placed remain supported by the boxes in the layer below.

### [00:04.750–00:05.750] Empty gripper returns to the infeed end

Camera: the camera slides slowly toward the front side of the station, producing continuous parallax across the empty pallet's board gaps, the elevated frame and the floor.

The joint cylinders drive the main arm/forearm; the horizontal frame plate lifts and swings back to the pick end, and the wrist block adjusts its orientation; the four clamp bars and the bottom plate move along with it, the thick hose's bend follows the motion, and the base stays fixed.

### [00:05.750–00:08.900] Waiting for the box group to line up

Camera: the same wide shot gently adjusts its framing downward, revealing more of the front of the fence and the incoming stock; the paper platform and background do not disappear.

The gripper hovers above the end; paired boxes gradually assemble into two rows of four boxes, with gaps still remaining behind them. The coarse guide-rail stop limits the queue, the roller conveyor provides continuous support, and the right-hand stack remains still.

### [00:08.900–00:09.843] Gripper descends and encloses the box group

Camera: keep the same wide shot and the occlusion relationship at the end; at the end of the shot, retain the gripper in its low gripping state.

The frame plate descends to rest against the box tops, and the four coarse clamp bars reach the outer sides of the eight boxes; in position at about nine and a half seconds. The boxes remain supported by the roller conveyor; contact must occur first before lifting is allowed.

### [00:09.843–00:10.750] Hard cut to an overhead view of the gripping position

Camera: hard cut to nearly directly overhead; the roller conveyor runs across the frame, incoming stock is on the left and the stack on the right, the arm enters from the top edge, and the gripper is centered; the camera moves slowly to the right along the roller conveyor.

The gripper stays over the eight boxes; the coarse frame and thick hose above keep occupying their space, and the two columns of incoming stock continue moving right.

### [00:10.750–00:11.950] Lift and turn toward the stack

Camera: the same directly overhead view is held; the gripper will occlude the carried boxes, so only the actually visible parts are shown, with no see-through display.

The eight boxes leave the roller conveyor and sweep an arc from left to right with the frame plate; the wrist block rotates about a quarter turn, turning the lateral group into a longitudinal arrangement of two columns and four rows aligned with the right area of the stack, with the gaps between the individual boxes maintained.

### [00:11.950–00:14.100] Descent, support and release

Camera: continue the overhead view; the contact area may be occluded by the frame plate, so keep the visible edges and the stable dwell; the camera does not reposition to show the contact.

The frame plate lowers the eight boxes onto the lower layer's support surface, long edges aligned with the adjacent row, settling at a little past twelve to thirteen seconds. Incoming stock continues moving right; at the end of the segment the clamp bars release, and the eight boxes stay on the stack.

### [00:14.100–00:15.782] Empty-handed swing back, revealing the top-layer arrangement

Camera: the camera continues moving smoothly to the right, letting the stack gradually come to center; after the empty gripper moves away, the complete top layer and the narrow slot on the left are revealed.

The empty frame plate lifts away, the wrist reverses and swings back left to align with the incoming stock; the mixed-orientation arrangement of twenty-six individual boxes and the narrow slot are revealed, and the eight newly added boxes must not move back.

### [00:15.782–00:17.100] Hard cut to a low-angle wide-angle pick

Camera: hard cut to a wide-angle frontal view at roller-conveyor height: the empty wooden pallet and the large roller surface are in front, the multi-layer box-loaded pallet is on the left, the pick group in the middle, and the following boxes on the right. The roof, mesh fencing and rear stations are visible together.

The frame plate descends onto the middle eight boxes, with the four clamp bars and two suction cups in front; after about sixteen point three seconds it makes contact, clamps and pauses briefly; the gaps between the four front-row boxes are maintained, and a dark blue humanoid figure outside the mesh walks in segmented motion.

### [00:17.100–00:18.350] Box group lifted as a whole

Camera: within the same shot, the viewpoint follows slightly upward; the box bottoms, the sides of the four front-row boxes and the gripper's black bottom layer are visible, and the previously occluded roller conveyor is gradually revealed.

The eight boxes rise steadily, the frame bottom and the four side contact blocks stay in contact, and the separation between the box bottoms and the roller conveyor widens; the next pair on the right continues to arrive, and the background humanoid figure remains outside the mesh.

### [00:18.350–00:19.453] Wide-angle follow of the suspended box transfer

Camera: within the same shot, a fast lateral follow pan combined with an upward tilt-follow, moving from the front of the gripper to its lower side; strong parallax among the pallets, columns, and roof. No cut is added around eighteen point seven seconds; at the end the boxes are still suspended.

The mechanical joints move the eight horizontal boxes toward the palletizing pallet; the box bottoms are visible and the clamp bars stay closed. Outside the fence, a light-clothed person briefly supports one box with a hand block while a dark-blue person walks past; at the end of the segment the boxes are still lifted, and no lowering is added.

### [00:19.453–00:20.250] Hard cut to a side close-up of the gripper

Camera: hard cut to a tighter close-up from the other side; the wrist housing and mounting bracket are cropped at the top, the front clamp bars/cylinders protrude, another group of boxes on the right exits the frame, and the fence and one dark-clothed person remain in the background layer.

Cut to a low position where the frame plate clamps the eight boxes on the table; the four clamp bars/push rods and suction cups are visible, and the box bottoms are close to the roller conveyor; another group on the right stays in place.

### [00:20.250–00:21.388] Leaving the roller conveyor in close-up

Camera: the camera follows slightly upward, still the same side close-up; the shot ends with the box group suspended, not lowered.

The gripper carries the eight boxes upward; the bottom gap grows from small to large, the clamp blocks on all four sides stay in continuous contact, and the boxes do not tip; the right group does not leave the roller conveyor.

### [00:21.388–00:22.723] Hard cut to a close-up of the paper-stack sensor

Camera: hard cut to a close-up of the material-station sensor, with the black housing and two blue round parts in front and the paper edges arranged diagonally behind; the camera drifts slowly and slightly, and the sensor stays fixed throughout.

The black box, the two round blocks of different sizes, the two layers of baffles, and the thick cable are fixed; the orange-red/small green status stays constant, and the stacked thin sheets behind remain still.

### [00:22.723–00:24.057] Hard cut to a low-angle view of the empty gripper

Camera: hard cut to a low angle looking up at the roof; the empty gripper sweeps in from upper right toward front left and grows larger, with the camera lightly following; long lights, crossbeams, and trusses are behind, and box stacks occasionally appear at lower right.

The empty frame plate approaches from upper right toward front left; the black base plate and clamp bars/suction cups keep their positions; it carries no box at the end, and no placement is added.

### [00:24.057–00:24.650] Hard cut to suction cups contacting the divider sheet

Camera: hard cut to an extreme close-up at the edge of the material station, with the paper surface and thin edges below, shafts/cylinders/hoses above, and stop plates at the edge; background columns, stacks, and people remain in the far layer; brief hold.

The top thin sheet lies flat, two thick suction cups press against it, the four clamp bars are flipped upward and outward with their end blocks off the paper, and the frame and necessary rods are above; a short pause establishes suction hold.

### [00:24.650–00:25.859] A single paper sheet is lifted and sweeps past the camera

Camera: keep the extreme close-up; the sheet goes from showing its thin edge to gradually presenting a larger underside, moves up and forward to cover the upper part of the frame, then reveals the paper stack and stop plates below; laying the sheet is not shown.

Only one coarse thin sheet rises with the suction cups, gradually leaving the paper stack, its edges bending slightly; by about twenty-five point three seconds it is already suspended and moving up and forward. The remaining layers and baffles do not move, and the clamp bars stay flipped up.

### [00:25.859–00:28.028] Hard cut to the tall box stack and pallet final state

Camera: hard cut to a side close-up of the tall stack, its top extending beyond the frame; slow tracking alongside the line, the stack roughly centered, corners/railings sliding relative to it. A wide gray baffle slides past the lower half, covering the pallet; at the end more supports and motors are revealed on the right; no unknown independent speed is specified.

A stack of at least six layers of two-tone boxes extends out of frame at the top, with individual box seams staggered, supported by a coarse-plank pallet and the roller conveyor; two dark-clothed proxies and a blue cart/orange boxes are behind. No unfounded speed decomposition between camera and stack; the final state is stable, with no fade-out.

# Query Global Quality and Consistency Requirements

Take the level of detail, representation method, permitted range of motion, scene content, and timing currently specified by this query as authoritative; within the established scope of expression, maintain the plausibility and consistency of structure, space, motion, interaction, and state changes, and proactively find and correct unintended errors introduced during production.

**This guidance does not raise the target level of detail. The simplifications, merges, omissions, fixed shapes, and motion restrictions specified in the main text are all production boundaries; a model must not be judged unqualified for lacking structures, appearances, or local motions that are explicitly omitted, and these must not be added back in order to satisfy wording such as "complete, natural, realistic, physically plausible." Whether each requirement applies is determined by the content the current query needs to express; the scope of inspection must not be narrowed on one's own by failing to build structures that should exist or by omitting necessary motions.**

The specific cases below are all non-exhaustive, guiding examples meant to illustrate problem types and approaches to identifying them. The corresponding principles should be generalized to other related problems within the current scope of expression; do not check only the listed phenomena, and do not add objects, parts, motions, or simulation tasks in order to cover the examples.

Stylization, special physical effects, intentional jumps explicitly required by the main text, as well as content that retains only semantics without requiring geometric demonstration, are handled as specified. Simplification must not change the entity correspondences, spatial relationships, key events, timing, and final states that must be preserved; do not rewrite these on your own because of representation limitations.

## 1. Plausible Geometry and Spatial Relationships

Maintain the proportions, entity boundaries, connections, containment, support, passage, and occlusion relationships required by the current representation, and avoid unintended interpenetration, self-intersection, penetration, or geometric anomalies that break these relationships. For example, an object entering an entity that should block it, passing through a closed boundary during motion, or sinking into a support surface for no reason are all problems to be identified on this basis. Normal occlusion, passing through holes, container containment, and reasonable overlaps needed to compose the same model are not directly judged as interpenetration. Inspection centers on the spatial relationships the task requires and does not require filling in the full thickness, internal structure, or surface detail of the real object for this purpose.

## 2. Consistent Structure and Mode of Movement

The model's composition, connections, relative relationships, and mode of movement should conform to the main text, keeping the structures that need to be expressed self-consistent during motion. For joints, moving parts, or deformations that the task requires to be retained, check whether their direction, range, and coordination are reasonable. For example, an existing moving part bending backward at a joint incorrectly, twisting abnormally, or becoming disconnected are possible manifestations of this type of problem. The basis for judgment is the structure of the represented object and the current representation method; do not uniformly apply human-body rules, and do not infer from the complete construction of the real object which parts the model must have. Explicitly omitted parts and local motions need not be built.

## 3. Coherent Motion and Timing

Within the permitted range of overall or local motion, maintain the coherence of path, orientation, speed changes, arrival, dwelling, departure, and the order of actions, so that motion is consistent with the specified events and timing. For example, unintended teleporting, jitter, sudden flips, interpolation overshoot, or errors in joining multiple motion phases are only some of the manifestations to watch for. Local coordinated motion required by the main text should be completed; gaits, pose changes, or secondary motion that the main text permits to be omitted are not added for "lack of naturalness." Preserve the specified degrees of freedom of motion, shape restrictions, and intentional discontinuous changes.

## 4. Credible Contact, Support, and Interaction

Following the agreed method of expression, make the interaction participants, objects, preconditions, positions and reachability, trigger timing, process of change, and results mutually consistent. Contact, support, attachment, or separation relationships that need to be expressed should hold in the corresponding phases. For example, a consequence being triggered before an object reaches the point of action, an associated object drifting for no reason, or a state reversing on its own after an action is completed can all serve as clues for identifying interaction mismatches. When interaction is expressed through position, orientation, or object state changes, check these relationships and their causal order; omitted fine contact areas or force-applying structures are not required to be made into visible geometry. Necessary passages, support, and motion clearance must still hold.

## 5. Plausible Macro Motion and Physical Causality

In the motions and interactions the current representation needs to present, maintain macro physical logic consistent with the situation. Changes in motion state should match the existing actions, drives, or constraint relationships; the support, falling, sliding, rolling, collision, bouncing, or deformation expressed should be consistent throughout at the scale at which they are expressed. Gravity, inertia, friction, direction of force, energy changes, and so on can be used to judge whether the relevant motion is reasonable; this guidance does not additionally require precise reproduction of real mass distribution, material parameters, local forces, or the complete dynamic process.

For example, an object's motion clearly conflicting with established constraints, bouncing higher and higher repeatedly without a corresponding energy source, or rotation and forward motion mismatching during pure rolling are all guiding examples, and other applicable physical contradictions should be identified on this basis. A collision may cause rapid velocity changes accompanied by energy dissipation; the impact required by the event must not be eliminated for the sake of smoothness, nor are all collisions required to conserve mechanical energy.

The cause of an action may be expressed through the participants, events, and state relationships specified in the main text, without modeling every power source or force-application process. Abstract motion used to express layout, overall staging, or action results is not judged erroneous for lacking a real driving structure; it must still conform to the specified causality, path, timing, and state relationships. Do not equate the shape of a simplified model with the physical construction of the real entity, and do not add parts, degrees of freedom of motion, material details, or simulation tasks in pursuit of a complete physical explanation.

## 6. Stable Identity, Form, and State

Before and after motion, turning, occlusion, entering/exiting the frame, and camera changes, objects should maintain the specified correspondences of identity, count, ownership, shape, and state; appearance attributes that need to be retained should also be stable, and justified changes occur as described. For example, entities appearing or disappearing for no reason, drift in shape or scale, confused attachment relationships, and unjustified state jumps are some of the manifestations of temporal consistency failure. Judge based on the attributes that should be retained in the current representation; do not require an appearance upgrade because simple shapes, uniform materials, or omitted textures are used. Distinguish changes in the object itself from on-screen changes caused by camera movement, perspective, or time handling explicitly specified in the main text.

## 7. Check the Complete Result Against the Principles

Apply the above principles to the complete animation and its transitional processes, checking the actual result against the relationships the current representation must achieve. For example, motion transitions, the moments before and after interaction triggers, occlusion changes, and shot transitions are situations that may need focused inspection, not a fixed or complete checklist. Passing must not be judged solely from a few key states or a single still frame; intermediate processes should be checked, and inspection should be extended to related segments based on the problems found.

Corrections should be completed within the established level of detail and permitted scope, and the affected parts should be rechecked. Problems must not be circumvented through additions beyond the target level of detail, unauthorized changes to specified content or shots, extra occlusion, or similar means. Record separately production errors, details explicitly not required to be expressed, content that the representation method itself cannot express, and parts not yet confirmed; do not count specified omissions as defects, and do not claim unexpressed or unchecked content as verified. Truthfully record necessary requirements that cannot be reconciled; do not resolve them by changing the level of detail or deleting events.
