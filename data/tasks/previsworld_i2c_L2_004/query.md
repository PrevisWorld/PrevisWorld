# CASE_ID: youtube_uWi2mvrBRtY_i2v

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model animation**: no people appear, and the central burger closes on the wrapping paper on the tabletop. The suspended lettuce proxy with sauce first lands on the fried chicken proxy, then the top bun descends and presses the stack together, while surrounding crumbs slowly scatter and four cropped groups of food accompaniments on the left and right move outward and exit the frame. Preserve the subject count, rough proportions, stacking order, spatial relationships, contact process, action pacing, and fixed-camera composition, without reproducing the specific appearance of commercial food photography. This render is the final video, with no subsequent video processing stage.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, preserve, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified by the text. Representation granularity and appearance must follow the L2 requirements in this query; the input image must not be used to restore colors, textures, materials, lighting and shading, or fine geometry removed at this level. All output frames, including the first frame, must be actually rendered from a three-dimensional scene; the input image must not be used as a texture, background, projection, or compositing input, nor packaged into the project.

Use **Blender 4.5.3 LTS** to create editable proxy models, simple matte materials, basic lighting, a camera, animation, and the necessary checks and repairs. **The clay model video must be rendered and finally exported using the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles.

The final video must be **1280x720, at one hundred percent output scale, at a constant 30 frames per second, frames 1 through 94**. The target video track duration is **3.13 seconds**, the encoded duration after sampling 94 frames is **3.133333 seconds**, and the start time of the last frame is **3.100 seconds**. Frame 1 corresponds to zero seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range. The final state must be reached at frame 94. Do not globally retime, stretch, or alter the action pacing by relabeling the encoded frame rate.

Ignore promotional titles, corner logos, certification graphics, watermarks, and other non-scene overlays. Do not model, texture, or composite them, or replace them with blank strips or color blocks used as masks. Preserve the wrapping paper's physical carrier, spread, and support relationships, while removing all ordinary text, printing, trademarks, and decorative patterns. Ignore sound, do not infer additional visual facts from an audio track, and do not create dialogue, music, or sound effects. The final `scene.mp4` must have no audio track, and no subtitles may be added.

Use only procedural basic geometry and general-purpose tools. Do not obtain ready-made models, textures, images, videos, or additional visual references from external assets, the internet, or generation services, and do not download HDRIs, environment maps, or material packs. Scripts, projects, previews, and inspection records created during production of this case are allowed.

## 2. Reference roles

### Division of responsibility between the input image and text

The input image determines the starting composition and rough volume relationships, with particular attention to: the broad, horizontally extended central fried chicken, the narrower bottom bun, the thin cheese slice between the bottom bun and fried chicken, the lettuce and top bun suspended above them in sequence, the four groups of side food cropped by the frame edges, the horizontally spread wrapping paper, and the portions of the frame occupied by the tabletop and background. Do not treat overlays as entities, and do not add hidden ingredients because of overlay occlusion.

The text specifies the subsequent descent, contact, tilt, pressing together, settling back down, exits, and crumb motion. Rear and hidden portions should be extended only as needed to maintain rough volume and reasonable closure, without adding internal structures, new intermediate layers, or new subjects.

The input image is not a basis for restoring fine appearance. Do not restore sesame seeds, bread micropores, fine fried chicken coating flakes, leaf veins, finely curled edges, small sauce droplets, paper printing, wood grain, or fabric texture for the sake of close-ups, recognizability, visual appeal, or making things "look more like the real thing."

### Tools and checks

If the execution environment provides Blender MCP, the service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify it, and `get_viewport_screenshot` to assist viewing; full names, prefixes, and parameters are subject to their runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case, and do not inspect other concurrent cases.

Choose methods according to the purpose of the check:

- Use numerical checks and animation evaluation to verify dimensions, frame count, the fixed camera state, whether animation takes effect, and the gaps, contact, and support relationships between ingredients.
- Use the viewport, Workbench, or quick EEVEE previews to check rough silhouettes, composition, occlusion, descent pacing, chicken patty tilt, crumb extent, and the exits of the four accompaniment groups.
- Checks must cover the initial separation, lettuce settling into place, top bun contact and pressing, the lower surface revealed when the chicken patty tilts, and the final stable state.
- Use necessary representative Cycles frames from the final project to confirm simple matte materials, auxiliary colors, basic lighting, form separation, and contact shadows. Quick previews cannot establish that the final Cycles clay model appearance has been confirmed.

After consolidated repairs, recheck the affected portions; there is no need to rerender the entire video after every adjustment. Save previews separately from final renders, and do not mix preview frames into the final video. Before final saving and rendering, restore Cycles and all final specifications required by this query; viewport screenshots cannot substitute for the final video.

### Deliverables and truthful records

Deliver the following four items in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can run independently and reconstruct the delivered scene, including proxy geometry, animation, materials, lighting, the camera, and the organization required for rendering and encoding.
- `scene.blend`: The final project, which can be reopened and replayed, retaining the final animation, materials, lighting, camera, self-created resources, and necessary caches, without depending on temporary files that will disappear.
- `scene.mp4`: The complete animation actually rendered through Cycles from the delivered project, encoded as H.264, with yuv420p pixel format and no audio track.
- `scene_manifest.json`: Valid JSON containing the five main fields `SCENE_TITLE`, `SCENE_SUMMARY`, `SHOT_PLAN`, `ENTITY_MANIFEST`, and `KEY_EVENTS`, respectively recording the L2 scene title, actual scene summary, shot timing and actual camera, the mapping between stable entity identities and project object names, and key event times with contact and support relationships. Entity descriptions should use rough proxies and necessary moving parts; removed appearance fields are not required, and unverified "passed" conclusions must not be entered.

Place temporary frames, previews, and inspection records in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Record the purpose, time, version, engine, resolution, key quality settings, findings, and repairs for each actual check. Record numerical checks separately from visual inspections, do not falsely report the number of checks, and do not calculate or verify hashes.

Before completion, reopen the final project and verify the actual Blender version, Cycles, dimensions, output scale, frame rate, camera, and animation evaluation. Fully decode `scene.mp4`, check its 94 frames, constant frame rate, timestamps, duration, encoding, pixel format, and absence of an audio track, and use actual rendering records to confirm that no preview frames from other engines were mixed in. Verify that the source code can reconstruct the scene and that the manifest corresponds to the final implementation.

The environment record must state the actual software, devices, rendering and encoding execution evidence, actual random seeds, and sources of self-created resources. Do not claim that a particular GPU participated in rendering solely on the basis of saved device settings. The completion record must truthfully state the usage boundaries for this query and the sole input image, actual limitations, and unconfirmed items. Incomplete work must not be recorded as complete.

## 3. Must preserve

### Scene, composition, and camera

There must be zero people and zero hands throughout the video. The scene contains only the central food stack, four groups of partial side food, wrapping paper, tabletop, background curtain proxy, and crumbs. Do not add plates, utensils, drinks, signs, or other set dressing.

Maintain a single continuous shot; adjacent action segments are not cuts. The camera remains fixed throughout, with no dolly-in, lateral movement, orbit, or zoom. The camera position is close to, and slightly below, the height of the food on the table, allowing the front of the bottom bun and the underside of the suspended top bun to be seen. As the top bun descends, its domed top gradually enters the frame in full. Ingredients approaching one another and changes in occlusion must result from actual three-dimensional movement, not image scaling, incorrect subject scaling, or translation of the entire subject.

The central product sits slightly below the middle of the frame. The fried chicken's horizontal span is a little more than half the frame width, clearly wider than both bun halves; the bottom bun occupies roughly one-third of the frame width. Initially, the bottom bun, cheese, and fried chicken form the lower stack, the lettuce is suspended above the fried chicken, and the top bun is higher up with its upper portion cropped by the top edge of the frame. Preserve clear air gaps both between the lettuce and fried chicken and between the top bun and lettuce.

The complete burger remains centered at the end, with the bottom bun supported by the wrapping paper and tabletop throughout. The fried chicken protrudes beyond the bun on both sides and must not shrink into a uniformly sized circular intermediate layer during pressing.

Construct the background curtain proxy from large vertical thin panels combined with a few broad raised strips and grooves, filling the frame and preserving vertical undulation and background occupancy. Dense fabric folds, fabric texture, and fine ripples are not required, but do not replace it with a blank plane. Represent the tabletop with a fixed horizontal slab occupying only a relatively narrow strip at the bottom of the frame, preserving the support and contact relationships among the food, paper, and tabletop.

Do not reproduce the original image's warm golden studio look, bright background bands, original food colors, oily highlights, or defocus. Use simple matte clay models, a few stable auxiliary colors, and basic lighting to distinguish entities; auxiliary colors must be written into the Base Color of the materials actually used by Cycles, not merely set as viewport display colors. Depth of field, motion blur, realistic reflection, refraction, light transmission, and complex environmental lighting are not required. Original depth distances, cropping, and occlusion relationships must still be preserved; removing blur must not result in placing the side food in incorrect positions.

### Central food and fixed support proxies

- **Bottom bun**: Represent it with a low, horizontally oval cylinder or flattened ellipsoid, preserving rough width and height and the visible extent of its front side. Its bottom remains in contact with the wrapping paper throughout, without lateral movement. Remove toasted coloring, pores, and surface micro-relief.
- **Cheese slice**: Represent it with a thin plate between the bottom bun and fried chicken, extending horizontally beyond the bottom bun, with a broad drooping corner at the front and a rough upward curl at the right end. It carries stacking and support relationships, with thickness far smaller than that of the fried chicken, and must not become a thick spacer block. It stays essentially on the bottom bun, conforming only slightly during pressing, without flying away.
- **Fried chicken**: Use a few connected flattened ellipsoids or rounded blocks to form one broad, thick, left-right asymmetric proxy, preserving a rounder, thicker rise on the right and a lower, irregular silhouette on the left. Both sides clearly protrude beyond the bun. Remove dense coating, small protrusions, leaf debris, powder, and internal meat texture; do not use large numbers of small primitives to rebuild the crispy crust. A few large-scale silhouette variations are allowed to maintain the original asymmetric volume. Raising the right end must actually reveal the underside of the same chicken patty, without adding a separate meat patty or a new intermediate layer.
- **Lettuce**: Use a few connected broad, thin, curved plates to represent a loose cluster of leaves, slightly wider horizontally than the top bun, with a few large drooping leaf lobes along the front edge. The plates must express initial contact, subsequent spreading, compression, and slight rebound; they must not be simplified into a flat circular sheet that remains rigid throughout. Remove leaf veins, dense wrinkles, and finely serrated curled edges.
- **Sauce**: Represent it with a few broad, thin matte patches or short strips attached to the lettuce, preserving its placement on the leaf surfaces and portions of the front edge. It descends and deforms with the lettuce, without independently pouring, splashing, or dripping. Remove wet reflections, fine specks, and small droplet details.
- **Top bun**: Represent it with a half-ellipsoid or a blunt, flattened dome, with width close to the bottom bun and clearly smaller than the fried chicken's horizontal span. Maintain stable thickness, volume, and identity; its underside and domed top must belong to the same continuous object, and it must not suddenly turn from a thin sheet into a thick bun during descent. Remove all sesame seeds, pores, toasted patches, and fine surface structure.
- **Wrapping paper**: Represent it with a horizontally spread thin plate and a few large folded panels, supporting the bottom bun and extending far to the left and right, with upturned folded corners on the left and front edges and the right side extending toward the frame edge. Preserve thin edges, broad undulation, and contact relationships, without dense paper wrinkles or printing. The paper and tabletop remain fixed throughout and do not flutter as crumbs scatter.

### Four groups of side food proxies

There are upper and lower partial food groups on each side, totaling four groups, all cropped by the frame edges. Do not add complete products. Maintain a readable separation between the upper and lower groups on the same side, without merging them into one huge object.

Build each upper group on the left and right from a few rough blocks and thin plates to express a stack consisting mainly of a fried chicken block, a thin lettuce-and-sauce layer above it, and a cropped bun block on top. Represent each lower group on the left and right with a low bun block and a thin sheet along its upper edge, positioned close to the tabletop. Preserve each group's rough silhouette, proportions, depth, and cropping, without restoring crust, leaf edges, sesame seeds, or material details, and do not replace an entire layered group with a single sphere.

All four groups exit outward toward their respective sides; the two upper groups also move slightly downward. They do not approach the center and do not reenter after exiting.

### Scattering crumb proxies

Crumbs are already airborne around the burger at the start, with fallen crumbs also on the paper and tabletop. Represent them with rough small blocks, short thin flakes, and a few small pieces in different auxiliary colors distributed around the subject, preserving size variation, spatial extent, rotation, slow falling motion, and the intensified outward scattering during pressing.

Crumbs may use simplified instances, but must maintain visible scattering in multiple locations around the subject, rather than only a few token markers, and must not rebuild the fried chicken coating by restoring dense surface fragments. Distribution at the center, in front and behind, and on the right must have spatial depth; readable airborne crumbs must still remain on the right at the end. Do not create glowing points, star-like points, fireworks, smoke, or additional liquid splashes.

## 4. Allowed reconstruction

Boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations are allowed, with self-organized objects, parent-child relationships, keyframes, simple armatures, or shape keys to achieve the specified actions. The amount of geometry is determined by the degrees of freedom required by the events; do not restrict action through a fixed part count, or rebuild detailed sculpture with large numbers of tiny primitives.

The lettuce may use bending and rotation of a few plates and local height changes to express leaf lobes making contact first, the main cluster spreading and landing, compression by the top bun, and brief residual motion. The top bun is allowed only restrained soft compression and settling; the fried chicken may raise its right end and settle back down according to the timeline. All deformation must serve explicit contact, without exaggerated rubber-like deformation or completing the closure through interpenetration.

Crumbs may use procedural instances and simplified motion; high-precision physics simulation is not required. Preserve the sequence of crumbs already present at the start, intensified outward motion during pressing, subsequent rotating and falling, some landing on the paper and tabletop, and residual crumbs on the right at the end.

Unseen closing and support surfaces may be reasonably completed, but no new subjects, new intermediate layers, or hidden mechanical structures may be added. Do not invent micropores, fine wood grain, fabric texture, sesame seeds, fine leaf edges, decoration, or printing. Do not increase to detailed geometry for close-ups, aesthetics, food recognizability, or a closer resemblance to the input image.

Final materials must use only simple matte surfaces and stable auxiliary colors, and lighting must serve only readability of form, layering, and contact. Do not restore the original image's color matching, textures, realistic metals, oily reflections, complex transparency, volumetric effects, depth of field, or detailed fluid or cloth simulation. Geometric simplification must not change the central composition, ingredient stacking order, the relationship in which the lettuce settles first and the top bun presses afterward, or the outward exit directions of the four side food groups.

## 5. Shot plan and sound requirements

All of the following belongs to the same continuous shot from a fixed camera position; adjacent segments are not cuts. All ingredients, accompaniments, and crumbs use the L2 proxies described above. The entire video has no audio track.

### [00:00.000–00:00.500] Separated ingredients begin slowly closing together

For the first frame, establish a three-dimensional rough proxy composition based on the input image, without reconstructing promotional overlays or removed appearance details. The bottom bun, thin cheese slice, and broad fried chicken are below the center of the frame, with the wrapping paper spread horizontally. The lettuce with sauce patches is suspended above the fried chicken, with some broad leaf lobes drooping downward; the top bun is higher, showing mainly its underside, with its upper portion still cropped by the frame edge.

The lettuce descends slowly as a whole, with slight bending of the broad leaf lobes, while the lowest lobes gradually approach and begin touching the top of the fried chicken. The top bun descends at the same time but retains a clear gap from the lettuce. The fried chicken begins tilting slightly, raising its right side a little; the bottom bun and wrapping paper do not move.

All four edge food groups remain visible and begin drifting outward toward their respective sides, with the two upper groups also moving slightly downward. Crumbs are already slowly falling and rotating in the air; they must not appear suddenly only in the latter half.

### [00:00.500–00:01.100] Lettuce conforms to the fried chicken, and the top bun fully enters the frame

The drooping lettuce lobes establish contact first, followed by the main broad leaf plates gradually spreading onto the fried chicken, retaining loose volume through slight bending, unfolding, and local height differences. Sauce patches remain attached to the leaf surfaces at all times, moving with the plates without independently dripping.

The top bun continues descending, and its domed top gradually enters the frame in full; its underside remains visible as the gap to the lettuce narrows. Maintain the dome's rough volume, without adding sesame seeds.

The fried chicken's right end rises slowly, producing a slight tilt with the right higher than the left and revealing portions of its lower edge and underside; its central horizontal position remains unchanged. The cheese stays on the bottom bun and must not be carried upward and fly away.

The upper food groups on the left and right continue moving outward and slightly downward to exit, while the two lower bun proxies move closer to the left and right frame edges. The fixed camera, background, and basic lighting remain stable.

### [00:01.100–00:01.700] Lettuce settles, and the top bun contacts raised leaves

The lettuce is now supported by the fried chicken and no longer continues descending as an entirely suspended cluster, retaining only slight rebound and local conformation of the broad leaf lobes. The top bun continues approaching slowly, first touching the higher leaf plates and then gradually pressing down their tops. The visible gap must shrink from large to small, without direct interpenetration or a sudden jump to a closed state.

The chicken patty maintains its right-end-high pose. Preserve the layering of the chicken patty's lower edge, thin cheese, and bottom bun through rough surfaces and actual gaps, rather than substituting internal texture for geometric relationships.

Contact from above loosens more small block and thin flake proxies around the lettuce and chicken patty, sending them outward to both sides. The two lower accompaniment buns move out of frame; only narrow cropped portions of the upper food groups on the left and right remain. Do not confuse the continuing identities of the upper and lower groups on the same side.

### [00:01.700–00:02.300] Top bun presses the stack together, and crumbs scatter outward

The top bun lands on the lettuce, completing the main closure. Under pressure, the leaf plates spread toward the front edge and both sides, with some broad leaf lobes still extending from beneath the top bun and sauce patches partly exposed between them. The top bun does not pass through the lettuce or chicken patty, using only restrained soft contact and slow settling.

The chicken patty's right-high, left-low tilt begins to diminish as it slowly settles back toward the cheese and bottom bun. Closure throws surrounding small blocks and larger thin flakes outward, accompanied by rotation and falling; crumbs at the upper right and right side are more prominent, mixed with a few small pieces representing leaf debris.

Only small block silhouettes remain against the edges from the upper accompaniments on the left and right; they must not move back toward the center.

### [00:02.300–00:02.800] Finished burger gradually settles, and accompaniments complete their exits

The complete burger continues settling by a very small amount. The chicken patty gradually returns to a more stable horizontal pose and establishes more continuous support with the cheese below; its front edge and both sides still protrude beyond the bun and must not shrink into a regular circular patty during pressing.

The broad lettuce lobes have brief, slight residual motion, and the top bun does not bounce substantially. The last fragments of the left and right accompaniments exit the frame, leaving clear relationships among the central finished burger, wrapping paper, tabletop, and curtain proxy.

Crumbs continue spreading on both sides of the burger, with some landing on the paper and tabletop; a visible cluster of crumbs still moves through the air on the right. Keep the camera fixed, without creating enlargement of the finished burger through a dolly-in, zoom, or subject scaling.

### [00:02.800–00:03.130] Central finished burger display and residual crumb motion

The burger finishes settling at the center: the domed top bun, thin lettuce plates with sauce patches, broad and thick asymmetric fried chicken, thin cheese slice, and bottom bun form a clear stack. The top bun is centered, the fried chicken protrudes on both sides, the bottom bun firmly contacts the wrapping paper, and the paper remains supported by the tabletop.

All side accompaniments have left the frame, with no new products, text, or signs added. The main ingredients retain only extremely slight residual settling motion. Crumbs continue rotating, drifting downward, and moving outward, with readable final airborne debris remaining on the right; do not make all particles disappear simultaneously.

Frame 94 presents the complete, stable L2 finished state, preserving rough volume, vertical background undulation, contact shadows, and clear support relationships. Do not restore fine food qualities, fade out, cut to black, or overlay text.

Output specification:
{"duration_seconds": 3.13, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 94}
