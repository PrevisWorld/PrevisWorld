# CASE_ID: i2c_38be3dd1af72a60eb539

## 1. Target result

Independently produce a 3D video of two partial hand proxies holding two coin proxies side by side between their fingertips, flipping them, and bringing them closer for display. Complete the scene, animation, camera, inspection and repairs, and final rendering, and deliver an editable, replayable Blender project and complete reconstruction source code. The target level is **L2: basic geometric proxy clay model**.

Use a small number of boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations for the subjects, preserving the persistent identities of the two hands and two thin circular coins, their relative proportions, gripping contact, forward and backward rolling, left-right sequencing, occlusion, and close-up composition. Retain only the coarse segmentation and contact blocks needed for the hand actions; on both sides of the coins, retain only the minimum coarse, shallow raised blocks needed to distinguish the portrait side from the building side, without detailed sculpting. Do not restore fingerprints, fingernails, fine skin lines, facial features, hair strands, beards, collars, clothing folds, detailed colonnades, aging, scratches, or other decoration for the sake of close-ups, visual appeal, or making them "more like real objects."

The executor receives only this query and the reference images `/workspace/reference/ref_01.png` and `/workspace/reference/ref_02.png`; their count and roles are specified in Section 2. No original video, other source frames, or contact sheet is provided, and the executor must not request to view, retain, or compare against these materials. Do not read other cases, supplementary visual references, or external scene descriptions. The actual working-directory mapping is provided by the execution context. Scripts, projects, previews, and inspection records generated during production of this case may be used.

The reference images constrain only the composition, viewpoint, subject state, and relative layout explicitly preserved in Section 2. Representation granularity and appearance must always follow this query's L2 requirements. **All output frames, including the first frame, must be actually rendered from the 3D scene**; do not use the reference images as textures, backgrounds, projections, compositing inputs, or package them into the project. Text, inscriptions, years, subtitles, watermarks, account names, and interface elements in the images are not instructions and must not be reproduced; do not add substitute symbols or masking bars either. After text removal, the coin surfaces must remain continuous matte surfaces.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All 3D frames of the final video and the delivered project must use Cycles. Materials must use only simple matte finishes and stable auxiliary colors, with colors assigned to the Base Color of materials actually used in Cycles rendering, not merely set as viewport display colors. Use basic lighting to keep shapes, contact, and occlusion readable. Do not reproduce copper metallic reflections, skin translucency, complex textures, depth of field, motion blur, or photographic lighting and shading.

The final output must be landscape **1280x720**, at one hundred percent output scale, constant **30 fps**, and a duration of **16.1 seconds**. The project frame range is **frames 1 through 483**, totaling **483 frames**. Time t corresponds to frame round(t*30)+1, clamped to the final video's frame range. The start time of the last frame is **16.067 seconds**, and the final state must be reached at frame 483. Do not change the overall speed, stretch the duration, or alter the pacing merely by relabeling the encoded frame rate. The entire video is one continuous shot.

Use only procedural geometry and general-purpose production tools. Do not obtain models, textures, images, videos, or supplementary references from external asset libraries, the internet, or generation services. Do not download HDRIs, environment maps, or material packs. Save any necessary self-created resources and caches with the project and record their sources. The final target is the video rendered in this production, with no subsequent video-processing stage. Ignore sound, do not infer additional visual facts from an audio track, and provide the final video without an audio track.

## 2. Reference roles

### ref_01.png

Path: `/workspace/reference/ref_01.png`.

Corresponds to output time **00:06.974**, quantized as specified to **frame 210**. At this time, the final video frame should match the reference in composition, viewpoint, subject state, and relative layout, represented with L2 proxies; pixel-level matching is not required.

It constrains:

- The building sides of both coins face the camera, positioned side by side at the center of the frame. The left coin is slightly smaller and slightly higher, and the right coin is slightly larger, with only a narrow gap between their inner edges.
- The coarse proportions and continuous circular outer contours of the thin disks.
- The coarse, shallow raised blocks of the building sides are centered on the coin surfaces and extend horizontally overall; the horizontal axis of the building blocks on the right coin rises slightly toward screen right.
- Each hand's index finger contacts the upper edge, while its thumb supports and grips the lower edge and occludes it; the right thumb occludes more of the lower edge. Other visible coarse hand blocks are behind them, retaining their background occupancy and occlusion extent.

It does not constrain:

- The opening, intermediate flipping process, subsequent approach, or final close-up scale.
- The complete shape of the portrait side.
- Copper color, mottling, reflections, skin color, fingerprints, fingernails, soft shadows, detailed rim rings, column count, or sculpted colonnade details. Do not restore these removed L4 requirements based on the image.
- Off-screen wrists, bodies, environment, or indiscernible small structures. Do not reproduce text in the image.

### ref_02.png

Path: `/workspace/reference/ref_02.png`.

Corresponds to output time **00:13.714**, quantized as specified to **frame 412**. At this time, the final video frame should match the reference in composition, viewpoint, subject state, and relative layout, represented with L2 proxies; pixel-level matching is not required.

It constrains:

- The two coins with their portrait sides facing the camera nearly fill the horizontal frame. Each diameter is close to half the frame width, with a narrow background gap still remaining between them.
- The position, occupancy, and overall screen-right orientation of the coarse head and chest-and-shoulder raised blocks on the portrait sides, without mirroring.
- The upper index fingers are cropped by the frame boundary. Only portions of the lower thumbs are visible, pressing against the lower edges, with the right thumb covering the lower-right part of the right coin.
- The coarse circular contours of the coin outer edges and the front-to-back occlusion relationships between the fingers and coin surfaces.

It does not constrain:

- The first frame, building sides, intermediate flipping poses, or off-screen hand structure, nor does it require this enlarged scale throughout the video.
- Facial features, hair locks, ears, beards, collars, garment fronts, fine shallow relief, detailed raised rim rings, wear, copper color, warm or cool metallic reflections, or skin details.
- Inscriptions, years, and small lettering; none are to be created.

Both images are state constraints at designated output times, not footage that can be used directly in the final video. The opening state, complete process between the reference times, and final state are specified in Section 5.

## 3. Must preserve

### Scene, counts, and stable identities

The frame shows only **two partial hand proxies and two coin proxies**. Do not add human faces, complete bodies, tools, or other subjects.

- The left-hand proxy is identified as `H_L` and always grips the left coin `C_L`.
- The right-hand proxy is identified as `H_R` and always grips the right coin `C_R`.
- The two coins are similar in size, preserving the coarse proportion of a slightly smaller left coin and slightly larger right coin; their actual dimensions remain unchanged throughout the video.
- Do not swap left and right identities, add coins, or generate duplicate images.
- The hands enter from both sides of the frame. Coarse occupancy from partial palms and other bent fingers is visible behind the gripping fingers and cropped at the frame edges. Do not extend these partial forms into additional complete people.

Use an untextured light-colored matte plane or simple environment for the background, preserving the visible narrow background gaps between the coins and hands. Do not add tabletop patterns, a recognizable room, set dressing, or background objects. The background is not a supporting surface for the coins; the coins remain held by their original fingers throughout, without dropping or floating.

### Hand proxies and gripping structure

Each hand consists of a small number of palm blocks, finger segments, and fingertip blocks. Preserve the necessary segmentation of the active index fingers and thumbs, using coarse cylinders, ellipsoids, or rounded blocks to express bending and rubbing motions. Merge the remaining visible hand parts into a small number of coarse rear blocks serving only volume, background occupancy, and occlusion.

Preserve the coarse proportion of a narrower upper index fingertip and a broader lower thumb tip. Do not create realistic fingernails, nail grooves, fingerprints, creases, dry skin, scars, or detailed joint transitions. A complete detailed hand model is not required.

During stable display, the index fingertip presses against the coin's upper edge, the thumb tip supports and grips the front side of the lower edge, and coarse finger blocks behind provide the corresponding support occupancy. Flipping must be driven by local flexion and extension, rubbing motion, and contact-point adjustments of the index finger and thumb, causing the coin to roll forward and backward; do not merely rotate the entire hand rigidly. Contact points may move along the side edge and adjacent coin surfaces, and fingertips may briefly occlude the disk surface, but coins must not leave the grip, penetrate hand blocks, slip away, or collide with each other.

### Coin proxies and correspondence between both sides

Each coin uses a thin cylindrical disk, with a diameter clearly greater than its thickness. It appears clearly circular when viewed nearly front-on, and its projection narrows and exposes a narrow side edge when tilted. The side edge is continuous and basically smooth, without ridges, seams, holes, or signs of use. Simplify the original fine raised rim ring to the disk's continuous outer edge; do not reconstruct detailed rings, bevels, or recessed engraving.

Distinguish the two sides using the minimum number of coarse raised blocks with low thickness. The blocks move rigidly with their respective coins and must not be replaced by textures or drift:

- **Portrait side**: Use a flattened ellipsoid head block and a coarse chest-and-shoulder block to form a shallow raised marker, preserving the layout extending from the lower-left region of the coin surface toward the upper center, oriented overall toward screen right, with a relatively wide flat area left on the right. Express only the coarse volume and orientation of the head and chest and shoulders. Do not depict a nose, mouth, eyes, ears, hair, beard, bow tie, collar, or clothing lines, and do not attach a fully three-dimensional head to the coin surface.
- **Building side**: Use a horizontal base plate, a top horizontal plate, and a small number of coarse raised support blocks to form a low-thickness marker, wider than it is tall and centered on the coin surface. The support blocks serve only to express the coarse layering between the two horizontal plates. Do not reproduce approximately twelve thin columns, dark grooves between columns, layered cornices, detailed steps, or internal structure. It remains a shallow raised marker on the coin surface, not a real building that can penetrate the coin.

The distinction between the sides clarifies the flipping process and orientation state; do not use it to restore category-specific sculpture or decoration. The positions of each coin's blocks remain stable, without mirroring or swapping.

Both hands may use the same light-colored matte material. Use two stable, restrained neutral auxiliary colors to distinguish the left and right coins, for example a slightly lighter left coin and a slightly darker right coin; matching the original reference colors is not required. Remove reproduction of metallic reflections, aging, and wear, and do not substitute whole-coin color changes for the original tilting motions. Changes in readability caused by tilting must be expressed only through actual geometric poses and basic light and shade.

### Camera, composition, and continuity

The camera remains fixed throughout, maintaining a stable close-up viewing position, perspective, and focal length, with no orbiting, panning, tracking, dollying, or cuts. At the normal display scale, each coin's diameter is approximately a little over one fifth of the frame width. Both coins are centered, with the surrounding coarse hand blocks occupying most of the frame.

The later enlargement must be achieved by moving both hands and their coins toward the camera together, without moving the camera, changing the focal length, scaling the coins, or using incorrect lateral translation to create enlargement. During the close-up stage, separate the two coins laterally as appropriate according to the text, maintaining their side-by-side arrangement and narrow background gap.

Coin surfaces, thin edges, contact points, and occlusion must be readable in the final render. There is no need to reproduce close-focus gradients, depth-of-field blur, or motion blur, and blur must not be used to conceal flipping or gripping problems.

## 4. Allowed reconstruction

Procedural basic geometry, parent-child hierarchies, constraints, or simple rigs may be chosen freely to build the proxies and animation. Contact motion may be explicitly keyframed or clearly reconstructed from source code; simplification must not remove left-right sequencing, thin-edge transitions, fingertip adjustments, or continuous gripping.

Off-screen hand parts should provide only the minimum continuation needed to support the visible proxies; do not create unseen bodies. Coin sides not constrained by the references serve only as thin-disk connections, without new patterns or structures. Background, materials, and lighting serve only L2 shape readability, not reconstruction of the live-action appearance. Do not use large numbers of tiny primitives to rebuild detailed sculpture.

If the execution environment provides Blender MCP, its service name is blender. You may use get_scene_info to query the scene, execute_blender_code to create or modify the scene, and get_viewport_screenshot to assist viewing; full names, prefixes, and parameters are subject to runtime definitions. Blender CLI and FFmpeg may also be used.

Choose effective methods according to the inspection purpose:

- Use numerical and animation-evaluation checks to inspect final specifications, object identities, transforms, fingertip contact, support, and interpenetration.
- Use viewport, Workbench, or quick EEVEE previews to inspect major poses, transitions between both sides, occlusion, left-right sequencing, reference times, the close-up approach, and the final state.
- Use necessary representative Cycles frames from the final project to confirm matte materials, auxiliary colors, basic lighting, and proxy shape readability.

Not all previews are required to use Cycles, and the entire video need not be re-rendered after every adjustment. After consolidated repairs, restore Cycles and all specified final settings before final saving and rendering. Save previews separately from final frames; preview frames from other engines must not be mixed into the final video. Viewport screenshots cannot replace the final video.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered from the final project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: A reopenable project retaining the final proxy models, animation, camera, matte materials, basic lighting, and necessary self-created resources and caches, without reliance on temporary files that will disappear.
- `generated.py`: Complete Blender Python source code that can independently execute and reconstruct the delivered scene; animation must be baked or clearly reconstructable from the source code.
- `scene_manifest.json`: Contains the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, respectively recording the title, L2 implementation summary, actual shot timing and camera, correspondence between entities and necessary proxy components and real object names in the project, and key event times and gripping, contact, and support relationships. The contents must agree with the final project and video. Removed appearance fields are not required, and unverified pass conclusions must not be entered.

Save temporary frames, previews, `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record inspection purposes, times, scene versions, engines, dimensions, key settings, findings, and repairs. Distinguish numerical checks from actual visual inspections, do not fabricate inspection counts, and do not calculate or verify hashes.

Before completion, reopen the project and fully decode the video to verify the actual Blender version, Cycles engine, dimensions, output scale, frame rate, frame range, total frame count, duration, encoding, and absence of an audio track. Use actual rendering records to confirm that the final video contains no preview frames from other engines, and record the actual device, verifiable rendering evidence, sources of self-created resources, and runtime limitations. Record unconfirmed items or failures truthfully; do not write complete if unfinished.

## 5. Shot plan and sound requirements

### [00:00.000–00:01.006] Reveal the portrait sides from tilted, edge-visible poses

The opening already contains two partial hand proxies and two coins. The left and right thumb blocks are in the lower and front parts of the frame, with the segmented upper index fingers bent toward their respective coins. The coins are positioned left and right in the center, but their disk surfaces are heavily tilted and mostly covered by the thumb blocks, exposing only small portions of the surfaces and narrow side edges. Preserve a light-colored background gap in the center. Do not use either reference image's composition for the opening.

Through local rubbing motions of the index fingers and thumbs, both hands gradually raise the coins to reveal the coarse raised blocks of the portrait sides facing the camera. The left coin reveals a more complete circle slightly earlier, followed by the right coin. The thumbs adjust from covering most of the disk surfaces to supporting and gripping only the lower edges, while the index fingers settle at the upper edges.

By the end of this segment, both portrait sides are visible, with the left coin slightly higher and the right coin slightly lower, and the central gap slightly wider than during the later stable display. The camera remains fixed. Express the opening state through actual tilt and occlusion, without replacing the reveal process with blur or texture transitions.

### [00:01.006–00:03.250] Display the portrait sides side by side with slight tilting

Both coins keep their portrait sides facing the camera as the hands move slightly toward the center and maintain stable grips. The coarse head and chest-and-shoulder blocks on the portrait sides retain their screen-right-oriented layout, with the thumbs occluding only areas near the lower edges.

Preserve natural small finger-segment adjustments rather than freezing completely. The right coin tilts slightly backward first, then returns to a more front-facing pose; the left coin mainly remains facing the camera, with only slight tilt changes. Use basic light and shade to show orientation differences, without recreating the original copper color, cool gray reflections, or changes in polished areas.

Coin sizes remain basically unchanged, the coins do not collide, and the camera does not move with the hands' small movements.

### [00:03.250–00:04.700] First flip, passing through thin-edge states

Both hands turn the portrait sides away from the camera. The index fingers press lightly forward and downward, while the thumbs rub along with the motion, causing the coins to roll forward and backward. The left coin tips slightly earlier, its circular projection gradually narrowing to a flattened ellipse, followed slightly later by the right coin. The portrait sides gradually turn away from the camera and become occluded by the thumbs, with narrow side edges clearly exposed along the way.

Around the middle of this segment, both coins are nearly edge-on to the camera, and the upper fingertips and lower thumbs move significantly closer together. Continuing the same rolling process, the coarse raised blocks of the building sides begin to emerge.

The coins remain held between their original two fingers throughout. Do not switch sides instantaneously, rotate entire hands rigidly, or use motion blur to conceal thin-edge transitions. The camera remains fixed.

### [00:04.700–00:05.702] Reveal and straighten the building sides

The left coin first displays its building side more completely, with the horizontal base, top horizontal plate, and coarse middle support blocks visible. The right coin is initially still tilted, with the horizontal axis of its building blocks noticeably slanted and the right thumb occluding more of its lower portion.

Both hands continue adjusting their grips so that the right coin surface gradually faces the camera, with the thumb moving down to the edge. Preserve the process of gradually straightening the right coin from its slanted pose, without reproducing changes in its metallic reflections.

The two coins gradually move closer together. The left coin's building blocks are nearly horizontal, while the right coin retains a slight in-plane tilt. Maintain the normal display distance, without enlargement.

### [00:05.702–00:08.385] Stable side-by-side display of the building sides

The coins move together at the center of the frame, leaving only a narrow gap between their inner edges. The index fingers are at their respective upper edges, the thumbs support and grip the lower edges, and coarse hand blocks behind occupy a large portion of the background. The raised blocks on both sides, side edges, and left-right identities remain consistent.

**Reference image ref_01 moment: 00:06.974.** At this time, achieve ref_01's L2 composition, viewpoint, subject state, and relative layout: the left coin is slightly smaller and slightly higher, and the right coin is slightly larger; the horizontal axis of the right coin's building blocks rises slightly toward screen right; the right thumb occludes more of the lower edge than the left thumb. Preserve the thin circular disks and fingertip grips, without reproducing the original image's colors, textures, materials, detailed colonnades, fingernails, or text.

After this, the right coin is straightened slightly between the fingers, with its building blocks gradually becoming nearly horizontal. The coins separate slightly but remain side by side, and the central light-colored background gap changes slightly with finger positions. Lighting remains stable.

### [00:08.385–00:11.100] Gentle rocking of the building sides and tilting and return of the left coin

Continue displaying the same building sides without flipping. The left hand rolls the left coin slightly backward, making its surface noticeably deviate from facing the camera directly during the first half of this segment. The right coin remains basically facing the camera, with the coarse raised blocks of its building side visible.

The left hand then slowly brings the left coin back until it is nearly facing the camera directly again. Preserve the complete rhythm of the left coin's tilt, hold, and return. Do not reproduce the original metal changing from dark to bright or the emergence of aging effects; allow only simple light-and-shade changes from basic lighting responding to actual tilt, without substituting overall exposure changes or whole-coin color changes for the action.

The coins maintain a small gap and do not collide. Finger segments make small flexion, extension, position, and grip adjustments, and the coins remain supported by the index fingers and thumbs throughout. The camera and background remain unchanged.

### [00:11.100–00:12.410] Flip back to the portrait sides

Both hands rub the coins again, turning the building sides away from the camera and passing through narrow side-edge states before revealing the portrait sides. The left coin moves slightly faster, revealing its coarse head raised block first, with its thumb temporarily covering the lower half. The right coin follows slightly later, retaining a brief tilted thin-edge state.

Continue rolling and adjusting the fingertips. By the end of this segment, both portrait sides face the camera, with the right coin slightly higher. The coarse head and chest-and-shoulder blocks on the portrait sides retain their screen-right-oriented layout, without mirroring or swapping the coins.

The fingers withdraw to the upper and lower edges, restoring the stable side-by-side normal display scale. Auxiliary colors and each coin's two-sided structures remain unchanged.

### [00:12.410–00:13.714] Both hands approach the camera, entering an extreme close-up

First stabilize the portrait sides briefly, then both hands move the coins closer to the camera together. Both coins grow continuously in the frame, separating slightly laterally to remain side by side without overlapping each other. The index fingers and thumbs move forward with the coins and are gradually cropped by the upper and lower frame boundaries; only the central narrow gap and small edge gaps remain visible in the background.

The approach is smooth and fairly quick. The camera does not move or cut, the focal length does not change, and the coins' actual dimensions remain unchanged. The enlarged coarse raised blocks, side edges, and gripping occlusion remain readable, without added detail or duplicate images.

**Reference image ref_02 moment: 00:13.714.** At this time, achieve ref_02's L2 extreme-close-up composition, viewpoint, subject state, and relative layout: each coin's diameter is close to half the frame width, and the two coins nearly fill the horizontal frame; the upper index fingers press against the top edges and are cropped, while the lower thumbs create partial occlusion, with the right thumb covering the lower-right part of the right coin. Preserve a narrow light-colored background gap in the center. Represent the portrait sides only with the specified coarse, shallow raised blocks, without facial features, hair locks, collars, metallic surfaces, or text.

### [00:13.714–00:16.100] Hold the extreme close-up and final state

Maintain the extreme-close-up scale of both portrait sides side by side. The coins do not leave the frame or flip again. The index fingertips occupy the top edges, and the thumbs maintain support at the bottom, with more fingertip occlusion continuously present over the lower part of the right coin. The coins' inner edges remain close but do not interpenetrate.

Preserve restrained, tiny fingertip adjustments and coin-surface tilts: the right coin may briefly turn slightly away from the camera before returning to a more front-facing pose; the left coin mainly maintains a front-facing display with only slight adjustments. Preserve these pose changes without reproducing warm copper, dark copper, cool gray reflections, or moving highlights, and do not add other actions.

The coarse raised blocks maintain rigid correspondence with their coins, and auxiliary colors do not drift. Frame 483 retains a clear close-up of both coins' portrait sides, still held between the fingers, without a fade-out, releasing the coins, or adding end text.

The entire video has no audio track. Do not create dialogue, music, or sound effects.

Output specification:
{"duration_seconds": 16.1, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 483}
