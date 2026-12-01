# CASE_ID: youtube_navWzVv_nPE_i2v

## 1. Target result

Independently produce a **25-second, 1280x720, constant 30 fps, 750-frame, single-shot, landscape, silent** mountaintop aerial video. The target is an **L3 detailed geometric clay model**: complete terrain and character modeling, continuous animation, camera flight, necessary checks and repairs, and the final video. Do not produce basic geometric proxies that only make the categories recognizable.

The scene is a rocky mountaintop beneath cloud cover. An adult man wearing a collared long-sleeved shirt and long trousers stands on the central rocky ridge. The camera flies continuously around him from a drone perspective, first descending slowly, passing through a lower side view, and then rising while continuing to orbit. Use real three-dimensional spatial parallax to progressively change the projected positions of rocks, grass clumps, hikers, and distant mountains, ultimately revealing the mountaintop and valley from a high position on the other side. Preserve the recognizable mountaintop silhouette, rock strata directions, vegetation distribution, human proportions, clothing structure, poses, occlusions, and contact relationships.

Use **Blender 4.5.3 LTS**. **Cycles must be used to render and finally export the clay model video**. All three-dimensional scenes in the final video and the delivered project must use Cycles, with the output scale at one hundred percent. The video actually rendered for this task is the final video; there is no subsequent appearance replacement or video processing stage.

Use simple matte clay model materials and stable auxiliary colors, with basic lighting that makes the geometry legible. Rocks, soil, vegetation, clothing, and the backpack may be differentiated using a small number of neutral grays and low-saturation auxiliary colors; auxiliary colors must be applied to the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Names below such as light blue shirt, red hat, white clothing, peach top, blue backpack, and magenta top serve to maintain entity recognition and do not require matching the exact colors of the input image. Do not restore photorealistic rock textures, weathered mottling, fabric patterns, skin microdetail, realistic reflection or refraction, volumetric fog, depth of field, motion blur, or the original image's lighting and shading.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against such materials. The input image constrains the subject, entity count, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent actions, cinematography, and timing are specified here. The representation granularity and appearance are governed by this document's L3 requirements. Do not restore colors, textures, materials, or lighting removed at this level based on the input image. **All output frames, including the first frame, must actually be rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, or package it into the project.**

Do not read or request other cases, design observations, additional scene descriptions, or supplementary visual references. Use only procedural geometry, simple materials, general-purpose tools, and scripts, projects, resources, previews, and inspection records generated during production of this case. Do not call external asset search, download, or generation services; do not obtain models, textures, HDRIs, environment maps, material packs, or other images from the internet, or obtain them indirectly through webpage screenshots, caches, or other services. Save self-created resources and necessary caches with the project, and truthfully record their sources.

This case has no legible scene text that needs to be added; do not reproduce clothing patterns, brands, or ordinary labels. Ignore watermarks, accounts, subtitles, scrolling comments, stickers, and other overlays unrelated to the filmed scene. Do not model, texture, or composite them, or replace them with blank bars or color blocks. Ignore sound, and do not infer additional visual facts or off-screen events from sound. The final video must have no audio track.

Deliver to `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the complete scene, animation, camera, materials, lights, and necessary self-created resources and caches.
- `scene_manifest.json`: A scene manifest consistent with the actual project and final video.
- `generated.py`: Complete, independently executable Blender Python source code that can rebuild the delivered scene, without relying on the input image as a rendering resource or on temporary state existing only in the current session.

Place previews, temporary frames, logs, and inspection records together in `/workspace/work/`. Do not deliver only code, still frames, or production instructions.

## 2. Reference roles

### Responsibilities of the input image and text

The input image constrains the geometry and projection relationships of the starting image. The opening is a wide mountaintop view from a relatively high camera position: the central man is small but fully visible, horizontally centered in the image, with his body straddling the image's horizontal midline; two nearby hikers in low postures are at the lower right, two standing people are on the rear-left ridge, and about four hikers are on the more distant summit at the rear right. The foreground rocky slope occupies most of the lower half of the image, with the valley and multiple layers of distant mountains unfolding behind it, and a large area of cloudy sky retained above.

This text completes the persistent scene structure, terrain revealed later, character actions, and timing of the single shot. Unseen rear surfaces should only be reasonable geometric continuations supporting a continuous orbit; do not invent buildings, caves, hidden facilities, or new subjects. Do not infer identities, text, or decoration from indistinct facial details or small distant objects.

Surface mottling, exact colors, fabric patterns, and atmospheric imaging in the input image are not reproduction targets. From the opening onward, use the detailed geometry, matte materials, stable auxiliary colors, and basic lighting specified here.

### Tools and production method

If the execution environment provides Blender MCP with service name `blender`, you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; use the runtime definitions for full names, prefixes, and parameters. Blender CLI and FFmpeg may also be used. Operate only on this case's scene and workspace.

First establish three-dimensional terrain, characters, and a camera matching the input image's projection relationships, then complete the continuous flight and local character actions. Use actual camera projection to check character sizes, ridge heights, occlusions, and frame entries and exits. Do not fake the orbit by moving the entire mountain, sliding distant background images, or scaling characters in two dimensions.

Maintain stable entity identities for each character, the backpack, major terrain regions, and the marker pole; an entity may consist of multiple project objects. The manifest's five main fields are:

- `SCENE_TITLE`: Record the title of the clay model final video.
- `SCENE_SUMMARY`: Record the actual scene, scope of L3 representation, and summary of major actions.
- `SHOT_PLAN`: Record shot time intervals and actual camera movement.
- `ENTITY_MANIFEST`: Record the correspondence between entities and actual object names in the project.
- `KEY_EVENTS`: Record key events and contact and support relationships.

Keep the manifest synchronized with the final implementation. Do not continue to record removed PBR, reflection, fogging, or focus effects, do not enter unverified "checks passed" conclusions, and do not add a separate appearance-description attachment.

## 3. Must preserve

### Mountaintop and foreground terrain

The mountaintop is not a flat disk, but a broad, gently rounded ridge crest falling away on all sides and composed of multiple exposed rock bands. The central man stands on a short raised stretch of broken rocky ridge; the nearby slope is steeper, with interspersed layered rocks, fissures, bare soil, and vegetation. The gentler rear summit edge has an irregular bare-soil footpath, bordered by low plants and clumps of dry grass.

Rocks must have distinct silhouettes of inclined slabs, elongated rock ribs, and angular broken blocks; do not replace them with uniformly sized round stones scattered everywhere. Preserve the overall thickness of the broad, thick, continuous outcrop at the lower left of the input image, its main longitudinal cracks, and its connection to the surrounding slope. Preserve the diagonal arrangement, slab thickness, deep grooves and gaps, and staggered relationships of the groups of narrow, elongated rock slabs from the center to the lower right. Scatter differently sized fragments beside the large rock masses, preserving local overlaps, support, and real thickness, rather than covering the area evenly. Rock strata directions and major outcrop positions must remain stable; do not replace the overall landform with randomly scattered stones.

Represent rocks using simple matte regions of light gray and a small amount of darker gray, without dense dark markings, weathered patches, micro-bump detail, or roughness textures. Use actual geometry for cracks, fracture faces, and gaps between slabs that affect silhouettes, layering, and occlusion.

Soil is mainly located in rock crevices, on the small platform near characters' feet, and along the ridge footpath, differentiated by a uniform low-saturation soil auxiliary color. Keep soil-rock boundaries irregular; a few fragments and grass clumps may form transitions, without soil-grain textures. Preserve only the extent and position of the small patch near the rocks below and in front of the central man's feet using a simple matte auxiliary color; do not expand it into a red line, text, or a conspicuous sign.

Vegetation includes low ground cover, grass clumps with slender blades, dry grass clumps, and scattered low shrubs. Preserve the upward-reaching, slightly outward-spreading silhouettes of grass stems and blades, concentrated mainly between rocks and on the gentler summit areas; ground cover follows fissures, slope bases, and the outer ridge edges. Low shrubs should retain their clustered volume, main branches, and the outer silhouettes of leaf groups. Dense repetitive small leaves may be generalized; individual grass stems and fine leaves need not all be modeled, but vegetation must not all be replaced with spheres or uniform turf. Preserve the patchwork of interspersed soil, rock, ground cover, and dry grass. Do not add tall woodland covering the foreground mountaintop.

The bare-soil footpath on one side of the mountaintop is gradually revealed during the orbit and becomes part of the foreground in the middle section. Beside the path is a slender, plain-colored marker pole with no legible text, with a small light-colored footing or ground marking around its base. The pole has no large sign face, flag, or extra decoration and is fixed to the ground. As the camera flies, it moves in projection from the right toward the foreground and then toward the left; do not create this projection change by moving the pole.

### Surrounding mountains and distant scenery

At the opening, the left side of the mountaintop descends into a deep valley, with ground-cover regions alternating with exposed rock bands along the slope. Represent the small-scale winding road far down in the valley as low-contrast narrow-band geometry, retaining a few light-colored land divisions beside it, without detailed foreground road infrastructure.

The background consists of continuous layers of mountains, valleys, and undulating mountain shoulders. Near layers retain major slope breaks, rock bands, and vegetation-cluster regions; distant layers retain recognizable ridgelines, peak shapes, and valley openings, with depth differentiated by simple matte materials becoming lighter and lower in contrast layer by layer, not by volumetric fog or textures. Preserve the position of the sharper distant peak near the center-right horizon in the opening.

After the camera has orbited, a nearer ridge with a gently rounded summit enters from the left, with a large scree slope and shrubs and tree clusters growing along depressions. Preserve these regions' volumes, major boundaries, and contributions to the mountain silhouette, without leaf textures or scree microsurfaces. This ridge becomes the main mountain behind the man in the middle section, then slides out to the right, revealing a broader valley, conical mountain shoulders, and a long, broad distant ridge.

Generalize land color differences and extremely faint settlement-like specks in the distant valley as sparse, low-contrast surface regions. Do not generate recognizable buildings or invent houses, towers, or landmarks. All mountains must have sufficient three-dimensional continuation to support continuous orbital parallax; do not use a single stationary distant plane as the entire mountain range.

### Central man

The central character is a slim adult man with short hair, wearing a collared long-sleeved shirt, long trousers, and shoes enclosing the feet. Use a light blue auxiliary color for the shirt, darker neutral colors for trousers and shoes, dark matte solid hair clumps for the hair, and a simple stable auxiliary color for skin, without pursuing the original image's skin tone.

Preserve head-to-body proportions, shoulders and neck, elbows and wrists, hips, knees and ankles, shoe shapes, and the division between shirt and trousers. The collar, cuffs, hem, and main folds at the shoulders, elbows, and knees should have geometric layering; do not substitute an unclothed-looking humanoid made of stacked cylinders. Retain simplified facial structure sufficient to identify head orientation, without inventing indistinct fine expressions, makeup, or skin details. Hands should retain palms, thumbs and other fingers, and naturally bent finger joints.

He stands on raised rocks with his feet apart, one foot on a slightly higher rock surface, knees naturally relaxed, and both arms mostly hanging at his sides. At the opening, his body faces near the camera and his head looks outward; he remains on the same small stretch of rocky ridge throughout the video, without walking down the mountain, running toward the camera, or rotating with the camera to remain front-facing. The orbit should naturally show his front, side, back, and then gradually his other side and front. Allow only slight head-looking movements, breathing, and weight shifts; do not add waving, jumping, or exaggerated performance. Do not enlarge indistinct small parts near his hands into camera equipment or other conspicuous props.

### Two nearby hikers and the blue backpack

At the opening, the pair are on a lower soil-and-rock platform to the lower right of the central man, separated from him by rock bands and grass clumps.

- **Person in a red hat and white clothing**: Wears a hat with a recognizable crown and brim, identified by a red auxiliary color; wears a light-colored top and light-colored long trousers, with a blue backpack and dark straps near the back. At the opening, sits low or half-squats beside a rock, with knees bent, torso leaning forward, and both hands near the fronts of the legs.
- **Person in a peach top**: Wears a top with a low-saturation peach auxiliary color and dark long trousers, and has short hair; the torso bends distinctly toward the ground and the legs are bent, near the person in white and the backpack. Do not replace this auxiliary-color region with a conspicuous fluorescent color.

Both mainly remain in low postures, with small rising, bending, and arm adjustments, without walking long distances along the slope. In the middle-to-late section, the person in a red hat and white clothing gradually stands, and the person in a peach top also transitions from a lower posture to a more upright one. Clothing should retain major folds, compressed contact, and folding caused by posture changes; shoulders, elbows, and wrists must move in coordination with hips, knees, and ankles, with reasonable contact between soles, buttocks, or hands and the corresponding rock or soil surfaces when sitting against rocks, crouching, or standing up. Visible hands must not be replaced with fingerless hand blocks. When hands rise near the head, preserve palm and finger directions and natural bending, without inventing a definite held object.

The blue backpack is always the same object. Preserve its thickness, main bag shapes, and straps, without reproducing labels, woven texture, or decorative stitching. At the opening, it is close against or overlapping the back of the person in white; later it is near the rocks and ground beside the pair, and at the end it is clearer beside the feet of the person in a peach top. Do not show the backpack both on a back and on the ground at the same time, or add a second bag. The removal from the back is unclear and may occur naturally during low postures and rock occlusion, without adding a conspicuous item-removal or handover storyline.

### Other hikers on the ridge

At the opening, two standing people are on the rear-left ridge, one taller and one slightly shorter, both wearing light-colored or gray-pink auxiliary-color tops and dark long trousers. Preserve their differences in build, clothing silhouettes, and independent identities. Do not reproduce checks, small checks, or mottled patterns on the tops; stable light-gray and gray-pink value differences may distinguish them. The pair remain by the ridge edge, shift slowly, or look at the scenery, without walking in neat synchronization. During the orbit they overlap, then project from behind the central man toward the rear right, and eventually leave the right edge one after the other; do not simulate occlusion by deleting the characters.

At the opening, about four hikers are on the distant rear-right summit edge, clearly farther away and smaller than the central man. One is identified by a magenta auxiliary-color top; the others use a few auxiliary colors such as light gray, gray-green, or warm gray, retaining value differences in lower-body clothing and the silhouettes of long trousers, shorts, and exposed lower legs. Do not invent indistinct patterns or clothing details. The group maintains loose spacing, short-distance movements, and sightseeing postures; do not expand it into a dense crowd.

Keep the overall character count at around nine, as seen in the opening, without adding tourist crowds. People revealed on the other side of the mountaintop and at the lower-left edge late in the video should be implemented only according to the counts, clothing silhouettes, and projection relationships in the timeline; do not claim unconfirmed identity correspondences between near and distant people, or duplicate characters merely because they reappear. Maintain stable character identities in the project so that occlusion, exits, and reappearances are continuous and believable. Do not reproduce the original check pattern on the light-clothed hiker at the lower left in the final section; maintain recognition through clothing silhouette, long trousers, stable auxiliary color, and the rock surface on which the person stands.

### Sky, basic lighting, and geometric legibility

Preserve the compositional relationship of a large expanse of cloud-covered sky; do not change it to clear blue sky or a plain white empty background. A simple gray-white environment background and a few broad, gently curved, layered cloud-like surfaces may express differences in cloud thickness, without realistic cloud volumes, scattering, halos, or weather simulation. Do not use the input image or external images as the sky.

Use broad, stable basic lighting to make characters, slab thickness, slope breaks, grooves, and contacts legible. Do not match the source image's exposure, color temperature, shadow shapes, or wet appearance. Keep foreground geometry and characters clear, and distinguish distant scenery through degrees of simplification and matte-material value layers. Do not obscure the subject with thick fog or conceal structure with shallow depth of field.

The flight is stable, without handheld shake or noticeable roll. Do not add dramatic sunsets, light shafts, lighting changes, or sudden weather changes anywhere in the video.

## 4. Allowed reconstruction

Detailed terrain, layered rock masses, geometric fissures, instanced grass clumps, simplified leaf groups, and necessary character rigs or equivalent deformation systems are allowed. Use procedural variation to establish rock strata, fracture faces, differences in rubble sizes, and vegetation-cluster distributions, not fine weathering textures, fabric textures, or photorealistic microsurfaces.

Walking, crouching, standing up, and raising hands must involve corresponding joint changes and support transitions, not just translation of an entire rigid humanoid. Major clothing folds may be implemented through modeling and controlled deformation; precise cloth simulation is not required. Indistinct faces and backs of clothing should only receive reasonable geometric continuation, without added logos, jewelry, equipment, or narrative actions.

Adjusting the real camera arc, flight distance, and height changes according to their projected effect is allowed, so that the initial composition and the timeline's specified occlusions, shot sizes, and parallax hold. The camera must actually travel continuously around the outside of the mountaintop; do not substitute in-place camera rotation, sudden repositioning, subject scaling, a mountain turntable, or cut shots. Keep the central man near the center of the image, with his full body uncropped. His height in the image should vary little throughout the video; the main changes come from viewing different sides and revealing the terrain, without suddenly pushing in to a close view of him.

### Checks and final rendering

Choose effective methods according to the purpose of each check: first use numerical or API checks for specifications, animation evaluation, character support, and the camera; viewport, Workbench, or fast EEVEE previews may be used to check terrain silhouettes, composition, occlusion, action, frame entries and exits, and flight continuity. Finally, use the necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic lighting, and the legibility of detailed geometry. Fast previews cannot establish that the final Cycles clay model appearance has been confirmed, and the full video need not be rerendered after every adjustment.

Focus checks on the opening projection, the low side view after the nearby ridge enters in the middle section, the marker pole passing through the foreground, the pair standing up and the backpack changing position, and the final high wide view. Check contact between soles and sloping rock surfaces, whether crouching characters intersect rocks, whether grass clumps unreasonably engulf bodies, and whether ridge occlusion is real and continuous. Slab thickness, main cracks, clothing folds, hand poses, and grass-clump silhouettes must be reviewed at a resolution sufficient to recognize them; do not judge completion solely from thumbnail previews.

Store previews separately from final frames, and do not let temporary engine or quality settings contaminate the final deliverables. Before final saving and rendering, restore and verify Cycles, one hundred percent dimensions, the correct camera, and complete animation; `scene.mp4` must not contain preview frames from other engines, and a viewport cannot replace the final video. Animation and necessary simulations should be baked or explicitly reconstructable from the source code.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Inspection records should state the actual purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs, distinguishing numerical checks from visual checks. Record the actual number of checks, with no fixed required number of rounds. Do not repeatedly review the same result without obtaining new information, and do not calculate or verify hashes.

The environment record should truthfully state the actual Blender version, confirmable devices and rendering configuration, actual execution and encoding methods, random seeds, sources of self-created resources, and limitations, without guessing unconfirmed hardware. A device being available does not mean its actual use for final rendering has been confirmed; fill this in based on execution records.

Before completion, reopen `scene.blend`, check the camera, animation, resources, and Cycles settings, and confirm that `generated.py` can rebuild independently. Fully decode `scene.mp4`, verifying H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 750 frames, 25 seconds, and continuous timestamps, and confirm from actual rendering records that the entire final video comes from Cycles. Also check that the manifest matches the actual objects, shot, and events. Truthfully record anything unfinished or unconfirmed, without false completion claims.

## 5. Shot plan and sound requirements

The entire video consists of one continuous shot; the following segments describe only changes within that same shot, not cuts. The project runs from frame 1 to frame 750, with frame 1 corresponding to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The last frame begins at 24.967 seconds, and the required end state must be reached at frame 750; the total video duration is 25 seconds. Produce according to these times, without filling the duration by relabeling the encoded frame rate, changing the overall speed, stretching, or repeating still frames.

### [00:00.000–00:02.500] Begin with a high wide view, establishing the mountaintop layout

Use the input image as the geometric and projection constraint for the first frame, rerendered from the three-dimensional scene: the man stands on the central broken rocky ridge, the nearby person in a red hat and white clothing sits low, and the person in a peach top bends beside them, both at the lower right. Two people at the rear left stand on the summit edge falling toward the valley, while about four people at the rear right are loosely distributed on the more distant ridge crest. Cloudy sky, layered mountains, and the foreground rocky slope together form a broad aerial wide view, all using the clay model materials and auxiliary colors specified here.

The camera immediately begins a slow lateral orbit around the outside of the mountaintop, descending slightly and continually aiming near the central man. Nearby rocks and the two low-postured people gradually move toward the lower middle of the image, while distant peaks slide more slowly to the right, creating real parallax at different depths. The person in a peach top makes one very small lifting motion of the lower back and torso before bending forward again, remaining on the original platform; the person in a red hat and white clothing remains seated low or half-squatting.

### [00:02.500–00:06.500] Continue the descending orbit as the distant right-hand group gradually exits

The camera continues orbiting in the same direction and descending slowly. The central man remains almost fixed at the center of the image, with his feet on the same group of rocks, gradually seen from a more side-on angle. Foreground diagonal rock ribs move left, revealing plant clusters and soil in rock crevices.

The distant right-hand group moves toward the right edge as the viewing direction changes, with some people shifting gently; they are cropped by the edge one after another. The person in the magenta auxiliary-color top leaves later and is essentially out of the right side by the end of this segment. The projections of the two people in light tops and dark trousers at the rear left gradually approach each other, partially overlap, and move behind the man, without disappearing or merging into one person.

The nearby pair move from the lower right to slightly left of the lower center. The person in a peach top continues bending toward the ground, while the person in white slightly adjusts the seated posture, shoulders, back, and legs, with the blue backpack still close beside them. There is no cut or noticeable zoom.

### [00:06.500–00:10.500] The two low-postured people shift to the left, revealing the red-soil platform

Continue orbiting and descending in the same direction. The projections of the two low-postured people and their small platform move toward the lower left, while the main character remains fully visible, standing in the center. The person in a red hat and white clothing raises the upper body slightly from the low seated posture, then bends low near the adjacent rock, while the person in a peach top remains bent over; hands and feet naturally adjust their support without leaving this small rock-and-soil platform.

The two standing people originally at the rear left gradually appear on the ridge crest behind and to the right of the main character, first overlapping and then becoming separately visible. The gentler bare-soil footpath and thin marker pole on the right begin to become clear. The visible extent of the light-colored land divisions, narrow road, and distant mountain shoulders in the valley increases, while distant mountains retain low-contrast layers without suddenly gaining detail.

The blue backpack begins to show more beside the rocks at the back side of the person in white, no longer appearing only as a silhouette against the back; maintain the same bag and its continuous positional relationships, without duplication or sudden jumps.

### [00:10.500–00:13.000] A lower side view as a green nearby ridge enters from the left

The camera descends to a lower aerial height close above the mountaintop, with a clearly shallower downward angle than at the opening, while still showing the upper surfaces of foreground rocks, dry grass, and the dirt path. The central man is seen from the side or rear quarter, with his body and the rocky ridge beneath his feet remaining stable.

A nearer, gently rounded ridge enters from the left, with scree slopes and shrub clusters unfolding along mountain depressions, represented by actual slopes and regional geometry; the more distant valley recedes in the center. The two people in light tops and dark trousers at the rear right shift gently along the summit edge, their projections continuing to move right. The thin pole and light-colored footing beside the right-hand path are clearly visible.

The nearby pair are on the left slope, with the person in white still low and the person in a peach top continuing to bend forward; parts of their lower limbs begin to be occluded by rocks or grass clumps. The blue backpack stays near the adjacent rocks and ground, without intersecting bodies or rock surfaces.

### [00:13.000–00:15.500] Orbit to the man's back as the two standing people leave the right edge

The nearby rounded ridge moves from the left to behind the central man, occupying a more substantial area of the background while retaining geometric regions of rock bands and vegetation clusters. The camera continues flying at a relatively low height, gradually revealing the man's back; this is caused by the camera orbiting behind him, not by the character turning with the camera.

The original two people in light tops and dark trousers are cropped out by the right edge one after another, leaving the image entirely around the end of this segment. The marker pole and footpath slide from the front right toward slightly left of the foreground center, while the pole and its footing remain fixed to the ground.

On the left, the person in a red hat and white clothing gradually extends the legs and raises the torso into a more upright posture; the person in a peach top stays lower, then raises the upper body slightly. Their lower bodies are intermittently hidden by mountaintop rock bands and grass clumps. Preserve coordinated movement of hips, knees, ankles, and torso during the rise, without a sudden pop upward. The blue backpack stays close beside them.

### [00:15.500–00:18.500] Pass through the low view as the nearby ridge moves right

The camera continues orbiting in the same direction, passing through the lower viewing-angle phase and beginning a smooth transition toward the subsequent rise. The central man remains standing on the same group of rocks, with the back view gradually changing to the other side, and only slight changes in where his head looks.

The rounded nearby ridge moves from behind the main character toward the right half of the image, revealing the valley on the left and more distant layered mountains. The bare-soil path passes through the bottom of the image, and the marker pole moves toward the left edge. Dry grass clumps, flat rocks, and ground cover create clear foreground depth and interwoven occlusion.

The nearby pair are now behind and below the main character on the left, largely occluded by the rocky ridge and grass clumps, with mainly the red hat, light-colored torso, or parts of the peach clothing visible; they do not disappear without cause. Near the end of this segment, a cropped portion of a light-clothed hiker may briefly appear at one side of the lower edge; do not reproduce checks on this character, and preserve the clothing's outer silhouette, stable auxiliary color, and actual spatial position on the mountaintop path, without enlarging this edge fragment into a new foreground main character.

### [00:18.500–00:21.000] The valley opens up as the ascent begins

The camera slowly rises while orbiting, increasing the downward viewing angle again. The nearby ridge continues leaving to the right, and a broad valley, light-colored land divisions, a sharper small mountain shoulder, and a long, broad distant ridge become the background. The central man remains fully visible at a stable small scale, while the visible area of rock around him gradually increases.

As the viewing side changes, the two nearby hikers previously hidden gradually emerge from behind the main character toward the right side of the image. The person in a peach top raises the upper body, and the person in a red hat and white clothing is more upright; the same blue backpack is visible between them and beside the rocks. Brief arm raises or posture adjustments are allowed, with natural coordinated shoulder, elbow, and wrist movement, without inventing definite photography equipment or an item-retrieval storyline.

Around the end of this segment, the person in the magenta auxiliary-color top and other group members on the farther summit begin to emerge at the upper left of the image. Maintain a clear distance and terrain separation between them and the main character, without adding new character instances because they reappear.

### [00:21.000–00:23.000] The upper-left hiking group unfolds and the nearby pair become fully visible

The camera continues rising and traveling in the same direction. The group on the more distant summit gradually enters the upper-left area, showing the person in the magenta auxiliary-color top and several people in lighter and darker clothing behind, standing scattered among rocks and low ground cover rather than in a neat line. The bare-soil mountaintop path curves into the distance on the left.

The central man continues standing in place, with the viewing angle gradually returning toward a more frontal view from the other side. The nearby pair project onto the rocky slope to his right and lower down. After standing upright, the person in a red hat and white clothing raises both arms near the head and spreads them slightly to the sides, preserving the arm lift, elbow bend, and palm and finger directions, as if adjusting the hat or looking into the distance; any object in the hands is uncertain, so do not add a phone or camera or force a definite grip. The person in a peach top is relatively upright beside them, occasionally bending forward slightly. The blue backpack is near the rock-and-soil platform by their feet.

Part of a light-clothed hiker's body may briefly pass along the lower-left edge, maintaining continuous occlusion and cropping, without restoring decorative checks or having the person cross in front of the central man.

### [00:23.000–00:25.000] Rise to a high wide view on the other side to finish

Continue orbiting in the original direction and rising, returning to a wide view with a more pronounced downward angle. The central man remains near the center of the image, his light blue auxiliary-color shirt and dark long trousers clearly distinguishable, fully visible standing on the same raised stretch of rocky ridge. Foreground rock slabs, soil, and dry grass clumps open into a broader mountaintop slope, while the background preserves the depth relationships of layered mountains and valleys without relying on photorealistic fog effects.

The distant hiking group gradually moves from the upper left toward near the upper center of the mountaintop, with loose spacing between the magenta auxiliary-color character and the others. The person in a peach top and the person in a red hat and white clothing on the lower platform to the right are both visible relatively completely; the person in white gradually lowers both arms, and the blue backpack remains on the ground beside the person in a peach top.

At the lower left, a hiker wearing a light-colored top and long trousers in a blue auxiliary color enters the image more fully as the composition opens, standing on a separate rock surface at a distance from the main character. Do not reproduce checks on this person, duplicate tourists because of reappearance, or claim unconfirmed identity correspondences between near and distant people.

Finish in a natural end state of continuous flight, without inserting a still frame, fade-out, subtitles, or logo. Reach the required wide-view layout and character end states at frame 750. The entire video is silent; do not create any audio track.

Output specification:

{"duration_seconds": 25.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 750}
