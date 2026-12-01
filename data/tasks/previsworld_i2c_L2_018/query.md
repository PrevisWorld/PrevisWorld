CASE_ID: youtube_tEa_YeSh8ic_i2v

## 1. Target result

Independently produce a video of five dancers on a commercial pedestrian street, targeting **L2 basic geometric proxy clay models**, with editable three-dimensional proxy characters, a streetscape, articulated animation, camera movement, necessary inspection and repairs, and a complete final video. The five young adult female dancers consist of featureless head volumes, torso and pelvis blocks, articulated limbs, and hand and foot blocks, with stable auxiliary colors and entity identifiers distinguishing their identities. They transition from an opening pose with hands near their heads into synchronized dancing, successively featuring `red_dancer`, `yellow_dancer`, and `maroon_dancer`. Preserve the five dancers' coarse proportions, relative sizes, positions, orientations, action phases, contact and support, and continuous camera movement, without reproducing the detailed appearance of the specific instances. This render is the official final video; there is no subsequent video-processing stage.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and opening composition at second 0; subsequent actions, cinematography, and timing are specified by the text. Representation granularity and appearance must follow this query's L2 requirements. The input image must not be used to restore removed instance-specific colors, textures, materials, lighting, or fine geometry, including facial features, complete fingers, clothing folds, hair strands, and decorations. **All output frames, including the first frame, must be actually rendered from the three-dimensional scene; the input image must not be used as a texture, background, projection, compositing input, or packaged into the project.**

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the clay model video**, and all three-dimensional frames of the official final video and the delivered project must use Cycles. Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting, prioritizing readable form, identity, and spatial relationships; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Realistic skin, fabric, metal, glass reflection or refraction, complex textures, depth of field, motion blur, and detailed simulation are not required.

The final video must be 1280x720, at one hundred percent output scale, in landscape orientation, at a constant 30 frames per second, with a duration of 30 seconds and a total of 900 frames. The project frame range is frame 1 through frame 900. Frame 1 corresponds to zero seconds; time t corresponds to frame round(t x 30)+1, clamped to the first or last frame when outside the valid range. The last frame begins at 29.967 seconds, and the final required pose must be reached on that valid output frame. Preserve the action timings in seconds and the cinematographic rhythm specified in the text; do not change the overall speed, stretch the image, or fill the duration with repeated still frames.

Ignore unrelated overlays such as platform watermarks, account names, added subtitles, titles, logo animations, sparkle points, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Do not create ordinary shop-name lettering, trademarks, or decorative patterns; retain only the coarse volume of the building or carrier on which they appear. If the input image contains a schematic trajectory, it is not an entity, surface texture, or character movement path, and must not appear in any rendered frame. This task has no additional frozen-trajectory requirement; do not invent movement based on schematic graphics.

Ignore sound. Do not read or transcribe audio tracks, infer additional visual facts from sound, or create dialogue, music, or sound effects. The official video must have no audio track. Character heads have no facial features; do not create lip movement or micro-expressions, and do not add actions to substitute for expressions.

Use only procedural geometry and general-purpose tools. Do not read the source video, other source frames, other cases, or supplementary visual references. Do not search for, download, or obtain ready-made models, textures, HDRIs, environment images, material packs, images, or videos through external generation services. Scripts, projects, necessary resources, previews, and inspection records created during production of this case may be used; necessary self-made resources must be saved with the project and their sources recorded.

Final deliverables go to `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the final proxy characters and streetscape, animation, camera, matte materials, basic lighting, and necessary self-made resources.
- `scene_manifest.json`: Entity, shot, and event descriptions consistent with the final project and final video.
- `generated.py`: Complete, independently executable Blender Python source code capable of rebuilding the delivered scene and animation. Delivering only code, still frames, or descriptions is not sufficient.

Place temporary frames, quick previews, logs, and inspection records in `/workspace/work/`, separate from official frames. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Accurately record inspection purposes, viewed times, scene versions, engines, resolution and quality settings, findings, and repairs; record numerical checks separately from actual visual inspections. Images that have not been viewed do not count as inspected. There is no fixed number of inspection rounds; do not repeat inspections that yield no new information, and do not compute or verify hashes.

## 2. Reference roles

The input image is responsible only for first-frame entity and geometric layout constraints; this query is responsible for the L2 representation boundaries, complete scene facts, and the sole action timeline. Use the input image to check the five dancers' relative heights, coarse body shapes, heads and necessary hair placeholders, spacing at their feet, the street vanishing point, and the placement of trees and buildings on both sides. Do not restore instance-specific clothing, faces, textures, or decoration from the image. Unseen back sides are only basic geometric continuations; do not invent important hidden structures, extra rooms, or new subjects.

Character identities remain stable throughout, using `blue_dancer`, `maroon_dancer`, `red_dancer`, `yellow_dancer`, and `pink_dancer` as entity identifiers. Five sets of simple auxiliary colors, blue, maroon, red, yellow, and pink, may be used respectively, but these colors serve only to distinguish identities and need not match the specific color values or clothing color schemes in the input image. Each entity may consist of multiple project objects; identities, volumes, and auxiliary colors must not be exchanged after position changes. Establish stable correspondences for individually distinguishable background people in the input image; do not generate duplicate people because different body parts become visible at different times.

If the execution environment provides Blender MCP, its service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to edit the scene, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Connect only to this case's project, do not inspect other concurrent cases, and do not assume unknown tools or devices are already configured.

Choose effective methods according to the inspection purpose: use numerical checks and animation evaluation to confirm specifications, rigging, poses, contact, and support; use the viewport, Workbench, or quick EEVEE previews to inspect silhouettes, composition, occlusion, gait, position changes, and camera movement. Finally, use the necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic lighting, and form readability. Quick previews cannot demonstrate that the final Cycles appearance has been confirmed, and the viewport cannot replace the final video. Consolidate repairs and recheck the affected portions; rerendering the entire video after every adjustment is unnecessary. Accurately record preview engines, settings, purposes, versions, and findings. Preview frames must not be mixed into the official video; restore Cycles and this query's official specifications before final saving and rendering.

`scene_manifest.json` needs only five main fields:

- `SCENE_TITLE`: Record the L2 proxy scene title.
- `SCENE_SUMMARY`: Record a summary of the actual scene and main actions.
- `SHOT_PLAN`: Record shot time intervals, camera information, and necessary cinematographic notes.
- `ENTITY_MANIFEST`: Record the correspondence between entities and actual project object names, using coarse proxy and necessary component descriptions.
- `KEY_EVENTS`: Record key event times and contact and support relationships.

Keep the content concise and consistent with the implementation. Removed appearance fields are not required. Do not enter unverified "passed" conclusions, or create separate appearance attachments or extra top-level descriptions.

Before completion, reopen the official project and verify the actual Blender version, Cycles, dimensions, one hundred percent scale, 30-frame-per-second rate, 900-frame range, camera, and animation evaluation at multiple times. Animation must not be considered effective merely because curves exist; joint motion and necessary coarse-volume swinging must be replayable and explicitly reconstructible from the source code. Check the main action states, handovers of the lead position, occlusion changes, and final state. Fully decode `scene.mp4`, check H.264, yuv420p, no audio track, dimensions, constant frame rate, total frame count, timestamps, and duration, and use actual rendering records to confirm that the final video contains no preview frames from other engines. Verify that the source code can rebuild the scene, resources do not depend on vanished temporary files, and the manifest corresponds to actual objects. Record the actual CPU/GPU, verifiable evidence of device use, execution and render-encoding methods, random seeds, and directory mappings; do not guess unknown configurations, and accurately record items that are incomplete or unconfirmed.

## 3. Must preserve

### Commercial street space and first-frame composition

The scene is a broad commercial pedestrian street with no motor vehicles, with storefronts on both sides converging toward the central distance. The first frame is a wide-angle full-body shot from approximately waist-to-chest height, retaining ample sky space above and the spatial presence of trees extending into the image, with a large area of empty paving below. The five dancers occupy the street's middle distance, with `red_dancer` centered and slightly forward, and the outer `blue_dancer` and `pink_dancer` spaced far apart. The central maroon, red, and yellow dancers are more closely grouped, but each retains clear space for dance steps.

Represent the ground with a continuous plane and a few broad panels, preserving the direction, scale, and perspective of the wide rectangular paved area extending along the street and its adjacent areas. Do not create small bricks, staggered joints, seam textures, or rough surfaces. Represent the slightly raised pedestrian areas on both sides and the continuous low curbs with cuboids, maintaining height relationships, circulation boundaries, and standing support for background people. Character foot blocks must actually contact the paving without floating, and weight-bearing support feet must not visibly slide.

There is a coarse tree trunk nearby on each side, represented by cylinders and a few coarse branches, preserving their positions, thicknesses, and spatial extent upward and toward the center. Leaf regions may be merged into a few canopy blocks; do not model individual leaves or restore bark. Represent the existing tall, slender distant trees with thin elongated trunk cylinders and top canopy blocks, preserving their count, distribution, canopy spread, and occlusion. Streetlights on both sides retain the coarse silhouettes and perspective arrangement of poles, crossarms, and necessary lamp-head blocks; do not create lampshade details or emission effects. Overhead string lights retain only a few coarse line-like placeholders needed to support the opening composition; do not create individual bulbs or dense hanging wires.

### Left-side buildings and fixed objects

Represent the nearest left storefront with wall blocks, coarse frames, and panels, retaining the coarse dimensions and positions of its large window, horizontal sign carrier above, and entrance. Represent the narrow facade, large decorative facade, and taller gridded facade behind it with corresponding large blocks, maintaining their adjacent order, width and height differences, main openings, and front-to-back occlusion. Remove shop names, trademarks, checkerboard patterns, and dense grilles; do not restore them with textures or large numbers of small cubes.

Merge more distant shop walls, dark entrances, and necessary railings into a few wall panels, openings, and coarse rods. Represent the tall tower in the upper-left distance with a vertical box and a few stepped top blocks, retaining its height and distant position. Do not create clock faces, numerals, window decoration, or densely detailed facades.

The left foreground trash bin is a separate cylinder, retaining its size and position; do not create vertical slats, fine edges, or a shaped disposal opening. Nearby low lounge chairs retain seat boards, slanted back boards, broad armrest blocks, and necessary supports, maintaining their orientations and relationships to the curb; do not create slats. Bags on and beside the chairs are merged into their own stable soft-bag placeholder blocks. Represent the few small containers on a nearby tabletop and beside the curb with simple cylindrical blocks, retaining their fixed positions and relative sizes. Do not create transparent materials, straws, bottle-body details, or labels, and they must never be objects held by dancers. More distant lounge chairs and vertical street fixtures retain their respective coarse blocks and spatial placement.

### Right-side buildings, stall, and fixed objects

The modern storefront on the right retains its large facade areas, main vertical frames, necessary horizontal frames, entrance, and shallow interior relationships. Represent the original glass regions with coarse frames, necessary thin sheets, and shallow interior blocks, maintaining closed boundaries and visible interior-exterior layering; do not treat closed surfaces as passable openings. Real reflection, refraction, and realistic transparency are not required, and reflected streetscape must not be reconstructed as extra entities. Visible interiors retain only the placement of shallow wall panels, low counters, and necessary freestanding sign carriers; do not expand them into complete rooms. Remove the upper trademark and its specific outline, retaining the upper facade's height, extent, and compositional relationships as it gradually becomes visible through camera movement.

The two lounge chairs near the foreground tree on the right each retain a seat board, slanted back, broad armrests, and support blocks, facing the street with their front-to-back stagger unchanged; stable auxiliary colors are sufficient to distinguish them. The right trash bin is another separate cylinder and must not be merged with the left trash bin.

The folding canopy in the right middle-to-background retains four legs, a low, gently peaked roof, necessary coarse supports, and clear space beneath it, assembled from thin panels, rods, and roof blocks. Do not create fabric patterns, seams, or tension details. Represent the long table, boxes, shelves, and goods inside the canopy respectively with a tabletop, boxes, coarse frames, and a few goods blocks, maintaining containment, support, and occlusion relationships. Hat-shaped goods may be merged into simple small blocks, and hanging clothing uses coarse flat panels. The clothing-display torso is a fixed display body, not a sixth dancer; do not add fine structures to its occluded lower portion. Storage boxes under and beside the table retain their positions and sizes.

The small kiosk farther down the street center retains its low polygonal roof, frame, necessary openings, and overall volume, while surrounding pedestrians and ground objects maintain their existing distribution.

### Stable proxies for the five dancers

All five use articulated proxies with natural coarse human proportions: featureless head volumes, torso blocks, pelvis blocks, articulated upper arms and forearms, thighs and lower legs, and hand and foot blocks. Preserve the height and coarse body-shape differences shown in the input image and the necessary ranges of joint motion. Shoulders, elbows, wrists, spine, hips, knees, and ankles must move in coordination; translating five rigid whole-person models must not substitute for dancing.

If hair contributes coarse volume, occlusion, or macro motion during head tosses, represent its length and swing with only a single or a few coarse placeholder blocks. Do not create hair strands, layered bangs, or detailed hairstyles. Clothing retains only coarse upper-body blocks, short-skirt-like lower-body blocks, and necessary hanging panels that affect the body's outer envelope. Do not create clothing layers, collars, cuffs, folds, stitching, woven textures, lace, shoelaces, sock folds, decorative chains, pendants, fingernails, belt buckles, or decorative lettering.

Use hand blocks and wrist orientation for ordinary gestures. Open palms, small fists, and a horizontal palm before the forehead do not require complete finger models; only explicit index-finger pointing events retain the minimum movable finger segments, without expanding into complete five-finger hands. Heads have no eyes, noses, mouths, eyebrows, or expression structures; actions beside the face or lips are expressed by hand-block positions near the corresponding region on the front of the head volume.

- **`blue_dancer`**: Distinguished by a blue auxiliary color and the coarse body shape from the input image. Retain a long-hair placeholder behind the head extending beyond the shoulder-and-chest region; the lower body is a short-skirt-like coarse block, and the feet are sneaker-sized foot blocks. In the first frame, she is left of center, with her body partly sideways and back toward the camera, both arms bent up near the head, her head turned sideways, and her feet apart. Remove details such as the top's star shape, skirt-hem layers, buttonholes, and crossed thin straps on the legs.
- **`maroon_dancer`**: Distinguished by a maroon auxiliary color and coarse body shape, retaining a long-hair placeholder and short-skirt-like lower body. If the long waist-side tie is used for later visible swinging, express it with a coarse short strip, without restoring the knot or fine chain. In the first frame, she is behind and to the left of the red proxy, facing away from the camera, with elbows raised outward and hand blocks near the sides of the head. Leg coverings and platform shoes are represented only as necessary coarse volumes.
- **`red_dancer`**: Distinguished by a red auxiliary color and a shorter hair placeholder near the neck and shoulders. The torso, short skirt, and waist wrap use simple blocks. Retain the longer hanging parts at the waist as a few coarse panels to express macro swinging during steps, without creating knitted textures, knots, lace, or fine layering. In the first frame, she is centered and slightly forward, facing the camera, with both hands raised to the forehead and sides of the head, both elbows spread outward, and both feet planted fairly wide apart.
- **`yellow_dancer`**: Distinguished by a yellow auxiliary color and coarse body shape, retaining a long-hair placeholder and a slightly flared short-skirt-like lower body. In the first frame, she is behind and to the right of the red proxy, facing away or partly sideways and away from the camera, with both arms bent up beside the head. Remove necklace, pendant, waist-chain, and sole color-scheme details.
- **`pink_dancer`**: Distinguished by a pink auxiliary color and a longer hair placeholder. Merge the short skirt into a coarse lower-body block; the taller boot shafts retain only the coarse outer envelope of the lower portions of the lower legs and foot blocks. In the first frame, she is right of center, facing partly sideways toward the camera, with one hand beside the head, the other lower, and both legs apart. Remove skirt folds, the belt, decorative numerals, and boot-surface details.

Skirt-like blocks, long-hair placeholders, the maroon proxy's coarse strip, and the red proxy's hanging waist panels may undergo small amounts of macro swinging with head turns, hip sways, and steps. Swinging must be caused by existing actions, not continuous unexplained floating; do not restore hair strands, skirt folds, or accessories with large amounts of small geometry.

### Background people and relationships

Preserve the pedestrians, stall personnel, and spectators visible near and far on both sides in the input image, along with their visible counts and distribution. Distant people use coarser head, torso, and limb blocks, maintaining orientations, placement, occlusion, and movement relationships; do not add unsupported crowd density. Background people must not enter the five dancers' clear dance space or join the dance.

Maintain stable correspondence for distinguishable individuals: the man beside the canopy with a yellow-and-black auxiliary-colored upper body, the older man with a green auxiliary-colored upper body, the woman with a dark upper body and light long trousers, the pedestrian with a light head placeholder and gray upper body, the person near the storefront with a light upper body and a crossbody-bag block, the woman beside the canopy with a light upper body and shorts, and personnel partly occluded by the table and frame. Do not create glasses, mask details, clothing patterns, or detailed hairstyles. On the left, retain the backpack pedestrian, people sitting or leaning by chairs, and existing slow walkers. The stroller revealed on the left later is represented by a carriage block, wheel cylinders, necessary push handles, and contact with the pusher's hand blocks; it must not become a dancer's prop.

The yellow-and-black auxiliary-colored man walks toward screen right along the front of the canopy and then stops to watch; the green auxiliary-colored man maintains a relaxed stance near the canopy and curb with one foot higher, and his foot blocks must have actual support. Other pedestrians mainly walk slowly, stand, or turn slightly. Maintain depth separation between background people and dancers throughout; do not delete or duplicate people because of foreground occlusion.

### Basic lighting and continuous cinematography

Use simple ambient light and basic lights to make proxy volumes, ground contact, and occlusion clear. The sky, ground, characters, and canopy roof use distinguishable matte brightness levels, without pursuing the original video's overcast exposure, skin tones, warm/cool reflections, or photographic qualities. Contact shadows need only help assess foot placement and support; do not use strong lighting effects to conceal missing structures.

The entire video is one continuously moving shot, with no hard cuts, split screens, transitions, or end fade-out. The initial camera is approximately at waist-to-chest height, with a slight upward angle in close views, maintaining wide-angle perspective relationships. Extremely slight smooth drift is allowed, but no severe shaking, tilt, or roll. When approaching, prioritize head volumes, hand blocks, and upper bodies; dancers at the edges may be cropped. When retreating, restore the whole group and foot placements. Actual camera displacement must produce parallax among buildings, tree trunks, canopy frames, and characters; overall character scaling or two-dimensional background transformations must not substitute for it. Close-range weaving consists only of small lateral shifts and avoidance while advancing, without passing through bodies or solid components or expanding into a wide-angle orbit.

## 4. Allowed reconstruction

You may choose procedural modeling, armatures, or other editable articulated driving methods. Use boxes, spheres or ellipsoids, cylinders, cones, thin panels, and a few simple combinations, setting joints, openings, supports, and movable coarse blocks as events require. Do not pursue category-specific fine silhouettes or rebuild detailed characters or streetscapes by piling up large numbers of tiny primitives.

You may continue unseen back sides and distant blocks, and fill in continuous transitions, weight shifts, landing cushioning, and necessary residual coarse-block swinging between prescribed actions. These freedoms must not change the five dancers' persistent identities, count, first-frame positions, main action order, lead order, background-person assignments, or camera rhythm. Do not add dancers, handheld objects, pets, vehicles, decorative lighting effects, or unsupported architectural structures.

Steps, turns, and single-leg lifts must involve shoulder and hip rotation, linked knee and ankle motion, and changes in center of gravity and supporting foot; do not cover the entire video with the same looping pose. Preserve action categories including holding hands beside the head, wrist sways, extensions, open palms, pointing toward the front of the head volume, a horizontal palm before the forehead, and bent-elbow small fists. During self-contact, hand blocks reach the outside of the head volume or body surface without penetrating the head volume; do not add grasping or body contact between characters.

Close views are not a reason to add detail. Restoring facial features, complete fingers, clothing folds, hair strands, decorative chains, text, patterns, or realistic materials because they "look good," "look more like real objects," or aid recognition is explicitly prohibited. After micro-expressions, mouth opening, and fine hair changes are removed, retain the existing head orientations, body poses, pauses, camera, and durations; do not add nods, head shakes, or hand raises as substitutes.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline for the entire video. Each segment describes only action and cinematographic changes within the same shot, not a shot cut. Throughout the text, "red, yellow, maroon, blue, and pink" refer to the corresponding stable proxy entities. The entire video is silent; do not add music, dialogue, sound effects, subtitles, or titles. All gestures beside the face, beside the lips, and before the forehead are positioned relative to featureless head volumes; do not create mouths, eyes, or micro-expressions.

### [00:00.000–00:04.000] Five dancers hold the opening pose with hands beside their heads, full-body street view

Build the first frame according to the input image's L2 geometric constraints: blue is left of center, partly sideways and facing away; maroon is center-left, facing away; red is central, facing forward; yellow is center-right, facing away; pink is right of center, facing forward and partly sideways. Retain the raised arms, outward elbows, head orientations, and spacing at the feet. Blue and red have both arms near the head, maroon and yellow also mainly use bent arms beside the head, and pink has one hand beside the head.

The five dancers have only slight body bobbing and necessary small residual movement of coarse blocks; do not begin synchronized dancing or major position changes early. The camera maintains a distant full-body view with slight smooth drift; the paved foreground, trash bins on both sides, chairs, nearby trees, storefronts, and upper spatial elements remain visible together. Background pedestrians walk slowly or watch.

### [00:04.000–00:05.500] Opening pose continues, camera briefly steadies

The five dancers' foot positions and orientations remain essentially unchanged, with only small weight adjustments. The camera is nearly stationary and continues to retain the opening composition. Every frame must still be rendered from the three-dimensional scene; the input image must not be used as a substitute. Background people in front of the canopy and beside the storefront maintain natural small movements.

### [00:05.500–00:07.200] Bent-knee side sways, rear-facing dancers turn to join

The five dancers begin bending their knees and swaying their hips from the opening pose, with heads and upper bodies tilting and turning sideways, and hand blocks moving naturally away from the sides of the head. Blue, maroon, and yellow turn through actual steps, gradually facing the camera; red remains central, while pink turns her head on the right and extends her lower arm. The turns drive appropriate macro swinging of long-hair placeholders and skirt-like blocks.

The camera begins advancing at medium speed, gradually enlarging the full-body figures and producing actual parallax among objects on both sides. By the segment's end, all five are essentially facing forward in a slightly staggered row: blue left, maroon center-left, red center, yellow center-right, pink right.

### [00:07.200–00:09.500] Synchronized row dance, push toward the central three

The five dancers plant their feet fairly wide apart, linking alternating knee bends, side sways, and head tosses back. Arm actions include low outward extensions, raising one hand beside the head, and bent-wrist sways. Blue and pink maintain the group's actions at the ends; red alternates both hands between the sides of the head and the chest, with maroon and yellow slightly behind on her left and right.

The camera continues pushing toward the center, moving from a full-body shot to a closer group view, then emphasizing maroon, red, and yellow. Blue begins to be cropped by the left edge, and pink by the right edge. Red tilts her head and bends her body, drawing both bent hands toward the front of the head volume, becoming the most prominent central foreground figure by the segment's end.

### [00:09.500–00:10.800] Close view of the red proxy, central three extend their arms

Facing the camera, red performs bent-wrist, gathered-hand-block, and gentle swaying actions in front of the head volume, then extends one arm diagonally upward while keeping the other hand near the shoulder, bending her waist sideways. Maroon raises an arm upward at the left rear; yellow extends her arms and leans sideways at the right rear. The three echo each other without completely duplicating the same action. Preserve red's existing head motion without creating mouth opening or expression changes.

The camera reaches a medium close shot and makes a small lateral weaving adjustment, keeping red centered; the dancers at both ends are mostly offscreen or only partly visible. The close view clearly shows the three dancers' coarse torsos, arms, waist volumes, and mutual spacing, without adding clothing or accessory details.

### [00:10.800–00:13.200] High-low wrist sways followed by extensions, retreat to restore all five

Red moves one hand from beside the head toward the front, alternating both arms between high-low and outward-extended poses while continuing side-to-side waist and hip sways. Maroon and yellow alternate arm raises, wrist bends, and diagonal body leans; blue and pink at the sides also raise one arm, with the other hand moving beside the chest or lower.

The camera gradually retreats, bringing blue and pink fully back into frame and restoring a composition that clearly shows the group's legs and most foot placements. The five form a wide row, with red still centered and slightly forward. Skirt-like blocks, long-hair placeholders, and necessary hanging panels swing slightly with the actions, while the background canopy and streetlights again provide more complete spatial references.

### [00:13.200–00:14.300] Red proxy prepares to lead again, others sway low to the sides

Red draws her feet in and then steps out, raising one arm before moving the gesture toward the shoulder, maintaining a slight twist within an upright stance. Blue leans forward and tosses her head on the left; maroon bends her knees sideways; yellow lowers her body and reaches sideways; pink sways her hips and turns on the right. Their hand blocks transition toward positions behind the waist or beside the hips.

The camera changes from retreating to approaching red again without abruptly changing focal length. All five remain within the same clear street space, with no collisions during stepping and position changes.

### [00:14.300–00:16.800] Red proxy walks close to the front, open palms beside the head and pointing actions

Red walks toward front-center, opening both hands beside the head volume, then uses the minimum finger segments to point toward the front of the head volume or beside the shoulder, gently turning her wrists in coordination with the existing head turns and side leans. Remove mouth opening, expressions, and hair-strand changes without adding replacement actions. Maroon bends low and rises again at the left rear; yellow performs waist-side support and arm sways at the right rear; blue and pink continue dance steps on the outside and may be cropped at the edges.

The camera pushes in again to a medium close shot of red, with the head volume, upper body, and pointing gestures readable as the lower body gradually leaves the frame. The camera moves slightly around her forward-reaching hand blocks without passing through arms or the body. Coarse hanging waist panels sway left and right with her steps.

### [00:16.800–00:18.000] Red proxy yields front-center, yellow proxy takes the position

After tossing her head, red lowers her arms and cross-steps toward the front-left of the image; blue turns at the left rear, and maroon changes position from the middle rear. Yellow steps from center-right toward front-center, first raising both hands beside the shoulders with palms open; pink takes small forward steps on the right and moves her hands to the waist.

The camera briefly pulls back to make the five dancers' position changes readable. By the segment's end, red no longer occupies the center; yellow reaches front-center, red is front-left, pink is on the right, and maroon and blue are partly occluded in the rear row.

### [00:18.000–00:19.500] Yellow proxy central close view, hands turn before the head volume and forehead

Yellow continues stepping toward the camera while bending her knees and swaying her hips. Her hands transition from open-palm and overlapping poses below and in front of the head volume to one hand horizontal before the forehead and the other palm open forward, followed by a gentle wrist turn. Maintain her camera-facing head orientation and existing body actions without creating a smile. The long-hair placeholder and skirt-like block swing with the motion. Red performs low gestures near the front-left edge; pink is at the right edge or offscreen; blue and maroon continue the group dance steps behind yellow.

The camera moves toward yellow to form a medium close shot, continuously transferring the central subject from red to yellow without a cut. The background canopy, green auxiliary-colored man, and yellow-and-black auxiliary-colored man remain at the right rear, with character identities and spatial correspondence unchanged.

### [00:19.500–00:21.000] Yellow proxy waves and leans sideways, slight retreat reveals formation

Yellow sweeps one hand across the front or side of the head volume while extending the other arm sideways and downward, leaning sideways and then recovering while continuing bent-knee rhythmic motion with a wide foot stance. Maroon draws her hands toward the head volume at the right rear; pink performs gestures beside the head and arm sways on the right; red twists her body, raises a leg, and lands on the left. Blue is largely occluded by the central figures and must not be deleted.

The camera retreats slightly, restoring a wider composition and layered formation: yellow front-center, red front-left, maroon rear-right, pink right, and blue partly visible at the middle rear or left rear.

### [00:21.000–00:22.900] Slight move around to the right, red and yellow synchronize head-side actions in front

Red and yellow continuously bend their knees and toss their heads in the front row, performing pointing or near-head-side actions and wrist sways with hand blocks below and in front of the head volume. Red leans her body to one side and then straightens; yellow briefly draws both hands toward the sides of the head volume and then opens them out. Maroon and pink echo the action at the rear right with both hands near the sides of the head volume, while blue appears intermittently through gaps in the occlusion.

While making small forward and backward adjustments, the camera shifts gently toward the street's right side, still aiming mainly at the dancers. The large right storefront and its upper facade enter the composition more fully, while the near left storefront becomes more cropped; do not create the upper trademark. The projected relationships of the canopy and tree trunks change continuously; do not translate the entire streetscape as a two-dimensional background.

### [00:22.900–00:24.500] Red and yellow point beside their heads near the front, maroon and blue change positions in the rear row

Red at front-left and yellow at front-center bring finger segments near the sides of their head volumes, bend their wrists, and extend their other arms low and outward, with heads slightly tilted and facing the camera. Maroon performs similar head-side gestures at the right rear while moving closer to the center; blue reveals her upper body from behind and continues stepping; pink maintains the rear-row actions on the right. Remove smiling and mouth-opening depictions without changing existing head orientations or body poses.

The camera slowly approaches again; part of red's left side may be cropped by the frame edge, and yellow becomes the main central figure. The close view retains red's coarse waist wrap and hanging panels, maroon's coarse waist-side strip, and actual rear-row distances, without restoring pendant, knit, knot, or decorative-chain details.

### [00:24.500–00:25.500] Bent-elbow small fists, prepare to hand the lead to maroon

Yellow raises both elbows near shoulder height, with hand blocks closed, alternating shoulder and waist-and-hip sways; red bends her elbows in sync at the front-left. Maroon steps closer from the right rear into the central passage, blue follows behind or to her right, and pink begins gradually leaving the main framing area.

The camera pulls back slightly and adjusts its aim to leave room for the new front row. Preserve the lead order of red, then yellow, then maroon; maroon must not move ahead of yellow early.

### [00:25.500–00:26.500] Maroon reaches the center, four dancers form front and rear rows

Yellow yields toward the right, red remains on the left, maroon walks from the middle rear to front-center, and blue becomes clearly visible at the right rear. The four continue with bent elbows, shoulder sways, and small alternating steps. Pink remains the existing fifth dancer and is only gradually moving out of frame; she must not be deleted from the scene.

The camera briefly retreats to show relatively complete bodies of red, maroon, yellow, and blue. By the segment's end, maroon is the front-center subject, with red at the left rear, yellow at the right rear, and blue farther right, forming shallow curved front and rear rows.

### [00:26.500–00:28.300] Maroon steps forward in the lead, alternating leg lifts and hip sways

Maroon waves her hands away from the front or sides of the head volume and steps toward the camera. The four then continuously perform dance steps with one foot supporting and the other leg lifted with a bent knee or kicked gently backward, followed by a side sway after landing. Maroon twists her body, with the skirt-like block swinging outward and the coarse waist-side strip following the motion; do not create a fine chain. Red follows at the left rear; yellow lifts a leg at the right rear; blue lifts a leg, tosses her head, and performs head-side gestures on the right.

The camera remains forward-facing and moves gently toward them without a large orbit. The framing changes from a wider body view to a medium close shot of maroon, while still showing red, yellow, and blue's following directions, single-foot support, and landing actions. Pink is offscreen.

### [00:28.300–00:29.200] Maroon opens both palms, approaching the camera

Maroon continues forward, raising both arms from low side positions to form a high-low open-palm combination before the chest and head volume, turning her wrists and briefly opening both hand blocks toward the camera. Her head volume faces the camera, her body leans slightly sideways, and the long-hair placeholder swings with the existing action. Red raises a hand outward at the left rear, yellow extends an arm at the right rear, and blue echoes the gesture at the right edge.

The camera approaches further, with maroon occupying a large central area of the image. Hand blocks enlarge naturally through perspective without exaggerated distortion. Parts of red and yellow's bodies are occluded by her, and blue begins to be cropped by the right edge.

### [00:29.200–00:30.000] Maroon holds a horizontal palm before the forehead, ending in a central medium close shot

Maroon places one hand horizontally above the forehead, palm down, forming a forehead-shading pose; the other hand reaches toward the camera and opens, with a gentle wrist turn and the palm facing forward and slightly upward. Maintain a camera-facing head orientation and natural side lean. The head volume has no facial features; do not create a smile or fine hair covering the face. The short-skirt-like lower body and coarse waist volume remain visible.

Red at the left rear also raises one hand to the forehead while extending the other arm outward; yellow performs a forehead gesture at the right rear; blue appears only partly at the right edge, and pink remains offscreen. The camera ends in a central medium close shot of maroon, maintaining continuous motion without stopping abruptly into a photograph or fading out. The last valid frame must reach the stable, distinguishable final state described above, retaining slight body bobbing and necessary residual coarse-block swinging.

Output specification:
{"duration_seconds": 30.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 900}
