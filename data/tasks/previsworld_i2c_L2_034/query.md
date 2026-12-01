CASE_ID: youtube_SYWhvvh6KrU_i2v
Target level: L2

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model video** of an indoor workshop woodturning lathe demonstration, completing an editable three-dimensional scene, partial arm animation, wood blank rotation and cutting-state changes, camera, basic matte materials, and lighting, and actually render the complete final video. This render is the official final video, with no subsequent video processing stage.

Use boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations of these for the scene. Preserve the subject count, rough proportions, spatial layout, occlusion, support, grip, cutting contact, and action timing, without reproducing the specific instance's colors, textures, realistic materials, or detailed contours. Do not restore skin details, complete fingers, clothing folds, fibers, wood grain, finely curled shavings, tool engravings, or decorative structures for close-ups, visual appeal, or to make objects "look more real."

Only one hand and part of one forearm belonging to a single operator appear in the frame; do not add a complete person. The hand first displays a turning tool with a transverse blade, then leaves and returns, reestablishes a firm grip on the tool while it is supported by the tool rest, and cuts near the central boss of the rotating wood blank. Coarse geometric debris gradually accumulates on the tool head and tool rest. The tool is then lifted to display the debris-covered head, some debris falls off, and the tool is lowered back to continue cutting. The entire video is one continuous shot, slowly approaching the workpiece in the later portion and finally holding a tighter cutting close-up.

The official production environment is **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the clay model video**. All three-dimensional scenes in the final video and the delivered project must use Cycles.

Output at 1280x720, 100% output scale, constant 30 fps, 13 seconds, totaling 390 frames, with the project range set to frames 1 through 390. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The final frame starts at 12.967 seconds, and the last required state must be reached at frame 390. Schedule actions according to the seconds specified in the body text, without overall speed changes, stretching, or changing the rhythm by relabeling the encoded frame rate.

Remove ordinary text, trademarks, tool engravings, and decorative patterns. Ignore unrelated overlays such as watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not replace them with blank strips or color blocks used as masks. Ignore sound and do not infer additional visual facts from the audio track; the final video has no audio track.

## 2. Reference roles

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets. Do not request to view, retain, or compare against those materials, and do not seek other cases, design observation records, or supplementary visual references.

The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and opening composition at 0 seconds; subsequent actions, cinematography, and timing are specified by this document. The representation granularity and appearance must follow this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting and shading, or detailed geometry removed at this level, including finger details, skin textures, clothing folds, fibers, fine wood shavings, and decoration.

**All output frames, including the first frame, must actually be rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.** Do not pass off image planes, partial image replacements, or two-dimensional image deformation as a three-dimensional scene. For backsides not shown in the image, provide only reasonable geometric continuations needed for support and motion; do not invent key hidden interfaces, rooms, or new subjects.

Use only procedural geometry and general-purpose tools. Do not obtain models, textures, HDRIs, videos, or supplementary references from external asset libraries, websites, screenshots, caches, third-party download services, or external generation services. Scripts, projects, and inspection records written during production of this case may be used; the actual working directory mapping is provided by the execution context.

If the execution environment provides Blender MCP (service name blender), get_scene_info may be used to query the scene, execute_blender_code to create or modify the scene, and get_viewport_screenshot to obtain supporting viewport screenshots. Full names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used, operating only on this case's scene.

Select inspection methods according to their purpose: numerical and animation evaluation checks for specifications, rotation axes, and contact states; viewport or Workbench checks for geometry, composition, occlusion, and motion; EEVEE checks for material coverage and basic lighting when necessary; and finally representative Cycles frames to confirm matte materials, auxiliary colors, basic shading, and form readability. Previews cannot replace the final video, and preview frames from other engines must not be mixed into the official video.

## 3. Must preserve

### Scene and initial layout

Reconstruct only the compact working area around the lathe needed to support the close-up; do not expand it into a complete room.

The wood blank occupies the main area in the upper center and toward the right of the frame, with its upper outer contour cropped by the frame. The headstock block is at the upper left, the curved guard is on the right, and the horizontal tool rest below occludes part of the wood blank's lower edge. The center support assembly extends from the lower-right foreground toward the center of the wood blank. The hand and partial forearm enter the lower half from the left, and the turning tool angles from below toward the upper right. Initially, the tool head is in front of the wood surface above the blank's center, with a gap between it and the wood surface.

The main mounting bodies of the headstock, guard, tool rest, bed, and center support assembly remain fixed; they must not move with the wood blank during cutting or camera movement. The wood blank rotates around its own central axis. Only the small part of the coaxial center that actually participates in rotation may move accordingly; the large foreground sleeve and main support body maintain their fixed mounting relationship.

### Wood blank proxy

There is only one large circular wood blank, represented by a combination of coarse solids of revolution with actual thickness, not a thin disc. Preserve the following coarse structures, all coaxial and belonging to the same wood blank:

- A broad, thick, slightly bulging outer circumferential volume.
- A smaller circular machined face toward the camera.
- Continuous annular steps around the machined face and coarse annular grooves with real depth.
- A small circular central boss and its contact position with the center.

The annular grooves preserve layering, occlusion, and the boundary of the machining area; do not create fine bevels, wood fibers, pits, tear-out details, or dense turning marks. Represent the central boss with a simple coarse solid, not a rough surface built from tiny geometry.

The wood blank must actually accelerate and continue rotating around a fixed axis, not be replaced by translation, wobbling, axis changes, texture swaps, or a static blurred image. The perimeter, steps, annular grooves, and boss remain coaxial throughout. Cutting only gradually reduces and smooths the periphery of the central boss; do not instantly replace it with a different finished object or scale the entire wood blank. A small circular central boss remains at the end.

### Hand and forearm proxy

Only one visible hand and part of one forearm appear, with no face, torso, full body, second hand, or other people.

Represent the hand as a coarse hand block and the forearm as a simple cylindrical or box-shaped body, with the necessary wrist coordination between them. Use only one coarse sleeve block to preserve the cuff's spatial presence and occlusion. Remove fingernails, joint creases, skin wrinkles, rings, fabric layers, fuzz, clothing folds, and powder textures. Express an ordinary grip through the contact position and pose of the hand block wrapping against the tool; do not create a complete hand model with separated fingers.

Release, return, firm gripping, pressing the tool down, lifting the tool, and lowering the tool must be expressed continuously through hand-block poses, establishment or release of contact, wrist rotation, and coordinated forearm movement. Do not merely translate the whole arm rigidly or instantly switch grip poses. The grip must not penetrate the tool; the hand must never touch the rotating wood surface.

Initially, the hand block is at the lower left, contacting the junction between the tool shaft and handle in a display grip. Follow the timeline for the exit direction, return direction, and subsequent working position. Retain only a few coarse blocks of debris on the hand and cuff that affect occlusion and accumulation state; do not create dense attached particles.

### Turning tool proxy

There is only one turning tool throughout, with a persistent identity. Construct it from a cylindrical handle, simple connecting block, long flat shaft, and transverse rectangular blade. Preserve the short "T"-shaped silhouette, with the blade clearly wider than the shaft, and real thickness.

Represent the two fastening points arranged side by side across the blade with two coarse cylindrical blocks, preserving the tool-head layout and their occlusion by accumulated debris and reappearance after debris falls off. Do not create threads, central recesses, fine fastening structures, or additional fasteners. Remove narrow bevels, scratches, engravings, and trademarks; polished reflections are not required.

Initially, the tool head is displayed above the wood blank's center; during cutting, it moves near the left side of the central boss. Maintain clearance between the tool head and the center rod extending from the lower right at all times; they must not intersect. The rear of the tool shaft may extend beyond the frame; do not add a second hand or extra tool for this reason.

### Tool rest, nameplate carrier, and bed proxies

Construct the tool rest from a thick horizontal support block, a narrower upper edge, and necessary lower supports. Preserve its extent from the left to below the workpiece center, its substantial volume, and its occlusion; do not simplify it to a thin line. In the working pose, the tool shaft is supported by the tool rest's upper edge, with its front end extending toward the wood blank.

Retain a fixed rectangular nameplate carrier in front of the tool rest, represented by a blank matte thin plate. Preserve its position, size, and occlusion by the hand, tool shaft, and falling debris; it is not a separate packaging box. Remove all text, logos, tool graphics, dirt, and scratches from the nameplate.

Retain a short cylindrical support beneath the nameplate. Represent the bed with a large horizontal block in a dark neutral auxiliary color and necessary coarse grooves, preserving support, collection of falling debris, and front-to-back layering. Represent the small amount of initial debris and the debris added during cutting with sparse coarse blocks.

### Center support assembly proxy

Represent the lower-right center support assembly with a fixed large cylindrical sleeve, a few cylindrical shoulders of different widths, necessary coarse annular grooves, and a thin rod or conical center extending toward the upper left. Preserve its axial direction, foreground scale, cropping by the frame, contact with the wood blank's center, and spatial constraint on the tool head.

Remove small holes, dense ring patterns, fine notches, and metallic reflection bands; do not add gears, screws, or hidden mechanical structures. The sleeve body remains fixed, and the center continuously presses against the central boss. Do not allow the entire assembly to rotate visibly with the wood blank.

### Headstock, guard, and background proxies

Merge the upper-left headstock into a substantial box or a few coarse sloped blocks. For larger controls visible in the input image, retain only coarse spatial placeholders and necessary occlusion. Do not restore label text, decorative colored rings, or control-panel details, and do not expand them into a complete console.

Use a thick curved plate or simple segmented plates for the right-side guard, preserving its height, arched top, orientation, cropping, and occlusion. Retain the large machine blocks visible along the upper edge as shown in the input image; do not treat the guard as a mere background color block.

The background consists only of the wall behind the machine, large equipment blocks, and necessary coarse pipe framing. Retain minimal coarse line-like geometry for cables and other thin structures only when they have a clear occlusion or compositional role. Do not add shelving, windows, other people, or extensive room furnishings.

### Debris proxy and cutting relationships

Represent debris using a small number of opaque matte chunks, short rods, or coarse curved strips. Preserve the process of generation at the contact point between the tool head and wood surface, outward scattering, falling, settling, and gradual accumulation. Do not create realistic wood dust, dense particles, or finely curled fibers.

Accumulated debris must cover the blade, the upper end of the tool shaft, and the tool rest's upper edge, with a small amount landing on the hand block, cuff, nameplate carrier, and bed. The accumulation must not bury the entire hand. The two coarse fastening points on the blade gradually become partially occluded and become more clearly visible again after the tool is lifted and debris falls off.

Stop generating new debris from the tool head immediately when cutting contact is broken, but allow existing debris to continue sliding, falling, or remaining on the tool. Resume a small amount of generation after contact is reestablished. Do not make all accumulated debris disappear simultaneously, and do not emit it uniformly from unrelated positions in the air.

### Camera and clay model presentation

The camera looks down from slightly above the central contact area, preserving perspective that shows the wood blank's thickness and the lower-right assembly extending into the scene. Follow the input image for the initial subject coverage, cropping, and occlusion.

Use one continuous shot throughout, with no cuts, no move to the back, and no obvious orbit. Keep the earlier portion stable, then smoothly approach with a slight lateral drift in the later portion according to the timeline. Changes in perspective, occlusion, and frame coverage caused by the camera must result from real camera movement; do not move or scale the subjects to imitate camera movement.

Use simple matte materials and stable neutral or auxiliary colors to distinguish the wood blank, arm, turning tool, supports, and main machine body. Auxiliary colors must not reproduce the original instance's color scheme. Colors must be written into the Base Color of the materials actually used for Cycles rendering, not only set as viewport display colors.

Basic lighting is intended to make forms, the contact area, and front-to-back layering readable. Realistic metal, skin, wood, complex reflection or refraction, textures, depth of field, motion blur, or atmospheric lighting are not required. The relationships between the tool head, wood blank center, hand block, tool rest, and center must be clear; do not use blur to conceal intersections or contact errors.

## 4. Allowed reconstruction

Necessary thickness, support, and simple connections may be added to occluded areas, and real clearance may be provided for tool movement. Keyframes, simple armatures, constraints, procedural mesh changes, and replayable coarse debris animation may be used to implement the actions.

Changes from machining the wood blank may use local mesh deformation or other reconstructible methods, but must affect only the designated machining area, maintaining continuity of the wood blank's identity, axis, overall thickness, and outer contour. Debris may use geometry instances or simplified simulation and must remain repeatably playable after reopening the project.

Do not change the entity count, initial layout, transverse tool-head structure, action order, hand entry and exit directions, support relationships, or final state. Do not add actions to replace removed appearance details, or introduce unsupported hand waving, jog movements, or extra displays.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete 390-frame video actually rendered through Cycles from the delivered three-dimensional project, with H.264 encoding, yuv420p pixel format, 1280x720, constant 30 fps, 13 seconds, and no audio track.
- `scene.blend`: The reopenable, editable final project, retaining the official camera, animation, matte materials, basic lighting, and necessary resources and caches. It must not depend on callbacks that exist only in the current process or temporary files that will disappear, and must not contain the input image.
- `generated.py`: Complete Blender Python source code that can be executed independently to reconstruct the delivered scene, including geometry, materials, animation, camera, and necessary resource generation.
- `scene_manifest.json`: Valid JSON containing only five top-level fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the actual proxy implementation; SHOT_PLAN records shot timing and camera; ENTITY_MANIFEST records the correspondence between coarse proxies, necessary components, and actual object names in the project; KEY_EVENTS records key event times and the establishment and release of grip, tool-rest support, center support, and cutting contact. The content must match the project and video. Removed appearance fields are not required; do not enter unverified conclusions that checks have "passed."

Store temporary frames, previews, inspection screenshots, and logs in `/workspace/work/`. Retain `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` according to the actual checks performed. For each inspection, record the purpose, times viewed, scene version, engine, resolution and quality settings, actual findings, and repairs; record purely numerical validation separately from visual inspection. There is no fixed number of inspection rounds. Do not repeat checks that add no new information, and do not compute or verify hashes.

First check the initial projection, hand-block grip, tool-rest support, center support, and animation evaluation, then check rotation startup, cutting changes, debris accumulation, tool lifting, and resumed cutting. Check contact continuity before and after each action transition; do not treat action segments as shot cuts. Required Cycles samples must cover the first frame, cutting with accumulated debris, the partially exposed tool face after lifting, and the tighter final state, confirming that the L2 clay model forms, auxiliary colors, and basic shading are readable.

Use quick previews according to the inspection purpose, consolidate repairs, and recheck the affected parts; it is not necessary to rerender the whole video after every adjustment. Use separate directories or restorable settings for previews from other engines; restore and verify Cycles and all official specifications before the official save and render.

Before completion, reopen the official project and check the camera, animation, resources, and final engine for all three-dimensional scenes in the final video. Verify the actual Blender version, dimensions, 100% output scale, frame rate, frame range, 390 frames, and 13-second duration. Fully decode `scene.mp4`, confirm H.264, yuv420p, constant frame rate, no audio track, and no unrelated overlays, and use actual render records to confirm that no preview frames from other engines were mixed in. Confirm that the source code can reconstruct the scene. Truthfully record device configuration, actual rendering and encoding methods, sources of self-created resources, the actual number of checks, and limitations. Do not guess unknown facts or mark unfinished work as complete. The input record must specify this query and the sole input image and state that no other source media were read.

## 5. Shot plan and sound requirements

The following segments all belong to the same continuous shot. They mark action transitions only, not cuts. The entire video is silent, with no music, dialogue, sound effects, or added subtitles.

### [00:00.000–00:00.650] Display the transverse tool head in front of the stationary wood blank

Begin with the three-dimensional proxy composition constrained by the input image. The wood blank is stationary, with clear geometric layering of the thick circumferential body, annular steps, coarse annular grooves, and central boss.

The hand block grips the tool connection at the lower left. The tool shaft angles from below toward the upper right, with the transverse blade above the wood blank's center and its two coarse cylindrical fastening points facing the camera.

The wrist rotates the tool slightly to display changes in the orientation of the transverse tool head and flat tool face, without adding other actions. Maintain a gap between the tool head and wood surface, with no cutting debris generated. The camera holds a stable close-up.

### [00:00.650–00:01.800] The hand exits toward the upper left and the tool head descends

The hand block releases its initial display grip, and the hand and cuff blocks move toward the upper left. The main part of the hand leaves the frame, revealing the previously occluded tool-rest arm, nameplate carrier, and lower support.

The turning tool remains in the frame, with its rear extending beyond the frame. The shaft remains diagonal as the tool head gradually moves downward along the front of the wood blank to the upper-left side of the central boss. Establish stable support between the tool shaft and the tool rest's upper edge; do not let the entire tool float unsupported, and do not add an off-screen second hand.

The wood blank remains stationary, and the camera is essentially still.

### [00:01.800–00:02.500] The wood blank starts rotating and the hand returns from the left

The wood blank begins accelerating around its fixed central axis. The mounting relationships of the annular grooves, overall outer contour, and central boss remain stable, without translation, wobbling, or a change of axis. There is no need to restore wood grain or use blurred textures to express rotation.

The hand block and cuff reenter the lower half from the left, approaching the junction between the tool shaft and handle from a not-yet-gripping pose. The small amount of coarse debris already on the cuff moves with the forearm.

The turning tool remains supported by the tool rest, and the tool head is now close to the central working area, without a large amount of flying debris yet. The lower-right center support assembly remains coaxially pressed against the center throughout.

### [00:02.500–00:03.600] Adjust the grip and tool-head position

The hand block gradually adjusts its position and orientation beneath and beside the tool, establishing a stable cutting grip. Express the adjustment through brief loosening and tightening, slight wrist rotation, and coordinated forearm movement. Do not create separated-finger details or instantly jump to the final pose.

The tool head changes its tilt slightly in front of the rotating wood surface and lowers to near the left side of the central boss. The rear of the shaft maintains its lower-left to upper-right direction and remains supported by the tool rest.

The wood blank continues rotating rapidly; the main center-support sleeve remains fixed. The camera maintains the existing close-up.

### [00:03.600–00:04.700] Establish cutting contact

The hand block presses the turning tool firmly in place, and one side of the transverse blade contacts the periphery of the central boss, beginning cutting contact. The tool rest's upper edge supports the shaft, and the tool head maintains clearance from the center rod.

Initially, only a small amount of coarse debris and short curved strips springs from the contact point, with a few pieces remaining on the blade and shaft. The edge of the central boss begins slowly shrinking and becoming smoother, preserving the coarse layering of the machined face and perimeter without creating dense turning marks.

The hand stays stable, making only slight feed and tilt corrections; the tool head does not sweep broadly across the entire circular face.

### [00:04.700–00:09.400] Continue cutting as debris gradually accumulates

The hand continues gripping the tool at the lower left, and the tool head makes slow, small feed movements around the working position on the left side of the central boss. Coarse chunks, short strips, and a few coarse curved strips intermittently fly out from the contact point. Some scatter outward or fall onto the bed, while others accumulate on the blade, upper end of the shaft, and tool rest's upper edge.

Debris on the tool face gradually changes from a sparse distribution into a small pile with volume, expressed through a small number of coarse blocks and short strips of different sizes. A few longer strips slide down along the shaft. Some debris lands on the hand block, cuff, and nameplate carrier, but does not bury the hand. The blade's two coarse fastening points gradually become partially occluded.

The wood blank maintains rapid, steady rotation, and the central boss gradually becomes smaller and more regular, without changing the scale or axis of the entire blank. The camera remains essentially stable, without tracking individual flying chips or adding focus jumps.

### [00:09.400–00:11.150] Slowly approach as central cutting becomes a tighter close-up

Cutting continues, with the tool head remaining in contact with the wood blank. Coarse debris above the tool head thickens further, with some sliding onto the tool rest and the upper edge of the nameplate carrier.

The camera approaches the workpiece very slowly with a slight lateral drift, continually aiming at the wood blank's center and the tool-head contact area. The wood blank occupies more of the frame, with more of its upper outer edge cropped. The visible areas of the left headstock and right guard decrease, while the hand, turning tool, and lower-right center support assembly naturally appear larger.

Changes in perspective and occlusion must result from real camera movement, not scaling the wood blank or moving the entire equipment assembly instead. The approach is smooth, with no sudden jump closer. Basic lighting remains stable.

### [00:11.150–00:11.750] Lift the tool toward the camera to display the debris-covered head

The wrist lifts and brings the turning tool toward the camera. The tool head leaves the rotating wood surface, breaking cutting contact. The head rises above the center, with the tool face turned more fully toward the camera and a clearly visible coarse debris clump still on the blade.

Some debris loosens due to lifting and tilting, sliding along the shaft or falling toward the tool rest; the rest remains in place and must not all disappear simultaneously. The hand block maintains its grip and coordinates continuously with the wrist and forearm as the tool tilts. Do not restore details such as rings or palm creases.

The separated tool head no longer generates new cutting debris. The wood blank continues rotating without stopping. The camera has approached the final tight composition and is becoming stable; it does not suddenly retreat with the tool lift.

### [00:11.750–00:12.300] Lower the tool back to the central working area

After briefly holding the display pose, the hand lowers the tool head back down. The tool again uses the tool rest's upper edge as a fulcrum, and the head returns to the central working area on the left side of the center rod.

The previous larger debris clump has partially fallen off. A few coarse pieces remain on the tool head and face, and the two coarse cylindrical fastening points are more clearly visible again.

The hand block, wrist, and forearm adjust continuously as the tool lowers. Tool-rest support becomes stable again, after which the tool head reestablishes cutting contact with the wood surface. The wood blank's rotation speed, mounting relationships, and local machined shape remain continuous, without a cut or reset to the first-frame state.

### [00:12.300–00:13.000] Continue cutting and end while holding the tight composition

The hand at the lower left continues gripping the tool and cutting near the central boss. A small amount of newly generated coarse debris again settles on the tool head and tool rest. The central boss retains a small circular outline, with the center pressing against its center, and the blade remains safely offset beside the center rod throughout.

The camera holds a tighter, slightly downward-looking close-up: the rotating wood blank occupies most of the central and upper frame, with its upper perimeter cropped out. Only partial edges of the left headstock and right guard remain, while the tool-gripping hand, tool-rest nameplate carrier, and lower-right sleeve remain visible below.

In the last valid output frame, the wood blank is still rotating, and the hand is still steadily gripping the tool and cutting. Do not stop the machine suddenly, fade out, or add another shot.

Output specification:
{"duration_seconds": 13.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 390}
