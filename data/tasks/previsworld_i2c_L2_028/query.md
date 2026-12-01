# CASE_ID: youtube_navWzVv_nPE_i2v

## 1. Target result

Independently produce a **25-second, 1280x720, constant 30 fps, 750-frame, single-shot, landscape, silent** mountaintop aerial **L2 basic geometric proxy clay model video**. Complete the 3D scene, character animation, continuous camera movement, necessary checks and repairs, and deliver the complete final video. The video actually rendered for this task is the formal target; there is no subsequent appearance replacement or video processing stage.

The scene consists of a broad, gently sloping but uneven mountaintop, raised rock ridges, bands of rock on the slopes, a ground trail, low vegetation placeholder blocks, surrounding valleys, and multiple layers of distant mountains. A slim adult male proxy stands on the central rock ridge, with approximately nine people in total nearby and on more distant ridges. The camera flies continuously around the central man, first descending slowly, passing through a lower side view, and then rising while continuing to orbit. Rocks, vegetation proxies, hikers, and distant mountains must change their projected positions through real 3D spatial parallax, ultimately revealing the mountaintop and valleys from a high position on the other side.

All subjects use combinations of boxes, spheres or ellipsoids, cylinders, thin slabs, and a small number of coarse curved surfaces. People use featureless head volumes, torso blocks, pelvis blocks, segmented limbs, and hand and foot blocks; rocks, plants, and mountains use coarse volumetric proxies. Do not pursue category-specific fine silhouettes, instance appearance, or detailed sculpting.

Use **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and ultimately export the clay model video**; all 3D imagery in the final video and the delivered project must use Cycles, with the output resolution scale at one hundred percent. Materials must use only simple matte surfaces, stable auxiliary colors or grayscale differences, and basic lighting. Auxiliary colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Do not reproduce the original image's clothing colors, rock mottling, ground textures, materials, weather lighting, or photographic appearance.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent actions, cinematography, and timing are specified here. Representation granularity and appearance must follow the L2 requirements in this document. Do not use the input image to restore removed details such as colors, textures, materials, lighting, facial features, fingers, clothing folds, hair strands, or decorations.

**The first frame and all subsequent frames must be actually rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.**

Use only procedural geometry and general-purpose tools. Do not obtain models, textures, HDRIs, images, videos, or supplementary visual references from external asset libraries, searches, downloads, or generation services. Scripts, projects, proxy assets, previews, and check records created during production of this case may be used; save necessary self-made assets with the project and record their sources.

Remove ordinary text, trademarks, and decorative patterns. Ignore unrelated overlays such as platform watermarks, account names, subtitles, scrolling comments, and stickers; do not model or composite them, and do not replace them with blank strips or color blocks. Ignore sound and do not infer additional visual facts from an audio track; the final video must contain no audio track.

Deliver to `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered from the final project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A project that can be reopened and replayed, retaining the complete proxy scene, animation, camera, materials, basic lighting, and necessary self-made assets.
- `scene_manifest.json`: A scene manifest consistent with the actual project and final video.
- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the delivered scene, without relying on the input image as a rendering resource or on temporary state that exists only in the current session.

Store all previews, temporary frames, logs, and check records in `/workspace/work/`. Do not deliver only code, still frames, or production instructions.

## 2. Reference roles

### Responsibilities of the input image and text

The input image is responsible only for the entities, coarse proportions, spatial relationships, poses, and projection constraints of the starting state. It does not impose L4 appearance reproduction requirements.

The opening is a wide mountaintop view from a relatively high camera position:

- The central man is very small but fully visible, near the horizontal center of the image, with his body straddling the image's horizontal midline.
- Two hikers in low poses are on a lower platform at the bottom right.
- Two standing people, one tall and one slightly shorter, are on the ridge at the rear left.
- Approximately four hikers are on the more distant crest at the rear right, noticeably smaller in scale than the central man.
- The foreground rocky slope occupies most of the lower half of the image, with successive layers of valleys and distant mountains behind it and a large area of sky above.

This document governs the persistent 3D structure, subsequently revealed areas, character actions, occlusions, and timing of the single shot. Unseen backsides of mountains require only coarse geometric continuation sufficient to support continuous flight; do not invent buildings, caves, facilities, or new subjects. Do not infer indistinct facial details, small objects, clothing decorations, or personal identities.

### Tools and production methods

If the execution environment provides Blender MCP, with the service name `blender`, you may use `get_scene_info` to query the scene, `execute_blender_code` to edit the scene and animation, and `get_viewport_screenshot` to assist viewing; use the full names, prefixes, and parameters defined at runtime. Blender CLI and FFmpeg may also be used. Operate only on this case's scene and workspace.

First establish the proxy terrain, people, and camera needed for the starting composition, then complete the continuous flight and local character actions. Check character size, ridge height, occlusion, entries into and exits from the frame, and parallax through actual camera projection. Do not fake orbiting by moving the entire mountain, sliding distant background images, scaling people in 2D, or rotating the mountain on a turntable.

Maintain stable entity identities for each person, the unique backpack, the marker pole, and the major terrain regions. An entity may consist of multiple project objects. The manifest should include:

- `SCENE_TITLE`: The L2 proxy scene title.
- `SCENE_SUMMARY`: A summary of the actual scene and main actions.
- `SHOT_PLAN`: The time interval, camera positional relationships, and movement of the single shot.
- `ENTITY_MANIFEST`: The mapping between entity IDs, coarse proxy components, and actual object names in the project.
- `KEY_EVENTS`: Key events, along with contact, support, occlusion, and backpack positional relationships.

Keep the manifest synchronized with the final implementation. Removed appearance fields are not required. Do not enter unverified "checks passed" conclusions or add a separate appearance-description attachment.

## 3. Must preserve

### Mountaintop, rock ridge, and trail proxies

The mountaintop is not a flat disc, but a broad, gently sloping crest descending in all directions, with multiple exposed rock bands. The central man stands on a short raised section of rock ridge; the nearby slope is steeper, while the rear crest is gentler and includes an irregular trail.

Organize the terrain using a small number of large inclined slabs, elongated rock ribs, wedge blocks, and angular rock blocks, preserving the main rock-layer directions and the relative positions of major outcrops:

- At the lower left is a broad, thick, nearly continuous rock mass proxy.
- From the center to the lower right are groups of narrow, elongated rock slabs arranged diagonally, with readable coarse grooves and height differences between them.
- A small number of coarse rocks at different scales may provide support, occlusion, or slope layering, but uniformly random scattered rocks must not replace the main landforms.
- The central standing platform, the lower platform occupied by the nearby pair, the rear crest, and the trail must have actual 3D surfaces capable of supporting people.

Remove fine cracks, weathering marks, rough surface textures, and small color patches with no role in events. Do not create dense rubble detail. Distinguish rock, soil, and vegetation areas only through large-scale surface blocks, volumes, and simple matte differences, preserving their interspersed layout.

The trail extends along one side of the mountaintop, gradually becoming visible during the orbit and entering the foreground in the middle section. At its edge is a slender marker pole fixed to the ground, represented by a single coarse cylinder or rod, with a small footing block at its base as the anchor point. Do not add a signboard, flag, text, or decoration. Camera movement causes its projection to move from the right, across the front, and then toward the left; the pole itself must not slide along the ground.

### Vegetation placeholder proxies

Represent low ground cover, grass clumps, and shrubs with a small number of flattened blocks, ellipsoidal crown blocks, or coarse clustered forms, preserving:

- Their distribution in rock crevices, at the foot of slopes, and along the outer edges of ridges.
- The sparse and dense pattern of grass interspersed with rocks and bare ground.
- The extent to which grass and rock bands intermittently occlude people's lower limbs.
- The relatively concentrated grass placeholders on gentler areas of the mountaintop.

Do not model individual leaves or stems, restore fine leaves, dry grass strands, flowers, or realistic plant materials, cover the mountaintop with uniform turf, or add tall woodland that obscures the foreground mountaintop.

### Surrounding mountain and distant landscape proxies

Use actual 3D mountain masses or coarse terrain surfaces for the surrounding valleys and layered mountains, preserving valley depth, undulating mountain shoulders, main peak shapes, front-to-back layering, and the parallax required for continuous orbiting. Do not replace the entire mountain range with a single background plane.

At the opening, the left side of the mountaintop descends into a deep valley. Preserve a small-scale curved road as a coarse strip placeholder and a few land divisions in the distance; do not create road facilities, vehicles, or recognizable buildings.

Near the center-right of the opening horizon is a relatively pointed distant peak. As the orbit progresses, a nearer ridge with a rounded, gentle summit enters from the left, becomes the main mountain behind the central man in the middle section, and then moves out toward the right. This ridge needs only coarse mountain masses, broad rocky slope proxies, and a small number of shrub placeholder blocks to express its relief and layout; do not restore rubble textures or tree details. After it moves away, the background should open onto a wider valley, a smaller pointed mountain shoulder, and a broad, long distant ridge.

Near and far layers may be distinguished by coarse volumes, stable grayscale values, or low-saturation auxiliary colors. Realistic atmospheric perspective, volumetric fog, or hazy materials are not required. Remove tiny settlement specks, and do not invent houses, towers, or other landmarks. Use a simple neutral environment background for the sky; if cloud placeholders are retained, use only large-scale simplified forms, without pursuing cloud texture, scattering, or weather photography effects.

### Character proxies and stable identities

Keep the overall number of people at approximately nine, as seen in the opening, without adding crowds of tourists. Distinguish people using stable IDs, coarse volumes, and auxiliary colors, not fine clothing, hairstyles, faces, or patterns. Remove facial features, mouths and eyes, hair strands, muscles, collars, cuffs, clothing folds, shoe-surface details, and accessory decorations from all people.

Use featureless head volumes, torso and pelvis blocks, segmented upper arms and forearms, thighs and lower legs, and hand and foot blocks. Preserve the coordinated shoulder, elbow, wrist, hip, knee, and ankle motion, center-of-gravity changes, and support transitions required by the actions. Use hand blocks for ordinary support and hand actions; do not create detailed fingers.

**Central man:**

- Preserve the slim adult body volume and original height proportions; the upper and lower body may be separated using stable auxiliary colors or grayscale values.
- Always stand on the same small raised section of rock ridge, feet apart, with one foot on a slightly higher rock surface, knees relaxed, and both arms mostly hanging at the sides.
- At the opening, his body faces approximately toward the camera, with his head looking outward.
- Do not walk down the mountain, run toward the camera, or rotate with the camera to remain front-facing.
- As the camera orbits, naturally reveal the front, side, back, other side, and a more frontal view in sequence.
- Retain only the slight head-direction changes, breathing posture, and weight shifts permitted by the text. Do not add waving, jumping, or exaggerated actions, or turn an indistinct small item by his hand into equipment.

**Nearby hiker A:**

- This is the person sitting low or half-squatting at the opening. Retain a single simplified hat block for identity and correspondence with the later hand-raising action.
- Use stable auxiliary colors for the upper and lower body; do not reproduce the original clothing colors.
- At the opening, the knees are bent, the upper body leans forward, and the hand blocks are near the front of the legs; subsequently rise gradually according to the timeline.
- While sitting against a surface, crouching, and rising, the foot blocks, buttocks, or hand blocks must establish reasonable support on actual rock or soil surfaces.

**Nearby hiker B:**

- Located near A and the backpack, with the upper body clearly bent toward the ground and the legs flexed at the opening.
- Distinguish B from A using a different auxiliary color and coarse body volume; do not create clothing details.
- Mainly bend over, raise the upper body, and transition to a more upright posture within the same small platform area, without walking long distances along the slope.

**Unique backpack:**

- Represent it with a single box-shaped or ellipsoidal bag block with thickness; do not create zippers, fasteners, or fabric textures.
- At the opening, it is close to or overlapping A's back, then gradually transitions to a position at the rock edge or on the ground beside the pair, ending near B's feet.
- It must always be the same object; do not show one on the back and another on the ground simultaneously.
- The exact removal action is unclear. Use the existing low poses and rock occlusion to achieve a continuous positional transition; do not allow sudden body penetration or teleportation, and do not add a conspicuous item-retrieval or handoff story.

**The two standing people at the rear left in the opening:**

- Preserve the volume difference of one being tall and the other slightly shorter, and their respective stable identities. Use different auxiliary colors, without retaining plaid or mottled clothing patterns.
- Remain near the ridge edge, slowly shift position, or look around, without walking in neat synchronization.
- During the orbit, their projections gradually overlap, then move from behind the central man to the rear right, and finally leave the right edge one after the other.
- Do not simulate occlusion or leaving the frame by deleting people.

**The distant group at the right in the opening:**

- Approximately four people, clearly farther away and smaller than the central man, maintaining loose spacing, short-distance movement, and looking-around poses.
- Individually identify the originally more conspicuous member with a stable auxiliary color, and distinguish the others through coarse volumes and auxiliary colors.
- Preserve coarse proportional differences arising from the lengths of lower-body clothing and whether lower legs are exposed, but do not create clothing layers, patterns, or skin details.
- As the camera moves, they first leave the frame on the right, then reappear at the upper left later; do not expand them into a dense crowd.

People revealed on the opposite crest or at the lower-left edge in the final section must maintain credible continuity within the scene and must not be duplicated upon reappearance. Do not make factual claims about identity correspondence before and after occlusion where the image cannot confirm it; the project must still handle occlusion, leaving the frame, and reappearance through stable identities and reasonable placement.

### Camera and image relationships

The camera must actually fly continuously along the outside of the mountaintop, maintaining a single shot and stable flight without noticeable roll or handheld shake. First descend, pass through low side and rear-side views, and then transition to rising; the direction of movement must remain continuous throughout.

The central man must always remain near the center of the image, fully visible, with little change in his image height. The main changes must come from viewing direction, terrain occlusion, and the opening of the valley view, without suddenly pushing in on the man. Do not replace flight with in-place camera rotation, sudden repositioning, character scaling, a mountain turntable, or shot cuts.

Materials and basic lighting serve only to make volumes, contact, and identities readable. Realistic metals, reflection and refraction, complex transparency, textures, volumetric scattering, depth of field, motion blur, or detailed fluid and cloth simulation are not required. Do not restore any removed details because of a close view, visual appeal, or a desire to make things "look more real."

## 4. Allowed reconstruction

Adjustments to primitive combinations, coarse terrain surfaces, rock slab dimensions, vegetation placeholder volumes, and character joint systems are allowed to express the facts above. Rigs or equivalent hierarchical animation may be used, but actual support and action phases must be maintained; do not accomplish stepping, crouching, or rising merely by translating rigid human figures.

The continuous camera arc, flight distance, and height may be adjusted according to projection results so that the starting composition, front-to-back occlusion, entries into and exits from the frame, and parallax hold true. Do not change the subject count, key terrain layout, character assignments, action sequence, or time intervals. Minimal coarse geometric continuation of unseen backsides is allowed, without adding new equipment, buildings, or story actions.

### Checks and final rendering

Choose the fastest effective method for each check's purpose:

- Use numerical values, APIs, and animation evaluation to check specifications, the camera, character sole positions, joint states, support, and backpack continuity.
- Use viewport, Workbench, or quick EEVEE previews to check terrain silhouettes, composition, occlusion, entries into and exits from the frame, character actions, and flight continuity.
- Use necessary representative Cycles frames from the final project to confirm L2 matte materials, auxiliary colors, basic lighting, and form readability. Quick previews cannot replace confirmation of the final Cycles appearance; rerendering the entire video after every adjustment is unnecessary.

Focus checks on the starting composition, the low side view after the nearby ridge enters, the marker pole passing through the foreground, the pair rising and the backpack changing position, and the final high wide view. Check whether foot blocks conform to sloping rock surfaces, crouching figures penetrate the terrain, vegetation blocks exceed their intended occlusion range, and ridge occlusion and people leaving the frame remain continuous. There is no need to check removed fine terrain markings, grass blades, or clothing textures.

Save previews separately from final frames; no preview frame may be mixed into the final video. Before final saving and rendering, restore Cycles, one hundred percent output resolution, the correct camera, and the full animation range. Animation and necessary caches must be replayable from the project or explicitly rebuildable from the source code.

Save in `/workspace/work/`:

- `render.log`
- `review_rounds.json`
- `production_done.json`
- `production_environment.json`

Check records must truthfully state the purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs, and distinguish numerical checks from visual checks. Record check rounds according to what actually occurred, without a fixed number of rounds. Do not repeatedly inspect the same result when it provides no new information, and do not calculate or verify hashes.

The environment record should state the actual Blender version, confirmable devices and rendering configuration, actual execution and encoding methods, random seeds, sources of self-made assets, and limitations. Do not guess unconfirmed hardware or treat mere device configuration as evidence of actual use.

Before completion, reopen `scene.blend`, check the camera, animation, assets, and Cycles settings, and confirm that `generated.py` can rebuild independently. Fully decode `scene.mp4` and verify H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 750 frames, 25 seconds, and continuous timestamps; use the actual rendering records to confirm that no preview frames from other engines have been mixed in. Cross-check the manifest, project objects, shot, and events. Truthfully record any incomplete or unconfirmed items, without false conclusions of completion.

## 5. Shot plan and sound requirements

The entire video contains only one continuous shot. The segments below describe changes within that same shot, not cuts. The project runs from frame 1 to frame 750, with frame 1 corresponding to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The last frame begins at 24.967 seconds, and the required final state must be reached at frame 750; the total video duration is 25 seconds. Do not fill out the duration by relabeling the encoded frame rate, changing the overall speed, stretching, or repeating still frames.

All people remain L2 featureless proxies. The identity labels below correspond to the stable entities in Section 3 and do not require restoration of original clothing colors, patterns, or appearance.

### [00:00.000–00:02.500] Begin with a high wide view, establishing the mountaintop distribution

Rerender the first frame from the 3D proxy scene according to the input image's subjects, count, coarse proportions, positions, poses, and projection relationships: the central man stands on the raised rock ridge; nearby A sits low or half-squats, while B bends over beside A, both at the lower right. The two people at the rear left stand on the crest descending toward the valley, and approximately four people at the rear right are loosely distributed on the more distant ridge crest. The foreground rocky slope, layered mountains behind it, and sky above form a broad wide view.

The camera immediately begins slowly orbiting laterally along the outside of the mountaintop while descending slightly, continuously aiming near the central man. Nearby rocks and the two people in low poses gradually move toward the lower center of the image, while distant peaks move more slowly to the right, demonstrating real parallax at different depths.

B makes one very small lift of the lower back and upper body before bending over again, remaining on the original platform; A remains seated low or half-squatting. The backpack stays immediately beside A's back, with no additional objects.

### [00:02.500–00:06.500] Continue descending and orbiting as the distant right group gradually leaves the frame

The camera maintains the same orbiting direction and descends slowly. The central man remains near the image center, standing on the same set of rocks, while the viewing angle gradually shifts toward his side. Diagonal foreground rock ribs move left, revealing coarse grooves between slabs, bare ground surfaces, and vegetation blocks.

As the viewing direction changes, the distant right group moves toward the right edge, with some members making gentle small steps before being cropped by the edge one after another. The member identified by a distinct auxiliary color leaves later; by the end of this segment, the group has largely exited on the right.

The projections of the two standing people at the rear left gradually draw closer and partially overlap, moving behind the central man while always remaining two independent entities, without disappearing or merging.

Nearby A and B shift in projection from the lower right to slightly left of the lower center. B continues bending toward the ground; A makes small adjustments to the seated posture, shoulders, back, and legs, while the backpack remains immediately beside the pair. There are no cuts or noticeable zooms throughout.

### [00:06.500–00:10.500] The two people in low poses move to the left, revealing the platform

The camera continues orbiting and descending in the same direction. The projections of A, B, and their lower platform move toward the lower left, while the central man remains fully visible standing at the center.

A raises the upper body slightly from the low seated posture, then bends low near the adjacent rock block; B remains bent over. Show support adjustments through segmented limbs and hand and foot blocks, without either person leaving this small platform.

The two people originally standing at the rear left gradually become visible on the ridge crest behind and to the right of the central man, first overlapping and then becoming separately visible. The gentler bare-ground trail and marker pole on the right begin to appear clearly.

The visible extent of the valley-floor land divisions, tiny curved road placeholder, and distant mountain shoulders increases, maintaining near-to-far layering without abruptly changing distant mountain contrast or detail level.

The backpack begins to appear more clearly at the rock edge behind A, rather than merely as a silhouette attached to A's back. Maintain the single bag block and continuous positional relationships; do not introduce a second bag.

### [00:10.500–00:13.000] Lower side view as the nearby ridge enters from the left

The camera descends to a lower aerial height close above the mountaintop, with a markedly shallower downward angle than at the opening, while still showing the upper surfaces of foreground rocks, vegetation blocks, and the trail. The central man is seen from the side or rear side, with his body and the rock ridge under his feet remaining stable.

A nearer ridge with a rounded, gentle summit enters from the left, its broad coarse rock slopes and shrub placeholder blocks extending along the mountain's depressions, while the more distant valley recedes in the center.

The two standing people at the rear right make gentle small steps along the crest, their projections continuing to move right. The trail, fixed pole, and small footing block on the right are clearly visible; do not add markings or decorations to the pole.

A and B are on the left slope, with A still low and B continuing to bend over; some of their lower limbs begin to be occluded by rock or vegetation blocks. The backpack remains at the adjacent rock edge near the ground, without penetrating a body.

### [00:13.000–00:15.500] Orbit to the man's back as the two standing people leave the right edge

The nearby rounded ridge moves from the left to behind the central man, occupying a more prominent area of the background, with its large-scale rock-slope divisions and vegetation volumes remaining stable.

The camera continues flying at the lower height, gradually revealing the central man from behind. This change must be produced by camera orbiting, not by having the man turn with the camera.

The original two standing people are cropped out by the right edge one after the other, becoming completely out of frame around the end of this segment; they still exist on the actual ridge. The marker pole and trail shift in projection from the front right to slightly left of the foreground center, with the anchor point unchanged.

On the left, A gradually extends the legs and raises the torso into a more upright posture; B remains lower, then slightly raises the upper body. Their lower bodies are intermittently occluded by rock bands and vegetation blocks, without suddenly springing up. The backpack remains close to the pair.

### [00:15.500–00:18.500] Pass at low height as the nearby ridge moves to the right

The camera continues orbiting in the same direction, passes through the lower-view stage, and smoothly transitions toward the subsequent rise. The central man still stands on the same set of rocks, with the viewing angle gradually changing from his back to his other side and only slight changes in head direction.

The rounded nearby ridge moves from behind the man into the right half of the image, opening up the valley on the left and the more distant mountain layers. The trail passes through the lower image, and the marker pole's projection moves toward the left edge. Rock slabs, vegetation clusters, and bare-ground blocks maintain clear foreground depth.

A and B are now behind, below, and to the left of the central man, heavily occluded by the rock ridge and vegetation blocks, mainly revealing A's hat block, part of A's torso, and portions of B's body. Do not create disappearance by deleting entities.

Near the end of this segment, a cropped portion of an existing hiker's body may briefly appear on one side of the lower edge. The position must be near the actual mountaintop trail. Do not restore the original plaid clothing, expand this partial edge appearance into a new foreground lead, or duplicate a person on that basis.

### [00:18.500–00:21.000] The valley opens as the camera enters the rising stage

The camera slowly rises while orbiting, increasing the downward viewing angle again. The nearby ridge continues leaving on the right, and the broad valley, large land divisions, a smaller pointed mountain shoulder, and a broad, long distant ridge become the background.

The central man remains fully visible at a stable small scale, with the visible area of rock around him gradually increasing.

As the viewing side changes, the previously occluded A and B gradually emerge from behind the central man toward the right side of the image. B raises the upper body, and A is more upright; the unique backpack is visible between the pair and at the rock edge. Brief arm lifts or posture adjustments are allowed, without adding explicit photographic equipment, phones, or item-retrieval story actions.

Around the end of this segment, the distinctly auxiliary-colored member of the original distant group and other members begin to appear at the upper left of the image, maintaining clear distance and terrain separation from the central man.

### [00:21.000–00:23.000] The upper-left hiking group spreads into view as the nearby pair become fully visible

The camera continues rising and flying in the same direction. The group on the more distant summit gradually enters the upper-left area, with the distinctly auxiliary-colored member and the several members behind that person standing loosely among rocks and vegetation blocks, not in a neat line. The trail curves into the distance on the left.

The central man remains standing in place, with the viewing angle gradually returning to a more frontal view from the other side.

A and B project onto the lower rocky slope to the right of the central man. After straightening up, A raises both arms near the head volume and spreads them slightly to the sides, retaining the existing pose resembling adjusting a hat or looking into the distance; express this only with hand blocks, without adding a phone, camera, or detailed fingers. B is more upright nearby, occasionally bending slightly. The backpack is near the platform at their feet.

Part of an existing hiker's body may briefly pass along the lower-left edge, maintaining continuous occlusion and cropping, without restoring plaid clothing or arranging for that person to cross the central man.

### [00:23.000–00:25.000] Rise to a high wide view from the other side to finish

The camera continues orbiting in the original direction while rising, returning to a wide view with a more pronounced downward angle.

The central man remains near the image center, fully visible standing on the same raised section of rock ridge, with stable upper- and lower-body auxiliary color divisions and slim body volume. Foreground rock slabs, bare ground, and vegetation placeholder blocks unfold into a wider mountaintop slope, while the background preserves the front-to-back layers of mountains and valleys.

The distant hiking group gradually moves from the upper left toward the upper center of the mountaintop, with the distinctly auxiliary-colored member and the others maintaining loose spacing.

A and B on the lower platform at the right are both relatively fully visible. A gradually lowers both arms; B remains more upright, with the unique backpack on the ground beside B.

An existing hiker at the lower left enters the image more fully as the composition opens, standing on a separate rock surface at a distance from the central man. Maintain identity continuity through coarse volumes and a stable auxiliary color, without restoring the original plaid clothing or inventing a new person.

Finish in a natural end state of continuous flight, without inserting still frames, a fade-out, subtitles, or logos. The required wide-view layout and final character states must be reached at frame 750. The entire video is silent; do not create any audio track.

Output specification:

{"duration_seconds": 25.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 750}
