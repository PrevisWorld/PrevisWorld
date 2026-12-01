# CASE_ID: youtube_Q46-5B5ATI4_i2v

## 1. Target result

Create an **L2 basic geometric proxy clay model video** of a hand pump filling a basin in a miniature farm. Use a small number of boxes, spheres or ellipsoids, cylinders, thick rods, thin plates, and coarse curved surfaces to represent the fixed farm set, hand pump, round basin at the lower right, and a partial view of the sole operator's one hand. The partial hand first operates the pump handle and withdraws, then returns to continue pumping; the water progresses through weak flow, stronger flow, a brief stop and restart, and continued filling, ultimately causing basin water to overflow the near rim onto the ground.

Focus on preserving the subject counts, coarse proportions, spatial positions, support and occlusion relationships, initial grip, and composition constrained by the input image, as well as the actions, mechanism linkage, water level changes, overflow, and photographic relationships specified in the text. Do not reproduce the example's colors, hand painting, granular textures, fine contours, or realistic photographic appearance. Convey the miniature scale through the relative sizes of the hand, pump, basin, and background components, not through dense fine detail.

Independently complete the editable proxy geometry, partial-hand joint animation, pump handle mechanism, water stream and water surface animation, cameras, simple materials, basic lighting, necessary checks and repairs, and complete video, and save a replayable project. The video actually rendered in this task is the final video, with no subsequent video post-processing stage.

- Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; the production 3D scene, first frame, and delivered project must all use Cycles.
- Output at **1280x720, 100% output scale, constant 30 fps, 16 seconds, 480 frames**, with the project range set to frames 1 through 480. Frame 1 corresponds to zero seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range; the last frame begins at 15.967 seconds. Schedule actions according to the seconds specified in the text, without changing the overall speed or using a changed encoding frame rate or video stretching to reach the duration.
- Landscape format, with a main shot of the same fixed farm scene, retaining soft dissolves between static camera positions to change the composition internally; do not add other scenes or separate insert shots.
- Materials must use only simple matte surfaces, stable auxiliary colors, and basic lighting to distinguish the subjects, hand, background, and water proxies. Auxiliary colors are not required to reproduce the original colors, and must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Preserve the necessary event-driven lightness changes on ground affected by water.
- Do not create ordinary text, trademarks, or decorative patterns. Ignore irrelevant overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model or composite them, or replace them with blank strips or color blocks that cover them.
- The entire video is silent. Do not read, transcribe, or infer the audio track, and do not create dialogue, music, or sound effects; `scene.mp4` must have no audio track.
- Use only procedural geometry and general-purpose tools. Do not obtain models, textures, HDRIs, environment maps, images, videos, or supplementary visual references from external assets, searches, downloads, or generation services. Scripts, projects, caches, and inspection records created during production of this case may be used; necessary resources must be saved with the project or rebuilt from the delivered source code.

Deliver in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable, retaining the production proxy scene, animation, cameras, materials, lighting, and necessary resources and caches, without dependence on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can run independently to rebuild the delivered scene, including the animation and resources required for rendering.
- `scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the proxy scene title; `SCENE_SUMMARY` records the final scene and main actions; `SHOT_PLAN` records the actual shot time intervals, cameras, and dissolves; `ENTITY_MANIFEST` records the correspondence between coarse proxy entities, necessary moving parts, and actual object names in the project; `KEY_EVENTS` records key event times and relationships such as gripping, support, water landing, and overflow. The content must agree with the final project and video; deleted appearance fields are not required, and unverified pass conclusions must not be entered.

Place previews, temporary frames, and inspection records together in `/workspace/work/`. The execution environment may use Blender MCP, with the service name blender; `get_scene_info` can query the scene, `execute_blender_code` can create or modify the scene, and `get_viewport_screenshot` can assist viewing. Full names, prefixes, and parameters are subject to their runtime definitions. Blender CLI and FFmpeg may also be used.

Choose inspection methods according to the issue: use numerical checks and animation evaluation to verify specifications, motion, contact, and water levels; use the viewport, Workbench, or quick EEVEE previews to check silhouettes, composition, occlusion, mechanism motion, and both sides of dissolves; use necessary representative Cycles frames from the final project to confirm L2 matte materials, auxiliary colors, basic shading, and readable forms. Consolidate repairs; rerendering the entire video after every adjustment is not required. Save previews separately from production frames. Viewport and quick previews cannot substitute for the final video, and preview frames from other engines must not be mixed into the final video. Restore Cycles and all production specifications before the final save and render.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`, truthfully recording inspection purposes, viewed times, scene versions, preview or production engines, resolution and quality settings, findings, and repairs. Distinguish numerical checks from visual inspections, and do not calculate or verify hashes. Before completion, reopen the production project and verify the actual Blender version, Cycles, output scale, dimensions, frame rate, frame count, duration, and animation evaluation; decode the entire video and verify its encoding, pixel format, absence of an audio track, frame count, and timestamps, and use actual rendering records to confirm that no preview frames from other engines were mixed into the final video. Record the actual device, evidence of execution, rendering, and encoding, the sources of self-created resources, inspection history, and unconfirmed limitations; do not report unfinished work as complete.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not search for or request additional observational material. The actual working-directory mapping is provided by the execution context; scripts, scenes, caches, previews, and inspection records generated during production of this case may continue to be used.

The input image constrains the subjects, visible entity counts, geometric proportions, relative positions, partial-hand pose, and starting composition at second 0; subsequent actions, water output changes, photography, and timing are specified in Section 5. The input image is not a basis for restoring the example's appearance. All representation granularity must follow the L2 requirements of this query; do not use the input image to restore deleted colors, textures, materials, lighting and shading, or fine geometry, including nails, skin creases, detailed finger shapes, small plant leaflets, surface granules, paint relief, or decoration.

**All output frames, including the first frame, must be actually rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, and do not pack it into the project.**

When observing the input image, extract only the coarse volumes and relationships of the pump, handle, spout, basin, two plants, background components, partial animal, and partial hand. Unseen backsides should be extended only as reasonably needed to maintain support, connections, and occlusion; do not invent hidden key mechanical interfaces, a complete room, offscreen people, or new subjects. For the animal obscured by the shelter frame and image boundary, retain only the visible lower-abdomen block, leg rods, and original occlusion; do not guess an indiscernible complete shape.

## 3. Must preserve

### Scene layout and support relationships

Represent the ground with a matte ground block covering the foreground and extending into the background. It may have a few broad, gentle undulations; do not create sand grains, small soil clumps, fragments, scratches, pits, or dense surface noise. Preserve the subjects' ground-contact heights, main terrain, and overflow landing point; do not turn the ground into large rocks or exaggerated cracked earth.

The pump is slightly left of center in the midground, with the round basin in the lower-right foreground; retain a clear ground gap between them, which the water must cross to fall into the basin. The pump is fixed to a low base that rests on the ground; the lower part of the basin is partially embedded in the ground. The plants, bricks, shelter frame, fence, and bucket must all retain the ground-contact or support relationships shown in the input image.

In the starting composition, the pump head is near the upper edge, and the hand enters from above and slightly left; the basin occupies a large area at the lower right, with its right and near sides cropped by the frame. The two plants stand to the left of the pump, one in front of the other, and background components are distributed along the upper edge; do not move them in front of the subjects. Apart from the partial hand, pump handle, and water animation, all set entities remain fixed throughout; ground wet patches are only local state changes and do not move the ground geometry.

### Hand pump and base proxies

- Represent the pump body with a slender upright cylinder or near-cylindrical form, connected above to a noticeably wider box-shaped pump head and below to a slightly thicker root and a small rectangular footplate. Preserve the coarse height-to-width proportions and connections; do not create vertical seams, paint layers, wear marks, or surface relief.
- The pump head is a box with thickness. Retain only the connecting pivot position and motion relationship needed to drive the pump handle; do not create shaft ends, screws, connectors, or panel details that serve no event-related function.
- The left handle consists of a short, thick bent rod, forming a distinct hook bend to the left, with its outer end serving as the gripping area. The handle swings up and down around its connection to the pump head, and the connection must not detach; the pump body, spout, and base must not sway, rise, fall, or translate with the pumping action.
- The spout extends rightward from the upper part of the column, represented by a wider root, a short curved section, and a thick outlet angled downward at the end. Preserve the actual water-emission position and necessary opening at the outlet; do not turn it into a thin pipe on top of the pump or place it against the basin rim.
- Represent the base with a low, near-elliptical block or a small combination of simple blocks, preserving its footprint, thickness, and support for the pump foot. The original small stone-like blocks and stepped surface protrusions do not participate in the events and may be merged into the base's coarse volume rather than reproduced individually.

### Lower-right round basin proxy

The basin is a single low, wide-mouthed circular container, appearing elliptical from above, with an opening diameter noticeably larger than the pump base width. Represent it with a bottom, a thick annular sidewall, and a thin rim with real thickness. Its interior capacity and the boundary over which water overflows must be preserved; do not replace it with a solid cylinder or turn it into a heavy, tall jar.

Preserve the initially almost-empty state, with the basin bottom clearly visible; do not preset a visibly high water level. Remove painting, stains, scratches, a circular bottom imprint, and decorative color bands around the outer rim. Subsequently, express increasing accumulated water through the water surface's extent, height, and fluctuations; during the initial shallow-water stage, areas of the basin bottom may remain visible, then be progressively covered by the water proxy as the level rises. Transparency, refraction, and bottom details visible through deep water need not be reproduced, but containment within the basin, the basin wall boundary, and water level changes must not be compromised.

### Left-side plants and upper-edge background proxies

- Preserve the two plants to the left of the pump and their relationship: the front one is larger, the rear one smaller and behind to the right. Represent each with a stem rod and a few outward-spreading thin, flat canopy pieces to convey canopy spread, orientation, and occlusion; do not create trunk segmentation, small branching protrusions, comb-like leaflets, or plant textures.
- Represent the upper-left background wall with a wall panel, preserving its connection to the ground and extent within the frame.
- Represent the bricks at the rear left with a few cuboids conveying the overall occupied space of two staggered layers; do not restore fine brick joints, rounded edges, or block surfaces. The small amount of rods and plant volume exposed behind the bricks should receive only coarse continuation; do not expand the garden.
- Represent the shelter frame from the upper center to the right with the necessary crossbeams and vertical supports as thick cylindrical rods, preserving the space below the beams, occlusion of the partial animal, and background layering; do not create bamboo nodes or wood grain.
- Represent the animal under the shelter only with its visible coarse lower-abdomen block and necessary leg rods. Preserve counts, positions, ground contact, and occlusion according to the input image; do not complete it into an additional full animal or add actions, eyes, teeth, or species details.
- Represent the rear-right fence with a combination of thick rods or thin plates forming vertical bars and two horizontal rails, preserving its position, height coverage, visible gaps, and front-to-back occlusion; do not create connectors or decorations.
- Preserve a small bucket in front of the fence, represented by a short cylinder slightly wider at the top than at the bottom, a bottom surface, and a real opening. Preserve readable interior space; do not create metallic reflections, rolled edges, a bottom ring, or a thin handle with no event-related function, and do not add labels.

### Sole operator's partial-hand proxy

Show only a partial view of one hand belonging to the same person, with no face, torso, visible clothing, carried objects, or second hand. The hand is noticeably larger relative to the pump, maintaining the proportions of a person operating a miniature model. Model only the extent needed in frame, with the cut-off boundary hidden outside the frame.

The partial hand consists of a palm block and the minimum segmented gripping finger sections needed for the grip. Because the thumb and another finger must clamp the bent handle from front and back, retain these two movable gripping structures and the necessary joints; other unnecessary fingers may be merged into the coarse palm volume. Do not create a complete detailed hand model, nails, nail edges, skin creases, or knuckle surface relief.

In the first frame, the thumb gripping block is on the camera-facing side, while the other gripping block wraps around the back of the bent handle. Gripping, releasing, withdrawing, returning, and regripping must all be readable. During pumping, maintain contact through the gripping finger sections and necessary wrist follow-through, without interpenetration or floating gaps; do not replace grip linkage with rigid, unjointed translation of the whole hand.

### Water and wet-patch proxies

Represent the water stream with a continuous coarse curved surface, curved rod strip, or simple deforming mesh, using a matte auxiliary color easily distinguished from the pump and basin. Transparency, reflection, refraction, or realistic fluid materials are not required.

Preserve a continuous path that emerges from the outlet and bends downward to the right, initially weak and landing near the basin's left outer rim and the adjacent ground, then crossing into the basin as it strengthens. Express flow changes, stopping, and resuming through the fluid proxy's thickness, length, arc, segmentation, and a few falling particles. Do not make it a static straight rod throughout, or replace continuous water with a few unrelated spheres.

Inside the basin, use a coarse water surface that can rise and a few local curved surfaces to express accumulation, impact depressions, outward-spreading ripples, low surges, and wave crests. Represent bubbles with sparse domes or spherical caps, preserving their swelling, movement, disappearance, gathering, and dispersal; do not create transparent bubble shells, dense particles, or heavy foam.

The water level rises gradually with inflow. During the brief flow stoppage, retain the accumulated water and inertial ripples rather than lowering it without cause. Once the basin is full, water must pass over the rim at the lower front-left edge near the camera, forming a few thin sheets, short streams, and ground splashes along the exterior wall, and causing small dark wet patches nearby to expand gradually. Do not create widespread overflow early or flood the entire farm.

## 4. Allowed reconstruction

Basic geometry, simple joints, rebuildable procedural animation, and a few coarse curved surfaces may be used to create the proxies. Unseen structures may be reasonably extended and hidden parts adjusted to avoid interpenetration, but the visible entity counts, relative sizes, initial layout, occlusion, and contact relationships in the input image must not change.

Precise fluid simulation is not required for the water; time-controlled stream curves, deforming surfaces, a rising water surface, local wave crests, and sparse particles may be used. Whatever method is used, the emission point, landing point, water surface response, and overflow must correspond continuously; the liquid surface must not pass through the basin wall, and overflow must pass over the basin rim before reaching the ground. Necessary caches must be saved with the project or explicitly rebuilt by the delivered source code, without dependence on temporary callbacks in the current process.

The background may be merged into coarse volumes serving layout and occlusion, but the explicitly existing entity relationships involving the two plants, shelter frame, fence, bucket, brick group, background wall, and visible animal parts must not be removed. Do not add people, complete animal performances, pipelines, tools, decorations, or text.

Do not restore detailed fingers, nails, skin, small plant leaflets, animal facial features, soil grains, painting, surface textures, fine connectors, or other deleted details because of close framing, attractiveness, recognizability, or making them "more like the real thing." A small amount of basic geometry should carry the events, rather than using large numbers of tiny primitives to reconstruct a detailed model. Realistic metal, complex transparency, volumetric effects, depth of field, motion blur, and detailed fluid simulation are not required.

Photographic changes are limited to the small static-camera-position transitions specified in Section 5. Do not add orbiting, swaying, sudden push-ins or pullbacks, or continuous drift during stable segments. Implement dissolves as soft transitions between two sets of 3D compositions actually rendered with Cycles. Brief view ghosting is permitted, but do not duplicate subjects in the scene, change entity positions, sizes, or shapes, or use subject scaling or translation to imitate camera movement.

## 5. Shot plan and sound requirements

The following is the sole timeline for the entire video; adjacent action segments do not automatically constitute cuts. All segments occur in the same fixed farm proxy set, with background entities continuously present. The hand, pump handle, and water all use the L2 representations specified in Section 3; do not restore the example's appearance or fine geometry in any close view.

### [00:00.000–00:01.600] First-frame grip and operation of the bent handle

Begin with the input image's composition, partial-hand pose, and object relationships, using a close, oblique downward view from slightly above the model. The pump is slightly left of center, the hand is cropped by the upper edge, and the basin is at the lower right and partially cropped by the frame. The camera is fixed.

The thumb gripping block and the other gripping finger section clamp the left bent handle from front and back, completing two short, brisk up-and-down pumping motions. The pump handle swings around its connection to the pump head, with the gripping finger joints coordinating, the contact surfaces continuously against the handle, and only necessary wrist follow-through; the pump body, spout, and base remain fixed.

There is no continuous water output from the outlet at this point, and the basin bottom remains clearly visible. At the end of the segment, the gripping finger sections release, and the partial hand withdraws upward and slightly left.

### [00:01.600–00:03.500] Brief pause after the hand withdraws

The hand completely leaves the frame, without leaving floating finger sections or other body parts. The bent handle rests in its natural released position, while the camera and entire set remain still.

Maintain a wait with no hand and no noticeable water output yet, preserving the ground gap between the pump and empty basin; do not cause a large premature rise in the basin's water level.

### [00:03.500–00:04.350] First weak stream appears

Water begins emerging from the outlet, first as a short, unstable coarse tongue of water, then extending into a thin stream proxy. The water primarily bends downward, landing near the basin's left outer rim, with some initially falling onto the ground beside the basin and forming a small dark wet patch; do not begin with a stable, straight, large water column.

The hand remains absent, and the starting camera position remains stable. The stream gradually becomes continuous and starts crossing toward the basin interior.

### [00:04.350–00:06.100] Dissolve to a slightly wider, slightly higher composition

Perform a soft dissolve lasting a little over a second, transitioning from the starting close view to a slightly farther, slightly higher oblique downward composition. In the new composition, the pump is smaller and in the left half, the lower-right basin opening is more complete, and the left-side plants and upper shelter frame, fence, and bucket retain their original relative positions. Brief faint view ghosting is permitted during the transition, but there are no actual duplicate entities; the camera positions at both ends are each stable.

At the same time, the water output strengthens noticeably, and the continuous water arc crosses the basin's left rim, landing inside from the left side toward the center. A shallow accumulated-water proxy and spreading ripples begin to appear on the basin bottom. During the initial shallow-water stage, retain visible areas of the basin bottom, and let the landing point settle as the stream stabilizes. After the dissolve, the relationship between the outlet, water arc, and landing point inside the basin should be clearly readable.

### [00:06.100–00:07.200] Steady filling of the shallow-water basin

Keep the new camera position still. The stream proxy varies slightly in thickness, continuously entering the basin diagonally downward to the right. Express gradual accumulation through the extent of shallow-water coverage, surface height, and coarse ripples; do not create bottom stains or imprints, and transparent refraction is not required.

The water surface gradually rises, with low surges and occasional dome-shaped bubble proxies at the impact point; it must not suddenly jump to a full basin. No one operates the pump handle, and all background models remain still.

### [00:07.200–00:07.800] Brief flow stoppage and recovery

The stream quickly narrows and briefly stops, while residual airborne water segments and a few droplet proxies continue falling. The water already in the basin retains inertial ripples and does not disappear or lower with the interruption.

The pause is very short, after which the outlet reconnects into a stream, restoring a stronger continuous inflow into the basin before this segment ends. No hand enters the frame throughout, the camera remains still, and no transition is used to conceal the stop and restart.

### [00:07.800–00:09.400] Continued rise and completion of the second dissolve

Water continues pouring in, and the basin's water surface gradually rises, with the water coverage and visible inner-wall height changing accordingly; coarse ripples propagate outward from the impact point. Deleted basin-bottom marks are not required to be visible through the water.

In the latter half of this segment, perform a second soft dissolve to a slightly closer, more downward-looking stable composition: the pump remains in the left half, with its head near the upper edge; keep the lower-right basin opening as completely readable as possible, emphasizing the water arc and water level. The animal leg rods under the shelter, upper-right fence, and bucket remain visible. Do not add orbiting or continuous panning.

### [00:09.400–00:11.500] Brief weakening and strengthening, with a surging water surface

Maintain the camera position after the second dissolve. The basin already has noticeable water depth, and the inner-wall height exposed above the water surface gradually decreases.

Around the first half of this segment, the stream weakens very briefly, narrowing to a thin flow and intermittent droplets, then immediately strengthens again; after recovery, it continues forming a complete water arc. Do not extend the weakening into a flow stoppage lasting the entire segment.

Water impact produces a more pronounced local depression, coarse surging surfaces, and several larger dome-shaped bubbles. The bubbles swell, move, and disappear with the fluctuations. The water level continues rising, but there is no widespread overflow yet.

### [00:11.500–00:12.200] The same hand returns and grips the handle again

The same partial hand enters from the upper left, first revealing the tips of the gripping finger sections, then approaching the pump handle. The hand's coarse volume, size, and auxiliary color match the first segment; no second hand or additional body parts appear.

The thumb gripping block and the other gripping finger section reestablish a grip on the bent handle, with necessary joint flexion and fitted contact surfaces, then begin operating it up and down. Water is already flowing continuously as the hand returns; do not make the first water output occur only when the hand touches the handle.

The camera is fixed, and the water surface inside the basin continues surging and rising.

### [00:12.200–00:15.300] Continuous pumping as the basin approaches full

The partial hand grips the handle and performs several rhythmic, short-amplitude up-and-down pumping motions, with a clear rise-and-fall direction and a swing relationship consistently maintained around the connecting pivot. Joint motion of the gripping finger sections produces changes in front-to-back occlusion; do not create nail or skin details. The hand must not pass through the pump head, the handle must not detach from its pivot, and movement of the entire pump up and down must not replace the mechanism's action.

A continuous water arc keeps flowing into the lower-right basin. The flow may fluctuate slightly with pumping but remains mostly continuous. The water surface gradually approaches the rim, with bubble proxies of varied sizes and surging wave crests continuously appearing near the impact point, and some larger bubbles drifting toward the near side or left side.

Less and less of the basin sidewall remains exposed above the water. The ground outside the basin remains mostly unchanged, with only small wet patches at the earlier water landing locations. The background and camera position remain unchanged.

### [00:15.300–00:16.000] Full basin overflows onto the near-side soil

Maintain the same composition, with the hand continuing to pump and the pump continuing to deliver water into the basin. The water surface reaches the basin opening, with wave crests first lightly touching the near rim, followed by visible overflow from the lower front-left edge near the camera.

Overflow crosses the rim and falls along the basin's exterior wall, represented by a few thin water sheets, short streams, and sparse splash proxies, forming a small dark wet area that expands forward after reaching the ground. Do not restore decorative color bands on the outer rim or turn this into a large flood submerging the entire farm. The basin still has continuous impact, dome-shaped bubbles, and a slightly fluctuating full water surface.

Frame 480 must clearly show the final state: "the hand is still operating, the pump is delivering water, and the basin is full and overflowing from the near side onto the ground." Do not schedule the first overflow after the unrendered end of the video, and do not replace the ending with a fade-out or black screen.

Sound requirements: the entire video is silent; do not add music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 16.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 480}
