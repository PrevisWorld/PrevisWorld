CASE_ID: grp_camera_ref_vdb_0170e052c40a319a428d_i2v
Target level: L2

## 1. Target result

Independently produce a first-person continuous skiing video on a high alpine snow slope, completing an editable **L2 basic geometric proxy clay model scene**, articulated character animation, camera animation, basic materials and lighting, necessary checks and repairs, and the complete final video. The video actually rendered in this production is the official final video, with no subsequent appearance reconstruction or video processing stage. Delivering only code, a static scene, preview frames, or production instructions is not acceptable.

Represent all entities using boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations. Preserve subject counts, coarse proportions, spatial layout, contact and support, continuous skiing, and the target camera movement. Do not reproduce original colors, textures, realistic materials, detailed foliage, fine snow-surface granules, clothing construction, or equipment decorations. Do not restore facial features, fingers, clothing folds, hair strands, branch details, or other removed fine geometry for close-ups, visual appeal, or to make things "look more realistic."

The final video is one continuous shot. The camera starts over nearby open snow and, while continuously descending, makes smooth turns in the sequence left, right, left, right, left, finally heading down toward the open snow slope below and to the left of the central dense forest, remaining outside the forest throughout. Use a skier's first-person standing skiing height, not a drone view, an aerial overhead view, or a tracking shot around a visible skier. The target camera movement in Section 6 takes priority; its two-dimensional red line must not become a character trajectory or a visible line in the scene.

The official production environment is **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All three-dimensional scenes in the official final video and the delivered project must use Cycles, and every official output frame must actually be rendered through Cycles. Use only simple matte materials and stable auxiliary colors, with basic lighting to distinguish the snow slope, tree groups, mountains, cloud blocks, and character identity. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Matching the original image's colors, snow reflections, realistic metals, reflection and refraction, complex textures, volumetric clouds or fog, depth of field, or motion blur is not required.

Output at width 1280, height 720, landscape 16:9, one hundred percent output scale, constant 30 fps, duration 16 seconds, totaling 480 frames. The project uses frames 1 through 480. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid output frame range. The last frame starts at 15.967 seconds, and the ending state is reached at frame 480. Do not fill the duration by relabeling the encoded frame rate, changing the overall playback speed, stretching the image, or repeating still frames.

Remove ordinary text, trademarks, and decorative patterns. Do not invent content for unconfirmed distant signs in this case. Ignore platform watermarks, account text, added subtitles, scrolling comments, stickers, and other unrelated overlays. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound, and do not add visual events based on an audio track; the final video has no audio track.

Deliver the following four files in `/workspace/exports/`:

- `scene.mp4`: The complete L2 clay model video actually rendered through Cycles from the delivered project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the final proxy geometry, animation, camera, matte materials, basic lighting, and necessary self-created resources and caches.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, without relying on undelivered templates, temporary callbacks in the current process, or manual follow-up steps.
- `scene_manifest.json`: A valid JSON manifest consistent with the final scene and video.

Store previews, temporary frames, logs, and check records together in `/workspace/work/`.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`. No original video, other source frames, or contact sheet is provided. Do not request to view, retain, or compare against those materials, and do not read, search for, or request other cases, extra scene descriptions, or supplementary visual references. When taking over production, continue using only this query, this sole input image, and scripts, scenes, resources, and check records generated during production of this case.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified by the text. Representation granularity and appearance must follow this query's L2 requirements. Do not restore removed colors, textures, materials, lighting and shading, or fine geometry based on the input image, including facial features, fingers, clothing folds, hair strands, branches, decorations, and equipment details.

**All output frames, including the first frame, must actually be rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, or package it into the project.** The input image is not a base image that can be output directly. The red line in the image constrains camera movement only in conjunction with Section 6. It is not snow texture, ski tracks, a fence, or a subject's movement route, and must not appear in any rendered frame.

Build this scene using only procedural basic geometry and general-purpose tools. Do not obtain ready-made models, textures, HDRIs, environment maps, material packs, images, or videos from external asset searches, downloads, or generation services. Do not bypass these restrictions through webpage screenshots, caches, or third-party downloading. Scripts, simple matte materials, basic lighting, and necessary caches created during production of this case may be used. Save self-created resources with the project and record their sources; the input image is not a resource that may be packaged.

If the execution environment provides Blender MCP, with service name blender, you may use `get_scene_info` to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots. Use the full names, prefixes, and parameters defined at runtime. Blender CLI and FFmpeg may also be used for production, rendering, encoding, and checks. Do not view other concurrent cases.

The manifest uses five main fields:

- `SCENE_TITLE`: Record the L2 proxy scene title.
- `SCENE_SUMMARY`: Record a summary of the final proxy scene and main actions.
- `SHOT_PLAN`: Record the actual shot time interval and camera. Action segments within one shot do not count as cuts.
- `ENTITY_MANIFEST`: Record the correspondence between stable entities and actual object names in the project, describing coarse proxy composition and parts needed for events. Removed appearance fields are not required.
- `KEY_EVENTS`: Record key event times and contact and support relationships.

An entity may consist of multiple basic geometric objects, but must maintain the same identity throughout the video. Update the manifest in sync with scene changes. Do not enter unverified "checks passed" conclusions, and do not use the manifest as a substitute for checking the project and images.

Choose the fastest effective method for each check's purpose: use numerical and animation evaluation checks for specifications, whether motion actually takes effect, support for both skis, camera height, and forest-edge clearance; use viewport or Workbench checks for coarse silhouettes, layout, poses, occlusion, support, and continuous camera movement; EEVEE may be used for quick inspection of auxiliary color coverage and basic lighting trends. Finally, use the necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic light and shade, and L2 form readability. Consolidate repairs first, then recheck affected times. There is no need to rerender the entire video after every adjustment or repeat checks that provide no new information.

Save preview and official frames separately. For each check round, record its purpose, inspected times, scene version, engine, resolution, key quality settings, findings, and repairs, distinguishing numerical checks from actual visual inspection. Preview settings must not contaminate the final project. Before official saving and rendering, restore Cycles, full dimensions, the correct timeline, and official matte materials and basic lighting. Preview frames must not enter the official video, and the viewport cannot substitute for the final video.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the actual Blender version, actual rendering device, final engine, dimensions, output scale, frame rate, frame count, duration, actual number of checks, execution and encoding evidence, and self-created resource sources and limitations. Do not guess unknown items. Before completion, reopen the project and verify the animation and official settings of all final-video scenes; verify that the source code is executable and can rebuild the scene; fully decode `scene.mp4`; check H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 480 frames, continuous timestamps, and a 16-second duration; and use actual rendering records to confirm that no preview frames from other engines entered the final video. Do not calculate or verify hashes, and do not describe unfinished or unconfirmed items as completed.

## 3. Must preserve

### Starting composition and spatial relationships

The starting image is a proxy of a broad high alpine snow slope. Nearby snow occupies most of the lower image and connects continuously to the higher slope on the right; the terrain on the left descends toward a lower forest belt and valley. Large blocks of dense forest occupy the center through the upper right, with the forest edge extending diagonally along the slope and uneven heights among the front-edge tree crown proxies. Preserve a broad, continuous, skiable area of open snow below and to the left of the central dense forest. Do not fill it with trees, solid obstacles, or a cliff.

The only visible skier is in the middle distance, right of center, in a snowy gap to the right of the central tree group. The character is small in the first frame, with a height approximately one sixteenth of the image height. Preserve the position, standing skiing pose, and scale relative to nearby trees shown in the input image. Do not enlarge the character or move it to the center of the image to emphasize it. Distinguish character identity through a stable identifier, coarse volume, and auxiliary color; the original orange jacket or clothing colors are not required.

Across the upper background, large blocks representing a valley, layered mountains, and distant ridges extend from the left toward the center, with cloud blocks above the peaks and in front of the mountain slopes. Preserve a noticeable tilt in the starting image, with the overall direction of the distant mountains and slope rising toward the upper right. Create this jointly through the initial camera pose and actual terrain, rather than uniformly tilting all tree trunks as a substitute for camera roll. Subsequent image positions, projections, proportions, and occlusions change naturally with the target camera movement; do not freeze the first-frame composition throughout the video.

### Continuous snow slope proxy: snow_slope

Represent the snow slope with a continuous, editable coarse terrain mesh and a small number of rounded blocks, supporting the character and camera route. The terrain is higher on the right and lower on the left, and extends downhill along the direction of travel. Preserve the coarse heights, extents, and distribution of low rises, shallow depressions, main slope breaks, and local snow mounds. Do not make it a flat board or uniform waves.

Preserve necessary accumulated volume near the forest edge, with tree trunk bases meeting the local terrain. No floating tree bases or uniformly aligned row of bases. The open snow traversed by the camera must be connected, and terrain undulations must actually affect camera height and ski inclination.

Remove fine snow granules, scattered small clumps, fine scratches, overlapping old ski tracks, sparkles, and procedural roughness textures. Convey the sensation of gliding past through terrain undulations, parallax on approach, and basic light and shade, not through detailed textures replacing a three-dimensional slope.

### Central dense forest, right-side scattered trees, and left forest belt proxies

`central_forest` is the fixed tree group from the center to the upper right. Its interior may be merged into a small number of crown blocks of varying heights; represent front-edge trees responsible for the forest-edge silhouette, parallax, and occlusion with trunk rods and conical or ellipsoidal crown blocks. Preserve the tree group extent, protruding front-edge volumes, coarse crown widths, height variation, and open-route boundary. Remove layered fine branches, twig tips, needles, and snow decorations.

`right_trees` is on the higher slope on the right. Preserve the coarse scale differences between taller isolated trees and shorter slender trees, as well as clear snowy gaps between trees. Use trunk rods and a small number of crown blocks. Do not merge the scattered trees and dense forest into an opaque wall.

`left_forest` is in the lower area on the left and the distant valley, with slopes and clearings remaining between forest belts. Use simple trunk rods and crown blocks for nearer trees, and merge distant trees into large blocks with undulating edges. Preserve density variation, placement, and height variation. Do not replace the layout with an obviously evenly spaced array.

The tree groups remain rooted in the same terrain, with stable identities and positions throughout. Camera turns change only parallax and occlusion; do not move forests, rearrange trees, or replace backgrounds to manufacture camera movement. Basic cast shadows may help convey ground contact and slope volume; branch-shaped shadows or reproduction of the original lighting and shading are not required.

### Distant mountains, valley, and cloudy sky proxies

Use large blocks and simplified ridges for `mountain_backdrop` to represent the distant valley, rounder mountains in the middle-to-far distance, and more distant peaks and ridges. Preserve depth layers, main peak positions, ridge directions, coarse undulations, and image placement. Distinguish layers through volume, distance, occlusion, and a small number of stable auxiliary colors. Do not reproduce snow-cover patterns, narrow snow gullies, fragmented rock surfaces, or photographic atmospheric perspective effects.

Represent `sky_clouds` using a solid-color world background and a small number of opaque matte cloud blocks. Preserve the clouds' extent in the sky and the relationships in which some cloud blocks obscure distant peaks or sit in the valley or in front of mountain slopes. Clouds are independent three-dimensional proxies. Do not use mountain landscape images as backgrounds or turn clouds into patterns stuck onto mountain surfaces. The overall environment remains stable throughout the video. Do not add rapid weather changes, incoming dense fog, or blizzards; fine cloud edges, translucency, and volumetric scattering are unnecessary.

### Only visible skier proxy: skier_orange

Only this one visible skier appears. Do not add crowds, fellow skiers, or other moving subjects, and do not specify gender, age, identity, or facial details. `skier_orange` serves only as a persistent entity identifier; reproducing the color in the name is not required.

Use normal coarse human proportions, composed of a rounded featureless head, torso block, pelvis block, segmented upper arms and forearms, segmented thighs and lower legs, hand blocks, and foot blocks. Incorporate headgear occupancy into the simple head form; do not create goggles, facial features, helmet rims, or similar details. Incorporate clothing thickness only into the coarse torso and limb volumes. Do not create collars, cuffs, jacket panels, trouser folds, or glove details.

Preserve two slender ski proxies and two ski pole proxies:

- Represent both skis with long thin plates, maintaining their spacing, orientation, and correspondence to the foot blocks. Fix the foot blocks to the skis; do not create detailed bindings, boot buckles, or ski surface decorations.
- Represent the two ski poles with simple rods, one for each hand, usually angled toward the sides and rear of the body. Represent ordinary gripping through hand-block contact with the rods, without adding fingers, grip details, or pole-tip parts.

The character continuously skis simply downhill on the open snow slope, with knees slightly bent, upper body leaning slightly forward, and arms naturally spread for balance. Preserve necessary coordination of the hips, knees, ankles, and torso during slight changes of direction. Do not achieve skiing by merely translating a rigid whole. Both skis stay close to the local snow surface and incline with the slope, without penetrating the ground or floating. Maintain hand-block ownership and contact with the ski poles.

Do not add jumping, falling, stopping to talk, waving, chasing, or entering the forest. Extremely light disturbance near ski edges is not a required detail. If retained, use only a small number of coarse matte blocks to indicate its local extent; do not create dense snow-spray particles or detailed fluids.

The character route is independent of the red line. The camera does not lock onto the character or deviate from the target route to keep the character fully visible. The character may move to the image edge or leave the frame due to actual viewpoint changes, but the entity continues skiing along the same continuous snow route. Do not accomplish the exit with visibility animation or sudden position changes.

### Secondary mountain structure proxies

Represent the coarse placement and connections of a small number of mountain facilities in distant forest belts and slope gaps using simple upright rods, crossbars, and small hanging blocks. Necessary cables may be consolidated into thick rods. Do not reproduce precise cableway structures or equipment models, and do not add passengers, vehicle activity, or mechanical-operation events.

Represent short sections of paired curved boundary lines or rail-like structures on snow near the forest edge with two simple thick rods or strip geometries, indicating their positions along the slope and occupied area. Consolidate the few thin marker poles into short rods and small blocks, preserving only count relationships, positions, and coarse silhouettes. Original red, pink, or orange colors are not required. Do not add lettering or expand them into complex facilities. Keep unclear functions unclear.

These actual background structures differ from the red camera-movement annotation in the first frame; do not reconstruct the camera-movement red line as a snowfield facility.

### Basic readability and first-person viewpoint

Use stable basic lighting to make the volumes, layers, and ground-contact relationships of the open slope, tree groups, distant mountains, cloud blocks, and character proxy readable. Do not reproduce the original sunlight, sky color, snow illumination, or long character shadow item by item. Do not relight the scene for turns.

Preserve a relatively wide field of view, keeping the snow ahead, forest edge, and distant mountains readable as a whole. Do not add lens dirt, grain effects, artificial flares, strong depth of field, or blur effects.

The first-person viewpoint does not require showing the camera holder's body, arms, skis, or poles. If a partial shadow traveling with the camera is retained during the slight downward look in the middle section, it may be cast using coarse head, shoulder, and torso shadow-casting geometry that does not directly enter the frame. This is the viewpoint holder's shadow, not a second visible skier. The shadow must change with the camera and actual slope. Do not use a two-dimensional texture or screen overlay, and do not refine clothing or body appearance.

## 4. Allowed reconstruction

You may independently solve terrain scale, camera field of view, tree group depth, camera clearance, and character motion based on the sole input image and this text, using relative relationships to establish a coherent three-dimensional scene. Recovering a unique absolute scale or unique three-dimensional route is not required. The red line is a two-dimensional schematic; translate its turning intent into continuous, smooth skiing on the snow slope, rather than mechanically connecting straight lines with sudden corners.

Editable coarse terrain, basic geometry instancing, a character rig or other replayable articulated animation method, simple matte materials, and basic lighting are allowed. Technical implementation may be efficient, but must preserve coarse proportions, layout, passage space, necessary parts, motion degrees of freedom, contact, and occlusion. Do not rebuild detailed branch, clothing, or equipment models by piling up large numbers of tiny primitives, or pass off higher polygon counts, uniform smoothing, or added decoration as meeting L2 proxy requirements.

For backsides, tree group interiors, offscreen terrain, and occluded parts not shown in the input image, create only the coarse geometric continuation needed for continuous motion, reasonable occlusion, support, and route clearance. Do not invent new spaces, key hidden interfaces, complex equipment interiors, new characters, or new events. Preserve only coarse placement for indistinct distant facilities; do not interpret blurry shapes as precision machinery.

The camera route must always correspond to open snow. At every turn and major slope break, check local terrain height, field of view, clipping, and forest-edge clearance, maintaining standing skiing height relative to the local snow surface. The camera may have only small body-height fluctuations and continuous roll. It must not pass through trees, enter dense forest or solid terrain, or substitute moving the scene, scaling terrain, or switching backgrounds for actual movement.

For the character, check support under both skis, foot-block connections to the skis, hand-block correspondence with the poles, and necessary joint coordination. Animation and necessary caches must be replayable from the delivered project or explicitly rebuildable from the complete source code. Geometric simplification must not change subject counts, ownership, spatial relationships, action phases, durations, or final states.

## 5. Shot plan and sound requirements

The entire video has only one continuous shot. The following segments are movement phases within the same shot, not cuts. Turns transition continuously near segment boundaries, without pauses or sudden jumps. The only visible skier continuously skis simply downhill along its own open-snow route. Its exact changes of direction have no additional specified events, and no particular screen position or exit time is mandatory. The snow slope, forests, distant mountains, and facility proxies continuously maintain the same spatial layout.

### [00:00.000–00:03.200] First skiing segment spreading left from the first frame

Frame 1 reconstructs the input image's composition with the red line removed, using the three-dimensional L2 scene: a broad nearby slope, dense forest blocks from the center to the right, higher slope on the right, lower forest belt on the left, distant mountains and cloud blocks above, and a small-scale skier proxy in the middle distance right of center. Preserve coarse proportions, positions, pose, and starting tilt, without reproducing the original image's colors, textures, or fine appearance.

The camera immediately descends at a smooth, medium-fast pace while traversing left across the open snow slope. It mainly faces forward along the direction of travel, retaining snow ahead and the forest edge. The initial tilt transitions smoothly into the left turn, without first rising into the air or panning in place. Nearby coarse rises, shallow depressions, and slope breaks pass quickly, while distant mountains change less and the lower forest belt on the left opens out through parallax.

The character maintains a standing skiing pose with slightly bent knees, both skis close to the local snow surface, and hand blocks gripping two poles, with slight joint and center-of-mass adjustments along its own route.

### [00:03.200–00:06.400] Continuous transition into a right turn

Smoothly transition from the previous segment's ending state into a rightward traverse, continuing downhill throughout. Camera roll changes gradually with the turn. Do not make left-right transitions into rotation in place or backward movement along the original route. The visible proportion of the higher right-side slope and scattered tree proxies may increase with heading, while edge blocks of the central tree group produce more pronounced parallax.

The character continues skiing. If the camera's natural route reduces the relative distance, articulated limbs, bent-knee pose, foot-to-ski connections, both skis, and two rearward-angled poles should remain readable. Do not restore clothing panels, goggles, fingers, or equipment details because of proximity. Do not pull the character in front of the camera, make the camera chase it, or arrange a collision. Basic lighting stays stable, with ground contact and occlusion changing according to the actual viewpoint.

### [00:06.400–00:09.600] Left turn with a slight downward look at the snow ahead

The camera continuously transitions into the next left turn, maintaining standing skiing height and descending with the local slope. It may look slightly downward to show the coarse rises, shallow depressions, and local snow mounds ahead more clearly, while still retaining the forest edge ahead and some distant scenery. It must not become an overhead view looking only directly below. Do not add detail using packed-snow textures, overlapping fine tracks, or complex shadows.

The character continues to exist in the same three-dimensional scene; whether it is within the frame depends on the actual routes of both parties. If it moves out at the edge, it must leave continuously rather than suddenly disappear. The camera does not turn to search for the character.

If a partial shadow of the viewpoint holder is retained, it must be formed by coarse shadow-casting geometry and basic lighting and change with turns and the slope. It cannot remain fixed on the screen or introduce a second visible skier.

### [00:09.600–00:12.800] Right turn while continuing to traverse downhill

The camera transitions smoothly from the left turn into a right turn, maintaining a medium-fast, continuously forward-moving pace. The downward look gradually returns to a primarily forward-looking view. Nearby forest-edge crown blocks, scattered tree volumes, and snow-slope breaks reveal volume through parallax, without refining branches or snow characteristics.

Visible short curved structures, rod-and-block markers, and distant facility proxies enter or leave the frame only according to their fixed actual spatial relationships, not as new action subjects.

Tree groups remain fixed on the slope, and the open route retains ample clearance. The character continues simple skiing on its own route, whether visible or not, without added falls, jumps, pauses, or chases. Do not enter tree groups, clip through crown blocks, or suddenly shake violently in this segment.

### [00:12.800–00:16.000] Final left turn descending toward the open slope below and left of the dense forest

Continuously enter the final left turn while continuing downhill, heading toward the open snow below and to the left of the central dense forest. The heading follows the direction of travel, keeping the forest edge and skiable area ahead readable. Nearby tree proxies and the forest edge appear larger as the camera approaches, but the endpoint remains outside the forest, neither penetrating the central tree group nor entering the left forest belt.

Maintain continuous skiing speed and small body-height fluctuations, reaching the target ending state on the final valid output frame. Keep open downhill snow ahead and stable relationships among the mountain forests, distant mountains, and cloud blocks in the image. Do not end by slowing to a stop, fading out, going to black, cutting, or turning around to retrace the route. The character continues along its own continuous route, without being forced to reappear at the endpoint.

Sound requirements: The entire video is silent. Do not add music, dialogue, skiing sounds, wind sounds, or subtitles; the delivered video contains no audio track.

6. Camera movement requirements
Generate the target camera movement based on the supplied first frame, the red curve on the first frame, and the text requirements in this section.
Viewpoint: A skier's first-person near-ground viewpoint, not an aerial overhead view.
Curve direction: Start from the nearby snow at the lower image edge, first spread left, then turn right, left, right, left in sequence, ending on the snow below and to the left of the central dense forest.
Position movement: The red line schematically represents the camera's continuous skiing route on the open snow slope. Traversing and descending happen simultaneously; do not move backward along the original line or enter tree groups.
Camera height: Maintain standing skiing height relative to the local snow surface, descending with the slope, with only small body-height fluctuations.
Camera orientation: Mainly look forward along each travel segment, retaining the snow ahead and forest edge. Roll smoothly during turns, with a slight downward look allowed in the middle section. Do not lock onto the character.
Movement rhythm: Smooth medium-fast skiing throughout, with continuous rounded turns, no pauses, sudden jumps, or back-and-forth retracing.
Endpoint requirement: Make the final left turn toward the open downhill snow below and to the left of the central dense forest, still remaining outside the forest.
The first-frame red line and this section jointly specify the target camera movement. The red line is a two-dimensional schematic, does not require recovery of unique three-dimensional coordinates, is not part of the scene, and must not appear in the final video.

Output specification:
{"duration_seconds": 16.0, "fps": 30.0, "aspect_ratio": [1280, 720], "audio": "silent", "codec": "H.264", "shot_structure": "single", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "orientation": "landscape", "end_frame": 480}
