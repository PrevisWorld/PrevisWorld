# case_0001｜Two robotic arms fold a top and move it to the front right — L3 detailed-geometry clay model

## Boundaries of This Level

This level retains the L3 detailed geometry and the existing recognizable parts, still using simple matte materials and stable auxiliary colors; contact checks cover the actual part boundaries and the geometry after macroscopic deformation, without using coarse collision boxes that miss protruding parts, and without adding L4 realistic materials or photographic effects.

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


## Production Goals and Content Conventions

Independently produce a **L3 detailed-geometry clay-model animation** in which two robotic arms, on a green workbench, arrange and fold a gray short-sleeved top and move the folded garment to the front right. Complete an editable three-dimensional scene, mechanical joint and cloth animation, a fixed camera, simple matte materials, basic lighting, and the necessary checks and fixes; actually render the complete video and save a replayable project.

Retain the specific outlines, proportions, part hierarchy, curved surfaces, garment openings and wrinkles, gripper-finger structure, grasping and support relations, continuous actions, and composition specified below. Static equipment and the background must also be rebuilt according to their visible structure and cannot be uniformly reduced to a few basic geometric proxies. The robotic arms must have segmented links, joint housings, wrists, grippers, and follow-along cables; the top must have a round collar, short sleeves, a hem, thin edges, and continuously changing stacked layers, and cannot be replaced by a single rectangular plane. Do not add unsupported screws, text, decorations, objects, or internal structures in occluded areas.

The entire film uses simple matte clay-model materials, with stable auxiliary colors distinguishing the green tabletop, the gray garment, the darker and lighter mechanical parts, the orange gripper fingers, and necessary background zones. The auxiliary colors must be applied to the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Do not reproduce exact original colors, fibers and wood grain, scratches and stains, metallic reflections, plastic gloss, or photographic texture; geometric and motion information cannot instead be carried by textures, external video, or fine materials.

This file is the only content input. Do not read the source video, extract frames, take screenshots, or use design observations, other cases, batch lists, or additional scene descriptions; do not ask the designer for supplementary visual information, and do not separately search for visual references. General tools may be used, along with scripts, projects, renders, necessary self-made assets, and check records generated by this case during production; when taking over work, continue based on the same query and this case's production records. If asset-location information is encountered unexpectedly, do not follow it to look for assets, and record the anomaly. Subsequent checks rely only on this file and the results generated for this case.

Implement this scene using only procedural geometry, simple material nodes, and basic lighting. Do not obtain models, images, materials, or supplementary visual references from external asset libraries, search, downloads, or generation services. Downloading color textures, normal, roughness, or displacement maps, HDRIs, environment maps, and texture-bearing material packs is prohibited, as is obtaining them via web screenshots, caches, or third parties. Do not use source frames as backgrounds, textures, or projections. Self-made assets must be recorded as generated for this case and saved with the project; their provenance cannot be claimed as verified merely because the files have no external paths. Cloth and cables may be implemented with appropriate animation or necessary simulation, but the continuous geometry and contact relations specified in the main text must be preserved.

For label tapes, stickers, carton labels, and the like in the scene, retain their carriers, positions, and meaningful thickness or curled edges; do not transcribe text, trademarks, or tiny faint marks, and do not guess unreadable characters. Keyboards retain the keycap layout without characters. Screens retain the outer frame, support, and dark screen surface, with no added display content. Ignore platform watermarks, account text, added subtitles, bullet comments, stickers, and other irrelevant overlays; do not model, texture, or composite them, and do not cover the corresponding areas with blank bars or color blocks.

Ignore sound: do not read or transcribe the source audio track, do not supplement events based on sound, and do not create or copy dialogue, music, or sound effects; the formal video contains no audio track.

## Exact Specifications and Timing Rules

The formal project uses **Blender 4.5.3 LTS**. Rendering and final export of the clay-model video must use the Cycles engine. In Blender 4.5.3 LTS, the actual identifier of this engine is **CYCLES**. All three-dimensional scenes in the formal film and the delivered project use Cycles, and clay.mp4 must be an actually rendered L3 detailed-geometry clay-model video.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


- Output size: 852×436 pixels.
- Output scale: 100%.
- Frame rate: constant 24 fps, fps_base is 1.0.
- Project range: frames 1–648, 648 frames in total.
- Video track duration and final film duration: 27.0 seconds.
- Duration quantization error: 0 seconds.
- Frame 1 corresponds to 0 seconds.
- Start time of frame 648: 26.958333333333332 seconds.

All times below are action seconds counted from the beginning, taking the nearest available frame at twenty-four frames per second; the first moment falls on frame 1, and the final state is reached at frame 648 and persists until the end of the video. Keep the seconds and the fast/slow rhythm of each action; do not copy frame counts from other frame rates, and do not pad the duration by relabeling the encoded frame rate, duplicating frames, or changing the overall speed. The entire film is a single continuous shot from one fixed camera; the time-segment divisions are only action stages within the same shot and do not indicate cuts.

## Workspace and Formal Deliverables

The workspace logical path is /workspace/, and the actual directory mapping is configured by the launch environment. Host file tools and the command line should use the mapped directory for this case; access /workspace/ directly only when an exclusive mount already exists, and do not configure the case by switching a global symlink.

The final four deliverables are:

- **/workspace/exports/generated.py**: Complete Blender Python source code that can be executed independently and can rebuild the delivered scene, including the final geometry, animation, simple matte materials, basic lighting, camera, and the build method for necessary assets or caches. The organization of rendering and encoding is up to you, but the animation cannot rely solely on temporary callbacks in the current process.
- **/workspace/exports/scene.blend**: A reopenable final project that retains the scenes, animation, camera, materials, lighting, and necessary self-made assets and caches actually used in the final film. All three-dimensional scenes in the final film are set to Cycles, with the actual engine identifier CYCLES. Assets use rebuildable sources, relative paths, or packed storage, without depending on temporary files that will be cleaned up; simulations must be baked or clearly rebuildable from the source code.
- **/workspace/exports/clay.mp4**: The complete 27.0-second clay-model animation with no audio track, actually rendered with Cycles from the delivered project, using H.264 encoding and the yuv420p pixel format. Delivering only source code, stills, previews, or descriptions is not acceptable.
- **/workspace/exports/scene_manifest.json**: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS. These respectively record the clay-model scene title, a summary of the final implementation, the shot time intervals and camera, the correspondence between entities and real object names in the project, and the key event times along with grasping, contact, or support relations. Field contents are organized for this case and may record detailed geometry, auxiliary colors, and correspondences of necessary assets; no fixed subfields or extra top-level copies are required. Action segments do not count as separate cuts; events follow the seconds in this text and the twenty-four-frame system, and are updated in sync after project changes. Record the actual implementation; do not record excluded realistic materials or photographic effects, and do not write unverified "check passed" conclusions.

Temporary frames, previews, logs, and check records are all placed in /workspace/work/, stored separately from formal frames. Save:

- /workspace/work/render.log
- /workspace/work/review_rounds.json
- /workspace/work/production_done.json
- /workspace/work/production_environment.json

The completion record states the true status, the actual Blender version, the final Cycles engine and its actual identifier CYCLES, size, output scale, frame rate and base, frame count, duration, the true number of checks, the sole input query.md, that source media were not read, and actual limitations. Unfinished work cannot be recorded as complete.

The environment record includes software, devices, run, render, and encoding commands, directory mappings, actual random seeds, and confirmable sources of self-made assets; do not guess unknown information. Final sampling and denoising follow this document's uniform requirements; CPU or GPU, the Cycles backend, and threads are chosen according to the actually available resources and the clay-model shape-reading needs; use device enumeration and run logs to verify support and actual usage, with final sampling and denoising governed by this document's uniform requirements and without adding fixed hardware quotas. Retain this case's device allocation and concurrency isolation; a GPU being available, or a certain device setting being saved, does not prove that a particular GPU actually participated in rendering. Do not substitute increased sampling for corrections to geometry, material zoning, contact, or animation.

## Tool Conditions and Check Requirements

If the execution environment actually provides Blender MCP, with the service name blender, you may use get_scene_info to query this case's scene, execute_blender_code to create or modify scenes, animation, materials, and cameras, and get_viewport_screenshot to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are as defined by the runtime tool definitions, and do not assume these tools are configured. Blender CLI and FFmpeg may also be used as needed for modeling, rendering, encoding, and checking. MCP connects only to this case's scene and does not view other concurrent cases; viewport screenshots serve only as auxiliary checks within their applicable scope and cannot replace confirmation of the final Cycles film.

Independently choose the fastest effective method according to the purpose of each check; numerical and animation evaluation, the viewport, Workbench, EEVEE, or Cycles representative frames may be used, and not all previews are required to use Cycles:

- First use numeric or API evaluation to verify the specifications, the animation at multiple times, the fixed camera, and the key contact relations. Confirm that the joints, gripper fingers, cables, and cloth actually change over time; do not assume the animation is in effect merely because animation curves are present; pay attention to correct binding between animated objects and their Action slot.
- Use the viewport, Workbench, or low-cost animation previews to check specific silhouettes, parts, composition, occlusion, grasping, joint coordination, motion, and cloth support; EEVEE representative frames may be used to check the auxiliary-color layout and basic lighting trends, and Cycles representative frames may also be used as the issue requires. Auxiliary previews cannot serve as grounds for considering the final imagery approved.
- Finally, view the necessary sample frames actually rendered with Cycles from the final project, confirming the L3 clay-model appearance as affected by materials, basic lighting, and the engine: the simple matte materials and auxiliary colors genuinely come from the Base Color of the materials actually used for the Cycles render; the joint and gripper structures, the collar and sleeve panels, thin edges, cloth folds, and stacked layers are all readable; and contact and clearance off the table are clear under the basic lighting. Do not restore realistic materials or photographic-reproduction requirements. This example has no cuts; check continuity on both sides of each boundary between action phases, and do not add cuts.
- Make corrections autonomously based on inspection findings; after consolidated fixes, recheck only the affected issues, then produce the final render with Cycles; do not re-render the whole film for every adjustment.

Checks must cover the static background, the different exposed faces of the two arms, the garment entering the frame and being spread out, the two distinct lifts, the two grippers converging and then separating again, the stacked layers settling onto the table, the local edge tidying, placement at the front right, and the final state. In particular, check that the cloth does not pass through the tabletop or the grippers, that the lifted portion stays continuously connected to the grasp points, that the stacked layers settling on the table do not suddenly disappear, and that the robotic arms do not interpenetrate each other when they converge; distinguish between being cropped by the frame, being occluded by a robotic arm, and an object actually disappearing.

When fine structures need to be identified, view the original pixel images or crops at sufficient resolution; thumbnails cannot be used for confirmation. Each preview must faithfully record the method or engine used, settings, purpose, time, scene version, resolution and key quality settings, findings, and fixes; each actual viewing must also record the conclusions the evidence can support. Record purely numeric checks separately from visual checks; images that were prepared but not viewed do not count as checked. Images generated and viewed after the scene or render settings change are recorded as a new version, without overwriting already checked versions, and history must not be reset by switching agents.

There is no fixed upper limit on the number of inspection rounds; when there are no new changes or unresolved issues, do not repeat checks that yield no new information. When image or context limits are actually encountered, preserve the history, pending items, and issues, and let the successor continue based on the same query and this example's records, without obtaining new source visual information.

Before the final save and full-film render, restore and verify Cycles (actual engine identifier CYCLES), 852×436, 100% output scale, and the exact timeline, as well as all final specifications stipulated in this document. Viewport, Workbench, EEVEE, or other temporary preview frames must not be mixed into the final video. Even if previews are also generated by Cycles, preview frames still must not be mixed into the final video, and they cannot be used as grounds to skip confirmation of the final film; final frames must correspond to the final project version and final settings, and actual render records must be used to confirm that no preview frames from other engines were mixed into the finished film.

After completion, reopen scene.blend and check the camera, animation, self-made assets, and the Cycles settings of all three-dimensional scenes in the final footage, as well as the actual engine identifier CYCLES; save a read-only technical verification record **/workspace/work/scene_technical.json** corresponding to the final project version. Technical reading must not enable auto-run scripts within the project. The Blender release version is determined by the actual executor and build log; do not treat the file-format subversion as the release patch number.

Fully decode clay.mp4 and verify H.264, yuv420p, no audio track, 852×436, constant 24 fps, 648 frames, continuous relative PTS starting from zero, and a duration of 27.0 seconds; confirm that the source code is executable and can rebuild the result, and that the manifest is consistent with the saved project and the actual video. File existence, successful packaging, or correct technical specifications cannot replace visual inspection of the clay-model geometry, actions, and contacts. File verification may use existence, size, modification time, original text, or decoding results. After everything is complete, report the paths of the four-piece deliverable set, technical results, inspection history, and actual limitations.

## Persistent Scene, Entities, and Geometric Representation

### Workbench and Fixed Installations

The scene is an indoor laboratory work area. The camera looks from above and in front of the workbench, fixed at a downward oblique angle toward the far end of the tabletop. A green rectangular workbench occupies most of the lower half of the frame; its near end spreads out to both sides, its far transverse edge lies in the upper half of the frame toward the top, and its near edge is outside the frame. The tabletop is a flat green auxiliary-color matte surface, with no scratches, fine lines, or mottled wear textures, and it is not made into grass, coarse cloth, or glass. The operating equipment on the tabletop consists of two fixed robotic-arm installations, and the only manipulated object is one top garment; retain the fixed stands and accessories described below, and do not add tools or piles of clothing.

Two independent but similar robotic arms are fixed side by side at the far end of the tabletop; the left arm and right arm are always named by the left/right identity as seen by the viewer. The bottom of each is a horizontally elongated flat black rectangular mounting plate, retaining the layered thickness of the plate and the small hole dots discernible around it; a black base and shoulder joint rise from the plate. Behind each, near the mounting plate, there is a short orange upright clamping accessory. The bases and mounting plates never move throughout.

Between the two arms is a slender black upright stand, located behind the center of the frame and extending past the top edge; its lower end is a narrow black base strip extending in the front-back direction. Next to the stand hang thin cables and a short orange clip. Retain the relative positions of the stand, base strip, cables, and clip. It is not a third robotic arm and does not move with the garment.

### Dual Robotic Arms and Grippers

Each robotic arm is continuously connected from black cylindrical and disc-shaped joint housings, longer silver-gray auxiliary-color links, and a black wrist, retaining the segmented construction of the specific hardware. The long link is wider at the end near the shoulder and gradually narrows toward the subsequent joints; retain the dark-gray side planes, the lighter outer edges, and the housing boundaries, using matte zoning to read the shape clearly, without environment reflections or metallic highlights.

The shoulder, elbow, and wrist can all bend. At the black joints, retain the round end caps, housing seams, and the few small hole dots already described, without piling on extra fasteners. External black cables run along the arm body, forming slack loops near the elbow and wrist, slightly changing their curvature with joint motion, and are not made into rigid rods floating in the air. Part of the left arm's silver-gray link is wrapped with a band of irregular light-brown tape; retain its identifying role with thin-layer geometry conforming to the link and an auxiliary color, without a tape texture.

Both arms' wrists terminate in a black cylindrical segment, and near the gripper each has a thin, narrow yellow label band. Retain the band-shaped carrier, without tiny dark marks or characters. Below the wrist is a horizontal black gripper crossbeam, with a small patch of white sticker or tape on part of its top surface; retain the thin-sheet silhouette with an occasional end curling up, and do not add text.

Each gripper has only one pair of slender orange fingers. Each finger is thicker at the root and tapers toward the tip, with the finger body dominated by straight edges and small angled bends. When the two fingertips close toward each other, they clamp the cloth; when open, there is a clear gap between them. The black gripper mechanism and the orange long fingers are modeled separately, and are not made into a human hand, a multi-fingered hand, or a tool block. In most grasping phases the fingertips point downward; when tidying the garment surface, the wrist can tilt the whole pair of open fingers to near horizontal.

All extending, raising, converging, and retracting are accomplished by coordinated shoulder, elbow, and wrist motion; translating the entire device cannot substitute for joint motion. Grasping should clearly show the two fingers opening, approaching the cloth edge, closing to establish the grasp, pulling along with the grasp point, and opening again to release the grasp, with continuous contact maintained between the cloth and the fingers.

### The Single Gray Short-Sleeved Top

The only manipulated garment is a medium-gray auxiliary-color crew-neck short-sleeved top with no discernible print. Represent it with a simple matte opaque material, without fibers, weave, or surface micro-detail. Its soft, thin character is conveyed through silhouette, bending, draping, cloth-edge thickness, and stress-induced deformation.

The body is fairly loose; when spread out, a straight hem, two fairly wide short sleeves, and a round curved neckline can be discerned. The crew neck has a slightly thicker narrow binding, retaining the inner and outer curved lines, an actual opening, and nearby small wrinkles. Cuffs, hem, and some connecting seams are represented with thin edges, narrow double edges, or simple hem-stitch geometry, without dense stitch textures. The garment must not become a rectangular cloth without a neckline and sleeves.

When spread out, the hem is on the left side of the frame and the neckline on the right, with the body spanning the lower middle of the tabletop; the sleeve closer to the viewer may extend beyond the bottom edge of the frame, and the far sleeve protrudes toward the robotic arms. Sleeves that are occluded or folded in always belong to the same top and must not be deleted or replaced.

The cloth forms wrinkles radiating outward around the grasp points. Lifted edges may be approximately taut, while the portion between the two grasp points and unsupported portions sag naturally; after being lowered, ripples and bulges gradually diminish while existing creases remain. Use actual fold surfaces, gaps between stacked layers, and basic lighting to read the layering clearly, without pursuing photographic matching of cloth shading or shadows. The top must not be rotated as a rigid board as a whole, nor may folding be represented by switching planar textures.

The final garment is a fairly flat but still lightly wrinkled multi-layer rectangle, with the sleeves inside or on lower layers, the crew neck remaining at one end on the surface, and thin layering at the edges. Maintain the curved edges and thin layers of a soft cloth bundle; it must not become another garment or a square box.

### Rear Desk, Equipment, and Background

Directly behind the green tabletop is a light-yellow auxiliary-color office desk; retain the rectangular outline of its top, without wood grain or light/dark stripes along the long side. Under the desk, retain the thin black legs and visible cables.

On the left part of the rear desk lies a narrow, long black keyboard placed horizontally, retaining the geometric layering of dense small keycaps arranged in rows, without transcribing characters. On the right stands an upright, landscape-oriented dark-gray rectangular screen-like device, tilted slightly backward overall, with a thicker gray folding support shell at the bottom; the screen stays dark with no discernible display content. In front of it is a low, slender, rounded dark-red auxiliary-color small box-like object. Farther back on the rear desk, only a few edges of small dark-green, black, and light-colored objects are exposed; retain them according to their visible edges, without inferring their complete category, internal structure, or quantity, and without adding display interfaces or decorations.

At the left rear of the frame is a bulging black backpack, retaining the soft bag's undulations, pocket layering, and strap edges, with light-brown cardboard boxes stacked below and beside it. A little light-wood-colored crossbar is also exposed at the left of the desk. The number of cardboard boxes is not separately determined; maintain the stacking relationship and visible outlines as described.

At the far left of the frame is the large upright side face and light-colored top surface of a white tall cabinet or counter, whose category is not further determined. Above it stands a slender black pole, with a dark-gray flat base below the pole, part of the structure being outside the frame, and a black wire hanging down near it. Under the desk at the rear center, a black disc-shaped support piece is visible; retain its curved-surface outline and the thin rod connecting upward, without curved-surface reflections.

On the right, light gray-white floor tiles are exposed; retain the grout-line layout, without scattered stains. At the back of the floor is a flat black rectangular shallow tray, next to which are an open small brown cardboard box and another obliquely placed piece of cardboard. The box retains a light-colored label carrier, without small text. At the right edge there are also hanging light-colored wires and black cables scattered in coils. The back wall or partition consists of light-colored surfaces and black horizontal and vertical frame bars; retain the frame-bar divisions and occlusion relationships, without determining whether it is a wall or a partition.

Background objects never participate in the operation throughout, and their positions and identities remain unchanged. Retain the specific outlines, layering, and relative scale of the visible parts, without fabricating off-frame interiors or back sides.

## Camera, Basic Lighting, and Motion Representation

The entire film has only one fixed camera and one continuous shot. The camera is positioned above and in front of the workbench, looking toward the far end of the tabletop from a fixed downward oblique angle, with the line of sight slightly biased toward the far end, maintaining noticeable but not overly exaggerated perspective. The two mounting plates and the rear office desk always provide stable references. Do not dolly in or out, pan, follow the grippers, or cut to close-ups, and do not simulate camera moves by moving or scaling the scene.

When the robotic arms rise substantially, their upper parts and grippers may extend beyond the top edge of the frame; when the garment comes close to the viewer, part of it may be cropped by the bottom edge. These crops are formed by the objects' actual motion and must not be achieved by changing the camera or deleting objects. Foreground and background remain discernible; do not use shallow depth of field or focus pulls.

Use stable basic lighting to clearly read the link side faces, black joint structures, orange gripper fingers, cloth fold surfaces, and background layering. Basic shadows may be used to help judge the cloth's height off the table and contact gaps, but do not match real-footage highlights, soft-shadow shapes, or exposure color, and realistic metal reflection, refraction, volumetrics, glow, depth of field, or motion blur are not required. The auxiliary colors of the tabletop and equipment remain stable, without extra color changes caused by motion.

Fast swinging in, lifting, and wrist swinging are expressed through continuous position, rotation, and deformation, without relying on motion blur to mask actions. After fast motion, the garment retains slight lagging sway, slackening, and settling of wrinkles, without exaggerated elastic bouncing. The fixed equipment, background, and camera always remain stable.

## Single Continuous Action Timeline

### [00:00.000–00:00.600] The top enters from the right and collapses onto the tabletop

At the start, the work area of the green tabletop is empty; both arms are tucked above and in front of their respective bases, with the orange gripper fingers pointing down and slightly open. Immediately after the start, a gray top in a bunched mass flies in from the right side of the frame, first showing a fabric corner, then tumbling as a whole leftward and down into the tabletop area. No person or hand is visible; do not add a thrower, and do not infer an off-screen source of force.

At about 0.1–0.2 seconds, the top has entered the right half of the tabletop. After hitting the tabletop, the bunched fabric collapses and slides slightly, coming to rest as an irregular crumpled mass right of center; preserve the shape of the cuffs and hem flaps overlapping one another. By 0.6 seconds the garment has essentially settled, and both arms begin to unfold through their joints, preparing to approach the garment.

### [00:00.600–00:02.400] The two grippers grasp the bunched fabric one after the other and begin pulling it apart

The right arm extends forward and downward first; its open gripper approaches the right rear side of the bunched fabric, then the two fingers close to grasp a small pinch of fabric edge. The left arm reaches diagonally forward and to the right from the left rear; at about 1.3 seconds its open fingertips reach the left front edge of the bunched fabric, and at about 1.6 seconds it grasps that spot.

The two grasp points gradually move apart, and the top is drawn from a small bundle into a shape spread out horizontally but still heavily overlapping; portions are first lifted, then laid back onto the table. While the right side keeps its grip, the left side pulls out a larger piece of fabric toward the left; narrow pointed wrinkles form near the grasp points, while thick diagonal folds remain in the middle. By 2.4 seconds, the two grippers are at the left and right ends of the garment, and the focus of manipulation has shifted to the center of the tabletop, but the garment is not yet fully flattened.

### [00:02.400–00:05.800] Low regrasp and lifting the overlapping edge

Both arms adjust their grasp positions low above the tabletop. The right gripper approaches the right edge, presses down, closes, and holds a short section of fabric edge; the left gripper first stabilizes the left side, then opens to release its original grasp point, moves to the left folded edge closer to the viewer, and reaches down.

At about 4.3–4.6 seconds, the left gripper, squarely facing this thicker folded edge, regrasps it; at about 5.3 seconds, both grippers have grasped fabric points separated left and right. The two grippers then briefly lift this edge together, so that the horizontally overlapping fabric leaves the lower layer, forming a soft band of fabric sagging in the middle, and revealing more of the garment body and the structure near the curved neckline below.

The lower layer of the garment is still supported by the tabletop, its edges sliding along with the pulling. The lifted fabric band must remain continuously connected to both grasp points and to the garment body below; it must not instantly go flat or be replaced by a different sheet of fabric.

### [00:05.800–00:08.400] Large two-point lift, then spreading and laying onto the table

Continuing the regrasping and pulling, the two arms carry the two separate grasp points to higher, wider positions. At about 7.8 seconds the most pronounced lift of this segment occurs: a large piece of gray fabric hangs suspended, occupying the center of the frame; the orange gripper fingers are near the top of the frame, a wide arc-shaped drape forms between the two grasp points, the garment body and sleeve pieces below hang downward, and the fabric temporarily occludes most of the work area.

The two arms then swing down, delivering the spread garment back onto the table. At about 8.2 seconds, the top is largely laid out, with the round neckline facing right and the straight hem facing left, and the two short sleeves projecting toward the far side and the near side respectively. The grippers open and leave the fabric edges, and the ripples in the garment body continue to diminish. By 8.4 seconds, the top's overall outline is clear, and the near sleeve is partially cropped by the bottom edge of the frame; the sleeve portion outside the crop still belongs to this same continuous garment.

### [00:08.400–00:11.600] Adjusting the spread garment body and the far sleeve

The left arm comes near the far edge on the hem side, while the right arm searches for the next grasp point along the round neckline and the far shoulder-sleeve area. Both arms make brief reach-down, grasp, light-pull, and release motions; the main body of the garment stays laid on the tabletop, and only the relevant edges and wrinkles change position with the grasping.

At about 10.3–11.3 seconds, the right gripper mainly handles the sleeve projecting toward the back of the table and the adjacent garment edge, while the left side stays relatively stable, making the far area suitable for subsequent two-point pulling. At this point the spread top's body, neckline, and sleeves must still be preserved; it must not be prematurely replaced with an already-folded rectangular garment bundle.

### [00:11.600–00:13.800] Lifting the long edge and tucking in the far sleeve

The two grippers establish grips at the left hem side and the right neckline side respectively, near the same long edge. Initially, the far sleeve still projects toward the back.

At about 13.1–13.2 seconds, the two arms together raise the grasp points, pulling up an edge spanning the garment body; at about 13.4–13.5 seconds, this edge is pulled taut between the two grippers into a nearly horizontal long line, still sagging slightly in an arc in the middle, while the garment body hangs down toward the viewer. The far sleeve becomes occluded as it is flipped over, tucked at the back or in a lower layer; preserve its existence and fabric continuity. The specific internal folding of the occluded part is uncertain, and the sleeve must not be deleted either.

The grasp points then descend, and the fabric lies back down on the table. By 13.8 seconds, a fairly straight long edge has formed on the far side, and the sleeve that originally projected backward no longer sticks out; the round neckline on the right is still recognizable, and the near sleeve still extends toward the bottom of the frame. For the internal layers occluded by fabric, only maintain coherence; do not invent additional gripper operations.

### [00:13.800–00:15.600] The left gripper regrasps the middle of the far long edge

The right gripper stays on the fabric edge adjacent to the right neckline. The left gripper releases the hem end, opens its fingers, and moves right to the middle of the newly formed far straight edge. The left wrist is noticeably tilted, and as the shoulder, elbow, and wrist rotate, the sides of the light-brown tape and silver-gray linkages are revealed; convey this revealing through changes in geometric orientation, not by relying on surface reflections.

At about 15.3 seconds, the left gripper is aligned with the middle fabric point, then closes to grasp it and lifts it gently, and a cluster of gathered wrinkles appears around that point. Most of the hem side still lies flat on the tabletop, the right gripper continues to control the neckline side, and the near sleeve still projects outward.

### [00:15.600–00:17.400] The two grippers converge and gather up the garment body

The left gripper carries the middle fabric point toward the right grasp point, and the fabric originally spread out to the left gathers toward the upper right, forming a diagonal tent-shaped fold surface. At the same time the right wrist turns inward, and the two orange grippers nearly touch each other above the right half of the garment; the front ends of the two arms appear crossed and converging in the frame.

At about 16.3–16.6 seconds, the convergence is most pronounced. The hem and sleeve below still drag on the table, and wrinkles fanning out in different directions form below the grasp points. Approaching 17.3 seconds, the two wrists begin to separate again, preparing to lift the garment. The grip connections remain continuous throughout; the mechanical parts keep actual clearance and must not interpenetrate, nor may the whole top suddenly shrink.

### [00:17.400–00:18.800] Lifting the narrowed garment and forming layers

The two grippers lift the gathered top while separating. At about 17.6–17.8 seconds, the garment hangs as a fairly narrow vertical soft sheet of fabric, with the round neckline at the upper right, and the ungrasped sleeve and lower fabric corners hanging and swaying downward. The upper edge connecting the two grasp points is fairly straight, the lower end is irregular, and a longer piece of fabric hangs below.

The two arms then lower together. The lower loose portion first folds back toward the rear and contacts the table; at about 18.2 seconds, a shorter rectangular fabric surface still hanging in front can be seen, along with the layer behind and below it that has already contacted the table. At about 18.4–18.6 seconds, the two grippers still hold the upper edge, and the loose fabric corners at the back gradually fall; the upper edge continues to descend, laying the upper layer over the fabric layer already on the table.

By 18.8 seconds, the garment forms a compact horizontal rectangular bundle located in the middle of the tabletop, slightly right of center. The round neckline is still visible at the right end, the sleeves are tucked underneath, the surface retains shallow wrinkles, and the four edges have soft bends and thin-layer thickness, not rigid straight sharp corners.

### [00:18.800–00:23.600] Alternating regrasps and fine-tuning the bundle edges

The folded garment remains supported by the tabletop throughout. The two arms alternately regrasp, lightly lift, and make small pulls near the left and right ends and the front and back corners, improving the alignment of the layer edges, without again spreading out the whole garment extensively.

At about 20 seconds, the left gripper controls the left rear corner, and the right gripper comes to the right front corner near the neckline end; at about 21–22 seconds, the left gripper turns to the left front corner, the right gripper returns to the farther-back corner on the neckline side, and diagonal shallow wrinkles appear in the fabric between the two brief grasp points. At about 23 seconds, the right gripper touches the right front edge again, while the left gripper stabilizes the garment at the left rear.

Each regrasp clearly shows the relationship of fingers opening, approaching, closing, and releasing. The bundle undergoes only small movements and deformations; the round neckline always stays at the right end, the straighter left end and the near layer edge remain continuously recognizable, and the already-formed lower layer must not disappear.

### [00:23.600–00:25.000] The open gripper fingers tilt to smooth the garment surface

The right gripper first releases and rotates its wrist, so that its two open long orange fingers tilt and lie low above the bundle, making brief pressing-smoothing and sweeping motions along the upper surface. At about 23.8–24.2 seconds, this tilted posture is pronounced, and the position and contact relationship between the fingers and the garment surface must be discernible.

The right gripper then lifts away, and the left gripper next rotates its wrist; at about 24.4–24.8 seconds it too approaches the garment surface obliquely with its open gripper fingers, completing one brief tidying motion. After the motion ends, both grippers return to a more downward-facing posture and leave the garment surface.

The garment bundle remains slightly right of center; its surface is a little smoother, but it retains the round collar, shallow folds, and thin layered edges. The tidying is always done by the original open orange gripper fingers; no iron or other tool is added.

### [00:25.000–00:26.400] The right arm alone draws the garment to the front right

The right gripper reaches down and grips the end of the garment bundle near the collar; the left gripper stays open and moves out of the way. At about 25.2–25.6 seconds, the right arm lifts this end, pulling the entire garment bundle toward screen right while beginning to turn clockwise. The main fabric layers stay folded, with wrinkles gathering only near the grip point; the underside may slide along the tabletop and be partially lifted off it.

At about 25.8 seconds, the garment bundle has reached the front-right area of the workbench, and its long axis has changed from the original left-right horizontal placement to a diagonal running from back left to front right, with the round collar, following the gripped end, now at the end closer to the viewer. The right gripper continues lowering, the garment bundle settles back onto the tabletop and moves further into position toward the front right, close to the lower-right boundary of the frame, with part of its front end cropped by the bottom edge of the frame.

By 26.4 seconds, the right gripper has released, and the top remains at the front right, does not return to the center, and undergoes no additional large fold. Keep the continuous process of drawing, turning, setting down on the table, and releasing the grip; do not replace the transfer with the garment teleporting.

### [00:26.400–00:27.000] Both arms retract and the front-right final state is held

The right gripper opens and lifts off the garment, and both arms retract through coordinated joint motion toward above their respective rear bases. After about 26.6 seconds, they gradually return to a tucked posture with the front ends facing down, near the back edge of the tabletop.

The center of the workbench is clear again, and the folded gray top rests at the front right, keeping its diagonal multilayer rectangular shape; the round collar is near the lower-right end of the frame, with part of the lower end out of frame, and the final small wrinkles in the fabric settle and become stable. The camera and background remain still; the final state is reached at frame 648 and continues until the end at 27.0 seconds, with no fade-out, cut, people, or subsequent actions added.
