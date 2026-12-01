CASE_ID: youtube_GlJXt9VU0Ss_i2v  
Target level: L2 basic geometric proxy clay model

## 1. Target result

Independently produce a continuous walking follow-shot clay model video of a mountain park hiking entrance: the camera approaches the long stone staircase ahead to the right from a paved road through the woods, then actually climbs the stairs, following four visitors walking upward. Preserve the spatial layers of the road fork, stairs and retaining walls, railings on both sides, entrance facilities, woods, and valley, as well as the persistent identities, actions, occlusions, and exits from frame of seven people.

The target is **L2 basic geometric proxy clay model**, not a detailed geometric clay model or a reproduction of instance appearance. Use featureless head volumes, torso and pelvis blocks, segmented limbs, and hand and foot blocks for people; use boxes, ellipsoids, cylinders, thin plates, and simple combinations for the environment. Retain only the structures necessary to express coarse proportions, passage, support, contact, occlusion, and actions. Do not restore facial features, finger details, clothing folds, hair strands, stone surface granules, masonry joints, leaves, decorations, or other fine modeling because something is close to the camera, looks better, or is "more like the real object."

Use **Blender 4.5.3 LTS** to independently complete editable proxy geometry, necessary rigs and animation, the camera, simple materials, basic lighting, and inspection and repairs. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional scenes in the formal final video and the delivered project must use Cycles, with the engine identifier `CYCLES`. The video rendered here is the formal deliverable target, with no subsequent video processing stage.

Use only simple matte materials and stable auxiliary colors to distinguish character identities, props, roads, stairs, walls, and vegetation masses; colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Reproduction of the original scene's colors, textures, realistic metals, reflection and refraction, complex transparency, volumetric fog, depth of field, motion blur, or detailed cloth simulation is not required. Basic lighting should make forms and contact relationships readable, rather than reproduce an overcast photographic appearance or subtle lighting details.

The final video must be **1280x720, landscape, 100% output scale, constant 30 fps, 12.8 seconds, totaling 384 frames**, with the project range set to frames 1 through 384. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid output range. The final frame starts at 12.767 seconds, and the final state must be reached at frame 384. Preserve the action timings in seconds and the pacing specified in the text; do not fill out the duration by relabeling the frame rate, changing the overall playback speed, stretching the image, or repeating still frames.

Ignore irrelevant watermarks, corner icons, promotional text, account text, and decorative borders in the input image: do not model, texture, or composite them, and do not replace them with blank strips or color blocks used as masks. Remove all ordinary text, trademarks, map details, and decorative graphics within the scene, retaining only the relevant sign carriers, dimensions, positions, and occlusion relationships. Ignore sound and do not supplement visual facts from the audio track; the formal video must have no audio track, subtitles, or other graphics or text added afterward.

## 2. Reference roles

### Sole input and resource boundaries

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not read other cases or supplementary visual references.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and initial composition at 0 seconds; subsequent actions, cinematography, and timing are specified by this query. Representation granularity and appearance must follow this query's L2 requirements. Do not use the input image as a reason to restore colors, textures, materials, lighting, or fine geometry removed at this level, including facial features, finger details, clothing folds, hair strands, and decorations.

**The input image is only for observation and establishing three-dimensional proxy relationships. All output frames, including the first frame, must actually be rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.**

Use only procedural geometry and general-purpose production tools. Searching for, downloading, or obtaining ready-made models, textures, HDRIs, images, or videos through external generation services is prohibited; do not circumvent this restriction through webpage screenshots, caches, or third-party downloads. Scripts, projects, and inspection records written during production of this case may be used. Save necessary self-created resources with the project and record their origin as generated for this case. For unclear areas, extend only the necessary coarse masses; do not guess text or invent hidden interfaces, new spaces, or new entities.

### Tools and deliverables

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify geometry, animation, materials, and cameras, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the formal clay model video actually rendered entirely in Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: reopenable and replayable, retaining the final proxy scene, character animation, camera, simple materials, lighting, and necessary self-created resources and caches, without depending on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can run independently and rebuild the delivered scene, restoring the animation and everything needed for formal rendering.
- `scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the L2 scene title; `SCENE_SUMMARY` records a summary of the proxy scene and actions; `SHOT_PLAN` records actual shot timings and the camera; `ENTITY_MANIFEST` records the correspondence between entities, necessary coarse parts, and actual object names in the project; `KEY_EVENTS` records key events and contact and support relationships. Do not require appearance fields that have been removed, and do not enter unverified conclusions that checks have passed.

### Inspection and records

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. Choose effective inspection methods according to the issue: numerical and animation evaluation checks for specifications, actions, and contact; viewport or Workbench checks for coarse silhouettes, composition, occlusion, foot placement, and camera movement; EEVEE may assist with checking simple material regions and basic lighting; finally, use necessary representative Cycles frames to confirm that L2 matte materials, auxiliary colors, forms, and contact relationships are readable.

Perform a consolidated repair pass before formal output, covering the initial composition, principal characters, look-back actions, transition at the foot of the stairs, close views of handrails and walls, exits from frame, and final state. There is no need to rerender the whole video after every adjustment, nor must all previews use Cycles. The viewport cannot replace the final video, and preview frames must not be mixed into the formal video.

For every inspection, truthfully record its purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs, distinguishing numerical checks from visual checks; images not viewed do not count as inspected. There is no fixed number of inspection rounds; do not repeat inspections that provide no new information, and do not calculate or verify hashes. Restore Cycles and the formal specifications in this query before formal saving and rendering.

Save `/workspace/work/render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Record actual software versions, devices, verifiable evidence of execution, rendering, and encoding, self-created resource origins, and actual limitations; do not guess unknown items or write complete for unfinished work.

Before completion, reopen the project and verify the software version, formal engine, dimensions, output scale, frame rate, 384-frame range, camera, and animation evaluation; fully decode `scene.mp4` and confirm the encoding, pixel format, absence of an audio track, dimensions, constant frame rate, frame count, timestamps, and duration. Use actual rendering records to confirm that the formal video contains no preview frames from other engines; verify that the source code can rebuild the scene, the manifest matches the implementation, and necessary resources are available.

## 3. Must preserve

### Site, roads, stone stairs, and railing proxies

The scene is a park hiking entrance surrounded by mountain woods; do not change it into a city street or an interior. Represent the foreground road with continuous coarse planes, without lane markings. The road forks in the midground: the left branch curves along the hedge and mountain foot, while the branch ahead to the right connects to the stone stairs through a short paved platform. Preserve the positions and extents of the platform's original two paving regions, which may be distinguished with coarse surface blocks; do not create individual brick joints. The sweeping area may retain a few small flat blocks to indicate the distribution of fallen leaves, without leaf shapes or veins.

The long stone staircase begins toward the right of the midground and rises toward the upper center of the image, wide enough for four people to walk in a staggered arrangement. Construct it from continuous actual step blocks, preserving relatively wide treads and low risers. Do not replace it with a smooth ramp; foot blocks must land on actual tread surfaces without penetrating the steps. Remove stone granules, wear, stains, and slab joints.

The left side of the staircase has a supporting wall that rises with the stair flight and carries the handrail above it; the right side has a taller retaining wall extending uphill, initially occupying the middle and lower right area and becoming an important close foreground side edge as the camera approaches. Represent walls with large, thick geometric blocks, preserving diagonal silhouettes, wall heights, wall-top positions, occupied space, and occlusion; do not recreate individual masonry stones, mortar joints, or rough cross-sections.

The left handrail rises diagonally along the stone stairs, using segmented posts and a continuous coarse upper edge; as the camera approaches, it forms a strong perspective line pointing from the lower left toward the visitors. The right railing is on top of the high wall and runs diagonally toward the upper right. Preserve simple vertical bars and actual gaps on both sides that produce the original degree of openness and occlusion rhythm, along with necessary horizontal connections; do not turn them into solid panels, glass panels, or an excessively sparse handful of bars. Use simple cylinders or square bars for vertical bars, without fine horizontal ridges, connectors, weathering, or surface color variation.

### Entrance and top-of-stairs facility proxies

Two adjacent vertical signs are fixed in front of the wall on the right side of the entrance: one wider and one narrower. Represent them with thick rectangular plates and minimal supports, preserving the widths, heights, adjacency, and fixed positions constrained by the input image. Remove maps, small text, symbols, and decorative color bands.

In front of and below the two vertical signs is a dual-compartment waste collection bin. Use side-by-side box blocks and simple sloped lids, preserving the overall boxy mass, dual-compartment relationship, and fixed position. Do not create labels, opening interiors, or side panel details.

A horizontal warning sign sits flush against the middle-lower part of the right retaining wall. Preserve its small rectangular plate and position, removing text and edge decoration. The railing above also has a prohibition sign; preserve its sign carrier, fixed position, and increasingly prominent projection as the camera approaches, without a circle-slash symbol, small pictures, or text.

At the top of the stone stairs, preserve a short platform, the thin-plate occupancy of a low horizontal fabric-like facility on the left, a few independent structural blocks, and a small sign on the right. Implement only these visible boundaries and relationships; do not expand them into buildings, stalls, or rooms, and do not add text.

These facilities remain fixed in the scene throughout. Their visibility may change only because of camera movement and occlusion; they must not slide away on their own or appear out of nowhere.

### Tree, mountain, fog-band, and distant-bird proxies

Preserve a continuous row of hedge blocks along the road in the left foreground, with a nearly horizontal upper edge, rounded corners, and a coarse curb underneath. Represent the woods behind them with trunk rods and a few canopy blocks of varying sizes and heights, preserving overall density, canopy spread, and visible gaps. Preserve the trunk and a few branches that define the main silhouette of the prominent large tree on the left. Do not create twigs or leaves, or mechanically fill the background with identical spheres.

Preserve the main horizontally spreading canopy and position of the ginkgo in the distance along the road, to the left of the stone stairs. An independent auxiliary color may distinguish it from neighboring canopy blocks, but its original yellow color or leaf shapes are not required. Preserve the independent occupancy of the small vegetation patch beneath or behind it. Represent the dense vegetation to the right of the ginkgo and left of the stairs with a few canopy blocks, retaining passage boundaries, interleaving, and silhouette gaps. Represent climbing vegetation near the entrance to the right wall with coarse blocks or hanging blocks close to the wall, preserving its coverage and occlusion; do not use a green coating or model individual leaves.

Construct the background mountains from large blocks forming a valley silhouette that is lower in the center and rises on both sides; preserve a few irregular rock masses on the upper-right ridge. Merge the woods into groups of undulating canopy blocks, maintaining hillside heights, density variation, and front-to-back layers; do not use a flat mountain landscape image.

The sky is a simple neutral background. Represent low fog with a few pale matte low blocks or coarse curved surfaces defining local occlusion across the central valley and right hillside, with slight large-scale changes allowed. Preserve the relationship in which distant mountains are partly obscured while the nearby road, people, and walls remain clear. Do not create volumetric scattering or dense smoke columns, and do not let the fog proxies cover the entire image.

At the start, a single extremely small distant-bird proxy appears in the upper sky. Use a simple small block that briefly flies rightward and exits the frame. Maintain its distant scale; do not add a flock, foreground animals, or feather details.

### Seven people and carried-object proxies

The first frame contains **seven visible people**: four visitors traveling together, a guard in the left foreground, a sweeping worker far along the left branch road, and an independent pedestrian at the top of the stone stairs. One member of the traveling group is heavily occluded in the first frame but must actually exist; the independent pedestrian at the top must not be merged into the leading visitor. Do not add any other passersby anywhere in the video.

All people use featureless head volumes, torso blocks, pelvis blocks, segmented upper arms and forearms, thighs and lower legs, and hand and foot blocks. Distinguish identities through persistent identifiers, coarse proportions, and stable auxiliary colors, not text, facial features, detailed hairstyles, or clothing patterns.

- **A, left-side leading visitor**: positioned inside the left handrail, some distance ahead of the other three. The head may retain a simple hat block, and an independent backpack block is on the back. Preserve the coarse torso mass formed by outer clothing, without collars, fine puffiness details, or clothing seams.
- **B, middle-left object-carrying visitor, corresponding to the original long-haired visitor**: mainly in the middle-left of the traveling group, initially near A. A single coarse block behind the head may preserve the outer head silhouette extending down to the back, without hair strands or layered locks. The backpack is an independent coarse block; the left arm supports a somewhat flat, slightly irregular parcel-like object represented by a simple combination of blocks. This object and the backpack must be distinguishable; do not interpret it as a bouquet, equipment, or another unconfirmed object.
- **C, middle-right bag-carrying visitor, corresponding to the original visitor in a pink jacket**: initially mostly occluded by B and D, then gradually becomes visible and moves ahead of B to the right. The right hand carries a soft bag-like object represented by a simple flat block, preserving the grip and gait-driven swinging, without cloth folds, quilting, hair bundles, or shoe details.
- **D, right-side visitor, corresponding to the original visitor in a gray-blue jacket**: on the right-wall side, usually slightly behind C, with a clear look-back action followed by resumed uphill walking. Preserve the relatively loose coarse leg masses and foot blocks, without English text, sleeve stripes, trouser folds, or sneaker structures.
- **G, left-foreground guard**: near the hedge, initially facing away from the camera, using a simple hat block and segmented human figure. A handheld bag block is on the left side, connected to its carrying position by minimal coarse handles, preserving its hanging occupancy and follow-through motion, without creases, lettering, or arm patches. During the shot, the head and upper body turn sideways to look toward the camera, while the head volume remains featureless; afterward, G walks along the edge of the left branch road and exits on the left.
- **W, sweeping worker**: far along the left branch road near the ginkgo, separate from the visitors' route. Both hand blocks contact a long handle; the broom uses a coarse rod and a wider broom-head block. Preserve the broom head's ground contact, broad sideways sweeps, arm pushing and pulling, slight bending at the waist, and small stance adjustments, without twigs or bundles of grass.
- **T, independent pedestrian at the top**: near the stair top in the first frame, clearly separated from the four-person group. Represent T as a distant segmented human figure with a single raised block on the back. T independently walks toward the right side of the platform, becomes occluded by the top wall, railing, or vegetation, and exits the frame without returning to the four-person group.

Hand blocks suffice for ordinary carrying and gripping; do not create complete fingers. Visitor backpacks remain connected to the shoulders and backs, with minimal wide strips allowed to express support; bag bodies have restrained small follow-through motion. B's parcel remains supported by the left arm, C's bag block remains attached to the right hand, and G's bag block remains on G's left side, without floating, changing hands, or transferring to another person.

The four visitors require alternating knee lifts, foot blocks landing on steps, trailing-foot push-off, slight forward body lean, weight shifts, and natural arm swings. Walking and stair climbing must not consist solely of translating rigid whole bodies. Offset each person's gait; do not use completely synchronized copied animation. The four do not hold hands, use the handrails, or interpenetrate one another.

### Camera and spatial relationships

Use natural wide-angle perspective, initially around chest to eye height, looking slightly upward, with the valley and mountains in the upper half and the road, people, stair foot, and walls below. Do not use exaggerated fisheye distortion.

Use a single continuous shot throughout. The camera travels along the road toward the stair foot ahead to the right, then actually moves forward and upward onto the stairs. Preserve slight walking bob and small side-to-side sway, without sudden whip movements, cuts, or large rolls. Changes in size, parallax, and occlusion caused by approaching must result from actual camera movement, not character scaling, incorrect translation, or two-dimensional image enlargement used to imitate forward movement.

The camera passes to the right of the guard and worker, then enters the stair passage, maintaining actual clearance from people, handrails, walls, and entrance facilities, without passing through any solid obstacle.

## 4. Allowed reconstruction

Based on the proportions and initial projection in the input image, you may reasonably plan actual dimensions, camera distances, rigs, stride lengths, step count, canopy-block distribution, and camera path for the L2 proxies. Coarse masses must serve the original layout and actions; instance-specific fine silhouettes are not required.

Necessary structures may be retained to accomplish contact, occlusion, or movement, such as actual steps, railing gaps, backpack support connections, carried-object connections, and the broom's long rod and head. Do not use these functional exceptions to restore fully detailed hand models, clothing layers, stone carving, screws, hinges, fine branches and leaves, or decorations.

Offscreen space may only reasonably extend the existing roads, hillsides, woods, and top platform to support camera movement, character exits from frame, and occlusion. Do not add unsupported buildings, vehicles, passersby, sign content, or new spaces.

Bag blocks, parcel blocks, and rear-head silhouette blocks may show restrained motion through simple rigid-body follow-through or coarse deformation, without precise cloth or hair simulation. All motion must be replayable or explicitly reconstructable from source code, without depending on temporary state in the current process. Close-up people, railings, walls, and vegetation must still be three-dimensional geometry, not camera-facing image cards.

Preserve the four visitors' relative walking order and changes in occlusion; do not force them into a neat single file. Only the look-back and body actions specified in the original text may occur; do not add nods, hand raises, turns, or other actions as substitutes for expressions or appearance details.

## 5. Shot plan and sound requirements

The following is the sole timeline. All segments connect continuously, and segment boundaries do not represent cuts. Keep the entire video silent, without subtitles or other graphics or text added afterward. Character names follow the identifiers in Section 3; head volumes remain featureless throughout.

### [00:00.000–00:01.700] Approach from the road as the four enter the long stone staircase

Establish the L2 initial composition from the input image in the first frame: G is in the left foreground near the hedge, facing away from the camera, and W is far along the left branch road; the four-person group is toward the right of the midground near the stair foot. A is farthest left and farther ahead, B is in the middle, D is on the right, and C is heavily occluded by companions. T is at the stair top, clearly distant from the traveling group. All people and props exist as actual three-dimensional proxies.

The four step onto the lower steps with natural, offset strides. A leads, B supports the parcel block with the left arm, D follows, and C's body and carried bag block are visible only intermittently. T walks toward the platform's right side and is gradually occluded by the upper-right facilities and vegetation, becoming essentially no longer visible by the end of this segment. The extremely small distant-bird proxy flies rightward across the upper sky and exits the frame.

The camera advances slowly ahead to the right, looking slightly higher toward the valley. The stone stairs, right wall, and visitors gradually grow larger, while the woods on the left show slight parallax. The dual-compartment waste bin moves out through the lower-right frame edge first, and the wide information sign then begins to be cropped by the right edge. G remains mainly facing away from the camera; W's broom handle angles toward the ground in the distance, with the broom head moving in contact with the road surface.

### [00:01.700–00:03.700] The bag-carrying visitor gradually emerges and entrance facilities leave the frame

The four continue climbing steadily. A moves uphill inside the left handrail, B is behind and to A's right, and the parcel block supported by B's left arm is clearly visible. C gradually emerges beside D and begins to move ahead of B to the right; the right-hand bag block swings gently with the gait. D continues uphill on the wall side without crossing past companions on the left.

The camera continues toward the stair foot with slight walking bob. The wide information sign and narrow vertical sign leave through the right edge, and the waste bin is already out of frame; these facilities remain fixed at their original entrance positions. The projections of the right wall and horizontal warning sign grow larger, the left handrail extends toward the middle of the image, and the four remain mainly in the right half. Preserve the mountain and central fog-band layers in the upper half, without suddenly changing to a close-up of the people.

G remains visible on the left, and W continues sweeping on the left branch road rather than following the visitors onto the stairs.

### [00:03.700–00:05.700] Approach the stair foot as the guard turns sideways toward the camera

A is already several steps higher than the other three. C walks ahead of B and D, with clear foot-block lifting, landing on steps, and support relationships. B's backpack block and left-arm parcel block retain independent silhouettes and do not merge. D maintains a natural forward lean and alternating foot placements.

The camera approaches the right side of the stair entrance and lowers the framing slightly, increasing the share of nearby road, paved platform, and steps; the mountains remain above. The right wall's horizontal warning sign approaches the right edge and then leaves the frame, while the relationship between the left hedge and the road bend remains clear.

G begins turning the head volume toward G's own right and turning the upper body sideways to look toward the camera. The head projection changes from a rear view to a side view, then reveals more of the front side. Express only head orientation and torso rotation, without facial details. The bag block remains on the left side and sways lightly with the body turn.

W sweeps sideways across the fallen-leaf area with the broad broom head. Both hand blocks move together with the long handle, and the broom head remains in ground contact rather than hovering.

### [00:05.700–00:07.100] Approach the paved platform as the guard leaves along the left side

The four continue climbing, with restrained small follow-through motion of backpacks, the parcel, and bag blocks. C's body is fully visible in the middle-right, slightly ahead of B. D is near the right wall and begins to slow slightly and turn the head volume backward.

After briefly looking toward the camera, G turns back toward the walking direction and walks along the left road and hedge toward the left frame edge. The segmented leg gait, arms, and bag-block swing are readable. G does not cross in front of the camera or enter the stone stairs.

The camera reaches the paved platform near the stair foot. The steps ahead to the right grow noticeably larger, while the stair foot, the platform's two paving regions, and the left branch road remain visible. The camera passes to G's right while keeping a distance. W continues sweeping deeper along the road branch, with W's projection gradually moving left as the camera approaches to the right.

### [00:07.100–00:08.500] The right-side visitor looks back as the camera turns into the stair passage

D briefly looks back while climbing: the head volume turns toward the camera behind, the upper body twists slightly with it, the stride shortens, and one hand block approaches the lower back or hip. Maintain foot-block support on the steps; do not rotate the entire person in place. The head volume and body then turn back uphill and resume climbing. B continues forward while supporting the parcel block, and C and A remain ahead.

G moves to the far left, with the body progressively cropped by the frame edge, and is essentially out of frame by the end of this segment. W continues sweeping on the left branch road, with the projection beginning to sit lower and farther left.

The camera actually enters the stair passage from the platform, changing to forward and upward movement, with the view again directed slightly upward. The left handrail rapidly grows larger and forms a foreground diagonal, while the right wall sits close along the right side of the image. Do not penetrate the handrail or conceal stepping onto the stairs with an abrupt zoom change. The fixed prohibition-sign carrier on the upper railing gradually becomes prominent, without added graphics or text.

### [00:08.500–00:10.500] Continue following uphill as the worker recedes to the lower-left edge

The camera advances uphill with a natural stair-climbing rhythm and slight, continuous bob. The four visitors gradually move from the right-side composition into the central area, maintaining A on the left, B in the center-left, C in the center-right and farther ahead, and D farthest right. Each person's foot blocks land on actual steps, and the legs accomplish stair climbing through knee lifts and flexion and extension, without trouser folds.

C briefly turns the head volume toward the left rear to look toward a companion or behind, with only slight upper-body follow-through. The right-hand bag block continues hanging and swinging; C does not stop or turn back as a result. D has resumed facing uphill.

G is completely out of frame. As the camera rises and moves right, W approaches the lower-left edge, still sweeping in the distance; by the end of this segment, only a small-scale, partly cropped figure remains. The left road, hedge, and ginkgo canopy blocks spread out below the higher viewpoint.

The coarse masses and gaps of the close left handrail, right wall, and vertical railing bars become clearer, but this must not prompt restoration of stone joints, weathering, or decoration. The valley fog band continues to preserve local distant occlusion and mountain layers.

### [00:10.500–00:12.800] Closely follow full-body rear views of the four, maintaining an uphill final state

W leaves the frame completely through the lower-left edge, remaining continuously present but excluded by the composition; do not use a disappearance animation.

The image is dominated by full-body rear views of the four visitors: A continues near the left handrail, B is in the center-left carrying the parcel block, C is ahead to B's right, and D is farthest right. C ends the brief look back and continues climbing forward. Their gaits are offset, their bodies lean slightly forward, and the bag blocks, backpacks, and necessary rear-head silhouette blocks have natural small follow-through motion.

The camera continues actually climbing and gradually closes the distance, without overtaking the four or cutting. In the final segment, the people are noticeably larger than in the first frame, but foot blocks, steps ahead, and background mountains and woods remain visible. The left handrail extends diagonally upward from the large lower-left foreground, while the right wall and railing with relatively dense vertical bars form a high side edge; the railing sign remains in its original fixed position. Background canopy blocks, hillsides, the central fog band, and sky remain visible.

Frame 384 shows a natural state of the four continuing to step upward; do not end with a freeze, fade-out, or sudden stop. The entire video has no audio track.

Output specification:
{"duration_seconds": 12.8, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 384}
