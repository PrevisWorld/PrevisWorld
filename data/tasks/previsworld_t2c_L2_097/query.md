# case_0001 — Dual Robotic Arms Folding Clothes and Moving Them to the Front Right (L2 Primitive Geometry Proxy Clay Model)

## Boundaries of This Level

This level keeps the L2 primitive geometry proxy: a small number of boxes, cylinders, thin plates, and coarse curved surfaces, retaining the openings, moving parts, and macroscopic deformations required by the events. Increasing motion and contact precision does not raise modeling precision; no detailed car models, wheel hubs, faces, finger knuckles, fabric textures, or complex materials are added. Collision geometry must correspond to these actual coarse volumes.

## Continuous Motion, Solid Boundaries, and Production Verification

First establish a world-space layout that satisfies both composition and motion, then create the animation. The scene uses consistent length and time units, and specifies ground height, solid dimensions, local forward directions, rotation pivots, real openings, and fixed obstacles; where values are missing, choose compatible implementation values yourself and record them, without claiming they are measurements from the source media. Record screen left/right separately from world coordinates. Do not change solid dimensions, move the entire environment, or re-pose the camera frame by frame for the sake of a single frame's composition.

The same entity persists throughout occlusion, leaving the frame, and reappearing. Segment boundaries are only action phases; position, pose, and velocity (when not subject to impact) are continuous, and each segment must not mechanically stop and restart. Contact impulses may change velocity but must not make position or pose jump. Check intermediate states of the actual interpolation curves to prevent automatic Bezier overshoot; collisions must not be bypassed by teleporting, swapping models, shrinking the subject, adding cuts, or hiding objects early.

The outer surfaces of solids may touch, but they may not occupy each other's interior volume. Support must occur on real surfaces: the ground, a tabletop, a shelf, or an existing contacting object supports the corresponding solid; when rotation is involved, verify using the transformed lowest point, and do not merely set the object origin at ground height. Container interiors and doorways are usable cavities and must not be sealed with solid collision boxes that fill the cavity. Permitted assembly connections, cutting passages, and soft-object contacts must be explained pair by pair; an entire object category must not be excluded from checking. Effect proxies such as dust and rain/mist are listed separately as non-solid, and they must not be used to hide unrepaired solid penetrations.

Before contact, both parties first approach along continuous trajectories; only after contact is established do the results of being pushed, rotated, placed, or released occur. While contact is maintained, solve the positions and poses of the two solids jointly, avoiding mutual penetration caused by interpolating each independently; after contact is released, keep the departure direction and velocity continuous. Existing damage or flexible changes apply only to components permitted at this level; do not scale an entire vehicle, an entire person, or an entire object to fake compression.

Save motion_plan.json, collision_audit.json, and collision_samples.csv in the production working directory. The audit is based on the actual evaluated results after the final project is reopened and covers every output frame; add subframe checks near fast motion, contact, flipping, and thin obstacles. The adaptive step size constrains both translation distance and the edge distance swept by rotation, keeping it smaller than the minimum relevant thickness or clearance; record the actual step sizes and covered intervals, and do not treat a few representative frames as proof of continuous collision checking. First screen with bounding volumes, then apply oriented bounding box, convex hull, or mesh distance/intersection checks to candidate pairs, distinguishing projected overlap, open space, and true penetration. Hidden collision proxies must conservatively cover the visible solids; detection boxes must not be shrunk in order to obtain a passing conclusion.

Report, pair by pair, the minimum clearance, maximum penetration depth, the frame/subframe of occurrence, pre- and post-contact states, support error, and excluded assembly pairs with reasons. Numerical tolerances are stated explicitly based on scene units and geometric precision, while also reporting raw maximum values; tolerances must not be enlarged to mask visible interpenetration. Any untested components, soft-body self-intersection, or dynamics mechanisms are listed separately as limitations and are not written up as a whole-scene pass. After corrections, recompute affected paths and contacts; verify visible results using the final Cycles render and close-ups at contact points, and additionally keep overhead/side diagnostic images without dust occlusion. Diagnostic cameras are used only for checking and must not alter the official shot. Animation, constraints, and necessary caches must be saved or baked so that they can still be replayed after the project is reopened, without relying on callbacks that only take effect within the generating process.

The above requirements verify geometric feasibility, motion continuity, and event causality; they do not require claiming an artistic accident reconstruction to be a precise accident dynamics simulation. When real mass, friction, impulse, or hidden mechanical causes are unknown, record this truthfully. Correct technical packaging and absence of penetration are separate check conclusions.

## Key Motion Corrections for This Example

The left and right bases and the central stand are fixed. Both arms continuously solve the end-effector trajectory from link lengths and joint pivots; it is forbidden for the wrist to reach its position while links detach or joint limits are exceeded. During 15.600–17.400 seconds, when the two grippers converge in projection, arrange front/back or above/below offsets between the two sets of solids that are compatible with the visible relationship; the complete links, wrist housings, and swept finger volumes must not pass through each other. Regrasping should first release, move away from the original cloth point, and then approach the new cloth point, without switching the binding across empty space.

The same garment maintains its topological identity from its initial entry into the frame to its final relocation. During gripping, the grasp points follow the corresponding gripper, ungripped parts sag under gravity, and lower layers already on the table remain supported; actual thickness is left between stacked layers, and interpenetrating thin sheets are not treated as folding. Landing on the table begins with contact by the lowest cloth piece, after which the upper layers continuously lay down; after the gripper withdraws, the garment does not follow the empty gripper.

During 25.000–26.400 seconds, when the right arm relocates the garment, first establish contact between the right gripper and the end of the garment while the left gripper yields clearance; the garment rotates continuously clockwise to the front right, either along the tabletop or after being lifted off it, and its bottom must not cut into the tabletop. The final position relies on compositional cropping rather than deleting the garment, and after release it is continuously supported by the tabletop.


Please independently produce a L2 basic geometric proxy clay model animation of two robotic arms on a workbench unfolding, smoothing out, and folding a short-sleeved top, then moving the folded garment to the front right. Complete an editable three-dimensional scene, robotic arm joint animation, macro-level bending and stacking animation of the garment proxy, a fixed camera, simple materials, and basic lighting; carry out the necessary checks and fixes, actually render the complete video, and save a replayable project.

Throughout the scene, use simple combinations of boxes, spheres or ellipsoids, cylinders, cones, thin plates, and a few coarse curved surfaces. The robotic arms retain the shoulder, elbow, wrist, and two-finger gripper required by the events; the garment uses a coherent, bendable coarse thin sheet, retaining two short sleeves, a coarse neckline opening for identifying orientation, and the minimum structure needed for grasping, hanging, folding back, and stacking. Background items are merged into large blocks that serve layout, support, occlusion, and composition; do not make detailed hardware or fine clothing models.

The number of subjects, left/right identities, coarse proportions, spatial relationships, contact and support, action order, timing, camera, and final state must be preserved. Do not add back joint seams, screw holes, labels, fine finger contours, garment stitching, weave texture, dense wrinkles, or background decorations because of close-ups, looks, or being "more like the real thing"; nor may the moving parts, neckline opening, sleeve pieces, and layer relationships required by the events be deleted to reduce geometry.

## Common Production Conventions

This file is the only content input. Do not read the source video, extract frames, take screenshots, or use design observations, other cases, batch lists, finished products of other levels, or additional scene descriptions; do not ask the designer for supplementary visual information, and do not separately search for visual references. Use only procedural geometry, simple material nodes, basic lighting, and general-purpose tools; scripts, projects, basic resources, renders, and check records generated by yourself during this example's production stage may be used. When taking over work, continue based on the same query and this example's production records. If asset-location information is encountered by accident, do not follow it to find assets; record the anomaly. Subsequent checks are based only on this file and the results generated for this example.

Do not obtain ready-made models, textures, images, videos, or supplementary visual references from external asset libraries, search, downloads, or generation services. Downloading color, normal, roughness, or displacement maps, HDRIs, environment maps, and textured material packs is prohibited; do not obtain them via webpage screenshots, caches, or third parties, and do not use source frames as backgrounds, textures, or projections. Self-made resources must be recorded as generated for this example and saved with the project or be rebuildable from source code; do not claim the source is verified merely because a file has no external path.

Remove ordinary text, trademarks, label contents, and purely decorative patterns; do not guess illegible characters. Ignore platform watermarks, account text, added subtitles, bullet comments, stickers, and other irrelevant overlays; do not model, texture, or composite them, and do not cover the corresponding areas with blank bars or color blocks. Ignore sound: do not read or transcribe the source audio track, do not supplement events based on sound, and do not create or copy dialogue, music, or sound effects; the official video contains no audio track.

Rendering and final export of the clay rendering video must use the Cycles engine. All three-dimensional scenes and the delivery project for the final production cut use Cycles; in Blender 4.5.3 LTS, its actual engine identifier is `CYCLES`.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


Materials use only simple matte surfaces and stable auxiliary colors: the workbench may be green, the garment medium gray, the robotic arms dark and light gray to distinguish links from joints, and the fingers orange; the background uses a few stable color blocks to distinguish placeholders. These color blocks serve only to distinguish form, identity, and layering, and do not need to precisely reproduce the original colors or materials. Colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Metallic reflection, transparent refraction, complex textures, volumetric effects, emission lighting the environment, depth of field, motion blur, or fine cloth simulation are not required. `clay.mp4` must comply with this file's L2 clay-model requirements.

## Exact Specifications and Timing Rules

- The official project uses Blender 4.5.3 LTS.
- Output size is 852×436 pixels, output scale 100%.
- Constant 24 fps, fps_base is 1.0.
- The project frame range is frames 1–648, totaling 648 frames.
- The video track duration and final video duration are both 27.0 seconds, with a duration quantization difference of 0 seconds.
- Frame 1 corresponds to 0 seconds, and frame 648 starts at 26.958333333333332 seconds.
- All times below are action seconds counted from the beginning, taking the nearest available frame at twenty-four frames per second; the first moment falls on frame 1, and the final state is reached at frame 648 and continues until the end of the video.
- Preserve action seconds, starts and stops, and fast/slow rhythm; do not copy frame numbers from other frame rates, and do not pad the duration by relabeling the encoded frame rate, duplicating frames, or retiming the whole.
- The entire video has only one fixed camera and one continuous shot. The sections below are merely action phases within the same shot and do not indicate cuts.

## Persistent Scene, Solid Proxies, and Spatial Relationships

### Workbench and Overall Layout

The scene is a coarse proxy of an indoor laboratory work area. A rectangular workbench occupies most of the lower half of the frame, its near end spreading out to both sides, its far transverse edge located in the upper half of the frame toward the top, and its near edge outside the frame. Represent the tabletop with a flat green slab of moderate thickness, retaining a real support surface; do not make scratches, fine lines, mottling, weave texture, or reflective appearance.

On the tabletop there are only two sets of fixed robotic arm installations and one garment being manipulated; do not add tools, other garments, or people. The robotic arm bases, the central stand, and the office desk behind provide a persistent, stable spatial reference.

### The Two Robotic Arms and Grippers

Two independent robotic arms of the same type are fixed side by side at the far end of the tabletop, always called the left arm and the right arm according to the left and right as seen by the viewer; their identities do not swap due to extension, convergence, or occlusion.

Each installation retains:

- A horizontally flat, elongated dark rectangular mounting plate.
- A stationary base block and a cylindrical shoulder joint.
- Links represented by cuboids or simple coarse truncated cones, and cylindrical or disc-shaped shoulder, elbow, and wrist joints. Retain the coarse proportion of links being wider near the shoulder end and narrower toward subsequent joints.
- A short cylinder at the wrist end and a transverse dark gripper crossbar.
- A small orange accessory proxy adjacent to the rear of the mounting plate, without making its clamping mechanism.

Links use a lighter gray, and joints, bases, and wrists use dark colors. Remove end-cap details, housing seams, small hole dots, reflective outer rims, tape shapes, yellow label bands, and white stickers. Left/right identity is maintained mainly by fixed position and persistent object correspondence, not by small decorations.

Each gripper has strictly only one pair of long orange fingers, represented by two coarse long bars that can open and close; do not make them a human hand or a multi-fingered hand. Retain the fingers' length relative to the crossbar, the fingertips closing toward each other, and the obvious gap when open; do not make fine bent corners or mechanical internals. During most grasps the fingers point downward; when smoothing the garment surface, the pair of opened fingers may tilt with wrist rotation, approaching horizontal. Cloth gripping between the two fingers must be able to be established and released.

The shoulder, elbow, and wrist work together to extend, raise, converge, and retract; translating the entire device must not substitute for joint motion. External cabling on the robotic arms is not reproduced strand by strand and may be merged into the coarse volume of the arm segments; slack arcs near the elbow and wrist that affect the outer silhouette are summarized with a few coarse arcs and slightly change curvature with the joints; do not make them floating straight sticks or fine cable bundles.

### Central Fixed Stand

Between the two arms, at the rear center of the frame, retain a dark upright thick pole whose upper end extends past the top edge of the frame and whose lower end is supported by a narrow base plate running front to back. The hanging cable beside the stand only summarizes the placeholder of its arc, and a short orange clamp is merged into a coarse block. It is not a third robotic arm, does not participate in the operation, and does not move with the garment.

### The Sole Garment Proxy

The only manipulated object is a medium-gray, opaque short-sleeved top proxy. A loose body sheet, two fairly wide short-sleeve sheets, and one coarse circular-arc opening at the neckline end form a single continuous garment. Retain the coarse boundary of the straight hem, the two short sleeves, and the neckline orientation, but do not make crew-neck binding, fine arcs of inner and outer layers, cuff stitching, hem topstitching, fibers, weave texture, or prints. It must not be simplified into an ordinary rectangular cloth without sleeve pieces and neckline.

When unfolded, the hem is on the left of the frame and the neckline on the right, with the body spanning the middle-lower part of the tabletop; the near sleeve piece faces the viewer and may extend beyond the bottom edge of the frame, and the far sleeve piece projects toward the robotic arms. Sleeve pieces that are occluded, folded back, or tucked into lower layers midway still belong to this same garment and must not be deleted or swapped for another asset.

Use a few bendable coarse surfaces, fold lines, and layer sheets to express macro deformation:

- The garment near the grasp points gathers toward the clamping positions, represented by a small number of coarse fold faces, without generating dense fine wrinkles.
- Between the two grasp points, a fairly straight upper edge may be pulled taut while the middle sags; the unsupported garment body and sleeve pieces continue to hang downward.
- The lifted portion must remain continuously connected to the grasp points and to the rest of the garment.
- When lowering, first establish contact with the tabletop, then gradually reduce the coarse undulations and the extent of bulging; fold relationships already formed continue to persist.
- After fast motion there may be slight delayed swaying, slackening, and undulating settling, without exaggerated elastic bouncing.
- Do not represent folding with rigid-board whole-body rotation or flat texture swapping, and there is no need to run a fine cloth simulation.

The final garment is a combination of fairly flat, multi-layered rectangular thin sheets, retaining a few shallow undulations and thin layer boundaries; the sleeve pieces are tucked inside or in a lower layer, and the coarse collar opening remains at one end of the surface. The edges need not be rigidly straight, and it must not become a solid box.

### Rear Office Desk and Tabletop Objects

Immediately behind the green workbench is an office desk, represented by a light-colored thin desktop slab and thin dark legs; retain the coarse sagging extent of the cables visible under the desk, and do not create wood grain.

Lying horizontally on the desktop, toward the left, is a narrow, long, dark thin box representing the overall placeholder for a keyboard; do not create per-key structure or characters. On the right, keep a horizontal dark gray rectangular screen-like device, tilted slightly backward overall, with a thicker support block beneath it summarizing a folding support case. The screen surface is a blank, stable dark face; add no displayed content. In front of it is a low, slender small box block, distinguished by a dark red auxiliary color, with no rounded corners or surface detail.

Farther back on the rear desk, retain only coarse color-block placeholders for the edges of a few dark and light objects; their identity, number, and off-frame structure are unclear, and they must not be completed into new recognizable devices or decorations.

### Remaining Static Background

- The bulging backpack at the left rear is represented by a dark ellipsoid or blunt rounded box block, and the light brown cardboard boxes below and beside it are summarized with stacked box blocks; retain the support and occlusion, without creating pockets, straps, printed text on boxes, or surface layering.
- The small amount of light wood-colored crossbar exposed at the left of the desk is represented by a coarse rod.
- The white tall cabinet or counter at the far left keeps this uncertainty of identity and is represented by a large upright side face and a light-colored top panel; the slender black upright pole above it and the dark gray flat base beneath it are retained, with part of the structure still off-frame, and the nearby hanging black wire only summarizes its occupied space.
- Under the desk at the rear center, retain the black disc-shaped support piece and the thin rod connected above it, represented by a cylinder and a coarse rod, without creating reflections.
- The visible floor on the right is represented by a light gray-white plane, without creating tile seams or scattered dark spots.
- At the back of the floor, retain a flat dark rectangular shallow tray, a small opened brown cardboard box beside it, and another obliquely placed piece of cardboard. The shallow tray is represented by a shallow box or a thin-board frame, the opened box summarizes its open state with a few coarse board pieces, and the cardboard is an obliquely placed thin sheet; remove labels and text.
- The hanging light-colored wire and the coiled black cable at the right border are summarized in their respective extents with a few coarse lines or coarse arcs, without creating connectors or individual wire strands.
- The rear wall or partition is represented by light-colored panels and a few dark horizontal and vertical rod blocks.

Background objects do not participate in the manipulation and always keep the same position and identity. Retain only the coarse volumes visible in the description; do not complete off-frame interiors or back sides, and do not rebuild detailed models by piling up large numbers of tiny primitives.

## Fixed Camera and Basic Shading

The camera is positioned above and in front of the workbench, fixed in a downward oblique view of the far end of the tabletop, with the line of sight slightly biased toward the far end. Maintain a noticeable but not overly exaggerated perspective, and the compositional relationship among the workbench, the two mounting plates, and the rear office desk. No dolly in/out, pan/tilt, following the grippers, focus changes, or cutting to close-ups.

When the robot arms rise substantially, their upper parts and grippers may extend beyond the top edge of the frame; when the garment approaches the viewer, parts of it may be cropped by the bottom edge of the frame. These changes must result from actual object motion and the fixed frame; do not compensate by scaling the subject or moving the camera.

Use stable basic lighting and simple shading so that the dark and light proxy blocks, gripper finger gaps, garment grasp points, hanging extents, and stacked layers are readable. Retain the basic shadows of objects on the tabletop, as well as support cues that change with height as the garment is suspended, approaches the tabletop, and lands on it; the original highlights, exposure, or photographic look are not required, and do not use depth of field or motion blur to mask contact, silhouette, or deformation problems.

## Continuous Action Timeline

### [00:00.000–00:00.600] The coarse garment bundle drops into the work area from the right

At the start, the tabletop work area is empty; both arms are retracted above and in front of their respective bases, fingers pointing down and slightly open. Right after the start, the same gray garment proxy flies in from the right side of the frame in a folded-bundle state, first revealing a cloth corner, then tumbling as a whole leftward and down into the tabletop; there is no visible person or hand, and no thrower is added.

By about 0.1–0.2 seconds, the garment has entered the right half of the tabletop. After hitting the tabletop, the coarse bundle collapses, slides slightly, and forms an irregular pile just right of center. Represent it with a small number of mutually overlapping body, sleeve, and hem fold pieces, without creating fine dense wrinkles. By 0.6 seconds the garment has essentially come to rest, and both arms begin to extend in preparation to approach.

### [00:00.600–00:02.400] Grasping both sides in turn and initially pulling apart

The right arm first reaches forward and down, its gripper opening as it approaches the right-rear side of the garment, then closes to clamp a small section of cloth edge. The left arm reaches diagonally forward and to the right from the left rear; at about 1.3 seconds the open fingers arrive at the left front edge of the garment, and at about 1.6 seconds they clamp that spot.

The two grasp points gradually pull apart, and the garment changes from a small bundle into a horizontally spread but still heavily overlapping shape, with portions lifted and then laid back down on the table. The right side keeps its grasp, while the left side pulls a larger sheet of the garment out to the left. Around the grasp points, a few coarse fold faces converging toward the clamping points represent tension, while thicker diagonal overlapping layers remain in the middle. By 2.4 seconds the two grippers are at the left and right ends of the garment respectively, and the focus of manipulation shifts toward the center of the tabletop, but the garment is not yet fully flattened.

### [00:02.400–00:05.800] Low regrasp and lifting the overlapping cloth edge

Both arms adjust their grasp positions low above the tabletop. The right gripper approaches the right edge, presses down, closes, and holds a small section of cloth edge; the left gripper first steadies the left side, then opens and leaves its original grasp point, reaching down toward the left fold edge closer to the viewer.

At about 4.3–4.6 seconds, the left gripper squarely regrasps this thicker fold edge, and at about 5.3 seconds both grippers are clamping cloth points spaced apart left and right. The two grippers together briefly lift this edge, so the horizontal overlapping sheet leaves the lower layer and forms a coarse soft band sagging in the middle, revealing beneath it more of the garment body and the sheet near the coarse collar opening.

The lower layer remains supported by the tabletop, with its edges sliding under the pull; the garment must not instantly return to flat, and the lifted sheet must not be disconnected from the lower layer.

### [00:05.800–00:08.400] Large two-point lift, spreading, and landing on the table

Continuing the regrasp and pulling, the two arms bring the two separated grasp points to higher, wider positions. At about 7.8 seconds the most pronounced lift of this segment occurs: a large piece of gray garment hangs in the center of the frame, the orange fingers are near the top of the frame, a broad arc-shaped sag forms between the two grasp points, and the garment body and sleeve pieces below continue to hang down, temporarily occluding most of the work area. Represent this hanging extent with continuous coarse curved surfaces; it must not be replaced with small markers or a flat board.

The two arms then swing down, delivering the spread garment back onto the table. By about 8.2 seconds it is largely laid out, with the collar facing right and the straight hem facing left, and the two short sleeves protruding toward the far side and the near side respectively. The grippers open and leave the cloth edges, and the coarse undulations of the garment body continue to diminish. By 8.4 seconds the overall coarse silhouette is clear, with the near sleeve partially cropped by the bottom edge of the frame.

### [00:08.400–00:11.600] Adjusting the spread garment and the far sleeve

The left arm comes near the far edge on the hem side, while the right arm searches along the collar and the far shoulder-sleeve region for the next grasp point. Both arms make brief downward reaches, clamps, light pulls, and releases; the main body of the garment stays laid out on the tabletop, with its edges and a few coarse fold faces moving with the grasps.

At about 10.3–11.3 seconds, the right gripper mainly handles the sleeve protruding toward the rear desk and the adjacent garment edge, while the left side stays relatively stable, making the far region easier for the next two-point pull. The garment is still the same spread-out top proxy and must not be replaced in this segment with an already folded rectangle.

### [00:11.600–00:13.800] Lifting the same long edge and tucking the far sleeve

The two grippers establish grasps respectively on the left hem side and the right collar side, at positions near the same long edge. Initially the far sleeve still protrudes toward the back.

At about 13.1–13.2 seconds, the two arms jointly raise the grasp points, lifting an edge that spans the garment body; at about 13.4–13.5 seconds, this edge is pulled into a nearly horizontal long line between the two grippers, its middle still sagging slightly in an arc, with the garment body hanging toward the viewer. The far sleeve becomes occluded as it flips over, tucked behind or in a lower layer; preserve this uncertainty and the sleeve's continuous attachment, do not delete the sleeve, and do not invent the specific hidden internal folding method.

The grasp points then descend, and the garment surface lies back down on the table. By 13.8 seconds a fairly straight long edge has formed on the far side, and the sleeve that originally protruded toward the back no longer extends outward; the coarse collar opening on the right is still discernible, and the near sleeve still extends toward the bottom of the frame. The internal layering hidden by the garment need only stay coherent; add no new finger operations.

### [00:13.800–00:15.600] Left gripper moves to the middle of the long edge

The right gripper stays on the cloth edge adjacent to the collar on the right. The left gripper releases the hem end, opens its fingers, and moves right, arriving at the middle of the newly formed straight far edge. The left wrist tilts noticeably, and the side of the linkage becomes exposed with the joint motion; do not express this change by restoring tape, labels, or hardware details.

At about 15.3 seconds the left gripper is already aligned with a cloth point in the middle section, then clamps it and gently lifts it; a small, locally gathered area of coarse folded facets forms around that point. Most of the hem side still lies flat, the right gripper continues to control the collar side, and the near-side sleeve panel still protrudes.

### [00:15.600–00:17.400] The two grippers converge and gather up the garment body

The left gripper carries the middle-section cloth point toward the right-side grasp point, and the garment gathers from the area spread out on the left toward the upper right, forming a diagonal, tent-like coarse surface. At the same time the right wrist rotates inward, the two orange grippers almost touch each other above the right half of the garment, and the front ends of the two arms form an overlapping, converging pose in the frame.

The convergence is most evident at about 16.3–16.6 seconds; the hem and sleeve panel below still drag on the table, and a few coarse folded facets spreading in different directions beneath the grasp points represent the pulling. Near 17.3 seconds, the two wrists begin to separate again and prepare to lift. The gripping connection remains continuous throughout; the robot arms must not interpenetrate each other, and the garment must not suddenly shrink.

### [00:17.400–00:18.800] Lift the narrowed garment and fold it down

The two grippers lift the gathered garment while separating. At about 17.6–17.8 seconds, the garment hangs as a fairly narrow vertical soft sheet, with the collar at the upper right; the ungripped sleeve panel and the lower cloth corner hang and sway downward. The top edge between the two grasp points is fairly straight, the bottom end is irregular, and a longer piece of cloth hangs down below.

Then both arms lower together, and the lower loose part folds back first and contacts the tabletop. At about 18.2 seconds, the shorter rectangular garment surface hanging in front and the stacked layer behind and below it that has already contacted the tabletop are visible. At about 18.4–18.6 seconds, the two grippers still hold the top edge, and the loose cloth corner at the back gradually drops; the top edge continues to descend, laying the upper layer over the cloth layer below.

By 18.8 seconds, a compact, horizontal rectangular garment bundle has formed slightly right of center on the tabletop. The coarse collar opening is still visible at the right end, the sleeve panels are tucked underneath, the surface retains a few shallow undulations, and the four edges are not made into hard, straight sharp corners. All stacked layers remain the same single garment; they must not suddenly disappear after landing on the table or turn into a solid box block.

### [00:18.800–00:23.600] Alternate fine adjustments of the perimeter and stacked-layer alignment

The folded garment remains continuously supported by the tabletop. The two arms alternately regrasp, gently lift, and pull slightly near the left and right ends and the front and back corners, improving layer-edge alignment, without unfolding the whole garment broadly again.

At about 20 seconds the left gripper controls the left back corner and the right gripper reaches the right front corner near the collar end; at about 21–22 seconds the left gripper turns to the left front corner and the right gripper returns to the farther-back corner on the collar side, and the garment forms a few diagonal shallow undulations between the two brief grasp points. At about 23 seconds the right gripper touches the right front edge again, while the left gripper steadies the left back side.

Each regrasp must show the relationship of the gripper fingers opening, approaching, closing, and releasing. The garment bundle undergoes only small movements and deformation; the collar always stays at the right end, and the straight left end and the near-side stacked-layer edges remain continuously discernible.

### [00:23.600–00:25.000] Low smoothing of the garment surface with open gripper fingers

The right gripper first releases and rotates its wrist, letting its two open long orange gripper fingers lie low and diagonally above the garment bundle, making short pressing-smoothing and sweeping motions along the top surface; this tilted pose is evident at about 23.8–24.2 seconds.

The right gripper then lifts away, and the left gripper next rotates its wrist; at about 24.4–24.8 seconds it also approaches the garment surface diagonally with open gripper fingers and performs one short smoothing pass. Preserve the approaching, contacting, or pressing-smoothing relationship between the gripper fingers and the garment surface; do not add new tools.

After finishing, the two grippers return to a more downward-facing pose and leave the garment surface. The garment bundle remains right of center, its surface slightly smoother, with the coarse collar opening and thin stacked-layer edges retained. The open gripper fingers must not be made into an iron or any other object.

### [00:25.000–00:26.400] The right arm alone moves the bundle to the front right

The right gripper reaches down and clamps the end of the garment bundle near the collar, while the left gripper stays open and moves out of the way. At about 25.2–25.6 seconds, the right arm pulls up this end, moving the whole garment bundle toward screen right while beginning to rotate clockwise. The main cloth layers stay folded, gathering only near the grasp point; the bottom surface may slide along the tabletop, and parts may be lifted off locally.

At about 25.8 seconds, the garment bundle has reached the front-right area of the workbench, and its long axis has changed from lying horizontally left-right to a diagonal from back left to front right; with the clamped end, the collar arrives at the end closer to the viewer. The right gripper continues lowering, the garment bundle settles back onto the tabletop and moves further into place toward the front right, approaching the lower-right frame boundary, with part of its front end cropped by the bottom edge of the frame.

By 26.4 seconds the right gripper has released, and the garment stays there; it does not return to the center, and no additional large fold is added.

### [00:26.400–00:27.000] Both arms retract and the front-right final state is held

The right gripper opens and lifts off the garment, and the two arms retract back toward above their respective bases at the rear. After about 26.6 seconds, they gradually return to a retracted pose with the front ends facing down, near the back edge.

The center of the workbench is cleared again, and the folded gray garment rests at the front right, keeping its diagonal multilayer rectangular shape. The coarse collar opening is near the lower-right end of the frame, part of the lower end is out of frame, and the final small surface undulations settle and become stable. The camera and background remain still; hold this final state until the end at 27.0 seconds, without adding fade-outs, cuts, people, or subsequent actions.

## Tool conditions, logical paths, and deliverables

The workspace logical path is `/workspace/`, and the actual directory mapping is configured by the launch environment. Host file tools and the command line should use the mapped directory for this case; access `/workspace/` directly only when an exclusive mount already exists, and do not configure the case by switching a global symlink.

If the execution environment actually provides Blender MCP, the service name is `blender`; `get_scene_info` can be used to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are governed by the runtime tool definitions, and do not assume they are already configured. Blender CLI and FFmpeg may also be used as needed for modeling, rendering, encoding, and inspection. MCP connects only to this case's scene and does not view other concurrent cases. Viewport screenshots serve only as auxiliary checks within their applicable scope and cannot replace confirmation of the actual Cycles final video.

The final four deliverables are:

- `/workspace/exports/generated.py`: complete, independently executable Blender Python source code capable of rebuilding the delivered scene, including how to build the final proxy geometry, joint and garment animation, simple materials, basic lighting, camera, and any necessary assets or caches. How rendering and encoding are organized is up to you; the animation must not depend solely on temporary callbacks in the current process.
- `/workspace/exports/scene.blend`: a reopenable final project retaining the scene, animation, camera, materials, lighting, and necessary self-made assets and caches actually used in the final video. Assets use rebuildable sources, relative paths, or packed storage, and do not depend on temporary files that will be cleaned up; if simulation is used, it must be baked or clearly rebuildable from the source code. All three-dimensional scenes in the final video use Cycles.
- `/workspace/exports/clay.mp4`: a complete 27.0-second animation without an audio track, actually rendered with Cycles from the delivered project, using H.264 encoding and yuv420p pixel format. Delivering only source code, still frames, previews, or descriptions is not acceptable.
- `/workspace/exports/scene_manifest.json`: valid JSON containing five main fields: `SCENE_TITLE`, `SCENE_SUMMARY`, `SHOT_PLAN`, `ENTITY_MANIFEST`, `KEY_EVENTS`. They respectively record the L2 scene title, the final implementation summary, the shot time interval and fixed camera, the mapping between entities and real object names in the project, and key event times along with contact or support relations. Entities are described using coarse proxies and necessary components; the mapping of simple materials and self-made assets may be recorded; the removed appearance fields are not required, and no fixed subfields or additional top-level copies are required. Action segments do not count as separate cuts; events follow the seconds in this document and the twenty-four-frame system, are updated in sync after project changes, and must not include unverified "check passed" conclusions.

Temporary frames, previews, logs, and inspection records are all placed in `/workspace/work/`, stored separately from the official render frames. Save:

- `/workspace/work/render.log`
- `/workspace/work/review_rounds.json`
- `/workspace/work/production_done.json`
- `/workspace/work/production_environment.json`

The completion record states the true status, the actual Blender version, the final Cycles engine and its identifier `CYCLES`, dimensions, output scale, frame rate and base, frame count, duration, the actual number of checks, the sole input `query.md`, unread source media, and actual limitations; an incomplete job must not be recorded as `complete`.

The environment record includes software, devices, the actual run, render, and encode commands, directory mapping, the actual random seed, and confirmable sources of self-made assets; do not guess unknown information. Final sampling and denoising follow this document's uniform requirements; CPU or GPU, Cycles backend, and threads are chosen according to actually available resources and the needs of the L2 clay-model image, and verified with device enumeration and run logs. A saved GPU configuration does not prove that a given GPU actually participated in rendering; do not substitute higher sampling for fixes to geometry, materials, contact, or animation.

## Inspection, repair, and final verification

Choose the fastest effective inspection method for each issue. First use numerical or API evaluation to verify specifications, multi-time-point animation, camera, and key contact relations, confirming that the robot arm joints and garment proxy actually change over time; do not conclude that animation takes effect merely because animation curves exist; pay attention to correct binding between animated objects and Action slots.

During production and self-correction, choose numerical and animation evaluation, viewport, Workbench, EEVEE, or Cycles representative frames according to the purpose of the check. Viewport, Workbench, or low-cost animation previews can check coarse silhouettes, necessary components, composition, occlusion, gripping, motion, and garment support; EEVEE can check auxiliary color layout and basic lighting trends. Finally, use the necessary Cycles sample frames from the delivered project to confirm the L2 matte material, auxiliary colors, proxy forms, basic shading, stacked layers, and contact readability affected by materials, basic lighting, and the engine, then perform the official render with Cycles; reproducing the L4 materials or photographic appearance is not required. Low-cost previews and viewports cannot prove that the official video has passed. Not all previews are required to use Cycles; after a concentrated round of repairs, recheck the affected issues, and do not re-render the full video for every adjustment.

Inspection covers at least:

- The static background layout, the fixed bases and central stand, and the coarse volumes of the different faces revealed during the motion of both arms.
- The garment entering from the right side, landing on the table, being initially pulled open, regrasped, and spread out.
- The two evident lifts, and the grip points, draping, and table-landing relations during the long-edge lift.
- The two grippers converging and then separating again, with no interpenetration when the robot arms meet.
- The hanging of the narrowed garment, the lower layer contacting the tabletop first, the upper layer covering it, and the stacked layers persisting.
- Local edge straightening, pressing-smoothing with open gripper fingers, and the establishment and release of each grip.
- The right arm moving the bundle alone, the clockwise rotation, landing at the front right, release, and the final retraction.
- In the final state: the garment position, diagonal long axis, collar end, bottom-boundary cropping, and fixed background.

Specifically confirm that the garment does not pass through the tabletop or the grippers, that the lifted portion remains continuously connected to the grasp point, that the sleeve pieces are only occluded or tucked into a lower layer rather than disappearing, and that the stacked layers placed on the table do not suddenly decrease or vanish. Distinguish frame cropping, occlusion by the robotic arms, and actual disappearance of a solid object; do not avoid continuous deformation by hiding objects.

When it is necessary to confirm gripper-finger gaps, grasp points, cloth-layer contact, or frame cropping, view the actual rendered original-pixel image or a crop at sufficient resolution; do not confirm using thumbnails only, and do not add fine structures on this account.

Each preview must truthfully record the engine, settings, purpose, and scene version used, as well as the actual findings and fixes; previews that were not viewed must be marked as not viewed, with no visual conclusion filled in. Each actual viewing must record the purpose, time, scene version, engine, resolution and key quality settings, findings, fixes, and the conclusions the evidence can support. Purely numerical checks are recorded separately from visual checks, and images that were prepared but not viewed do not count as checked. Images generated and viewed after the scene or render settings change are recorded as a new version; they do not overwrite checked versions, and the history is not reset by changing the executor. There is no fixed upper limit on the number of check rounds; when there are no new changes or unresolved issues, do not repeat checks that yield no new information. When image or context limits are encountered, keep the history, pending items, and issues, and let the successor continue based on the same query and this case's records, without obtaining new source visual information.

Before the formal save and the full-film render, restore and verify Cycles (engine identifier `CYCLES`), the original size of 852×436, the 100% output scale, and the exact timeline. No preview frames may be mixed into the formal video, including Workbench, EEVEE, other-engine, and Cycles preview frames; all three-dimensional imagery in the formal video must be actually rendered by Cycles after the formal specifications have been restored.

After completion, reopen `scene.blend`, check the camera, animation, self-made assets, and the Cycles settings and engine identifier `CYCLES` of all three-dimensional scenes in the final film, and save the read-only technical verification record `/workspace/work/scene_technical.json` corresponding to the final project version. Technical reading does not enable auto-run scripts inside the project. The Blender release version is determined by the actual executor and build log; do not treat the file-format sub-version as the release patch number.

Fully decode `clay.mp4` and verify H.264, yuv420p, no audio track, 852×436, a constant 24 fps, 648 frames, continuous relative PTS starting from zero, and a duration of 27.0 seconds. Confirm that the source code is executable and can rebuild the scene, and that the manifest is consistent with the saved project and the actual video. Combined with the actual render records, verify that all formal three-dimensional imagery was rendered by Cycles and that the final film contains no other engines or any preview frames. File existence, successful packaging, or correct technical specifications cannot substitute for actual render checks of the L2 proxy scene and events.

File verification may use existence, size, modification time, raw content, or decoding results. After everything is complete, report the paths of the four deliverables, the technical results, the check history, and actual limitations; do not record unfinished or unviewed items as passed.
