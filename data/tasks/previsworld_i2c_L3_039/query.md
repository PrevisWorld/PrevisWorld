# CASE_ID: i2c_36143f4f519307762a54

## 1. Target result

Independently produce a 3D animation of assembling a two-tier side table inside a tool workshop. The formal target is **L3 detailed geometric clay model**: fully create the scene, character, furniture, tools, animation, camera, necessary checks and repairs, and final video. Preserve recognizable silhouettes, components, curved surfaces, major clothing folds, solid hair locks, facial features, palm and finger contact, assembly actions, and spatial depth; do not reduce these to a few boxes, cylinders, or basic proxies without facial features or fingers. Use simple matte materials, stable auxiliary colors, and basic lighting throughout. Do not reproduce the original precise colors, wood grain, carpet texture, printing, realistic glass, or metallic appearance, and do not restore these using the input image. The video rendered in this task is the final video, with no subsequent video processing stage.

There is only one adult man in the entire video, with short hair and glasses, wearing a crew-neck short-sleeved top, long trousers, and shoes, standing behind the workbench. He first straightens and tightens the last leg of an upside-down side table, briefly inspects it and tightens it again, then flips the connected table forward into its upright position. After setting it down securely, he takes a thin shelf board from the left and pushes it rightward into the lower position between the four legs. Finally, he straightens up, briefly gives a double thumbs-up to indicate completion, and lowers both arms. Use a fixed, elevated oblique downward-looking wide shot from in front of the workbench, in one continuous shot, with no cuts, dolly movement, pans, tilts, or focal length changes.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against these materials. Do not read other cases, additional visual references, or external ready-made assets. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and initial composition at second 0; subsequent actions, cinematography, and timing are specified by the text. Representation granularity and appearance follow this query's L3 requirements; do not use the input image to restore the removed colors, textures, materials, or lighting and shading. All output frames, including the first frame, must actually be rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project. Scripts, scenes, necessary resources, caches, renders, and inspection records generated independently during production of this case are allowed.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all 3D scenes for the final video and the delivered project must use Cycles. The final video is 1280x720 landscape, at one hundred percent output scale, constant 30 fps, frames 1 through 568. Frame 1 corresponds to second 0; time t corresponds to frame round(t x 30)+1, clamped to the first or last frame when outside the valid range. The start time of frame 568 is 18.900 seconds, and the actual playback length of 568 frames is 568/30 seconds; 18.933 seconds in the output specification is its representation to three decimal places. Schedule actions according to the seconds in the text. Do not change the pacing by relabeling the frame rate, changing the overall speed, stretching, or adding duplicate frames; the completed state must be reached before the last frame.

Ignore irrelevant overlays such as platform watermarks, account names, subsequently added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or substitute blank strips or color blocks to cover them. Do not transcribe clothing printing, brands, ordinary labels, or illegible small text; retain existing label carriers as specified in the text, without creating additional covers. Ignore sound, do not transcribe it or use it to supplement visual facts, and do not create dialogue, music, or sound effects. The final video must have no audio track.

Use only procedural geometry, simple materials, basic lighting, and general-purpose production tools. Downloading textures from the internet is prohibited, including color, normal, roughness, displacement, HDRI, environment maps, and material packs containing textures; do not obtain them indirectly through webpage screenshots, caches, or third-party services. Do not call external asset search, download, or generation services to obtain models, images, or additional references. Do not replace key structures with textures, external video, or detailed materials; necessary self-created resources and caches must be saved with the project.

## 2. Reference roles

The input image determines the initial geometry and composition and does not impose L4 appearance reproduction requirements. Reconstruct editable 3D objects with real thickness, continuous structures, and occlusion relationships, rather than merely arranging flat color patches from the image. Both sides of the tabletop, the four legs, foot ends, and board edges revealed during the table flip must belong to the same continuous geometry.

Independently complete modeling, character rigging, joint and finger animation, camera setup, L3 matte materials, basic lighting, checks and repairs, final rendering, and encoding, and save a replayable project. If the execution environment provides Blender MCP, its service name is blender; get_scene_info may be used to query this case's scene, execute_blender_code to create or modify the scene, animation, materials, and camera, and get_viewport_screenshot to assist viewport inspection. Full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Do not inspect other concurrent cases.

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete clay model video actually rendered through Cycles from the final delivered project and encoded as H.264, yuv420p, with no audio track, meeting the specified dimensions, frame rate, and frame count.
- `scene.blend`: Reopenable, retaining the final scene, animation, materials, lights, camera, and necessary self-created resources and caches, without depending on temporary files that will be deleted.
- `generated.py`: Complete Blender Python source code that can independently execute and rebuild the delivered scene. Animation and simulation must be replayable from the saved project or explicitly rebuildable from the source code, rather than working only in the current session.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the clay model scene title; SCENE_SUMMARY records a summary of the scene and actions actually completed; SHOT_PLAN records the shot time intervals and camera; ENTITY_MANIFEST records the mapping between entities and actual object names in the project; KEY_EVENTS records key event times and contact, connection, or support relationships. The manifest must agree with the final project and video, must not record removed wood grain, reflections, or cinematographic effects, must not contain unverified "passed" conclusions, and must not depend on separate appearance attachments.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. Choose the fastest effective inspection method for each issue: use numerical checks and animation evaluation to check specifications, connections, support, and contact; use the viewport, Workbench, fast EEVEE, or representative Cycles frames to check silhouettes, composition, occlusion, poses, and motion. Not all previews need to use Cycles, and the entire video need not be rerendered after every adjustment. After consolidated repairs, use necessary representative Cycles frames from the final project to confirm matte materials, actual auxiliary colors, basic lighting, and geometric readability before the formal Cycles render. Fast previews and viewport displays cannot substitute for the final video, and preview frames from other engines must not be mixed into it.

Checks must cover first-frame geometry and composition, hand contact during tightening, the table's near-vertical state, landing its feet after the flip, shelf insertion, and the completed state, as well as continuity at the transitions between actions. Record the purpose, time, scene version, engine, resolution and key quality settings, findings, and repairs for each check, distinguishing numerical checks from actual visual inspection. Do not repeat checks that provide no new information, do not set a fixed number of review rounds, and do not compute or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record actual software versions, the actual rendering device, execution and render/encoding configurations, actual random seeds, sources of self-created resources, and verifiable execution evidence; do not guess unknown hardware or unverified results. Restore Cycles and all formal specifications before final saving and rendering. Before completion, reopen the final project and verify the version, Cycles, dimensions, output scale, frame rate, camera, and animation; fully decode `scene.mp4` and verify H.264, yuv420p, no audio track, 568 frames, constant 30 fps, timestamps, and duration, and confirm from actual rendering records that no preview frames from other engines were mixed in. The source code must be executable to rebuild the scene, and the manifest must be updated accordingly. Record failures, limitations, and unconfirmed items honestly; do not mark incomplete work as complete.

## 3. Must preserve

### Room, spatial relationships, and initial composition

The setting is a long, narrow indoor tool workshop. A large rectangular workbench occupies the center through the foreground, with the man standing behind it; the upside-down side table occupies the center-right of the workbench, and the separate thin shelf board lies flat on the left. The left part of the back wall has a broad window with blinds, and the right part has a closed door. On the left side of the image are a large whiteboard, a tripod equipment stand, and hanging cables; an equipment housing cropped by the frame is at the lower-left corner. A trash bin is at the base of the back wall toward the left. The right wall has multiple long shelves extending toward the foreground, with tools and cables on the lower working shelf. These objects remain in their original positions throughout; do not remove background furnishings to accommodate the character's actions.

Retain the walls' panel structure, visible vertical seams, horizontal divisions, and skirting boards along the wall base, using light gray matte wall surfaces and slightly darker skirting zones. Retain the continuous carpeted floor area, represented by a medium gray matte surface, without dense speckles, fibers, or fabric texture. The right shelves and left equipment stand create clear front-to-back perspective; preserve the room scale and screen occupancy of the input image. Do not add unsupported decoration to the ceiling or offscreen space.

The workbench top is a broad rectangular board that is thin but has real thickness, with an almost horizontal front edge and side edges converging backward in perspective. Beneath it are sturdy supports, crossbeams, and broad foot bases, with a clearly visible front transverse connecting beam and supports on both sides resting on the floor. Retain the top's edge thickness, support connections, and under-bench space, distinguishing a light gray top from dark gray supports; metallic reflections or source-image shadows are not required. The workbench remains stationary throughout.

### Geometry and action capabilities of the sole character

The character is an adult man with a slim-to-average build, natural human head-to-body proportions, and reasonable body structure. His short hair is slightly fluffy on top, with natural locks at the front and a sideways direction, represented by groups of solid hair locks rather than a smooth helmet or individually modeled hair strands. Preserve the facial outline, eyes, nose, mouth, ears, and the gaze and expression changes required for the actions; there is no obvious beard, and skin microdetail is not required.

Preserve the glasses' thin frame, near-rectangular lens outlines, temples, and wearing position. Use only functionally simplified transparency for the lenses to keep the eyes visible. Refraction, reflections, and realistic glass appearance are not required, and opaque white plates must not cover the eyes.

The crew-neck short-sleeved top retains its neckline, sleeve openings, hem, and major folds at the shoulders, armpits, waist, and abdomen; remove the chest lettering and sleeve markings without adding blank patches or masking strips. The long trousers retain their legs, major bends, and drape, and the shoes retain their upper and sole outlines. Distinguish the top, trousers, shoes, and skin with stable light gray, dark gray, and intermediate gray matte zones, without matching the original red color scheme or cotton appearance. Even when most of the trouser legs and shoes are hidden by the workbench, maintain correct hip-knee-ankle relationships and ground support; do not leave the character floating behind the bench.

Initially, the man stands near the center behind the table, leaning toward the leg to be installed at the image's front-left corner, with his head lowered to look at the connection. His right arm is on the left side of the image, with his right hand gripping a higher part of the uninstalled leg; his left arm reaches across the front of his body toward the lower connection, with his left hand supporting the lower part of the leg post and aligning it with the corner. Preserve shoulders, elbows, wrists, palm surfaces, opposing thumb grips, wrapping of the remaining fingers, and bent finger joints. Leaning must be achieved through coordinated torso and joint motion, not merely translation of the whole body.

During tightening, show wrist rotation, regripping with both hands, and coordinated forearm motion; when flipping the table, both hands grasp opposite tabletop edges, palms and fingers adjust to the load, and elbow and torso poses change with the weight; when picking up and pushing the board, both hands actually support its edges. Sideways body movement must include weight shifts and reasonable foot placement, not sliding. Major clothing folds undergo necessary deformation with the pose; realistic cloth micromotion is not required.

### Side table, four legs, and separate shelf board

The side table is a simple rectangular table without drawers or a backrest. The tabletop's long side runs horizontally, with a length-to-width ratio of approximately one and a half, and its thickness is noticeably greater than that of the separate shelf board. Use a uniform, stable light gray matte material for the tabletop, leg posts, and shelf board; small grayscale differences may distinguish the table from the workbench. Remove wood grain, grain-aligned color bands, knots, distressing, smooth gloss, and broad bright areas; do not use material textures in place of board edges and structure.

Initially, the tabletop lies flat upside down at the center-right of the workbench. Its underside retains a large rectangular surface and a subtle frame-like layering formed by thicker perimeter edges; after flipping upright, the upper surface is continuous and flat, with a clear thick front edge. It is always the same solid object; do not create another table. The structure and thickness on both sides of the tabletop remain continuous throughout the flip.

The four table legs are slender, nearly square in cross-section, with slightly rounded edges. They are straight legs, not thick cylinders or tapered carved legs. Their length is of the same order as the tabletop's short side. Retain the visible outlines of rounded end faces or foot pads at their free ends; these change orientation with the entire table during the flip and must not disappear. Represent the few visible small holes or fastening points on the sides of the leg posts with simple recessed holes or local geometry, without expanding them into dense screw decoration.

Initially, three legs are already connected at the rear-left, rear-right, and front-right corners as seen in the image and point upward. The fourth is at the image's front-left corner, with its lower end against the tabletop corner and its shaft leaning toward the upper-left of the image, held by both of the man's hands. Only this leg remains to be straightened and tightened; do not have all four legs upright in advance, or add a fifth leg. Corner terms such as front-left and front-right refer to the table as seen by the fixed camera, not to the character's own left and right.

After straightening, the fourth leg is always twisted about its own long axis at the same corner, without the connection drifting or separating from the tabletop, and without rotating the whole table along with it. Once connected, the tabletop and all four legs flip as a firmly connected whole and must not come apart. After flipping upright, all four feet ultimately rest on the workbench, not the room floor; the table remains at the center-right of the workbench.

The separate shelf board is a thin, flat rectangular board with real thickness. Initially, it lies on the left side of the workbench, with its long direction extending front to back; its end nearest the camera and its left side extend slightly beyond the workbench edges. Its length is close to the side table's long side, its width fits the internal clearance between the four legs, and its thickness is less than the tabletop's; it must not become a thicknessless sheet of paper. The shelf board remains stationary while the table is flipped and is picked up by the man only after the table is set down securely.

For insertion, the shelf board becomes horizontal, with its long direction adjusted to left-right, entering rightward between the two legs on the table's left side. The right end enters first, and the exposed length of the left end decreases continuously. Board edges must not pass through leg posts, and the board must not jump directly to its completed position. Ultimately, it forms a lower plane between the four legs, below half the leg height and still separated from the workbench top by a gap, leaving a larger open storage space above. Support and alignment must be valid, without inventing complex hidden catches or internal mechanisms.

### Back wall and left-side equipment

Retain the broad back-wall window's narrow frame, densely and evenly arranged horizontal blind slats, and their layering. The blinds cover almost the entire window, with no clear outdoor view. Retain the thin pull cord and small end piece on the window's right side, and the narrow lower frame. Distinguish the window frame and blinds with different grayscale matte materials; reflections are not required, and a single unstructured flat board must not replace the blinds.

The door is a tall, narrow, flat door leaf with a retained frame. At mid-height on its left side are a small mounting plate and horizontal handle, and small visible hinges are on the right edge; retain the broad rectangular ventilation grille in the lower part and its internal horizontal slats. Use simple matte grayscale zones for the door, frame, handle, and grille, without requiring the original dark red or metallic appearance, and remove nonfunctional dot-like marks on the door. The door remains closed throughout; do not add space outside the door or a door-opening event.

The large whiteboard on the left wall retains its thin frame, bottom tray, and largely blank board surface, without adding graphics or text. Retain the horizontal cable channel, outlets, and other small electrical components on the wall below, including their connection relationships with the wall panels.

The tripod equipment stand stands on the left-side floor, with slender legs spreading in three directions. Retain telescoping sections, central diagonal braces, the upper head, a horizontal rectangular device, and a short horizontal handle beside it. Retain the thin cables hanging from above, bending and crossing, continuing below toward the power strip on the left-side floor and nearby wiring; do not make the cables thick solid columns. Use dark gray matte materials for the stand, device, and cables; tiny glowing points are not required.

Only part of the equipment housing at the lower-left corner is in frame. Retain its visible top strip-shaped ventilation structure, housing edges, and existing small label carrier, without guessing the label text or requiring tiny indicator lights. Do not infer a complete offscreen structure.

The trash bin at the back-wall base on the left, below the window, is a small rectangular container with a rounded rim and a garbage bag visible inside. Retain the opening, container thickness, and major folds at the bag opening, using grayscale differences between inner and outer layers, without detailed plastic creases. Keep the bin behind and to the man's left, rather than moving it to the foreground.

### Right-wall shelves and tools

The long shelves on the right are supported by repeated vertical slotted rails and brackets, extending from the background toward the right foreground and creating clear repeated layers and perspective convergence; portions near the top of the frame and lower-right are cropped. Preserve the number of shelves, spacing, narrow thick edges, slotted rails, and visible supports according to the input image; do not turn the entire wall into a flat background. The upper shelves are mostly empty, while the broad lower working shelf holds tools.

Toward the back, retain a cardboard box and a smaller box-shaped object, a diagonally placed handle-shaped tool, and a small cylindrical container beside it. Retain the cardboard box's boundaries and main seams, without paper texture, packaging printing, or label content.

In the middle, retain a cordless drill lying down: its drill end points toward the left side of the image, and its body, grip, and substantial battery base each have clear volume and connection relationships. Use a few grayscale tones or low-saturation auxiliary colors to distinguish the body, grip, and battery zones, without matching the original green-and-black color scheme or adding brand text or realistic metal surfaces.

Farther forward, retain the separately placed hand tools: ring-handled scissors, a handle-shaped tool, a tool with a slender shaft and handle, a long-handled tool, and a slender strip-shaped tool. Reconstruct each according to its visible ring-handle openings, shaft thickness, handle outlines, length, orientation, and independent placement; do not combine them into one lump of uniform geometry. A few stable grayscale tones or low-saturation auxiliary colors may help distinguish them, but do not restore the original exact colors.

At the lower-right, retain the cable coiled into multiple loops and its visible connectors, small plugs, or label carriers. The coils must have actual height variation and overlap, retaining front-to-back occlusion rather than being represented by line-texture maps. For the cropped object at the extreme lower-right, retain only its visible boundary without inventing its complete identity. None of the tools are picked up by the character at any time, but they still need recognizable specific structures and layered placement.

### Camera and clay model rendering

The camera is high in front of the workbench, looking obliquely downward, and always includes the man's upper body, the workbench and supports, the side table, the left-side equipment, and the right-side shelves. The opening framing matches the input image's broad wide shot, subject positions, occlusions, and room perspective. The character is centered toward the back, the workbench occupies the middle-lower area, and the right-side shelves form a large diagonal boundary. Camera position, orientation, focal length, and framing remain unchanged throughout; do not use camera tracking to hide object-motion errors.

Use primarily simple matte materials in white, light gray, medium gray, and dark gray, with a few stable low-saturation auxiliary colors when necessary to distinguish neighboring objects. Auxiliary colors must be set in the Base Color of the materials actually used for Cycles rendering, not only in viewport display colors. All surface zones remain stable without reproducing the input image's exact color scheme.

Use stable basic lighting to make the character, board edges, leg posts, palms and fingers, shelves, tools, and contact relationships readable; matching the source image's warm/cool balance, exposure, reflections, or shadows is not required. PBR appearance, realistic reflection and refraction, volumetrics, emission illuminating the environment, depth of field, and motion blur are not required; blur must not reduce contact readability. No additional visible light fixtures, dramatic spotlights, or colored rim lighting are needed.

## 4. Allowed reconstruction

You may choose modeling, rigging, and joint-control methods based on the initial geometry constrained by the input image and the descriptions here, and independently plan continuous motion paths consistent with human ranges of motion, table dimensions, and clearance between the legs. The character must have bendable fingers, necessary facial features, solid hair locks, and natural major folds; furniture and tools must have the components, thicknesses, openings, and connections described above, without degrading into simple segmented proxies.

For back surfaces and occluded parts not shown in the image, create only the minimum reasonable geometric continuation needed to maintain silhouettes, thickness, and actions. Do not infer hidden structures or invent new subjects, rooms, drawers, key hidden interfaces, complex hardware, or additional assembly steps. Do not guess text on labels or small markings; existing actual label carriers may be retained without adding masking color blocks.

Simple internal supports that do not affect known visible structures may be used to establish shelf-board contact, but the board must not float, pass through legs, or attach by unexplained attraction, and unknown supports must not be described as complex catches or mechanisms.

Minor adjustments to regrip positions, center of gravity, and elbow/wrist transitions are allowed for physical plausibility, but do not change the number of people, the four-leg count, the initial state with three legs already installed, the corner of the leg to be installed, the shelf board's initial position, the assembly order, the forward flip into the upright position, or the left-to-right shelf insertion direction. Do not reduce the background tools, or substitute increased polygon counts, smooth surfaces, or unsupported decoration for necessary geometry. Do not reconstruct textures, printing, original colors, realistic materials, or cinematographic effects removed at this level.

## 5. Shot plan and sound requirements

The entire video is a single fixed, elevated oblique downward-looking wide shot. The following segments are continuous actions within the same shot, not cuts; each segment's end state flows continuously into the next. The room, workbench, equipment, and tools remain stationary throughout, and matte material zones and basic lighting remain stable.

### [00:00.000–00:00.338] Quickly straighten the last leg from its tilted state

The first frame is rendered from an actual 3D scene, with the character pose, entity counts, geometric proportions, furnishing layout, and composition consistent with the input image, and appearance following the L3 clay model requirements here. The man leans forward with his head lowered, his right hand gripping a higher part of the front-left leg to be installed and his left hand supporting it near the tabletop corner. The connection end remains at the front-left corner as he quickly brings the leg's free end from the upper-left of the image to a vertical position.

The other three legs remain upright and connected to the upside-down tabletop, and the shelf board on the left remains completely stationary. After straightening, both hands gather on the same leg post, with palms and fingers maintaining wrapping and opposing grips, immediately transitioning into tightening.

### [00:00.338–00:06.857] Continuously regrip with both hands to tighten

The man keeps looking at the front-left corner connection, maintaining a slight forward lean. Both hands rapidly and repeatedly regrip around the vertical leg post, showing wrist rotation about the leg's long axis, releasing and grasping again, and coordinated forearm motion; one hand stabilizes the leg while the other rotates it, alternating as needed. The fingers release and reestablish contact with each regrip, and the leg post gradually tightens at the corner without large swaying or separation from the tabletop.

The shoulders and elbows move slightly up and down with the action, and the top's major folds change with torso and arm poses. The tabletop, the other three legs, and the separate shelf board stay in place, and the camera remains unchanged.

### [00:06.857–00:07.600] Release the leg and inspect the table

The man releases the just-tightened leg, straightens slightly, and returns toward the center behind the table. Both hands move to support edges on either side of the table near its rear edge, and he lowers his head to inspect the state of the four legs and tabletop. The table remains upside down and lying flat, with all four legs pointing up; do not flip the table early in this segment. After the brief inspection, he leans toward the front-left corner again.

### [00:07.600–00:09.222] Return to the same leg for additional tightening

The man leans forward again, grips the front-left leg with both hands, and quickly performs another round of tightening and regripping, retaining the same leg-post identity and corner as in the previous round. After finishing, he releases it and moves both hands to opposite table edges to prepare to lift. The shelf board remains separate on the left.

### [00:09.222–00:10.481] Grasp the table edges, lift, and flip to near vertical

The man firmly grasps both sides of the table, lifts the edge nearest himself, and briskly flips the upside-down table toward the camera. The tabletop and four legs move as a connected whole and must not separate. The tabletop turns from horizontal to nearly vertical, with its large rectangular underside facing the camera, and the leg posts gradually change from pointing upward to pointing forward, revealing rounded foot ends or foot pads at their free ends.

The flip takes place above the workbench, with brief transitional contact against the front table edge or leg ends allowed, but without penetrating the workbench top. The man's arms spread outward and rise, his body straightens with the weight, and palm/finger grips and load-bearing relationships remain readable.

### [00:10.481–00:11.833] Continue past vertical as the four legs turn downward

After passing through a near-vertical pose, the table continues flipping forward into its upright position. The man adjusts the supporting positions of both hands and bends moderately, controlling the tabletop as it gradually turns from facing the camera to having its upper surface facing up and all four legs pointing down. The four legs remain rigidly connected to the tabletop, with foot ends and structures on both sides of the tabletop rotating with the whole.

The rotating tabletop briefly obscures the man's abdomen and parts of his arms through actual occlusion by the table geometry, not by hiding the character. Near the end of this segment, the side table is essentially upright, with all four feet approaching the workbench, while the thin shelf board on the left remains stationary in its original position.

### [00:11.833–00:12.060] Set all four feet securely on the workbench

With both hands still supporting the table edges, the man gently sets the upright side table down at the center-right of the workbench. All four feet establish stable contact, the tabletop returns to horizontal, and its upper surface, thick front edge, and open space beneath it are clearly visible. The table does not bounce, slide off, or land on the room floor. The man releases it only after it is secure.

### [00:12.060–00:13.185] Move left and pick up the separate shelf board

The man quickly moves from the center behind the table toward the left side of the image, turns his head toward the thin shelf board, bends, and reaches to grasp two of its edges. He first raises one side of the shelf board off the workbench, then supports it with both hands and lifts it completely, changing its surface from the original flat pose to a visibly tilted one.

During pickup, the board edges successively lose contact with the workbench; the entire board must not float unsupported. The body movement includes reasonable foot placement and weight shifts. The upright side table remains stable with unchanged four-foot contact, and the man does not touch the tools on the right.

### [00:13.185–00:13.951] Turn the board horizontal and align its right end with the gap between the left legs

From a position behind and to the left of the table, the man quickly adjusts both hands, turning the tilted shelf board horizontal and aligning its long direction left-right. He sends its right end toward the gap between the two legs on the upright table's left side, with a long portion of the left end still extending outside the table.

The board surface is below the upper tabletop, near its final lower-tier height. The hands respectively support the outer board edge and a position closer to the right end, with clear palm/finger contact against the board edges. Maintain the board's real thickness, horizontal pose, and clearance between the legs; do not suddenly scale it to fit the opening.

### [00:13.951–00:16.789] Continuously push the board into the lower tier from left to right

The man continuously pushes the shelf board rightward, with the right end entering the interior enclosed by the four legs first, followed by most of the board sliding beneath the upper tabletop. The exposed length of the left end decreases continuously, making the process from outside to inside the table clearly visible; the board must not appear directly in its final position.

He gradually leans forward, bringing his head and gaze close to the table's side to inspect height and alignment, with one hand continuing to push the exposed left end and the other guiding the board edge. The board does not pass through the left leg posts or intersect the upper tabletop, and the table does not drift as a whole with the pushing motion. Preserve front-to-back layering and actual occlusion between the upper tabletop, leg posts, internal shelf board, and exposed board end. Basic lighting must keep board edges and hand contact readable; reproducing wood colors or projected shadow effects is not required.

### [00:16.789–00:17.734] Lean forward to complete the final alignment

The shelf board is now between the four legs, and the man remains leaning behind and to the left of the table, looking beneath the tabletop. Both hands make brief small pushes and adjustments at the board edge and table side. The lower shelf board reaches a stable horizontal position with a reasonable support relationship to the four legs, a neatly aligned front edge, and a remaining gap above the workbench top.

The upper tabletop, four legs, and workbench remain stationary. Once finished, both hands stop supporting the shelf board; do not add tapping, screw installation, or tool-pickup steps.

### [00:17.734–00:18.933] Straighten up, signal completion, and lower both arms to finish

The man quickly straightens, remaining behind the side table. His expression shifts from focused to slightly satisfied, conveyed through necessary changes to the eyes, mouth, and facial outline, without adding realistic micro-acting. He briefly gives a double thumbs-up in front of his chest to indicate completion: both thumbs extend upward while the other fingers curl inward. He then lowers both arms, returning them to his sides and drawing them slightly backward, rather than holding the pose through the end. The arms-lowered state is reached before the last frame.

The completed two-tier side table remains at the center-right of the workbench, with all four feet stable and the lower shelf fully in place; the workbench area on the left where the shelf board originally lay is now clear. End with the same fixed wide shot, stable clay model materials, basic lighting, and room furnishings, without moving closer, fading out, or adding captions or a completion icon.

Sound requirements: The entire video is silent. Do not create music, dialogue, sound effects, or any audio track.

Output specification:
{"audio": "silent", "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "duration_seconds": 18.933, "end_frame": 568, "fps": 30.0, "height": 720, "orientation": "landscape", "shot_structure": "single", "width": 1280}
