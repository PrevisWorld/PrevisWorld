# CASE_ID: youtube_TcprcAiTdjg_i2v

## 1. Target result

Independently create an editable, replayable courtyard residence scene using **L2 basic geometric proxy clay models**, including architectural and furnishing proxies, two characters, carried objects, door-opening and stair-descent animation, continuous camera movement, basic materials and lighting, inspection and corrections, and the complete final video. The video rendered in this production is the final deliverable; there is no subsequent video-processing stage.

The scene is a two-story residence and its courtyard. No one is visible within the active image area at the opening: a narrow straight staircase on the left leads to a closed upper-level door, while three tall vertical windows and a continuous horizontal cornice beneath them occupy the center-right background. A man opens the door and emerges, carrying a travel bag low in his right hand. He pauses at the top of the stairs, turns his head to look around, looks down to check the steps, and then descends step by step. The camera continuously descends from a wide view of the upper building, tilts downward, and makes a slight lateral adjustment, gradually revealing two pointed-arch openings on the lower level, curtains, tables and chairs, potted plants, and the courtyard ground. A woman carrying an open laundry basket emerges from inside the right arch. After reaching the bottom of the staircase on the left, the man turns his head toward the woman on the right; they maintain separation in depth, with no physical contact or exchange of objects.

Represent all entities using boxes, spheres or ellipsoids, cylinders, cones, thin panels, and a small number of simple combinations. Preserve rough proportions, layout, necessary openings, occlusion, support, grips, and actions, without reproducing the appearance of specific real-world examples. Characters use featureless head forms, torso and pelvis blocks, segmented limbs, and hand and foot blocks; architecture and furnishings use large blocks and the minimum structure required by the events. Do not restore facial features, fingers, hair strands, clothing folds, decoration, detailed plants, or instance-specific materials for close-ups, visual appeal, easier recognition, or to make objects "look more real."

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**; all three-dimensional scenes in the final video and the delivered project must use Cycles.

The final output is 1280x720 at one hundred percent output scale, constant 30 fps, and 471 frames in total; the project frame range is frame 1 through frame 471, with a duration of 15.7 seconds. Frame 1 corresponds to zero seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid output frames if out of range. The final frame starts at 15.667 seconds, and the final state must be reached on that frame. Do not change the overall speed by relabeling the encoded frame rate, stretch the actions, or fill the duration with repeated still frames.

Preserve the equal-height black cinematic bars at the top and bottom of the input image, each approximately one eighth of the image height, with the courtyard image spanning the full width between them. The bars are fixed boundaries of the final video, not architectural entities; generate them procedurally rather than copying pixels from the input image.

The entire video is silent. Do not create dialogue, music, sound effects, or subtitles, and the final `scene.mp4` must have no audio track.

## 2. Reference roles

### Input boundaries and responsibilities

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not read observation history, other cases, or supplementary visual references.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and initial composition at second 0; subsequent actions, cinematography, and timing are specified in this document. The granularity of representation and appearance must follow the L2 requirements in this document. Do not use the input image to restore removed colors, textures, materials, lighting and shading, or detailed geometry, including facial features, fingers, clothing folds, hair strands, and decoration.

Use the input image to establish the rough proportions, perspective, occlusion, and composition among the left foreground wall, the narrow staircase and solid parapet, the closed door, the three upper-level windows, and the horizontal cornice beneath the windows. Lower-level spaces and furnishings not yet visible in the initial image must still be built as specified here and must not be omitted. Both characters must begin inside the building or outside the active image area; neither may stand on the staircase or in the courtyard prematurely.

All output frames, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, compositing input, or pack it into the project.

Entity identities remain consistent throughout the video. The travel bag is always held in the man's right hand, and the laundry basket always belongs to the woman. The door leaf and characters may move, and carried props move with the characters' carrying actions; the building, tables and chairs, potted plants, bucket, small stool, and other courtyard furnishings remain fixed and do not move with the camera or appear temporarily.

### Resources and tools

Use only procedural geometry and general-purpose tools. Do not search for or download models, textures, HDRIs, environment maps, material packs, videos, or supplementary visual references from the internet or external asset libraries, and do not obtain these resources through webpage screenshots, caches, third-party downloads, or external generation services. Scripts, projects, and inspection records created during production of this case may be used. Do not generate patterns or textures to restore removed appearance details.

Blender MCP may be used if available among the runtime tools, with the service name blender: `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to assist with viewport inspection. Full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only within this case's workspace and scene, and do not inspect other concurrent cases.

Ignore irrelevant overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, and do not cover their locations with blank blocks. Remove ordinary text, trademarks, and decorative patterns, including the small graphic on the travel bag; preserve only their supporting objects and motion relationships. Ignore sound, and do not infer additional visual facts from an audio track.

### Deliverables and checks

Save the following four deliverables in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can run independently to rebuild the delivered scene, including proxy modeling, materials, animation, camera, lighting, and rendering and encoding logic.
- `scene.blend`: A reopenable project containing the final animation, camera, Cycles materials and lighting, and necessary resources and caches, without dependencies on temporary files that will be deleted, and without the input image.
- `scene.mp4`: The complete animation actually rendered from the delivered project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene_manifest.json`: Contains five main fields. `SCENE_TITLE` records the title, `SCENE_SUMMARY` records a summary of the actual proxy scene and actions, `SHOT_PLAN` records shot timing and camera details, `ENTITY_MANIFEST` records the correspondence between coarse proxies and necessary components and actual object names in the project, and `KEY_EVENTS` records key event times and gripping, foot placement, contact, and support relationships. The contents must match the final project and video. Fields for removed appearance details are not required; do not enter unverified "passed" conclusions or add separate appearance attachments.

Place previews, temporary frames, and inspection materials in `/workspace/work/`. Depending on the purpose of each check, use numerical and animation evaluation, the viewport, Workbench, fast EEVEE, or representative Cycles frames to verify specifications, major states, geometry, composition, occlusion, grips, foot placement, and the final state. Consolidate corrections first, then recheck the affected parts; there is no need to re-render the entire video after every adjustment.

Use the necessary Cycles sample renders to cover the opening architecture, the man's platform pose, foot placement during descent, the reveal of the lower courtyard, the woman holding the basket, and the final state, confirming the L2 matte materials, auxiliary colors, basic lighting, and readability of forms in actual renders. There is no need to inspect removed fine textures, decoration, or detailed structures. Fast previews cannot replace confirmation of the final Cycles appearance, and the viewport cannot replace the final video. Save previews separately from final frames; the final video must not contain preview frames from other engines. Restore Cycles and the final specifications in this document before final saving and rendering.

Save `/workspace/work/render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Inspection records must state the actual purpose, time, scene version, engine, resolution and quality settings, findings, and corrections, distinguishing numerical checks from visual checks. Do not fabricate inspection counts or calculate or verify hashes. The environment record must state actual software versions, devices, actual rendering and encoding settings, execution evidence, random seeds, and the sources of resources created for this case; do not guess unknown information.

Reopen the final project and confirm that all three-dimensional scenes in the final video use Cycles, and that dimensions, timeline, animation evaluation, and resources are correct. Fully decode `scene.mp4` and verify H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 471 frames, timestamps, and a duration of 15.7 seconds, and use actual rendering records to confirm that no preview frames from other engines were included. Confirm that the source code can independently rebuild the scene and that the manifest matches the actual objects. Truthfully record incomplete, failed, or unconfirmed items in the completion record; do not treat the existence of files as a substitute for completion checks.

## 3. Must preserve

### Architecture and initial spatial proxies

- **Residence main structure and foreground wall:** Construct the two-story residence using wall panels, floor slabs, and necessary support blocks. A tall solid wall in the left foreground occupies a large part of the opening left side, occluding the outside of the staircase and part of the doorway; preserve a narrow open area near the top of the wall. Do not create grain, stains, cracks, masonry joints, or troweled surface relief on the walls.
- **Narrow straight staircase:** Located between the left wall and the solid sloping parapet on the right, continuously connecting the upper platform and the courtyard, without added turning landings or metal handrails. Steps must be solid treads that can actually support foot placement, retaining both treads and risers. Represent the right parapet with a thick wall block with a sloping top, extending slightly above the platform at the stair top and continuing down to the courtyard. Preserve the staircase width, passage clearance, wall occlusion, and the scale relationship between the character and the steps.
- **Upper-level door:** Located in a recessed wall to the left at the stair top. Preserve the relatively narrow, tall doorway, a thick doorframe, and a door panel that can rotate about an axis. It is closed at the opening, then opens outward toward the platform, revealing a dark doorway. Behind the door, provide only a shallow space sufficient for the man to emerge; do not add a room. Remove panel divisions, fine framing, and decoration; the door panel itself or a small coarse handle block may represent the location where the hand approaches the door, without restoring detailed hardware.
- **Three upper-level windows:** Arranged horizontally on the center-right main wall, preserving the count, proportions, spacing, and recesses of the three tall vertical rectangular windows. Represent them with coarse frames and darker inset panels; a central horizontal divider may be retained as a simple volumetric relationship. Remove decorative curved edges at the window tops, fine railings, vertical textures, and detailed window components, and do not add louvers.
- **Horizontal cornice beneath the windows:** Represent it with a continuous horizontal slab with actual thickness and projection, extending along the main wall and returning onto the right wall, preserving its height, projection, and role as the division between the upper and lower levels. Remove closely spaced brackets, small progressively recessed tiers, and other decorative subdivisions. Merge other nonfunctional projecting wall lines into the main wall mass rather than restoring decorative divisions.
- **Two lower-level pointed arches:** There must remain two adjacent openings, not three openings or semicircular arches. Use a few coarse segmented wall blocks or simple coarse curved surfaces to form the arch shoulders and pointed tops, preserving wall thickness, genuine passable openings, and the thick rectangular pier between the arches. The left arch is partially occluded by the stair parapet, and the right arch is in the center-right background. Provide only visible shallow spaces inside the arches, without adding new people or buildings farther inside.

### Lower courtyard and fixed furnishing proxies

- **Left arch area:** Represent the rear curtain with vertical thin panels or a few coarse curved surfaces, preserving only its hanging position, extent of drape, and occlusion, without folds or patterns. The horizontal rectangular table in front uses a tabletop and supports, and the tablecloth retains only coarse thin panels covering the tabletop and hanging edges. Represent the dark chair in front of the table using a seat panel, a back panel or a few horizontal bars, and legs. Combine the small cluster of objects at the rear of the tabletop into a single coarse block; retain only a simple thin-panel carrier for the image on the rear wall, without drawing its contents.
- **Right arch area:** Place coarse curtain panels on both inner sides, leaving a genuine central opening for the woman to pass through. Combine furniture deeper inside into a few fixed blocks; preserve only the coarse scale and occupied space of the tall vertical object and the small rectangular carrier on the wall, without internal structure, text, or images.
- **Hanging fabric panels:** Preserve the positions, lengths, widths, and occlusion extents of the vertically hanging fabric on the stair parapet facing the left arch, the narrower strip near the central pier, and the hanging fabric on the right wall. Use simple thin panels or coarse curved surfaces without restoring stripes, small patterns, or folded details.
- **Potted plants at the wall base:** Build a fixed group of potted plants at the central pier, on both sides of the right arch, and below the right wall, with approximately six distinguishable at different stages; plants occluded at the opening must also exist in advance and must not continually appear as the camera descends. Represent pots with truncated cones or cylinders, simplified rims, and soil surfaces, without detailed inner walls. Represent plants with a few stems and combinations of canopy blocks or coarse leaf panels of varying height, width, and density, preserving upright, low-growing, slender tall, and outward-spreading occupied forms. Do not model individual leaves or replace all plants with identical spheres.
- **Foreground potted plants at the stair bottom:** Also preserve two larger, primarily visible potted plants, maintaining their overlap and canopy spread into the courtyard; represent the directions and occlusion of the spreading plant with a few coarse panels or elongated ellipsoids, without small pinnate leaflets.
- **Bucket, small stool, and recessed ground area:** Represent the bucket near the stair bottom with a simplified open truncated cone, fixed beside a low base. The nearby small stool uses a low seat panel and the minimum support blocks; retain the rectangular ground recess or drainage area as a shallow recessed surface or coarse surface block. None participate in character actions.
- **Right-side chair group and round table:** Preserve the independent count, orientations, and relative positions of three chairs: the central chair faces the camera more directly, both side chairs angle inward, and the far-right chair may be partially out of frame. Use seat panels, back panels, coarse rod frames, and necessary legs; do not combine them into a sofa or create fine tube joints, fabric divisions, or patterns. Preserve a small round table between the chairs, represented with a circular tabletop and simplified supports.
- **Small right-side window and pipes:** Preserve the scale and position of the horizontal rectangular dark window on the right wall, represented with a coarse frame and a dark panel. The vertical pipe at the right edge of the image and the bent pipe on the lower left wall may be represented with a few coarse cylinders preserving their positions and routes, without connection details.
- **Courtyard ground:** Use a continuous walkable plane or thin slab, preserving the open passage area and connectivity between the stair bottom and the two arches. Remove paving joints, wear, and color-variation textures; do not turn it into grass, standing water, or a mirror-like surface.

### Two characters and carried-object proxies

**Man:**

Use rough normal adult proportions, with a stable body volume and auxiliary color that distinguish him from the woman. Represent him with a featureless head form, torso and pelvis blocks, segmented upper arms and forearms, thighs and lower legs, and hand and foot blocks. Remove facial-shape details, eyes, eyebrows, nose, mouth, beard, hair strands, collar, pockets, belt buckle, cuffs, fabric weave, and folds. Represent the top and long trousers only through coarse volumes or simple auxiliary-color divisions, without clothing layers.

Preserve the actions of exiting the door, establishing a stable stance, turning the head, looking down, descending the stairs, coming to a stop, and slight following movement of the shoulders and chest at the end. Express head direction through rotation of the head form, without relying on eyes or microexpressions. Stair descent must include alternating foot placement, coordinated hip, knee, and ankle movement, lowering of the center of gravity, and support transfer, rather than simply translating the entire character.

The travel bag is always carried low in the man's **right hand**, beside his right thigh to knee; when he faces forward at the opening, it is on the left side of the image. Represent the bag with a horizontal rectangular block or a simple combination of an ellipsoid and a box to express its broad, thick volume and blunt-cornered silhouette, not as a hard suitcase or backpack. Preserve the minimum coarse strap or rod connections for two handles, keeping the hand block in gripping contact with the handles, without requiring fingers. The bag swings slightly with his steps and settles after he stops; it must not pass through legs, walls, or steps, switch hands, or touch the ground. Remove logos, side graphics, decorative straps, stitching, and soft fold details.

**Woman:**

Use rough normal adult proportions, a featureless head form, torso and pelvis blocks, segmented limbs, and hand and foot blocks, distinguishing her from the man with a stable auxiliary color and persistent numbering. Preserve the coarse outer volumes of a long top and loose long trousers; scarf-like fabric that affects the body silhouette may be reduced to a few coarse thin panels that sway slightly with the body. Remove facial details, hairstyle details, patterns, clothing folds, cuffs, jewelry, and fine sandal structures; do not restore identity through details.

The laundry basket is an **open** carried object, not a closed water vessel. Represent it as a coarse rectangular container wider at the top and slightly tapered at the bottom, preserving its depth, thick rim, genuine top opening, and the minimum grip areas on both sides; remove molded recesses, mesh holes, or other plastic details. Represent a small amount of light-colored fabric inside the basket with one to a few coarse thin panels or simple blocks, without adding unknown objects.

The woman grips the upper rim or side grip areas in front of her body, with the basket hanging from in front of her waist and abdomen toward her knees. Keep the hand blocks in contact with the basket, which tilts and sways slightly while she walks. Later, its opening faces the camera more directly so that the interior and fabric are visible. When she briefly raises a hand to adjust the fabric, the other hand must continue to support the basket; preserve the process of fabric showing beside her hand or shoulder, then falling back and the basket being steadied again. Do not add putting down the basket, tossing fabric, or large swinging movements.

### Materials, lighting, and image relationships

Use only simple matte materials, stable auxiliary colors, and basic lighting. Walls, characters, bag, basket, fabric panels, and furnishings may be distinguished with a small number of neutral or low-saturation auxiliary colors; the original color scheme is not required. Colors must be assigned to the Base Color of materials actually used for Cycles rendering, not only to viewport display colors.

Use basic daytime lighting to make the steps, doorway, arch interiors, characters, and props readable, maintaining necessary tonal separation between darker interiors and walls. Do not reproduce the original sunlight direction, exposure, realistic shadow qualities, or photographic softening; do not create photorealistic metal, plastic highlights, reflections or refractions, complex textures, volumetric effects, depth of field, motion blur, or detailed fluid and cloth simulations. Do not use blur or excessive darkness to conceal interpenetration, grip errors, or incorrect foot placement.

## 4. Allowed reconstruction

Actual dimensions, stair count, character segment lengths, and animation paths may be determined from the rough proportions in the input image and this document, but the layout, relative sizes, and connectivity among the narrow straight staircase, upper-level door, three windows, two pointed arches, and courtyard furnishings must be preserved. Unseen back surfaces should only continue the geometry simply, without adding hidden interfaces, new rooms, new characters, or extra decoration.

Procedural geometry, simple rigs, constraints, and keyframes may be used to achieve the actions with the minimum necessary structure. Character joints, hand-object connections, container openings, door pivots, steps, and pointed-arch passages are structures required by the events and cannot be removed as part of clay model simplification. Use hand blocks for ordinary grips without adding complete fingers. Fabric panels may use a few coarse pieces for overall swaying and falling back, without simulating fine folds.

Use actual camera projection to check the opening composition and subsequent occlusion, leaving clearance for exiting the door, descending step by step, and carrying the bag and basket. Do not avoid collisions by changing the established layout, shrinking props, temporarily hiding obstacles, or allowing characters to pass through walls. The woman must transfer support when crossing the threshold, and the man must not slide, float, or skip multiple steps.

The camera must be an actual three-dimensional camera, using continuous descent, downward tilt, and slight lateral adjustment to change the composition. Maintain a single uninterrupted shot, without cuts, transitions, sudden zooms, or obvious shake. Do not substitute overall character scaling, incorrect translation, panning a crop of the image, or background cards for camera movement. Furnishings remain fixed throughout, and changes in their later visibility arise from the camera and occlusion relationships.

Do not add nods, raised hands, turns, pacing, or other new events as substitutes for removed expressions, materials, or details. Preserve the existing poses, head directions, pause durations, and action rhythm according to the sole timeline below.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Each segment is an action phase within the same shot, not a cut. All characters and props use the L2 coarse proxies described above, without adding detail in later close views.

### [00:00.000–00:01.000] Empty opening, door opens and the man appears

Establish the architectural rough proportions, entity positions, occlusion, poses, and composition of the first frame according to the input image: fixed black bars at the top and bottom, the large left foreground wall and narrow staircase occupying the left side, the door at the stair top closed, and three dark windows with a continuous horizontal cornice beneath them on the center-right. No characters are visible within the active image area. Do not copy materials, textures, or lighting and shading from the input image.

The camera is stationary, showing a wide view looking slightly upward at the upper-level wall. The door panel quickly swings outward toward the platform, revealing a dark doorway. The man's head form and upper body appear first, and then he steps over the threshold; his left hand block briefly approaches the door panel or coarse handle location, while the bag carried low in his right hand appears with him through the lower part of the doorway. Maintain partial occlusion of the body by the doorframe, without passing through the door panel.

### [00:01.000–00:01.900] Walk to the stair-top platform

The man finishes exiting and walks near the front edge of the platform, facing slightly toward the courtyard. His full body is readable at the stair top, with the bag hanging low from his right hand and his left hand naturally lowering after leaving the door. Both feet establish stable support on the platform, and his body briefly settles.

The door panel remains open behind him, and the doorway stays dark. The camera remains stationary, with architectural proportions and the initial composition unchanged.

### [00:01.900–00:04.200] Pause and look around on the platform

The man pauses at the stair top, first turning his head toward the courtyard on the right, then returning his head and looking down to inspect the staircase. Preserve head and neck rotation with slight shoulder follow-through, without pacing back and forth. His bag-carrying right arm remains mostly straight, and the bag gently settles after he stops, then stays steady.

The three windows, wall surface, and horizontal cornice remain visible, and the woman has not yet appeared within the active image area. The camera remains stationary. Do not add facial features or microexpressions, or add substitute actions.

### [00:04.200–00:05.000] Begin descending

The man shifts his weight onto the leading foot, keeps looking down, lifts the other foot toward the next step, and begins leaving the platform. Show the foot block landing on the tread, the knee bending, and the body lowering with the step; do not slide directly from the standing pose to the next position.

The bag resumes a small forward-and-back swing, and the left arm begins coordinating with the gait. At the end of this segment, the camera gently starts from rest, transitioning continuously into a descending follow.

### [00:05.000–00:07.500] Continuous descent, camera begins lowering

The man steadily descends the left staircase step by step with alternating foot placements, his upper body relatively upright and his head form occasionally lifting forward before looking down toward his feet again. His right hand holds the bag throughout, maintaining clearance between the bag and the adjacent wall.

The camera physically lowers slowly and tilts downward, with a slight adjustment to the right, making the background windows gradually move upward and leftward in the image while keeping the man on the left. The character gradually becomes larger as he approaches and the camera distance changes, without a sudden zoom.

Behind the man, the door panel gradually swings back toward the frame, then becomes occluded by position and composition; do not emphasize complete closure or add any new entry or exit events.

### [00:07.500–00:10.000] Lower pointed arches gradually emerge

The man continues descending step by step without stopping or skipping steps. His left hand block swings slightly and naturally, while the bag in his right hand swings beside his knee with his steps; express the gait through joint changes in segmented limbs, without creating sleeve or trouser-knee folds.

The camera continues descending and tilting downward, with the upper-level horizontal lines and windows gradually approaching the top of the active image area. Below, the pointed tops of the two arches appear first, followed by their shoulders, the central pier, and the darker interiors. The small horizontal window and vertical pipe on the right begin to enter the image.

All courtyard furnishings are revealed by the camera; they do not rise from underground or move into the scene.

### [00:10.000–00:11.500] Courtyard furnishings unfold, woman visible inside the arch

The man reaches the lower half of the staircase and continues approaching the left foreground, briefly turning his head form to the right before looking down at his feet again.

The camera continues descending, revealing the left arch's curtain panels, tabletop and coarse tablecloth panels, chair back, hanging fabric panels, and the upper parts of potted plants at the wall base. The woman and her laundry basket gradually become visible inside the right arch; she is still in the background passage, with her body partially occluded by the arch edge and curtain panels. The interior is generally dark, but her silhouette remains readable.

The woman must already exist inside the passage, rather than suddenly appearing in the next segment or emerging through a wall.

### [00:11.500–00:13.500] Woman walks out with basket, man approaches the final steps

The woman slowly moves forward out of the right arch, first crossing the threshold and then reaching the ground in front of the arch. Her segmented legs show foot placement and support transfer. The basket hangs toward her knees in front of her body, with both arms adjusting to maintain the grip; she briefly raises one hand block, exposing a coarse light-colored fabric panel beside her shoulder or hand, after which the fabric falls back and she steadies the basket again. During the adjustment, the other hand continuously supports the basket, which only tilts and sways slightly and does not intersect her body, the doorframe, or the curtain panels.

The man is still descending the left staircase step by step, with the bag in his right hand, and the two characters do not make contact.

The camera lowers to a height that shows the courtyard ground and more pot openings, and the bucket, low small stool, foreground potted plants, and right-side group of three chairs successively enter the active image area. The upper-level windows begin leaving through the top, and the background emphasis shifts to the two pointed arches.

### [00:13.500–00:14.700] Man steps onto the courtyard, woman stops near the front of the arch

The man completes the last few steps and approaches the left foreground, establishing foot support from the steps onto the courtyard ground. As he comes closer, his lower legs may gradually be cropped by the lower edge of the active image area, but must not disappear prematurely. The bag remains carried low, swinging somewhat more noticeably with the final two steps before settling.

The woman walks a short additional distance forward from the right arch opening, remaining in the center-right background rather than approaching the man's side. The basket is slightly tilted, making its opening and the light-colored fabric inside easier to see. The right-side chairs, round table, right-wall fabric panel, small window, plants at the wall base, and ground layout become fully revealed.

The camera approaches courtyard eye level, and its descent gradually slows. The man occupies the left foreground at a larger scale, while the woman's full body is in the center-right background. The sloping stair parapet remains a prominent architectural divider between them.

### [00:14.700–00:15.700] Man turns to look at the woman, camera settles

The man comes to a stop near the stair bottom, first looking slightly downward, then turning his head toward the woman on the right side of the image, with a small following movement of the shoulders and chest, without turning his back to the camera. As he settles, the bag in his right hand swings slightly outward, exposing more of its side volume, then gradually steadies; do not restore graphics or decorative straps on the bag.

The woman remains near the front of the right arch, with her head form directed toward the man and both hands steadying the slightly tilted open basket in front of her body. They maintain separation in depth, with no handshake, embrace, exchange of objects, putting down the bag, or putting down the basket.

After completing its descent and downward tilt, the camera comes smoothly to rest, without adding a cut. The final state retains the man in the left foreground, the woman in the center-right background, the two pointed arches, stair parapet, foreground potted plants, and right-side chair group. The man's lower legs may be partially outside the active image area, while the woman remains essentially fully visible. The final state is reached on frame 471, without extending the ending with still frames.

The entire video is silent, with no music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 15.7, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 471}
