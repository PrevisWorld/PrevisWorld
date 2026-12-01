# case_0028｜L2｜Workstation Operations and Factory Traversal of a Vehicle with an Empty Driver's Seat

Independently complete, for this case, the editable scene, models, animation, cameras, necessary inspection and fixes, and complete video of the L2 basic geometric proxy clay model. Build it from boxes, ellipsoids, cylinders, thin plates, and the minimum necessary movable structures; people use featureless head bodies, torso and pelvis blocks, segmented limbs, and hand and foot blocks. Ordinary grasping uses hand blocks; use minimal finger segments only when the event requires it. Do not add back facial features, clothing folds, hair strands, fine decorations, or category-specific detailed sculpting because of close-ups, aesthetics, or resembling the real object more. This query is the only content input; the actual directory mapping is provided by the execution context. Use only procedural geometry, simple materials, and general tools; do not read the source video, source frames, screenshots, observation notes, other cases, batch lists, or supplementary visual material; do not call external asset search, download, or generation services; and do not use source frames as textures, backgrounds, or projections. You may continue from scripts, projects, resources, and inspection records you generated yourself while producing this case; if you unexpectedly encounter material-location information, only record it as an anomaly and do not look for the material. Remove ordinary brands, readable text, and non-functional patterns; retain the functional zones and carriers specified in this text. Ignore watermarks, account names, added subtitles, bullet comments, and stickers, and do not turn them into blank occlusions; ignore sound, do not infer events from the audio track, and the final video has no audio track.

Use Blender 4.5.3 LTS. The final footage must come entirely from Cycles renders of an editable three-dimensional scene, with a frame size of 1280×720, a resolution scale of 100%, a constant 24 fps, fps_base set to 1.0, and a frame range of 1–721, for a total of 721 frames. The relative duration of the source video track is 30.03 seconds; the duration of the 721 output frames is 30.041666666666668 seconds, the last frame starts at 30.0 seconds, and after quantization the output is 0.011666666666668 seconds longer than the source track, a difference smaller than half of a 24 fps frame interval. Schedule actions according to the relative seconds given in this text: snap each event to the nearest 24 fps frame, then add the offset for the first frame starting at 1 and clamp it within 1–721; place the source's final state at frame 721. If the implementation involves cuts, each cut must fall on an integer frame boundary, but this example has no cuts that need to be added. Do not copy the source video's frame count, relabel the frame rate in a way that causes a speed change, or duplicate still frames to pad the duration.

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

Focus on verifying all the brief open/close time windows, the two front-hood events, the front vehicle's tailgate/light blocks, the storage compartment, and the three right turns; segmented people must not pass through doors/the wheel, and doors and mirrors must be coaxial as a whole. Before the final save and full render, restore and verify, for all final scenes, Cycles, the original width and height, 100% output scale, 24 fps, fps_base 1.0, the specified frame range, time mapping, and the final materials and lighting. Preview/final frames are separated by version and purpose and must not be mixed with other engines, resolutions, or old versions. Verify that the Action slot in Blender 4.5.3 LTS is correctly bound, and read actual evaluated values at multiple times; for multiple scenes, check in the dependency graph of each scene/view layer, and do not judge animation valid merely because curves exist. When the camera is close to objects, verify clipping, real gaps, and intentional occlusion, and do not mistakenly pass through solid structures.

Save render.log, review_rounds.json, production_done.json, production_environment.json in /workspace/work/, as well as the scene_technical.json corresponding to the final saved version. The log retains the actual render and encoding commands and evidence; the environment record notes the real software version, the available and actually used devices, threads/backend, modeling or reconstruction commands, directory mappings, the actual random seeds, and the confirmable sources of self-made assets, without guessing unknown items. The completion record truthfully states the status, version, final CYCLES, dimensions, 100% scale, fps/fps_base, frame count, exact duration, the real number of checks, the sole query input, the boundaries of unread source media, and limitations; if not finished, do not write complete.

Before finishing, reopen the formal /workspace/exports/scene.blend and verify the real Blender 4.5.3 LTS, all final-cut scenes/cameras/animations/engine/specifications, and assets; confirm that generated.py can independently rebuild. Read-only technical verification does not render, does not view images, and does not enable auto-run scripts embedded in the project; the release version is evidenced by the executor, build, or checking process, and the project file format sub-version must not be taken as the release patch number. Fully decode clay.mp4 and check H.264, yuv420p, no audio track, 1280×720, constant 24 fps, the specified total frame count, relative PTS, and the exact duration of this case, with no missing frames, mixed frames, or unrelated overlays; confirm through the real render log that the formal video contains no preview frames from other engines, and check that the Manifest objects and events match the actual project/video. Passing technical packaging, numerical, and media checks does not mean visual or asset-source checks pass; the final report states only the actual paths, technical results, check history, and unconfirmed limitations.

## Scene, entities, and persistent relationships

The ego vehicle is left-hand drive, with both front seats always empty; there is no driver and no hand on the wheel. The interior is built from the headliner/two sun visors, coarse slanted A-pillar blocks, left and right door panels/seat blocks, the dashboard, and the center console box. The camera is fixed relative to the vehicle body at the rear center of the front seats facing forward, with wide-angle position/orientation/focal length unchanged; forward movement and right turns of the vehicle body produce relative motion outside the windows, with no separate camera panning.

The steering wheel consists of a coarse ring, a trapezoidal hub, a crossbar, and a U/V spoke with real gaps, and turns by itself at the original timings; buttons/engraved patterns are removed. The black and white two-layer dashboard, long thin-panel screen, double tray slots, sliding cover, and long armrest are expressed with blocks and panels; the screen has a constant light background/coarse zones, the four light zones at the top and the red dot in the middle are retained, the fourth gear-position zone is warmer and brighter in the later segment, and letters are removed. The pedals are a wide plate and a narrow plate, with no one pressing them. The storage compartment uses a real recessed box with a thin downward-flipping panel; an unknown light-colored thin block inside is not made specific.

The left and right doors are rigid door panels/coarse white inlay blocks/handle bars with necessary recesses, swinging outward about the front hinge points together with the red frame and the red-housing exterior mirror. Window openings genuinely exist, and closed glass is still an impenetrable boundary; inside the mirror frame, a synchronized coarse view of the same background represents changes in the light corridor, workstations, and vehicle bodies, without reproducing reflective materials. The two seats are fixed coarse seat cushions/side bolsters/backrest blocks, with fine wrinkled film/perforation patterns and decorations removed. The rearview mirror retains only the bracket, mirror frame, and the original small bright area, with no face added.

The workshop floor/walls/pillars/beams and long light-bar blocks, the main red and yellow pipelines, and the yellow boundary lines are retained; the starting workstation consists of the red frame, bench cabinets, screen panel, round fan body, and shelf blocks, preserving layout/passages, without textured walls. The dark vehicle ahead consists of a body/cabin box, wheel cylinders, a separately hinged tailgate, and horizontal red/side light zones. The black entrance of the inspection corridor and the multiple rounded white frames maintain perspective and a real passable opening; functional identification zones use coarse blocks, with no brand printing. The roller-shutter door panel at the end of the corridor, the shelf openings on both sides, the barrier posts/fire boxes/sign surfaces are maintained, with text and graffiti removed. In the short passage, the left roller shutter, the right inspection frame/parked silver-white car, and the green door with diagonal folding partition zones/bright windows/identification blocks ahead are clearly defined.

The long passage keeps, by segment, the left-wall mesh fences and cabinets/fire boxes/rear-segment tire stack/ladder rack and the row of vehicle blocks on the right; parked vehicles use body/cabin blocks/wheel cylinders and necessary open-hood panels. The middle segment has tall cabinets/pipes and barriers; the rear segment has white inspection boxes/bench frames/coarse hanging-curtain surfaces/blue pillars and lift frames, with the raised gray car having real support; the sectional end door with bright windows and the red car in the right window are maintained. Do not merge different backgrounds into cabinet walls.

People use only featureless head blocks, torso/pelvis, segmented limbs, and hand/foot blocks, distinguished by black clothing, vest, and glove colors. Walking outside at the side, bending and squatting, leaning the upper body in, and a coarse tablet block are retained; without evidence of buttons, no finger segments or functions are added. Purely partial arm shots build only the visible forearm/hand blocks, without completing a full person or tattoos. The whole film is one continuous in-vehicle shot, maintaining the original rapid irregular opening/closing and driving rhythm, with optical blur and exposure reproduction removed.

## Sole continuous timeline

### [00:00.000–00:00.417] Initial workstation with the right door already open

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the ego vehicle is at its initial workstation, and the red frame, equipment and people on the left and right outside the windows are visible.

The right door is open and the left door closed, the tailgate of the vehicle ahead is raised, and the steering wheel is centered with the seat empty. At about zero point zero four to zero point zero eight seconds, a segmented figure in black outside on the left bends forward, and a blue hand block moves away from behind the near mirror/window sill.

### [00:00.417–00:00.667] Left door opening and right door closing

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the door frame and exterior mirror swing out with the door, and moving the camera must not be used as a substitute.

The left coarse door panel/red frame/mirror swing outward together; first both doors are open, then at about zero point four five nine seconds the right door closes while the left remains open.

### [00:00.667–00:00.959] Partial reach on the right side and left door closing

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the armrest area inside the right door and the returning left door remain continuously in the original composition.

The right door is closed; a partial forearm coarse rod/white hand block crosses the window sill near the armrest and then withdraws, with no buttons or full body added; the left door swings inward at about zero point nine one eight seconds and is closed in the final segment.

### [00:00.959–00:01.460] Side operation while both doors are closed

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the original equipment, fan and small screen are still outside the windows, and the tailgate of the vehicle ahead is still open.

Both doors are closed; at about one point zero eight to one point one seven seconds a segmented figure on the left bends its knees and leans forward, at about one point two one seconds a white hand block crosses the door panel near the armrest, and the other proxies move outside.

### [00:01.460–00:01.668] Brief reopening and closing of the left door

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the whole door, its frame and the mirror move together.

The left door/frame/mirror swing outward again, remain open during the interval at about one point five zero to one point five four seconds on the full-video timeline, and are already closed at about one point five eight seconds; the right door does not move, and the hand block does not touch the steering wheel.

### [00:01.668–00:02.085] Tailgate of the vehicle ahead closing and taillight change

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the rear of the same dark vehicle ahead remains visible throughout.

The dark vehicle's tailgate panel closes at about one point seven five seconds, and the red/red-orange light blocks stay lit until about two point zero four seconds, then go dark; the ego vehicle's two doors are closed, and the people outside move.

### [00:02.085–00:02.544] Advancing toward the light corridor and storage compartment opening

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the ego vehicle begins approaching the dense white-frame corridor, the vehicle ahead is still directly in front, and workers are divided on both sides.

The recessed box lid is still closed at about two point five zero seconds and flips downward at the end of the segment, revealing a black recess and an unknown light-colored thin sheet; who opened it must not be inferred.

### [00:02.544–00:03.128] Driving into the inspection entrance with the compartment open

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the black entrance frame and continuous white frames go from far to near and pass by on both sides.

The compartment lid stays flipped down without moving; the ego vehicle enters the coarse white-frame passage, segmented figures on both sides walk/lean forward or hold flat-panel blocks, and there is no driver.

### [00:03.128–00:03.587] Continuous state within the dense frame lights

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the near part of the vehicle ahead, the continuous light frames and the brief figures on both sides keep the original composition, with no new camera movement or exposure-transition action added.

Coarse frame-light structures surround the vehicle, the tailgate panel of the vehicle ahead is closed, segmented figures/flat panels pass quickly on both sides, and the storage box is open; there is no requirement for fine reflections or exposure.

### [00:03.587–00:03.837] Tailgate of the vehicle ahead briefly opening and closing again

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the same tailgate ahead forms a real occlusion of the rear window, and the side figures are still close to the vehicle.

The independent tailgate panel of the vehicle ahead lifts again, remains open during the interval at about three point six three to three point seven one seconds on the full-video timeline, then pivots downward and closes during the interval at about three point seven five to three point eight zero seconds; the vehicle block does not flicker.

### [00:03.837–00:04.087] First hood raise and lower, with brief operations on both sides

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the red hood blocks the vehicle ahead/light corridor in the middle section of the front window, with gaps still remaining at the lower edge and both sides; after it closes, the view is restored.

The red hood lifts at about three point eight eight seconds, blocking the window; while the right door is open, a side figure's segmented upper body leans in, and the hand block reaches toward the seat area and then withdraws; the right door closes at about three point nine six seconds. The left door opens at about four point zero zero seconds and closes at four point zero five seconds, and the hood lowers at the end.

### [00:04.087–00:04.212] Right door reopening and storage compartment closing

Camera: the same vehicle-mounted fixed wide-angle camera, with its position, orientation and focal length relative to the vehicle body unchanged, and the stable in-car foreground persisting; the forward view from inside the vehicle has reopened.

The hood is closed; the right door opens again until about four point one seven seconds and then closes again, the storage box lid rotates upward and closes at about four point one three seconds, and the light-colored sheet inside does not move out.

### [00:04.212–00:04.421] Leaning in on the left side and second hood raise and lower

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the front/back occlusion by the door frame/steering wheel/hood remains continuous, and the black-framed tablet appears near the lower left.

The left door opens; the worker's segmented body leans in at about four point two five seconds, with the hand block and the tablet at the lower left, and withdraws at about four point three zero seconds, without sitting in the seat or touching the wheel. At the same time, the hood lifts for the second time and occludes the center of the windshield during the interval at about four point two five to four point three eight seconds on the full-video timeline; it lowers and closes at the end of the segment.

### [00:04.421–00:04.879] Left door still open, person withdraws

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the light frame/pillars/vehicle ahead and the person at the side are revealed again, and the same screen page is maintained.

The hood/compartment lid is closed while the left door is open; the proxy withdraws outside, and the rear light blocks of the vehicle ahead light up again near the end; the screen panel's zoning is unchanged.

### [00:04.879–00:05.255] Left door closes and vehicle ahead moves right

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the vehicle ahead gradually moves toward the exit on the right, and the people outside the window are still active.

The left door swings back quickly at about five point zero zero seconds and is closed at five point one three seconds; the vehicle ahead lights up at about five point one seven seconds and moves right, while the empty seat and closed lid are maintained.

### [00:05.255–00:05.422] Right door opens and closes once briefly

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the whole door's red frame and the mirror swing together, while the other interior parts stay stable.

The right door/frame/mirror opens from about five point two five to five point three zero seconds and closes from five point three four to five point three eight seconds, without using visibility toggling; the vehicle ahead moves right.

### [00:05.422–00:05.672] Right door makes two quick back-and-forth swings

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the vehicle ahead recedes to the right, and the exit roller-shutter wall and the shelves on both sides are gradually revealed.

The right door executes two sets: open at five point four two / close at five point four six, and open at five point five one / close at five point five five, closed at the end; the vehicle ahead leaves the straight-ahead position.

### [00:05.672–00:06.298] Both doors closed, facing the exit wall

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the roller shutter/openings on both sides/yellow railing/fire box are revealed, the right pillar and exit sign pass the right window, and the mirror retains a view of the light frame behind.

Both doors are closed, with the exit wall ahead; a short stop from about six point one three to six point two five seconds, while a segmented person in black on the left stands beside the platform with both hand blocks near the front of the body.

### [00:06.298–00:07.091] Steering wheel first turns counterclockwise to an angle

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; still facing the roller-shutter wall, the gear area in the top bar begins to brighten.

The fourth gear zone becomes warmer and brighter; the steering wheel turns counterclockwise with no hands, the thick silver spoke reaches the lower right and holds until nearly six point nine seconds, then begins to reverse; all doors and lids are closed.

### [00:07.091–00:08.967] First right turn

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the roller-shutter wall sweeps toward the left of the frame, the left roller shutter shifts into the side window, the light-frame inspection bay/silver-white car on the right appears from the front side and recedes, and the synchronized background in the near mirror changes with the turn.

The coarse wheel quickly turns in reverse and then returns to center; the vehicle follows a right arc into the side aisle, the fixed scenery outside the window sweeps left, and the coarse synchronized view within the mirror frame updates.

### [00:08.967–00:10.219] Straight driving along a short aisle

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the left roller shutter recedes up close, the right inspection frame exits; the green door/diagonally folded zone/identification block/bright window ahead grow larger, with yellow bollards in front of the wall.

The vehicle travels along the short aisle, and the functional zones ahead grow larger; the wheel/seat/pedals are not operated by anyone, and the constant screen panel is unchanged.

### [00:10.219–00:12.300] Second right turn into the long aisle

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the green door and gray wall sweep left, the row of vehicles on the right and the long aisle unfold to straight ahead, and the near wall pillar passes rapidly; still the same vehicle-mounted shot.

The coarse wheel ring turns sharply clockwise and then returns to center, and the vehicle turns right; by about eleven point seven to twelve seconds the long aisle is already visible, and the coarse vehicle blocks on the right recede.

### [00:12.300–00:16.000] Fast straight driving along the long aisle

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; the left wall pillars/mesh fence/cabinets recede, and the black-gray row of vehicles and red workstation frames on the right pass by; near objects show obvious speed, while the center of the distant aisle stays relatively stable.

The vehicle drives fast and straight with small wheel corrections; the coarse rows of vehicles/cabinets and edge lines on the left and right recede in sequence, and the near gray barrier gradually occludes the vehicle row on the right.

### [00:16.000–00:20.000] Passing through a narrower equipment section

Camera: the same fixed vehicle-mounted wide-angle camera, with its position, orientation, and focal length relative to the vehicle body unchanged; the stable interior foreground persists; tall gray cabinets/pipes/vertical panels on the right pass close by, while the gray equipment mesh structure/roller shutter/fire box on the left is continuous; the overhead beam lights, red and yellow pipes, and the background in the mirror change accordingly.

Coarse cabinets, pipes, panels, and the left-side equipment sweep past continuously; a few faceless segmented people stay in their original side positions, and the vehicle drives straight.

### [00:20.000–00:24.000] Open workstations and vehicle rows reappear

Camera: the same fixed wide-angle camera riding with the vehicle; its position, orientation, and focal length relative to the vehicle body do not change, and the stable in-car foreground persists; on the right, the hoarding gives way to an open bench frame/white car, then a red car's side passes close by the white car, while the tire stacks/rack cabinets on the left persist; the far aisle recedes in depth in the same direction.

Open coarse bench frames/car boxes and the coarse surface of a white curtain enter on the right, while the tire-column stacks/rack cabinets on the left remain. The ego vehicle moves forward quickly; the other vehicles are stationary.

### [00:24.000–00:28.900] Approaching the end door and the lifted vehicle

Camera: the same fixed wide-angle camera riding with the vehicle; its position, orientation, and focal length relative to the vehicle body do not change, and the stable in-car foreground persists; on the left, the white ladder rack/cabinet/fire-safety marking pass by; on the right, the tall inspection box/blue column/car/lift unfold, and the sectional door at the end with bright windows grows larger and larger.

A coarse lift holds a gray car up high; the black-and-red car block/tall inspection box beside it and the ladder rack on the left pass by in turn, and in the final stretch the wheel begins to turn noticeably.

### [00:28.900–00:30.030] Final state during the third right turn

Camera: the same fixed wide-angle camera riding with the vehicle; its position, orientation, and focal length relative to the vehicle body do not change, and the stable in-car foreground persists; the bright-windowed door wall ahead slides to the left, the side of a red car on the right and its black windows enlarge and pass through the right window, and a worker in a yellow vest is in the distance beside the door.

The ego vehicle makes its third right arc; the steering-wheel block quickly turns to a slant, and the coarse yellow-vested figure near the door remains; at the end it is still turning indoors and does not stop.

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
