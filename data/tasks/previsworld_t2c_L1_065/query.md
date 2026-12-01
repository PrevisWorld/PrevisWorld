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

# Q0｜case_0035｜Three parkour participants cross a rooftop light well and travel along narrow pipes and beams

## Production, Input, and Delivery Conventions

Based solely on this text, use Blender 4.5.3 LTS to complete this case's L0 minimal functional-block scene, animation, camera, necessary checks and fixes, and the formal final render. Visible geometry follows the functional whitelist below and the unified S0 assignment; in the final render, bodies and flexible motions retain their timing semantics. query.md is the sole content input; the actual working-directory mapping is provided by the launch environment. Do not read or request source videos, source frames, screenshots, observation records, other cases, batch lists, or additional visual descriptions; a successor taking over production uses only this text and this case's self-built scripts, project files, caches, and genuine check records. If asset-location information appears unexpectedly, record the anomaly and do not search based on it. Use only procedural geometry and general-purpose tools; do not download textures, HDRIs, or external models, do not call external asset search, download, or generation services, and do not use external images, videos, or projections in place of the three-dimensional scene; resources self-built for this case must have their sources recorded and be saved, and the existence of a file does not mean its source has been verified.

Ignore platform watermarks, account names, added subtitles, bullet comments, and stickers, and do not convert them into blank occluders. Ordinary in-scene brands, labels, and decorative text are not reproduced; only the coarse zones and functional patterns that the text has explicitly assigned to carry motion or spatial relationships are retained. Ignore sound, do not add events based on the audio track; the official video has no audio track. Simple matte materials, stable auxiliary colors, and basic lighting carry the readability of form and identity; auxiliary colors are written into the Base Color of the actual Cycles materials, not merely set as viewport display colors. Realistic reflection and refraction, microsurfaces, volumes, depth of field, motion blur, or reproduction of source shadows are not required; transparent internal relationships, synchronized reflections, and event scopes required by the text must still be implemented, and relationships may not be deleted on the pretext of simplified appearance.

Rendering and final export of the clay-rendering video must use the Cycles engine. All three-dimensional scenes and delivery projects for the final cut use Cycles; in Blender 4.5.3 LTS, the engine identifier is CYCLES.

## Exact Specifications and the Sole Timing Rule

Use Blender 4.5.3 LTS; all three-dimensional scenes in the final rendered film are rendered with Cycles. Output width 1280 pixels, height 720 pixels, output scale 100%, landscape 16:9; constant 24 fps, with fps_base set to 1.0. The project range is frame 1 through frame 721, 721 frames in total. The duration of the video track on which visual timing is based is 30.030 seconds; the final film duration is 721 divided by 24, i.e., 30.041666666666668 seconds, and the last frame starts at 30.000 seconds. The final film is 0.011666666666668 seconds longer than the video track, about 11.667 milliseconds; this is a whole-frame quantization difference. The timeline below covers 00:00.000 through 00:30.030, preserving the original action durations in seconds, pauses, and shot rhythm; place each event on the frame position, in the 24-frame system, nearest to its time in seconds, with frame 1 corresponding to zero seconds; any end state that falls beyond the range is concluded at frame 721, and cuts fall on integer frame boundaries. Do not copy the source frame count, and do not make up the duration merely by changing the encoding frame rate, applying an overall speed change, or repeating frames.

## Paths, Runtime Conditions, and Records

This environment is known to display at most 50 images per session; count truthfully from the first display, and prioritize viewing frames that carry new information. view_image and image forwarding both retain original detail; each cell of a contact sheet keeps its original pixels, and if too large or likely to be downscaled, split into pages or crop, preserving contact boundaries and adjacent references. Thumbnails are for navigation only, not for judging key details, contact, interpenetration or missing entities. When capacity is insufficient to complete the checks, first save in this case's production record the version, frames viewed and their times, confirmed facts, issue status, anomalies and remaining check scope; then the scheduler launches a new agent that does not inherit old images or conversation. The successor receives only the same frozen query and directory mapping, and continues based on this case's production artifacts and records, without reading the original clip or design observations. Clearing context requires confirming that the tool supports it and that capacity is actually released; batching, switching turns or switching agents does not reset the true inspection history. Unviewed means unchecked; incomplete necessary coverage must not be marked complete; the image limit is not a limit on the number of inspection rounds.

The workspace is uniformly /workspace/; temporary frames, previews, logs, and inspection records go in /workspace/work/, and the final delivery is only the four-piece set: /workspace/exports/generated.py is complete Blender Python source code that can run independently and rebuild all final scenes; /workspace/exports/scene.blend can be reopened and saves the models, animation, camera, materials, lights, and necessary self-made resources and caches of the actual final video; /workspace/exports/clay.mp4 is the complete clay-model animation without audio actually rendered through Cycles from the delivered project, using H.264 encoding and yuv420p pixel format; /workspace/exports/scene_manifest.json is valid JSON consistent with the final implementation. The project uses relative paths, packed resources, or clearly rebuildable sources, does not depend on temporary files that will disappear, and may not deliver only source code, stills, or descriptions.

scene_manifest.json contains and is organized around five main fields: SCENE_TITLE records this example's title, SCENE_SUMMARY records the actually implemented space, subjects, and actions, SHOT_PLAN records the real shot timing and camera, ENTITY_MANIFEST maps entities to real project object names, and KEY_EVENTS records the times of key events and contact and support relationships. Field contents describe the actual expression, auxiliary colors, and self-built resources of this level's clay model, without requiring removed materials and textures; motion segments must not be misrecorded as new cuts; update synchronously after repairs, and do not pre-fill unverified passes.

If the runtime environment provides Blender MCP (service name blender), get_scene_info may be used to query the scene, execute_blender_code to edit models, animation, materials, and the camera, and get_viewport_screenshot to assist viewing; full names, prefixes, and parameters follow the runtime tool definitions. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and inspection. MCP connects only to this example's independent scene and does not view concurrent cases; host file tools and the CLI use this example's directory mapping, do not use a global symlink to switch /workspace/, and each example's workspace and Blender session are independent. Runtime detection records software, CPU/GPU, backend, threads, and memory allocation; do not guess at an existing GPU, do not hard-code CUDA, and do not force a "one card, one task" lock; actual device usage is confirmed by enumeration and render-run evidence, and a GPU mode setting is not evidence of use.

## Staged Inspection and Acceptance

Inspect based only on this frozen text and this example's results. First use the API, numerical values, and animation evaluation to verify specifications, multi-time animation, the camera, and verifiable contacts; correctly bind Blender 4.5.3 LTS Action slots, and for multiple scenes evaluate within the dependency graph of the corresponding scene and view layer; the existence of curves does not prove the animation has taken effect. Choose numerical evaluation, the viewport, Workbench, EEVEE, or Cycles representative frames according to the purpose of the inspection; the viewport or Workbench may be used to check form, position, occlusion, and camera, and EEVEE or material preview to check auxiliary colors and basic lighting. Finally, use the necessary Cycles sample frames from the delivered project to verify matte materials, actual Base Color, basic lighting, and the geometric readability of this level; quick previews cannot replace this item or the official final video. Not all previews are required to use Cycles, and the official specifications explicitly stated in this text may not be lowered without authorization.

Check segment by segment all key sub-second moments, the four R/N/P0/O identities, the first/second gaps and the tower ledge path, the single R aerial leap, the 9.977 candidate hidden cut and the 15.549 hard cut, the two-stage corner crossing, the four narrow pipes/beams with the open wells on both sides, and the position of the gray beam edge at the end. Establishment/release of palm and finger support, shoe landing points, airborne leg tucking/tuck position, rolls, full occlusion by real cloth, and the final beam grab are all key semantics and representation limits; a proxy passing over a position must not be claimed as passing via contact.

Choose the fastest effective method that answers the question, covering the initial state, key states, both sides of every real cut, and the final state; after consolidated repairs, recheck only the affected parts; do not re-render the whole video for small changes, do not set a fixed number of inspection rounds, and do not repeat views that yield no new information. Each round records its purpose, time, scene and image version, engine, resolution, key quality settings, findings, repairs, and scope of evidence, distinguishing numerical from visual. After modification, a new version is recorded separately without overwriting history, and records are not deleted on account of a change of agent; images not actually viewed do not count as inspected, and when limited by images or context, the truly viewed and unviewed scope is retained. Original-pixel contact sheets are allowed; thumbnail grids may not be used to prove that key structures or events have been inspected.

Save previews and final frames separately; temporary engines or inspection copies must not contaminate the deliverables. Before final saving and rendering, restore and verify, for every three-dimensional scene, Cycles and this document's original resolution, 100% output, fps/fps_base, frame range, and final materials and lighting. Every final three-dimensional frame must actually be generated by Cycles, with no Workbench or EEVEE previews mixed in; the actual render logs must make it possible to verify this. Check near clipping, occlusion, passage clearance, and support, distinguishing objects leaving the frame, grazing past, and genuine interpenetration; animations or simulations should be baked or explicitly reconstructed from the source code, not dependent on temporary callbacks in the current process.

Save render.log, review_rounds.json, production_done.json, and production_environment.json in /workspace/work/, recording the actual Blender version, engine, width and height, scale, frame rate, frame count, duration, number of inspections, that the sole content input is query.md, unread source media, and real limitations; if unfinished, complete must not be written. The environment record includes the real software and devices, run/render/encode commands, directory mapping, actual random seeds, and confirmable sources of self-made resources. Upon completion, reopen the official project to verify the camera, animation, resources, and final settings; the release version is determined by the executable and build/run logs, and the file-format subversion may not substitute for the release patch number. Save in /workspace/work/scene_technical.json a read-only technical verification corresponding to the final project version, without enabling embedded auto-run scripts, and do not attach rendering or visual inspection to this verification. Fully decode clay.mp4, verifying no audio track, H.264/yuv420p, the exact width and height above, a constant valid frame rate, total frame count, relative PTS, and duration, and verify the four-piece set and self-made resources; a technical pass cannot replace inspection of events, space, camera, and this level's geometry. Record unknowns and failures truthfully. Verification may rely on file existence, size, modification time, project reopening, media decoding, and actual PTS. Finally report paths, real technical results, inspection history, and limitations, without requesting the original video for comparison.

In this case, access /workspace/ directly only if an exclusive mount already exists; otherwise host file tools and the CLI use this case's mapped directory, without switching the global symlink. Necessary Cycles representative frames or partial renders may be used to check this level's geometry after repair, auxiliary colors, and narrow supports; do not use previews to prove the final appearance. Before completion, verify by actual execution that generated.py can be rebuilt independently, and perform a read-only technical verification with the project's auto-execution of embedded scripts disabled; place scene_technical.json in /workspace/work/; this verification does not render and does not look at images.

## Necessary Functional Entities and Minimal Block Whitelist

First list the functional entities: R, the red-haired male lead runner; N (text alias "No. 10"), the male follower; P0, the first-person camera operator; and O, the onlooker in the second half — four stable person identities in total, of which three take part in parkour and one watches. R and /N/O are each one fixed headless, limbless person rigid body; P0 has only the source-visible extent of partial arms/legs and shoes, recorded by the first-person camera position and action semantics, without adding a whole person pillar or hands and feet into frame. R and N are distinguished by low-saturation identity colors and stable sizes; the number 10 is not rendered.

The required environment is: in the first half, the pink-walled rooftop and multi-story deep wells, the first narrow wall/distant pink wall/tall tower ledge/second wall group/laundry walkway, the high gray roof and low pink roof and the orange-brick landing spot; in the second half, the gray-white rooftop, the rectangular deep light well, narrow wall copings, the black dish and O behind the pipes, the four parallel members spanning the well and the opposite wall, plus several large skyline buildings. All clothing, shoes, laundry, ropes, empty hangers, hair and fine lines get zero geometry, while still preserving the original semantics of the laundry being pushed aside and swinging back and of the full-occlusion switch.

## GEOMETRY_DECISIONS: Layout, Passages, and Component Purposes

Roofs/walls/tower use coarse ground and enclosures with thickness; the first gap, the second gap, and the gray-white light well must truly extend down multiple stories and connect correctly with each other, with well bottoms far below the movement level; they must not be filled with black planes or fake bridges. The tall tower is one main block with a real triangular notch and the necessary narrow ledge; around 2.24–3.0 seconds R climbs onto the ledge and P0/N sweeps past the tower around its right, requiring that support and opening, which must not be merged into a solid big box. Wall copings serve as wall-top support surfaces, not additional decoration. The high gray roof/low pink roof/eave thickness/doorway/orange-brick ground must keep a one-roof correspondence; the height differences in 11.511–15.549's actual jump-down onto the roof, grabbing the same eave to lower down, and landing on the bricks must not be flattened.

The U-shaped ladder handle on the right of the pink building is the identifying anchor for the 7.600–13.013 camera position; use one coarse U-shaped rigid body that keeps the gap in the middle, without splitting off fine joints; for nearby air conditioners/pipelines keep only coarse bodies that affect the camera/passage, and give zero blocks to other window panes, pipe bundles, cables, equipment racks, patch textures/brick joints. The laundry area builds no clothing or cloth substitutes; its real passage is bounded by the ground, the left and right roof edges, and at least two rigid rack posts (implementation choice), without blocking the people's or the camera's path. The hidden cut at about 9.977 cannot prove concealment without cloth; see representation limits; do not build a blocking board.

The gray-white roof keeps only the main ground and the thick walls at the well edge; the bending directions of the near-shot coarse white-light-blue/beige-rust-brown pipes are kept as a few coarse pipe bodies; keep the black tilted dish as one coarse disc body plus one low pedestal, two blocks in total; during 18.752–21.254 O stands beside the dish behind the pipes and the space under the disc does not form a sealed wall; removing the separation would change the O/well-mouth visibility relationship; the dish mesh, radial rods, and tripod fine parts get zero blocks. The distant small white dish keeps one coarse body for the far-near parallax in 25.492–28.500, not an identical repeated array.

In the final well crossing, the gray metal outer beam, beige round pipe, light-blue-white long member, and rust-brown thin strip are each one independent coarse rigid body, four parallel narrow members in total; keep each one's cross-section shape, the gaps between them, and the open wells on both sides; do not add bridge decks/railings or widen them into a walkway. During 23.757–25.492 N first stays outside the wall, then braces against the wall to steady and then releases the hands; 25.492–28.500 along the narrow members, 28.500–29.263 crossing the opposite wall, and after 29.263, P0 holding the edge below on the side of the gray beam all depend on each member's position and real width; they must not be merged or have gaps filled. The coarse person bodies record only route/occupancy; their bottom faces must not be passed off as shoe soles.

In the skyline, keep one main block each for the vertically ribbed tower, the blue-green pointed-wedge building, the stepped building/external diagonal-line passage, and another gray tower; the latter's three dark protruding boxes are one coarse body each, kept in correspondence during the 16.516–18.752 building sweep, without adding window panes. The huge façade advertisements keep only the original large warm-color/red-black zoning on the building face, with zero text or patterns, following the building's perspective, not as screen overlays.

## Fixed Person Proxy Boundary

A person uses one closed, fixed-size, headless and limbless rigid body with unequal width and depth and different front and back bevels, with local -Y as the front; each visible complete identity is independent, not merged, and not deleted due to occlusion. Scale is applied at creation; for the whole film scale=(1,1,1), rotation.x/y=0, and only location and yaw may change. There is no skeleton, appendages, hands or feet, clothing, hair, or hidden human body, and poses are not substituted by stretching, folding, tipping over entirely, or changing shape; identity colors are a few stable low-saturation colors. Fixed seated persons/riders may optionally use a fixed short body, but it does not represent a real seated posture. An identity that only shows a partial arm does not get a complete person block forced into the frame.

## Implementation Values and Production Records

Implementation choices: this text gives no metric dimensions, exact focal lengths, coordinates, or random seeds. First draw up and record a self-contained numeric plan based on person/main-object scale, screen coverage, source time windows, and real pathways; this must not be used to rewrite the shots; Cycles final sampling uses 64 samples with OpenImageDenoise enabled, following this document's uniform sampling and denoising requirements. Use the Standard view transform, exposure 0, Gamma 1, neutral matte, and broad soft light, and convert output to sRGB before encoding. If basic lighting readability requires repairs, adjust the relevant geometry, materials, or lighting and record the reason and result, without changing the final sampling and denoising configuration, aspect ratio, fps, duration, or final engine. The device is chosen per runtime enumeration and actual logs; CPU is an available fallback, and GPU use must not be claimed based on settings alone. Code, JSON, and written production records all use UTF-8. Each time mapping uses floor(t*24+0.5)+1 clamped to the main-text frame range; no interpolation across a hard cut.

In ENTITY_MANIFEST, record item by item geometry_manifest (entity ID, actual object name, per-frame part count, multi-scene copy count, retained function, deleted details, in-film completion semantics), and record SEMANTIC_ONLY, REPRESENTATION_LIMITS, UNRESOLVED. All renderable Mesh, Curve, Surface, Font, Meta, instances, and their internal components are included in the check; join must not be used to hide small parts. No IDs, text, arrows, trajectories, or debug UI appear in the frame.

## Cinematography and Single Timeline

First-person ultra-wide angle, near fisheye: the framing areas of near wall copings/hands and shoes are large at the frame edges, straight lines bend toward the edges, distant buildings are small, and the depth and parallax of the deep wells are preserved. The camera bobs strongly up and down with running, and actually pitches and rolls during crossings, head turns and rolls; do not substitute object scaling or scene translation. There are only the position switch within roughly ten seconds of real cloth occlusion and the explicit hard cut to the gray-white roof at 15.549 seconds; from 7 to 9 seconds the camera operator continuously shoots, in a low-angle view in the laundry area, the same single R jump, and must not cut to an aerial side shot. Around 9.977 seconds is only an implementation switch candidate usable within the full occlusion; the original exact edit frame is unknown; quantize at 24 fps and record it. All other action segments are continuous; do not add cuts, landings, or a rescue ending.

Each segment below keeps its specified time window and composition for cinematography; the "event contract" states the subjects, contacts, actions, order, and results that must occur in the film, and does not authorize creating human bodies or soft objects. Actual geometric execution follows the segment's "block execution" and the whitelist: achievable overall routes, rigid opening/closing, object turning, occlusion, and states must be executed; specific body performance, clothing/soft-object deformation, and zero-geometry details are all SEMANTIC_ONLY. Unobservable matters are collected under representation limits, and semantic existence must not be used to claim geometric passing.

### [00:00.000–00:00.750] The two lead runners reach the first narrow wall

Camera: P0 looks forward and slightly down from the old gray roof edge, the pink wall and deep opening close ahead; R takes the high edge at front left, N enters from near right, and the wall coping below grows rapidly larger.

Event contract: R first advances toward the high wall edge; N leaps out from near right, arms adjusting, knees tucked, and at about 0.500 to 0.734 seconds lands with both feet on top of the first narrow wall and bends the knees to absorb. P0 follows, clothing hems and trouser legs moving with the takeoff and landing; the same tower-and-wall space stays unchanged.

Block execution: R first goes along the high edge at front left, N approaches the first wall from the right and reaches its top during 0.500–0.734; at P0 the camera follows; foot landing and knee bending are semantic only.

### [00:00.750–00:02.500] N dives forward across the gap, R goes ahead toward the tower ledge

Camera: the view first looks down at the well wall's windows and pipes, then tilts up to find the lead runners, the near wall sweeping past at the bottom of the frame; at about 2 seconds P0's two shoes near the top of the first wall and follow toward the far edge.

Event contract: after extending, N at about 1.234 seconds dives forward toward the distant pink wall, body extended and then legs tucked; at about 2.002 seconds both palms bear on the far wall, elbows and shoulders take load, knees and legs pass over the edge and then the hands release; at 2.500 seconds lands in the shallow brick corridor behind the wall. R goes ahead along the high edge on the left, beginning at about 2.24 seconds to kick off and jump to the tower ledge. P0's two shoes near the top of the first wall at about 2 seconds, then follow across.

Block execution: N crosses from the near wall to the far wall, takeoff at 1.234, reaching the far coping support zone at 2.002, reaching the corridor behind the wall at 2.500; R heads to the tower ledge at about 2.24; P0 reaches the first wall at about 2 seconds and then follows across; keep the deep opening.

### [00:02.500–00:04.738] Around the tower and over the second group of pink walls

Camera: the camera chases N turning right and charging ahead, the pink tower face, triangular dark opening, window eaves and pipelines sweeping past close by; the relationship of the two openings is continuous; R, near 3 seconds, is only partially visible at upper left and then exits frame.

Event contract: R continues by leaping onto the ledge, reaching the high point at about 2.74 seconds; around 3 seconds, part of R's body is still visible in the upper left of the frame, and R subsequently leaves the framing. N walks the shallow brick corridor around the right of the tower, takes off at 3.236 seconds, crouches with bent knees on top of the second wall at 3.503 seconds, rises at 3.737 seconds, from 4.0 to 4.24 seconds dives forward toward the next opening and crosses the edge while bracing on the wall, and at 4.50 seconds lands on the black-gray path on the right and continues toward the laundry.

Block execution: R reaches the high ledge at about 2.74 seconds; around 3 seconds, part of R's body is still visible in the upper left of the frame, and R subsequently leaves the current framing. N goes around the right of the tower, transitions into the takeoff semantics at about 3.236 seconds, reaches the support area atop the second wall at 3.503 seconds, transitions into the standing-up semantics at about 3.737 seconds, crosses the gap during 4.0–4.24 seconds, and has already landed on the path at about 4.50 seconds; position/yaw remains continuous; do not simulate the crouch or vault.

### [00:04.738–00:06.506] P0 braces both hands on the wall, rotates, and drops toward the walkway

Camera: at about 5.239 seconds it pitches sharply down into the deep well, multi-story windows, pipes, and the dark bottom filling the frame; at 5.505 seconds, following the turn, it crosses the edge and descends toward the black-gray walkway; the view flip is continuous with the support phase.

Event contract: at about 5.005 seconds P0 presses both palms, fingers spread, on the narrow wall coping, at 5.239 seconds looks down into the well, at 5.505 seconds turns, tucks the legs, crosses the edge and descends; at about 6.006 seconds and 6.24 seconds the hands slide along the coping, bracing, then release and move forward. N is gradually blocked by the laundry; the palms on the wall do not drift or interpenetrate.

Block execution: the P0 camera, within the windows of 5.005 wall bracing, /5.239 looking down into the well, /5.505 turning and crossing, /6.006 and 6.24 sliding-brace release, actually pitches, rolls and descends, with the walls not moving; without palm geometry, support cannot be proven.

### [00:06.506–00:07.600] Through the laundry, looking up continuously

Camera: close to multiple layers of clothing, black clothes, blue trousers, and brightly colored cloth take turns occluding at close range, ropes and racks crisscrossing; P0 moves forward and looks up, sky and distant buildings visible between the high pink building on the left and the low pink building on the right, the clothing still giving a ground-level camera position reference.

Event contract: the arm brushes past hanging cloth and partially pushes it open; the cloth folds shift and then swing back, and ropes and empty hangers keep their original hanging points; P0 continuously travels on the ground while looking up, without opening another camera position.

Block execution: P0 walks the laundry-area ground route and tilts the camera up; clothing being pushed and swinging back is zero-geometry semantics; N's observability as occluded by clothing in the source is recorded as insufficient, and must not be simulated by deleting entities.

### [00:07.600–00:09.410] R performs a single tucked rotating leap from the high eave toward the low house

Camera: from the laundry-drying area, a continuous low-angle view tilted slightly to the right follows R; the clothesline, hangers, and fabric are at the lower front, and the right U-shaped ladder handle of the low house and the high-rise window grid remain present; the landing point is blocked by the eave and the viewing angle.

Event contract: at about 7.608 seconds R leaps from the left high eave toward the right low roof; before 7.808 seconds R extends forward leaning down; from 8.0 to 8.609 seconds R draws both legs in, hugs the knees into a tuck, and rotates in the air; at 8.809 seconds R extends the legs and opens the arms; at 9.209 seconds R nears the near eave of the low house; at 9.409 seconds the details of the foot landing are occluded. One complete airborne phase; do not split the identity or add a second jump, and do not force a specific move name.

Block execution: R has only one continuous spatial leap arc from the left high eave to the right low roof; from 7.608 leaving the eave to 9.409 near the landing point, the figure stays fixed upright and does not rotate or flip, and the tucked aerial rotation is semantic only; P0 keeps the ground-level low-angle view.

### [00:09.410–00:10.110] Location switch within live-action light-colored clothing occlusion

Camera: at 9.609 seconds a close shot of light-colored clothing; at 9.809 seconds both hands and the fabric occupy a large portion; at 9.877 seconds hands and fabric are still present; from 9.910 to 9.943 seconds dark full occlusion; at 10.010 seconds close light fabric; the candidate 9.977 seconds is only the implementation point for the hidden switch; at 10.043 seconds the high gray roof begins to be revealed, and at 10.110 seconds it is mostly visible.

Event contract: P0 looks back from the low-angle view toward the drying laundry and pushes aside or squeezes into the light-colored clothing; the folds and palms create the sequence bright fabric → dark occlusion → light fabric revealing; the change to the high gray roof location happens only within the occlusion; the exact original cut frame is unknown, quantized at 24fps. Do not use a fade or a baffle appearing out of nowhere.

Block execution: preserve the temporal semantics of 9.609 light clothing → 9.809/9.877 hands and fabric → 9.910–9.943 dark full occlusion → 10.010 light fabric → 10.043 high roof revealed → 10.110 roof mostly visible. The implementation takes the nearest boundary to candidate 9.977, frame 240 at /9.958333333 seconds, for the location-branch transition; because there is no fabric, a geometric occlusion cut is impossible, so it is explicitly recorded that concealment is not satisfied, and no baffle is added.

### [00:10.110–00:11.511] Running across the high gray roof toward the low pink house

Camera: first-person, already on the bare high gray roof, advancing toward the eave with bobbing and an increasing downward tilt; the black roof of the opposite low pink house comes to the center, with the yellow board, short white pole, and right U-shaped frame visible; below, the green cloth, blue clothes, orange bricks, and pipelines are exposed, and the height difference and gap between the two roofs are clear.

Event contract: P0 runs along the high roof up to the edge; the low roof/front door/laundry under the eave remain the same entity; no floating before stepping off.

Block execution: the camera is already running on the high gray roof toward the eave; the low pink house keeps the same black roof/doorway/orange bricks under the eave/ladder handle and a real gap between the two roofs.

### [00:11.511–00:13.013] P0 jumps down onto the low roof

Camera: the airborne viewpoint presses down toward the low black roof; from 11.745 to 12.246 seconds a close shot of both legs and shoes below; at 12.513 seconds near the eave; at 12.747 seconds the roof surface occupies a large portion; the landing jolts until support at 13.013 seconds.

Event contract: P0 raises the arms and leaves the high edge; from about 11.745 to 12.246 seconds one leg extends forward and the other follows; at 12.513 seconds the shoes near the eave; at 12.747 seconds lands, drawing the body in to cushion; at 13.013 seconds the palms brace on the lower edge of the roof surface; the order must not be changed, and the real gap between the two roofs must not be filled.

Block execution: P0 the camera actually goes airborne across the high and low roofs and presses down, 11.745–12.246 to 12.513 near the eave, 12.747 touches the roof and sinks to the support point at 13.013; limbs follow the phase semantics, and no legs are added.

### [00:13.013–00:14.248] Turning outside the eave, gripping the edge with both hands and lowering down

Camera: looking down at the orange bricks, laundry, and pipelines below, the viewpoint goes around the eave to show the same roof surface, eave thickness, pink wall, and the ground below; at 13.747 seconds the grip changes, at 14.014 seconds it tightens, at 14.248 seconds the legs tuck in front of the wall.

Event contract: P0 adjusts from the original bracing point; at about 13.747 seconds both hands re-grip the eave; at 14.014 seconds the palms and bent fingers clamp tight; at 14.248 seconds the knees tuck, hanging and lowering down; the changes in grip and load bearing are real, not merely palms resting against the surface.

Block execution: the camera goes around the outside of the same eave and lowers down; 13.747 grip change, 14.014 clamp tight, 14.248 knees tucked while hanging preserve the semantics and the reachable edge; do not force the full human column in front of the lens.

### [00:14.248–00:15.549] Releasing the eave, dropping, and rolling on the bricks

Camera: at 14.515 seconds a close shot largely occluded by parts of P0's clothes, trousers, socks, and shoes, with the pink wall and brick ground rapidly moving up at the edges; at 15.249 seconds after touching the bricks the camera rotates upward with the roll; at 15.516 seconds legs/sky light/laundry rotate in, still in the pink-wall area.

Event contract: after releasing the eave, the fall continues; at 14.515 seconds torso, legs, and clothes nearly occlude; at 15.015 seconds hands reach toward the ground; at 15.249 seconds both palms press onto the orange bricks with elbows and shoulders bending, and as the body curls the roll continues until legs and sky light rotate in at 15.516 seconds. The heels of the palms contacting the bricks and the camera rotation are coordinated; the hard cut comes only at the end of the segment.

Block execution: the camera falls after releasing the eave, 15.015 approaches the ground, 15.249 after contacting the orange bricks rolls synchronously until 15.516; the absence of near-occlusion by the human body must be recorded; do not cut early within the pink-wall segment.

### [00:15.549–00:16.516] Hard cut to the gray-white roof and pushing up

Camera: at 15.549 seconds a hard cut to a new gray-white roof and a huge building-facade advertisement; the previous area is last visible at about 15.516 seconds; the new shot continues with the residual momentum of the roll, looking up at the sky/glancing past limbs, then nears the thick white-blue pipe and orange ground as the upper body rises.

Event contract: in the new area P0 pushes off the ground with the hands to get up; the thick pipe's elbow and coupling appear up close, and the advertisement carrier and new skyline enter; the cut point follows the nearest 24fps integer boundary, with no dissolve.

Block execution: only at 15.549's nearest integer boundary, frame 374 at /15.541666667 seconds, hard cut to the new gray-white roof, continuing the roll's residual momentum looking up at the sky and then the push-up camera; dissolves are forbidden.

### [00:16.516–00:18.752] Continuous pan across the new skyline, then looking at the light well and the onlooker

Camera: first pans across the vertically striped tower, then back to the huge vertical advertisement, the blue-green spired building, and the stepped building; the near gray wall cap and thick pipe persist; at 18.485 seconds the shoe tips near the top of the white wall, then turning right; at 18.752 seconds the black dish and O behind the pipe enter the composition.

Event contract: P0 stands up, turns the head, and nears the edge of the light well; the advertisement is carried by the original building facade and changes with perspective; do not write its graphics or text; the deep well's side walls, roof surface, and city share the same space. O stays standing and does not make contact with the runner.

Block execution: continuously pan across the vertical tower/original building advertisement/spired building/stepped building and then to the deep well; 18.485 near the top of the white wall, 18.752 O behind the black dish and pipe enters the frame; O stays standing without contact.

### [00:18.752–00:21.254] R vaults over the light-well corner by bracing on the walls in two stages

Camera: first shows the black dish, O, and the gray-white well corner; as R turns, the multi-level windows and pipes inside the well are below; O stays beside the dish behind the pipe throughout.

Event contract: at about 19.253 seconds R runs in from the right and accelerates; at 19.753 seconds both palms brace on the near cap; at 19.987 seconds the legs lift up behind; at 20.253 seconds the body leans down flat to cross the corner; at 20.487 seconds the front hand lands on the far cap; at 20.754 seconds bears weight again and tucks the knees; at 20.987 seconds the feet drop toward the bricks inside the wall; at 21.254 seconds stands straight and runs off; the two hand braces, near and far, must not become an unsupported flip.

Block execution: R19.253 accelerating from the right, 19.753 near cap, 19.987 lift up, 20.253 crossing the corner, 20.487 far cap, 20.754 bearing weight again, 20.987 dropping, 21.254 running off are all recorded as positional stages; the two hand braces cannot be proven by an upright block.

### [00:21.254–00:22.489] N closely follows over the corner

Camera: R leaves the close shot ahead, N follows in from the right, the camera begins advancing along the same corner route, and the boundary of the grey-walled deep well grows larger.

Event contract: N crouches near the near edge at about 21.481 s, pushes off with both feet at 21.755 s, reaches forward with both hands and leans down at 21.989 s, at 22.256 s both palms meet the far cap, legs tuck, and weight is borne over the edge, and at 22.489 s N lands on the orange bricks and keeps running. The identity of the cap and black-and-red clothing does not change; removing printed lettering does not change the person.

Block execution: N21.481 near edge → 21.755 leaves the ground → 21.989 reaches forward → 22.256 far cap → 22.489 continues running on the brick ground; the figure does not change shape / rotate x/y.

### [00:22.489–00:23.757] P0 crosses the same courtyard-well corner and then keeps chasing

Camera: at 22.756 s it strides forward across the corner, and while airborne it sweeps the window rows, air conditioners and pipes inside the well, which shrink downward; at 23.49 s the viewpoint nears the far edge and landing point and then sinks; at 23.757 s the chase resumes; some foot contacts go out of frame.

Event contract: P0 raises both hands and jumps across at about 22.756 s, approaches the far edge at 23.49 s, after which the body sinks, lands, and continues stepping; at 23.757 s it chases R/N; do not fill in the specific off-screen order of toe contacts.

Block execution: P0 camera 22.756 crosses the same corner, 23.49 nears the far edge and sinks, 23.757 continues chasing the two people; preserve the parallax of the well bottom, and do not add an off-screen foot-landing order.

### [00:23.757–00:25.492] N goes over the wall onto the pipe beams, R stays inside the wall and looks back

Camera: P0 closes in on the top of the wall and follows toward the narrow members, and the deep well beyond the wall suddenly opens up; N faces away going forward, R is on the right side inside the wall, and the look-back position is visible at 24.992 s.

Event contract: N leaps up and braces on the grey wall at 23.991 s, reaches the top at 24.258 s and then crosses to the outer beam, from 24.491 to 25.258 s pushes back against the wall with both hands while feet step on the narrow members to steady; at 25.492 s releases the hands and spreads both arms for balance. R stays on the inner right side with hands near the wall, at 24.992 s turns the face back to look at P0, with no action of getting onto the beam.

Block execution: N23.991 leaps the wall, 24.258 reaches the top and onto the beam, 24.491–25.258 steadies against the rear wall, 25.492 releases hands; R always on the right side inside the wall, 24.992 looks back; do not move R onto the beam.

### [00:25.492–00:28.500] Alternating steps along the narrow pipe beams above the deep well

Camera: P0 closely follows N, with local shoes, legs and arms entering the close shot; the camera sways up, down, left and right with each step and at times looks down at the feet; the parallel members extend toward the opposite side, the windows, air conditioners and pipes inside the wells on both sides spread downward, and the distant billboard, white dish and tower change slowly.

Event contract: N's arms are near horizontal with slight adjustments per step, knees and ankles bent, and the black shoes with light soles alternately bear on the upper edge of the narrow beams or pipes; P0 follows with careful foot placement, and must not let a foot slide across a gap without support. Wide sleeves and hems move slightly; no bridge planks or railings; keep the empty wells on both sides.

Block execution: N and P0 advance carefully in the same direction of the four members, with actual occupancy along the centers and edges of the narrow supports, keeping the wells empty on left and right; the precise alternating shoe-sole contact sequence is not observable.

### [00:28.500–00:29.263] N braces on the wall on the opposite side and vaults over

Camera: approaching the opposite side, the narrow beams and wall cap appear large up close, with the deep well still beside them; in the final part N only shows part of crossing the far wall, and foot landing points hidden by the wall are not filled in.

Event contract: N drops the balancing gesture, braces on the wall and lifts a leg at 28.762 s, at 28.996 s both palms bear on the cap and both legs swing sideways over the edge, the body vaulting to the other side of the wall; P0 keeps approaching, and the end does not show the unseen full landing.

Block execution: N28.762 reaches the opposite wall, 28.996 after crossing is gradually occluded by the wall; P0 keeps approaching; do not fill in N's occluded foot landing points.

### [00:29.263–00:30.030] P0 tilts sideways and down, grabs the beam edge, and ends

Camera: the view suddenly rolls sideways and down, the well windows and walls rotate at a slant, and the grey beam comes sideways close against the lens; at 29.763 s the right hand's position reaches the beam edge, at 29.997 s it is still holding the beam and the viewpoint probes down into the well, and frame 721 holds the already-seen final state.

Event contract: P0 extends the right arm; at about 29.763 s the right palm grabs or wraps around the grey beam edge, with bent fingers in continuous contact; at 29.997 s still holding the beam, the downward-probing body and camera show no subsequent landing or fall to the bottom. The final frame ends; do not add a fade-out, rescue, opposite-side footing, or repeated frames.

Block execution: P0 the camera suddenly rolls sideways and down, close against the grey beam; 29.763 reaches the semantic position of the right hand holding the edge; 29.997 still holding and probing the well; frame 721 holds; do not add landing / fall to the bottom / rescue.

## Final State and State Persistence

Frame 721 continues the final state seen at 29.997 s: the P0 viewpoint tilts sideways and down, probing into the well, the right palm's grab/wrap of the grey beam edge is still ongoing, and there is not yet any evidence of a subsequent landing or fall to the bottom; N has crossed the opposite wall with the footing occluded, R stays inside the front-side wall, O observes beside the dish, and these identities are not otherwise changed. The deep wells on both sides and the four narrow members remain; the end does not fade out, has no rescue, and does not fill in opposite-side footing; only whole-frame quantization differences of 30.030 to 721/24 are accepted.

## SEMANTIC_ONLY / REPRESENTATION_LIMITS

SEMANTIC_ONLY: P0 both palms with spread/bent fingers bracing on caps, grabbing eaves, grabbing beams; R/N push-off jumps with knee tucks/hand supports; R's single tucked aerial rotation; weight-bearing landings; P0 lowering down and the brick-meeting roll; laundry being pushed aside and swinging back, and all sleeve/hem, hair and beard motion; all of the source's sub-second triggers and transitions are written into each segment's contract. The figures do not express these poses through whole-body toppling, stretching/shrinking, or shape changes. P0 is a partial subject and no full body is built; when the close-shot hands and legs are not present, it cannot be called a complete action reference for the shot.

REPRESENTATION_LIMITS: in 9.410–10.110 the original live-action cloth causes a hidden position switch of bright cloth → dark full occlusion → light cloth, yet clothing/soft objects must have zero geometry; since it cannot be proven in L0 that the switch is occluded, adding baffles, black frames, or fade-outs is forbidden. Candidate 9.977 is only an implementation choice; the original exact cut frame is unknown, and the uncertainty is kept. R/N crossing walls/narrow beams and R's aerial rotation depend on real body poses and contact topology, and fixed upright blocks may conflict with the wall/beam occupancy; do not resolve this by widening supports, changing the camera work, or shrinking the people—only record the conflict as fail/unobservable and choose a different action representation. The weight bearing of the final P0 holding the beam is not observable, and a secure grip cannot be judged from the camera position.

Pending production verification: textual correspondence and packaging do not prove camera projection, solid-body clearance, support, occlusion, or motion success. Record pass / fail / unobservable item by item, with actual frame evidence; when key body contact, posture, or soft-object occlusion is unobservable, list it as unobservable, and do not remove it from the coverage denominator. If necessary, verify separately using real motion reference, keyframes, or a more suitable representation; human or soft-object geometry must not be added to circumvent S0.

## Five-Segment Semantics Handed to V2V

### 1. Final Film Goal

Restore the three parkour participants crossing openings on the pink-walled rooftops, going around the tower, passing through the laundry, one aerial leap from a high eave to a low roof, and P0 lowering from the eave edge and rolling onto the bricks; after switching to the grey-white rooftops, the two runners cross the well corner one after the other, N and the first-person camera operator advance along the four narrow pipe beams, and the final viewpoint probes into the well while the right hand holds the grey beam. Keep the identities of red-haired R, black-capped N in black and red, the partial P0, and O beside the dish; natural footing and hand supports must not inherit straight-column sliding, and the original camera work and unfinished final state stay unchanged.

### 2. Reference Responsibilities

The clay model that has passed actual acceptance governs cinematography, cut points, timing, identity positions, rigid body routes, occlusion, and event timing. There are currently no actually bound images or external assets, only a text asset brief; do not fabricate @tags, image numbers, or interface support. If real character/scene/prop references are prepared later, their responsibility is identity and appearance, and they must not override cinematography or space.

### 3. Must Preserve

Preserve every identity and its count in this Q0, starting positions, the single timeline, cut points, routes/openings, occlusion order, each event's before state—transition—after state, and the final state. Where the visible extent is unknown, do not fill in plot; key performances not observable in the geometry are still restored according to that segment's event contract and verified separately.

### 4. Permitted Reconstruction

Restore natural human bodies, gait, faces, hand-object contact, cloth flexibility, materials, and realistic scene art; do not inherit the shapes, sliding, or gray materials of headless, limbless proxies. Macro routes, arrival times, object states, and cinematography must not change; adding people, adding props, changing timing, or adding shots for the sake of added detail is prohibited.

### 5. Single Timeline and Sound

Cinematography and events uniformly use all the original time windows above; do not append a duplicate shotlist. Keep the full specified duration, and do not cut the story or change speed because of downstream length limits; when segmentation is needed, record continuous time and state handoffs according to actual interface capability, and a segmented approximation must not falsely claim to satisfy the original continuous long take. No audio track; do not add dialogue, ambient sound, or music.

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
