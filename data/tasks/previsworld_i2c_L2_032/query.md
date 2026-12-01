# CASE_ID: grp_camera_ref_vdb_8ca1a64a5aa59552440a_i2v

## 1. Target result

Independently produce a video showcasing an unoccupied open-plan residential kitchen connected to an empty dining area on the left and an empty area outside the island. The target is **L2 basic geometric proxy clay model**: use boxes, cylinders, spheres, thin slabs, and a small number of simple combinations to represent the architecture, island, cabinets, appliances, doors, windows, and light fixtures. Preserve the subject counts, coarse proportions, layout, supports, openings, occlusion, and camera movement, without reproducing the instance colors, textures, realistic materials, or fine structures. Complete the proxy scene, camera animation, necessary checks and repairs, and the full final video; the formal target is this rendered final video, with no subsequent material enhancement or video processing stage.

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**; all three-dimensional scenes in the formal final video and the delivered project must use Cycles. Materials must use only simple matte white, gray, and a small amount of stable auxiliary color to distinguish entities and major surfaces. Colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. Use basic lighting to keep forms, openings, and front-to-back layering readable. Realistic metal, stone, glass, complex reflection or refraction, textures, depth of field, and motion blur are not required.

The final video is landscape **1280x676**, at one hundred percent output scale, a constant **30 fps**, with a video track duration of **11 seconds**, covering project frames **1 through 330**. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid output range. Frame 330 starts at 10.967 seconds, and the final pose must be reached on that frame. Do not achieve the duration by relabeling the encoded frame rate, changing the overall speed, stretching, or repeating still frames.

The entire video consists of a single continuous shot. Architecture, furniture, appliances, doors, windows, and light fixtures remain static; only the camera moves as specified in Sections 5 and 6. There are no people, tables or chairs, cooking, running water, door opening, cabinet opening, object movement, pendant light swinging, or ceiling fan rotation.

Remove all ordinary text, brands, display characters, and decorative patterns. Do not invent replacement text or symbols. Ignore platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not cover them with blank strips or color blocks. Ignore sound, and do not infer additional visual facts from an audio track; the final video has no audio track.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the delivered three-dimensional project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: A reopenable, editable project retaining the final proxy scene, camera animation, matte materials, basic lighting, and necessary self-made resources and caches.
- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene; the animation must not depend solely on temporary state in the current session.
- `scene_manifest.json`: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, recording respectively the L2 title, an overview of the actual proxy scene, shot timing and camera, mappings from entities to project object names, and key event times and contact or support relationships. Entity descriptions use coarse proxies and necessary components; deleted appearance fields are not required. The contents must match the final implementation, without unverified claims of passing checks.

Store previews, temporary frames, logs, and check records in `/workspace/work/`; they must not be mixed into the formal video.

## 2. Reference roles

The executing party receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not require it to view, preserve, or compare against those materials. Do not read or search for design observations, other cases, additional scene descriptions, or supplementary visual references, and do not request these materials from the designer. Scripts, scenes, materials, images, caches, and check records generated during production of this case may be used.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified by the text. The representation granularity and appearance are governed by this query's L2 requirements. Do not restore colors, textures, materials, lighting effects, or fine geometry removed at this level based on the input image, including decoration, small handles, carved cabinet door frames, dense blinds, fine gaps, and surface details.

**All output frames, including the first frame, must be actually rendered from a three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.** The red line in the image constrains camera movement only in conjunction with Section 6. It is not an entity, surface texture, floor marking, or subject movement route, and must not appear in any rendered frame.

The main text specifies the complete spatial relationships, subjects and coarse surfaces revealed later, static states, and timing; Section 6 specifies the target camera movement and takes precedence over other camera descriptions. Do not lock the initial objects to their image positions: projection, occlusion, and cropping after moving around them must arise from the real relationship between the three-dimensional scene and the camera.

Use only procedural basic geometry and general-purpose tools. Do not obtain ready-made models, textures, images, or videos from external assets, searches, downloads, or generation services. Do not use color, normal, roughness, or displacement maps, HDRIs, environment maps, or textured material packs, and do not bypass these restrictions through webpage screenshots, caches, or third-party services. Self-made resources must serve only this case's L2 proxy representation. Save necessary resources and caches with the project, and record their generation provenance for this case.

If the execution environment provides Blender MCP (service name blender), get_scene_info may be used to query the scene, execute_blender_code to create or modify the scene, animation, materials, and camera, and get_viewport_screenshot to obtain supplementary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and checks. Operate only on this case's workspace and scene.

## 3. Must preserve

### Space, starting composition, and circulation relationships

Use wall slabs, floors, ceilings, and necessary door and window frames to form a continuous open-plan kitchen, an empty dining area on the left, and an empty area outside the island, all on the same level. Preserve wall positions, thicknesses, turns, and major boundaries; do not replace the entire interior with a single bounding box. Wall-base trim may be consolidated into simple narrow strips, without detailed baseboard profiles.

Leave the foreground floor empty. The wall containing the large front-left window forms a broad upright wall surface facing the interior, with the left dining area connected behind its right edge; the dining area has no table or chairs, and has another, smaller window on its rear wall. The stove and the full cabinet group are at the rear of the kitchen. On the right, preserve the adjacency order of the door, refrigerator, and another group of cabinets and countertop.

The first frame must retain the input image's wide-view relationships: the large window on the left and the wall below it are cropped by the image edge; the left dining area is revealed beyond the right side of the wall; the island is slightly right of center; the stove is behind the island, with the microwave directly above the stove; the right-side door, refrigerator, and cabinets retain their original adjacency and edge cropping. The floor occupies a broad foreground, a large area of ceiling is visible, and only part of the blades of the same ceiling fan appears along the top edge.

Use a continuous simple floor for the kitchen, dining area, and outer empty area, preserving the overall extent, horizontal support, and perspective relationships without reproducing tile colors, staggered joints, grout lines, or cloud-like textures. The floor may be represented with a uniform matte gray, without requiring stone reflections or texture rhythm.

The area outside the island's left short end, the dining-area floor, and the working aisle between the island and stove countertop must genuinely remain empty to support the walking viewpoint specified in Section 6. Do not block them with hidden geometry, and do not shrink, move, or pass through the island to accommodate camera movement.

### Island, sink, and faucet proxies

Represent the island with a rectangular box base and a thin countertop slab. Preserve its horizontal rectangular proportions, with the countertop length clearly greater than its depth, and make the countertop overhang, thickness, and base support relationship clear. The long side facing the first-frame foreground is a broad, flat facade, without edge bevels, stone granules, or decorative trim.

Preserve **two brackets** beneath the front countertop overhang, positioned at the left and right portions of the long side; do not replace them with four table legs. Use a small number of coarse boards for each bracket to form a support structure, expressing the vertical part against the base and the part extending outward to support the countertop. Remove curved decorative profiles, and use a stable auxiliary gray to distinguish them from the base.

Preserve a fixed **double-basin sink** in the middle of the island. Use two sets of coarse bottom plates and sidewalls to form adjacent nearly square cavities, with a narrow divider between them. The corresponding countertop location must have real openings and cavity depth. Do not substitute two flat color patches for the basins, and do not make the countertop a complete solid slab covering the sink. Remove rounded-corner refinement, drain holes, and metallic gloss; use matte gray on the inner and outer surfaces to keep the cavities readable.

Preserve a fixed high-arched faucet beside the sink, using a vertical rod and a small number of bent or coarse curved rods. Maintain the height and scale constrained by the input image, with the upper section extending over the sink and the outlet pointing into a basin. Retain only the main arc and mounting relationship; do not create varying cross-sections, small control levers, connectors, or polished reflections. There is no running water, water staining, tableware, or cleaning supplies.

After moving around the left short end, preserve side-surface divisions and the narrow end face that differ from the front side. Use stable, different gray values to express the correspondence of these coarse surfaces, without retaining the instance colors or copying the same appearance onto every side. The visible panel near the bottom of the end face may be represented by a flat thin plate, without sockets, text, or functional details; do not invent drawers, handles, or internal structures.

### Rear-wall cabinet and stove proxies

Use grouped cabinet boxes for the rear-wall upper cabinets. Preserve a taller double-door upper cabinet group on each side of the microwave and a shorter double-door cabinet group above the microwave. Each group may use a cabinet block and two flat door panels to express its count and grouping, without recessed door panels, carved frames, fine door gaps, crown molding profiles, wood grain, or handles.

The lower cabinets continue on both sides of the stove, using cabinet blocks, an upper drawer band, and lower door-panel regions to express the coarse layout. Preserve the support between cabinets and countertop, the stove's inset position, and the lower setback relationship; remove small handles and detailed trim. The rear-wall countertop is a thin slab, and its low backsplash is a simple narrow board. The area above remains wall surface; do not add a full tiled wall or decorative wall. Represent visible small wall panels only with simple thin plates, without sockets or text.

The stove and oven are a fixed appliance box located in the middle of the rear-wall cabinetry. Preserve the flat cooktop, the slightly raised rear control area, and the closed oven door below. The large window region on the door may be distinguished from the main body using a matte flat panel, without glass reflections. Remove knobs, illuminated display points, digits, fine handles, and metal trim. There are no cooking pots, open flames, or food being cooked.

Represent the microwave with a horizontal box, a thin panel for the large front window region, and a narrow control region on the right. Preserve its position between the upper cabinets, directly above the stove, and the proportions of its major face regions. Remove fine borders, curved handles, buttons, brands, and display characters; the screen does not play content.

### Right-side cabinets, refrigerator, and doors

The separate cabinet group on the right retains its original position and count relationships: a shorter double-door upper cabinet group is above the refrigerator, and a taller double-door upper cabinet group is above the adjacent countertop. Below, preserve the short countertop, low backsplash, upper drawer region, and lower double-door cabinet. Represent all of these with cabinet blocks, thin countertops, and a small number of flat door panels, without restoring cabinet door frame lines, crown molding decoration, or slender handles. Cabinets cropped at the first-frame edge must still exist; later reveals must not be achieved through temporary generation or duplication.

Represent the refrigerator as a tall, large box, maintaining its relative height and depth compared with the surrounding cabinets. Use two upper door panels to represent the side-by-side doors and one wide lower panel to represent the freezer drawer, preserving the major vertical and horizontal divisions. The doors and drawer remain closed throughout. Use a stable matte auxiliary gray, without brushed finishes, bright and dark reflection bands, fine handles, or seal gaps; do not add a water dispenser, magnets, packaging, or notes.

The door to the left of the refrigerator sits within a narrow wall section and is represented by a coarse door frame and a single door panel. Preserve the fixed door-leaf angle and door-gap relationship in the input image, with no opening or closing event and no added room behind the door. Remove non-event details such as the six recessed door panels and round door knob. Represent visible small panels on the nearby wall only with thin plates, without invented text or functionality.

### Windows, limited exterior views, and connected empty area

Represent the large front-left window with a coarse frame of real thickness and necessary vertical divisions, preserving the narrower right-hand sash and the wall opening. Consolidate the horizontal blinds within the window into a small number of broad thin plates, expressing only horizontal layering and the occluded area, without reproducing the dense thin slats individually, their angles, fine shadows, or glass refraction.

Build only the limited coarse volumes actually visible outside the window: low fence boards, a small number of vegetation canopy blocks behind them, and a vertical curtain proxy outside the window. Represent the curtain with a simple vertical thin volume expressing its coarse silhouette gathered in the middle-to-lower section, without retaining the original color or fine vertical folds. Preserve front-to-back occlusion among the window frame, blind proxies, and exterior view. Do not place the curtain inside the kitchen or extend the yard, patio furniture, or complete exterior buildings.

The smaller window on the dining area's rear wall retains its horizontal rectangular shape and two-section division, represented with a coarse window frame and a small number of horizontal thin plates. Outside it, include only fence blocks, vegetation blocks, and a small number of distant roof volumes; do not invent house details.

The area revealed outside the island is a broad empty area within the same open space, with the floor and walls extending continuously. Preserve a narrow vertical window on the farther side wall and its coarse horizontal layering; a small number of wall panels may be consolidated into simple thin plates. Beside the refrigerator, preserve the short visible circulation space leading to another closed door, along with its walls, door frame, door panel, floor, and ceiling light position. Build only the visible extent, without extending unseen rooms or letting the camera enter a doorway.

### Pendant light, ceiling light, and ceiling fan proxies

There are **three pendant lights** in total: a wider, flatter cylindrical drum proxy in the left dining area and two narrower vertical cylindrical proxies above the island. Preserve their count, positions, suspension heights, and relative scales. Each light uses a coarse ceiling plate, a single suspension rod, and a small number of rings and coarse rods to form an open frame, retaining a simple light-body block inside. Do not create fine chains, helically crossed metal bands, or decorative connectors. Do not duplicate the dining-area light at the same scale as the two island lights, and do not turn all the open frames into solid columns that obscure their interiors.

The first-frame ceiling shows **six circular recessed lights**, represented by fixed discs or short cylinders. Represent the rectangular ventilation grille with a light-colored flat panel, without fine parallel slots or a black opening. Preserve the recessed lights in the visible background circulation space at their actual positions. Pendant and ceiling lights remain on throughout and may be represented by stable light-colored light bodies; emissive materials illuminating the environment are not required, and the lights do not flicker or move.

The partial blades along the top edge belong to **the same ceiling fan** above the empty area outside the island; do not add a second fan. Express its overall occupied volume with a central body block, a short downrod, coarse long blade plates, and a central light-shade block; more blades and the shade may be revealed in the final segment. The blades remain fixed, and the central light shade remains on. Remove body decoration and fine blade shaping.

The cinematography preserves a wide interior view, natural perspective, and generally stable vertical wall lines, without fisheye curvature, overhead views, or aerial movement around the scene. Basic lighting serves only to keep clay model forms and occlusion relationships readable and remains stable, without reproducing window-light atmosphere, warm light points, metal highlights, or stone reflections. Do not add shaking, abrupt focus pulls, breathing exposure, or strong motion blur.

## 4. Allowed reconstruction

You may organize editable basic meshes, coarse curves, simple matte materials, and basic lighting yourself to implement this query's L2 proxies. Preserve the openings, supports, groupings, and visible volumes necessary for events and composition; do not rebuild detailed sculpture by piling up large numbers of tiny primitives. Do not restore stone granules, wood grain, brushed metal, mirror-like glass, carved cabinet door frames, dense blinds, fine chains, screws, fine handles, or decoration for close-ups, visual appeal, easier recognition, or to make things "more like real objects."

Unseen backsides should only continue simply in a manner consistent with the known coarse outlines, thicknesses, and supports. Do not add hidden interfaces, kitchen equipment, rooms, furniture, people, or decoration. When local information is insufficient, retain visible boundaries, occupied volumes, and adjacency rather than replacing unknown information with imagined details.

The camera path is jointly constrained by the input image's red line and Section 6, and must leave clearance based on the actual occupied volumes of the island, walls, and cabinets. Do not fake movement around objects by moving, scaling, or temporarily deleting scene entities; do not let the camera pass through the countertop, base, cabinets, or walls. When turning near the short end, you must check that the overhanging countertop is not intersected either. All objects retain the same identity, stable auxiliary colors, and spatial positions across time.

Choose the fastest sufficiently effective check method for each purpose:

- Use numerical checks and animation evaluation to verify specifications, camera animation, movement rhythm, path, and clearance.
- Use the viewport, Workbench, or fast EEVEE checks for silhouettes, composition, occlusion, persistent object identity, and movement around the end.
- Use necessary representative Cycles frames from the final project to verify matte materials, basic lighting, and clay model readability, covering the starting wide view, the close view around the end, and the final longitudinal view.

Consolidate repairs for discovered issues and recheck affected parts. Not all previews are required to use Cycles, and the whole video need not be rerendered after every adjustment; fast previews and viewport views cannot replace the formal final video, and preview frames must not be mixed into the formal video.

Store previews separately from formal renders. For each check, record its purpose, viewed times, scene version, engine, resolution and key quality settings, actual findings, and repairs; record purely numerical checks separately from visual checks. Do not repeat checks that provide no new information, and do not calculate or verify hashes. Before formal saving and rendering, restore Cycles and all formal specifications in this query; every formal frame must come from Cycles.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record the actual Blender version, device and rendering backend, evidence of actual execution and encoding, random seeds, self-made resource provenance, number of checks, findings, and limitations. Do not guess unknown hardware or unconfirmed matters.

Before delivery, reopen `scene.blend` and confirm that the final camera animation can be evaluated, all final-video scenes use Cycles, dimensions and output scale are correct, the frame rate is 30, the frame range is 1 through 330, and necessary resources do not depend on temporary files that disappear. Confirm that `generated.py` can reconstruct the scene independently and that the manifest's five fields correspond to real project objects and the actual shot.

Fully decode `scene.mp4` and verify H.264, yuv420p, 1280x676, constant 30 fps, 330 frames, 11 seconds, and no audio track. Check the major stages, changes in occlusion, starting composition, and final state, and confirm there are no red lines or unrelated overlays. Use actual render records to confirm that no preview frames from other engines were mixed into the final video. Completion records must state only actually verified statuses; do not mark incomplete work as complete.

## 5. Shot plan and sound requirements

The following are cinematographic stages within the same continuous shot; segmentation does not indicate cuts. All entities exist throughout and remain static; windows, doors, cabinet doors, and appliances do not change state, and only the viewpoint causes new reveals, occlusion, and cropping. The overall path, height, orientation, and endpoint must also satisfy Section 6.

### [00:00.000–00:03.000] Move slowly forward-left from the empty foreground area

Begin with an L2 three-dimensional first-frame composition built from the input image, with no red line in the image. Preserve the combined relationships of the large left window, walls, empty dining area, island slightly right of center, rear-wall stove and microwave, and right-side door and refrigerator.

The camera moves smoothly forward and slightly left from the empty foreground area at the bottom of the image, gradually approaching the outside of the island's left short end rather than heading straight toward the island's front. Maintain a stable ordinary standing eye height. The view initially encompasses the entire kitchen and begins slowly turning right as the camera advances, making the sink, island, and rear-wall cabinets the main focus.

The island gradually becomes larger in the image, with the thin countertop and two brackets becoming clearer; the large front-left window and nearby wall naturally move partially out of frame to the left, while the smaller dining-area window remains visible. Perspective changes in the floor and blocks must come from camera movement, not from scaling the scene.

### [00:03.000–00:06.000] Approach the left short end, slowing noticeably in the middle

The camera continues through the empty area on the left toward the island's short end, with a noticeably lower movement speed while still moving slowly forward, without stopping and reversing. Its orientation adjusts continuously to the right, framing the double-basin sink, nearby countertop, stove, and upper cabinets together; the right-side door and refrigerator become more fully visible as the viewpoint changes.

In the close view, keep both sink cavities, the narrow divider, and the faucet's main arc readable, without adding surface textures or fine parts. The two island pendant lights appear larger as the distance changes; their suspension sections or shades may approach the upper image edge, and must not be artificially shrunk to avoid cropping. Light fixture states and basic illumination remain stable.

The camera remains outside the countertop's overhanging edge at all times and begins a continuous curve around the left short end. The vertical surfaces with different gray values below the short end and the narrow end face are gradually revealed, while the foreground long side becomes foreshortened as the viewing direction changes.

### [00:06.000–00:09.000] Complete the turn around the end and curve into the stove-side working aisle

Continue seamlessly from the slowdown stage, resuming steady slow movement along the outside of the short end around the island, then entering the vicinity of the aisle between the island and stove countertop. Do not cross through the island or enter a door or any other doorway.

The camera continues turning right, placing more of the stove, microwave, and rear-wall cabinet faces on the left of the image, with the refrigerator, right-side cabinets, and nearby circulation space farther away. The island gradually shifts from a horizontal presentation to an oblique view into depth, with the double-basin sink and faucet remaining readable. The occlusion order among the front facade, side surfaces with different gray values, narrow end face, and coarse end-face panel changes naturally as the camera moves around the island.

The open empty area on the right begins to expand, gradually revealing the continuous floor, walls, and farther narrow window. The visible circulation space outside the kitchen is revealed only as background, without new subjects or door-leaf movement. The three pendant lights retain their identities; the dining-area light may move out of frame because of the viewpoint, but must not be deleted or duplicated.

### [00:09.000–00:11.000] Look along the island and toward the outer empty area, coming to a smooth stop

Continue the short movement after rounding the end, gradually decelerating and stopping near the stove-side aisle reached by turning around the island's left end. Reach the final state on frame 330, without sudden position jumps, backward movement, or an additional transition.

Look along the island toward its farther end while also including the broad empty area outside it. The nearby countertop creates clear depth, and the relative arrangement of the two sink basins changes naturally with perspective; the faucet retains its main arc and stable mounting position. The stove, microwave, and part of the rear-wall cabinets may be cropped at the left edge, while the refrigerator and right-side cabinets remain farther away.

The wall, narrow window, and empty area outside the island enter the frame more fully, and the same ceiling fan and its central light shade, which remains on, may be revealed above. The camera maintains ordinary standing eye height, slightly above the countertop, without rising to an overhead view or performing an aerial orbit. Materials, light fixtures, and basic lighting remain stable; the kitchen and connected empty area stay unoccupied, with no object movement.

Sound: The entire video is silent. Do not add music, dialogue, sound effects, or added subtitles; the encoded file contains no audio track.

6. Camera movement requirements
Generate the target camera movement based on the supplied first frame, the red curve on the first frame, and the textual requirements in this section.
Shooting viewpoint: An indoor floor-level walking viewpoint, without overhead views or aerial movement around the scene.
Curve direction: Start in the empty foreground area at the bottom of the image, pass through the left dining area, round the island's left short end, and follow the curve to the stove side.
Position movement: First approach the island moving forward and slightly left, then curve along the outside of the short end into the working aisle between the island and stove, without crossing through the island.
Camera height: Maintain ordinary standing eye height, slightly above the countertop, without noticeable rising or falling.
Camera orientation: Start by looking at the entire kitchen, gradually turn right while moving around the island, and continuously include the sink, island, and rear cabinets; in the final segment, look along the island and toward the empty area outside it.
Movement rhythm: Steady slow movement, noticeably slowing in the middle without reversing, then continuing to complete the movement around the end.
Endpoint requirement: Stop near the stove-side aisle reached by turning around the island's left end, without entering any doorway.
The first-frame red line and this section jointly specify the target camera movement; the red line is a two-dimensional schematic, does not require recovery of unique three-dimensional coordinates, is not part of the scene, and must not appear in the final video.

Output specification:
{"duration_seconds": 11.0, "fps": 30.0, "aspect_ratio": [1280, 676], "audio": "silent", "codec": "H.264", "shot_structure": "single", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 676, "orientation": "landscape", "end_frame": 330}
