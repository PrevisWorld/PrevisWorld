CASE_ID: youtube_q4qlnSi2m7Q_i2v  
Target level: L2 Basic geometric proxy clay model

## 1. Target result

Independently produce a 3D basic geometric proxy animation of off-road driving through a muddy gully in a leafless woodland: a long, narrow, open, high-clearance four-wheel tube-frame off-road vehicle, carrying the only visible driver, climbs a steep slope from the shallow muddy ditch in the foreground with its nose raised high. All four wheels rotate continuously and disturb the soil at their contact points, while the left and right suspension alternately compresses and extends over surfaces at different heights. A UTV is parked in a fixed position behind the thick tree trunks at the top of the slope; another UTV travels leftward in the distance; a third, longer UTV subsequently enters from the right and passes leftward along the road at the top of the slope. The entire video is a single continuous shot. The camera stays in its original position beside the ditch, looking slightly upward, with only slight handheld drift and an upward framing adjustment.

The target is an **L2 basic geometric proxy clay model**, not a reproduction of the specific appearance or a low-poly model preserving detailed contours. Use boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations to represent the terrain, vehicles, segmented driver, and vegetation. Preserve subject counts, coarse proportions, open spaces, contact and support, motion phases, occlusion, and composition. Do not reproduce the original image's colors, textures, materials, fine geometry, or photographic appearance. Do not restore facial features, fingers, clothing folds, hair strands, tire tread, coil springs, decoration, or mechanical details for the sake of close-ups, recognizability, attractiveness, or making things "look more like the real object."

Complete the editable proxy scene, driver joint animation, vehicle motion and suspension, camera, coarse geometric soil spray effects, necessary checks and repairs, and the complete final video. This production render is the final video; there is no subsequent video post-processing stage.

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the clay model video**. All 3D imagery in the final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to make entity identity, volume, and contact relationships readable; auxiliary colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Original colors, realistic metal or rubber, reflection and refraction, complex textures, volumetric scattering, depth of field, motion blur, and detailed fluid simulation are not required.

The production specification is 1280x720, 100% output scale, constant 30 fps, 3.8 seconds, totaling 114 frames; the project range is frame 1 through frame 114. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t x 30)+1, clamped to the valid project range. The start time of the last frame is 113/30 seconds, approximately 3.767 seconds, and the required ending state must be reached by the last frame. Do not change the overall speed, stretch the action, only modify the encoding frame rate, or round off the ending duration.

Remove ordinary text, logos, vehicle-side graphics, and decorative markings. Ignore irrelevant overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not create substitute occluders. Ignore sound and do not infer off-screen events from it; the final video must have no audio track.

Use only procedural geometry, simple materials, basic lighting, and scripts written specifically for this case. Do not obtain models, textures, HDRIs, environment images, videos, or supplementary visual references from external assets, websites, or generation services, including indirect acquisition through screenshots, caches, or similar means. Save self-created resources and necessary caches with the project and document their sources.

Deliver in `/workspace/exports/`:

- `scene.mp4`: A video of all 114 frames actually rendered in full from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable project retaining the production proxy scene, animation, materials, lights, camera, and necessary self-created resources and caches, without depending on temporary files that no longer exist.
- `generated.py`: Complete Blender Python source code that can run independently and rebuild the delivered scene.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the final proxy scene and action; SHOT_PLAN records the actual shot time intervals and camera; ENTITY_MANIFEST records entity IDs and the mapping of coarse proxies and necessary components to actual object names in the project; KEY_EVENTS records key event times and contact and support relationships. The contents must match the final project and video. Deleted appearance fields are not required, and unverified "pass" conclusions must not be entered.

Place previews, temporary frames, and inspection records in `/workspace/work/`.

## 2. Reference roles

The executor receives only this query and the single input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not be asked to view, preserve, or compare against those materials. Do not read, search for, or request other cases, design observations, additional scene descriptions, or supplementary visual materials. Scripts, projects, resources, renders, and inspection records generated during production of this case may be read; actual working-directory mappings are provided by the execution context.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified by this document. Representation granularity and appearance must follow this document's L2 requirements. Do not use the input image as a reason to restore deleted colors, textures, materials, lighting and shading, or fine geometry, including facial features, fingers, clothing folds, hair strands, decoration, tire tread, and mechanical details.

**All output frames, including the first frame, must be actually rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, and do not pack it into the project.**

In the first frame, keep the main vehicle toward the lower left of center, with its nose pointing uphill and away from the camera, and the downhill-end tires partially cropped by the bottom edge of the frame. The thick tree trunks at the top of the slope, the parked UTV behind them, the erosion gully on the right, and the distant road must have corresponding projected positions and occlusion. The small cropped vehicle silhouette at the far left edge belongs to the same UTV that subsequently travels leftward; do not add another vehicle.

The equal-width black side borders in the input image are part of the framing relationship, not scene entities. Preserve that framing relationship within the specified 1280x720 output frame; the black borders must not be 3D objects and must not be used to conceal scene areas that should be reconstructed. Do not use the content of the input image in output compositing.

For backs and interiors not shown in the input image, use only simple geometric continuations needed for support, motion, and occlusion. Do not invent important interfaces, additional subjects, or complex hidden structures. Lines or markings in the input image must not be turned into new scene entities or subject movement routes; all subsequent camera movement in this case must follow Section 5, with no additional trajectory constraints.

## 3. Must preserve

### Site, terrain, and vegetation proxies

The site is a muddy gully and earthen slope in a deciduous, leafless woodland, not a desert, lawn, or flat racetrack. Express the layout with coarse terrain blocks, low-segment slopes, and a small number of irregular blocks:

- The lowest foreground area contains shallow muddy water and wet silt. Represent the muddy water with an opaque matte surface or thin block, preserving its low-lying position and the process of the tires leaving this area; water reflections or realistic turbid materials are not required.
- The center is a distinctly raised, steep, uneven gully-bank climbing face, connecting above to gentler ground at the top of the slope and then to a transverse road. Preserve longitudinal wheel ruts, contact surfaces at different heights on the left and right, and the main slope breaks; do not merge the terrain on both sides into one smooth inclined slab.
- A deeper erosion gully lies at center-right, extending from beside the main vehicle toward the upper right. Represent the gully opening with an actual depression and a few coarse soil lips and collapsed notches; do not replace its depth and traversable boundaries with flat color patches. The main vehicle climbs along the narrower central climbing strip, with its right wheels close to the gully edge and its left and right wheels not always at the same height.
- Consolidate ground leaves, twigs, dry grass, and dead stalks into a small number of ground placeholder blocks and coarse rod clusters. Do not reconstruct them leaf by leaf or stalk by stalk, and do not create textures or a uniform noise surface. Preserve their main distribution, occlusion, and relationship to the road and climbing strip.
- Represent the long, thin forked branch lying across the left slope and the thicker diagonal branch extending down-left from near the trees at the top of the slope with a few fixed coarse rods each. Preserve their positions, orientations, and projected relationships; they must not move with the vehicles. Simplify grass stalks and small shrubs along the right slope edge into sparse rod clusters or canopy blocks; remove fine leaves, seed heads, and decorative branching.
- Represent the group of closely spaced thick tree trunks slightly left of center at the top of the slope with combined cylinders, preserving the visible count, spacing, thickness, and occlusion extent shown in the input image. Combine the uneven mound at their roots and vegetation into coarse blocks. The thick trunks continuously obscure most of the parked UTV and serve as a stable spatial reference to the left of the main vehicle's endpoint; do not create bark textures.
- Represent the background leafless woodland and shrubs with unevenly distributed groups of coarse rods and distant large blocks, preserving depth layers and the open road area while removing fine branches and individual plant appearances. Preserve the visible extent of sky at the top of the frame without reproducing sky color, thin clouds, or atmospheric lighting.
- The road at the top of the slope extends laterally and is clearer on the right. Keep the road connected to the central slope exit, with background vehicles driving on it; do not turn the road into a closed barrier or let vehicles pass through tree trunks.

### Main vehicle V0: Open four-wheel tube-frame proxy

The main vehicle remains the same vehicle throughout: long and narrow, with high ground clearance, a wheel track distinctly wider than the narrow cockpit, and a long exposed chassis span between the front and rear axles. Its nose always faces the top of the slope, and the camera mainly sees the downhill-facing end, cockpit, and chassis. In the first frame it pitches sharply upward, with the front wheels high and rear wheels low, but it is not a completely vertical rigid column.

Represent it with the following coarse structures:

- A few body blocks and thin plates: preserve the coarse volumes and positions of the higher cover at the uphill end and the wide, flat transverse panel at the downhill end. Remove detailed curved surfaces, bevels, notches, markings, original colors, and paint finishes.
- Necessary cylindrical frame rods: represent the inclined rectangular top frame, the crossbar above the driver, the frames on both sides of the cockpit, and connections to the front and rear chassis. Preserve an actually open cockpit, necessary rod thickness, and gaps; do not replace solid geometry with textured lines or add closed doors or large windows. Retain only rods that establish the coarse silhouette, support, spatial boundaries, and occlusion.
- Represent the exposed assembly at the camera-facing end with one vertical coarse block, and nearby axles, struts, and necessary triangular supports with coarse cylindrical rods; the bulge in the middle of the axle may be represented with a simple block. Do not restore tubing, screws, raised or recessed patterns, or uncertain mechanical functions.
- Represent the four large tires with thick cylinders, preserving their diameter, width, front and rear positions, wheel track, and ground contact. Remove tread, mud patches, hubs, and sidewall details; actual rotation must be verified through animation evaluation, and rotation, vehicle advance, and soil spray at contact points must be synchronized. Do not use decorative textures to prove rotation.
- Represent suspension with the minimum number of segmented struts and telescoping cylinder combinations, providing the required independent degrees of freedom for each wheel. Preserve alternating left-right compression and extension without reconstructing coil springs, internal mechanical structures, or precision connectors.

Use a stable auxiliary color to distinguish the main vehicle from the background vehicles; the source image's blue is not required. All parts must use simple matte materials without reproducing realistic metal, rubber, adhered mud, or reflections. Do not add light strips, license plates, armor, decals, or decorative parts.

### Driver P0: The only visible segmented humanoid

There is only one visible driver, positioned in V0's central seat, with the body reclining along the tilted seat inside the tube frame.

Represent the driver with a featureless near-spherical head, torso block, pelvis block, segmented upper arms and forearms, segmented legs, and hand and foot blocks. Do not add a conspicuous helmet shape, hairstyle, or equipment to the head; remove facial features, expressions, hair strands, and clothing layers, using coarse volumes and stable auxiliary colors to distinguish body parts.

Both arms extend toward the control position in the front of the interior. The hands hold no objects; use hand blocks to maintain control contact without adding fingers. The legs stay inside the cockpit throughout and do not extend outside the vehicle. Represent the seat with simple support blocks, maintaining continuous body-seat contact without floating or passing through the frame rods. The shoulders and back, head, and arms make small adjustments with chassis jolts, preserving necessary joint coordination rather than replacing the driver with a single unjointed block; do not add waving, standing up, leaving the seat, or substitute actions expressing subtle facial expressions.

### Three background UTV proxies

There are exactly three background vehicles, making four vehicles including the main vehicle. Distinguish their persistent identities through IDs, coarse proportions, and stable auxiliary colors. Do not add a fourth background vehicle or any other recognizable people.

- **V1: UTV parked behind the trees.** This corresponds to the red-and-black UTV in the original description, fixed behind and slightly left of the thick trunks at the top of the slope. Represent it with body blocks, a roof plate, necessary open frame rods, and four wheel cylinders, preserving the visible portions and occlusion from the trunks, diagonal branch, and dry grass as shown in the input image. Remove the original red-and-black colors and tire details; do not move the trees aside to show the entire vehicle.
- **V2: Short UTV traveling leftward.** Represent it with a short nose and body blocks, a flat roof plate, an open cabin frame, and four wheel cylinders. The small amount of roof and frame silhouette at the far left edge at the start belongs to V2; it is briefly obscured by the edge and coarse dust clumps, then becomes more fully visible to the left of the trees at the top of the slope and travels leftward. Do not add another vehicle to explain the edge fragments or invent an off-screen back-and-forth route.
- **V3: Longer UTV entering from the right.** This corresponds to the UTV with green graphics in the original description. Represent it with longer body blocks, a roof plate, an open cabin frame, side panels, and four wheel cylinders. Preserve the coarse proportion of its visible side being longer than V2's, remove the green outline graphics and all text, and distinguish its identity with a stable auxiliary color and ID. It enters from the right with its nose facing left and drives leftward along the road at the top of the slope, always in more distant space behind the main vehicle, without descending the slope or colliding with the main vehicle. Keep only seat blocks and necessary interior volumes in its cabin; do not add a clearly visible driver or passengers.

### Soil spray and visible extent

Soil spray originates at tire-ground contact points. Use a small number of coarse soil clods, sparse particles, and opaque matte dust clumps to represent ground-level churning, backward and downhill scattering, falling, and dissipation, preserving their extent and timing without dense particles or volumetric smoke.

During the specified phases, dust clumps obscure the low tires and soil wall and spread along the road behind the vehicles driving on it; they must not shrink into small markers that provide no occlusion, become fixed smoke columns, or remain as a single cloud always following a vehicle body. At the start, a small amount of low-lying mud disturbance may appear near the muddy water, represented by coarse blocks or short strips; do not add fountain-like splashes.

## 4. Allowed reconstruction

Simple joints, constraints, procedural control, or baked animation may be used to coordinate vehicle climbing, pitch changes, roll, wheel rotation, suspension travel, and secondary driver motion. All animation and necessary coarse geometric effects must be rebuildable from source code, or the required bakes and caches must be saved with the project; do not rely solely on the temporary state of the current session.

Coarse blocks and low-segment terrain may be used to adjust wheel ruts, slope breaks, gully edges, and soil lips to make support and the route work, but must not change the input image's coarse proportions, layout, occlusion, or subject count. Represent the two disturbed strips created by the rear wheels digging into the soil with coarse surface blocks, shallow grooves, or a few moving soil clods, not detailed mud textures. Do not fake driving through whole-vehicle translation plus scaling, let the vehicle float above the slope or pass through soil lips, or let the driver pass through the tube frame.

The camera position and shooting distance remain essentially unchanged, with no dolly movement, orbit around the vehicle, cuts, or sudden zooms. The main vehicle's decreasing size in frame must primarily result from moving away from the camera up the slope, not artificial model scaling. The permitted slight handheld drift and upward composition adjustment must follow Section 5 only.

If the execution environment provides Blender MCP (service name blender), get_scene_info may be used to query this case's scene, execute_blender_code to create or modify the scene and animation, and get_viewport_screenshot to assist viewport inspection; full names, prefixes, and parameters follow the runtime definitions. Blender CLI and FFmpeg may also be used.

Choose the fastest effective method for each inspection purpose:

- Use numerical checks and animation evaluation to verify specifications, wheel rotation, active animation, each wheel's contact, suspension travel, and driver support.
- Use viewport or Workbench checks for coarse silhouettes, starting composition, the open cockpit, vehicle paths, occlusion, tire support, and the ending state.
- EEVEE may be used to preview auxiliary colors and basic lighting trends.
- Use necessary representative Cycles frames from the final project to confirm L2 matte materials, basic light and shade, the shallow muddy-water proxy, coarse dust-clump occlusion, and shape readability.

Fast previews do not prove that final Cycles appearance has been confirmed, and the entire video need not be rerendered after every adjustment. Preview frames must not be mixed into the production video, and viewport output cannot replace the final video. After consolidated repairs, restore Cycles and all production specifications before the final save and render, then render the complete sequence with Cycles.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. For each inspection, truthfully record its purpose, inspected times, scene version, engine, resolution and quality settings, findings, and repairs; record numerical and visual checks separately. There is no fixed upper limit on inspection rounds. Do not repeat checks that provide no new information, and do not calculate or verify hashes.

Before completion, reopen the final project and verify the actual Blender version, Cycles settings, dimensions, output scale, frame rate, frame range, animation, and necessary self-created resources. Fully decode the video and verify H.264, yuv420p, no audio track, 114 frames, timestamps, 3.8-second duration, and ending state. Use actual execution and render records to confirm that the final video was entirely rendered with Cycles and contains no preview frames from other engines. Record the actual device and evidence of its use; saved GPU settings must not be treated as proof that a GPU was actually used. Truthfully report incomplete, failed, or unconfirmed items.

## 5. Shot plan and sound requirements

The entire video contains only one continuous shot. The camera is beside the ditch at approximately eye level, looking slightly upward at the slope; the shot begins medium-wide, with the main vehicle toward the lower left of center and the thick trunks at the top of the slope toward the upper left of center. Subsequently, only a slight upward framing adjustment and tiny handheld drift keep the climbing vehicle readable; the final portion becomes more stable, revealing more sky and the road at the top of the slope. The following segments are only action phases within the same shot, not cuts.

### [00:00.000–00:00.600] Starting on the steep slope and tires digging into soil

Begin from the pose constrained by the input image: V0's front wheels are already high on the earthen slope, its rear wheels are near the shallow muddy water at the bottom of the ditch, its body is pitched sharply upward, and the downhill rear wheels are partially beyond the bottom edge of the frame. The vehicle moves upward along the central climbing strip and away from the camera, with the front wheels continuing to seek higher support surfaces and the rear wheels rotating continuously and beginning to dig visibly into the soil.

The body makes brief vertical jolts and slight left-right sways, with the suspension of each wheel compressing and extending at different times and by different amounts. P0 remains reclined against the seat, with small head and upper-body movements following the vibration and the arms maintaining the control pose. Low-lying soil disturbance and coarse clods scattered downhill appear at tire contact points.

V1 remains parked in a fixed position obscured by the thick trunks; V2 retains only a tiny cropped silhouette at the far left edge and does not stand out as a new subject. The camera is essentially still.

### [00:00.600–00:01.800] Rear wheels leave the ditch bottom as the entire vehicle continues climbing

V0 continuously climbs to the middle of the slope, with the rear wheels gradually leaving the lowest muddy-water area and all four wheels and the longer axles coming more fully into frame. The nose remains raised; as the front wheels enter the gentler upper ground, the vehicle's pitch begins to ease gradually rather than suddenly leveling.

The left and right wheels contact ruts at different heights, the frame rolls slightly, and the coarse suspension components alternately compress and extend with the height differences. All four wheels rotate continuously, and the rear wheels throw soil clods and coarse dust clumps backward and downward from their contact points, creating two clearer disturbed strips on the slope. P0 maintains support inside the cockpit, with secondary body motion consistent with chassis movement.

V1 and the trees at the top of the slope remain fixed. V2 does not yet form a clear, complete silhouette. The camera remains nearly stationary in the first half of this segment, then begins extremely slight handheld drift and upward framing adjustment in the second half, without changing shooting distance or zooming.

### [00:01.800–00:02.450] Approaching the slope exit to the right of the trees as the left background vehicle emerges

V0 continues upward to the lower right of the thick trunks, with its front wheels approaching the upper edge of the slope and its rear wheels still on the steep climbing strip. After slight swaying and bouncing, the vehicle regains tire support. The right tires remain close to the erosion gully without passing through the soil lip or moving sideways into the trunks.

The main vehicle naturally becomes smaller as it moves away from the camera; the exposed assembly block at the camera-facing end, the wide flat panel, and both rear wheels remain readable. Flying soil continues, with more clods falling along the ruts and coarse dust clumps briefly obscuring the lower tires and soil wall.

V2 becomes more fully visible to the left of the thick trunks at the top of the slope and travels slowly leftward along the distant road, with its body and roof passing through the road dust's occlusion area; it maintains a distinct identity from the stationary V1. The camera adjusts slightly upward, increasing the visible extent of sky and the road at the top of the slope while retaining the central climbing route. At the end of this segment, V3's nose begins to appear at the far right edge.

### [00:02.450–00:03.200] Right-side UTV enters as the main vehicle's front wheels climb onto higher ground

V0's front wheels successively reach the higher, gentler ground at the slope exit, while its rear wheels continue climbing along the ruts. The body pitches upward less, but remains clearly in an uphill posture. The left and right suspension maintains asymmetric motion, with especially pronounced vertical travel as the right tires cross the height difference at the gully edge. The body makes only small directional corrections needed for the route and does not drive toward the left side of the trees.

V3 gradually enters fully from the right and travels leftward along the road at the top of the slope, preserving the coarse projected relationships of its longer side, roof plate, and open cabin frame without restoring side decoration. It remains behind the main vehicle, does not collide with it, and does not descend the slope to join the climb. Its tire contact points raise coarse dust clumps that spread along the road. V2 continues leftward, gradually nearing the left edge; V1 remains stationary behind the trees.

The camera completes its main upward composition adjustment, and the slight drift diminishes, with no cuts or obvious push-in or pull-back.

### [00:03.200–00:03.800] Main vehicle reaches the slope exit to the right of the trees, ending before fully cresting

V0 continues climbing a short distance and reaches the slope exit to the right of the thick trunks. Its front wheels are near the upper ground, while its rear wheels remain on the slope and in the ruts, with the relationship between the right rear wheel and the deeper gully edge remaining particularly readable. The ending state is not all four wheels already driving steadily on the level road, and the action does not continue into driving along the top of the slope.

The body still has slight suspension movement and upward pulling motion, and P0 maintains support in the seat. Soil spray from the tires gradually diminishes without stopping abruptly, and residual coarse dust clumps and small clods fall into the ditch. V0 is near the central slope exit in the frame, smaller and higher than at the beginning, with the road at the top of the slope and sky occupying a larger proportion of the image.

V3 travels leftward to just right of center, farther behind the main vehicle. It may be partially obscured by the main vehicle, trunks, and coarse shrubs, but its persistent identity and longer side volume remain distinguishable. V2 approaches or gradually exits the left edge rather than disappearing without cause; V1 remains obscured by the trees at the top of the slope and does not change position. The camera is essentially stable in the final segment, maintaining continuous framing, with no fade-out or freeze-frame padding.

Sound requirements: The entire video is silent, with no dialogue, music, sound effects, or added subtitles.

Output specification:
{"duration_seconds": 3.8, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 114}
