# CASE_ID: youtube_bvp2q6tJUEs_i2v

## 1. Target result

Independently produce a three-dimensional animation of a tractor continuously pulling a moldboard plow through a harvested field. Complete the **L2 basic geometric proxy clay model** scene, animation, camera, necessary checks and repairs, and complete final video, and deliver an editable, replayable Blender project.

Represent the tractor, plow, driver, and field using combinations of boxes, ellipsoids, cylinders, thin plates, and a small number of coarse curved surfaces. Preserve the subject counts, coarse proportions, relative positions, occlusion, towing connections, ground contact, soil penetration, soil-turning path, and camera timing, without reproducing the specific instance's colors, textures, materials, or detailed contours. Do not restore tire tread, wheel hub fasteners, mechanical details, labels, facial features, fingers, clothing folds, hair strands, or decoration because of close-ups, visual appeal, or making it "more like the real thing."

Only the same tractor, the same plow assembly, and the same driver are present throughout. The tractor moves away from the camera toward the upper right of the image. The plow retains both the raised plow surface at the upper left and the working plow surface penetrating the soil at the lower center. The working plow surface continuously lifts the soil layer, causing strips of soil to roll over toward the right of the image, split, and land, leaving a depressed furrow extending toward the foreground. The camera actually tracks forward and gradually approaches from a low medium shot behind the vehicle, slightly toward the right rear wheel side, then maintains a tight close-up of the working plow surface and small rod, with the large rear wheel still at the upper right. The entire video is a single continuous shot.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against these materials, and do not seek other cases or supplementary visual references. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, camerawork, and timing are specified by this document. Representation granularity and appearance must follow this document's L2 requirements. Do not use the input image to restore removed colors, textures, materials, lighting effects, or detailed geometry. Every output frame, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or pack it into the project.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional scenes for the final video and the delivered project must use Cycles. Materials must use only white and gray matte surfaces and necessary stable auxiliary colors to distinguish forms and persistent identities. Colors must be written into the Base Color of materials actually used for Cycles rendering, not merely set as viewport display colors. Use basic lighting to make silhouettes, depressed furrows, contact, and occlusion readable. Do not reproduce realistic metal, rubber, paint finishes, refraction, volumetric scattering, strong sunlight photography, depth of field, or motion blur.

The final output is 1280x720, at one hundred percent output scale, a constant 30 fps, and 14 seconds, totaling 420 frames. The project range is frame 1 through frame 420. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range. The start time of the last frame is approximately 13.967 seconds, with an exact value of 419/30 seconds. Do not meet the specification by relabeling the frame rate, duplicating frames, or changing the overall playback speed.

Remove ordinary text, trademarks, equipment labels, and decoration with no role in events. Ignore watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank bars or color blocks. Ignore sound and do not infer additional visual facts from an audio track. The final video has no audio track. The final video itself is the formal target of this task and must not rely on subsequent video processing to improve the result.

## 2. Reference roles

### Input and production boundaries

The input image determines only the starting entities, coarse volumes, spatial relationships, poses, and composition; this document determines the L2 representation, continuous working process, camera advance, and ending state. Unseen rear surfaces or occluded parts may only be continued with simple geometry needed to maintain support, connections, and occlusion. Do not invent key hidden mechanisms, new subjects, a cab interior, or off-screen surroundings.

Use only procedural geometry and general-purpose tools. Scripts, projects, and check records created during production of this case may be used. Do not search externally, download, or obtain models, textures, images, videos, HDRIs, environment maps, material packs, or supplementary references through generation services. Do not bypass these restrictions using webpage screenshots, caches, or third-party downloading. No surface textures need to be made. Self-created animation and necessary caches must be reliably saved with the project, with their sources truthfully recorded.

### Tools and checks

If the execution environment provides Blender MCP, the service name is blender. You may use get_scene_info to query the scene, execute_blender_code to edit the scene and animation, and get_viewport_screenshot to assist inspection; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only within this case's workspace and scene, and do not assume unverified tool states or hardware configurations.

Choose an effective method according to the purpose of the check:

- Use numerical checks and animation evaluation to verify specifications, tire rotation, vehicle displacement, towing connections, driver support, soil penetration depth, and the world positions of objects after landing.
- Use the viewport, Workbench, EEVEE, or other fast previews to inspect coarse silhouettes, composition, occlusion, furrow and ridge heights, camera paths, soil-layer overturning, and straw landing positions.
- Use necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic lighting, and L2 form readability, covering the starting composition, local structures after the advance, the peak of soil turning, straw falling, and the final state. Consolidate repairs before the final render.

Not all previews are required to use Cycles. Do not re-render the entire video after every adjustment. The viewport cannot replace the final video. Save previews separately from final frames; preview frames must not be mixed into the final video. For every check, truthfully record its purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs; record numerical and visual checks separately. There is no fixed number of check rounds. Do not repeat checks that provide no new information, and do not compute or verify hashes. Restore Cycles and the final specifications before final saving and rendering.

### Deliverables and records

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete animation actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: A reopenable project retaining the final proxy geometry, animation, camera, matte materials, basic lighting, and necessary resources and caches. Resources must use reliable relative paths or packing, must not depend on volatile temporary files, and must not include the input image.
- `scene_manifest.json`: Contains five main fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the actual proxy implementation; SHOT_PLAN records shot time intervals and the camera; ENTITY_MANIFEST records the mapping between persistent entities, coarse proxies and necessary parts, and actual object names in the project; KEY_EVENTS records key event times and contact, support, towing, and occlusion relationships. Do not require or fill in removed appearance fields, and do not write unverified conclusions that checks have passed.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, including animation and necessary resource generation processes, without depending on temporary callbacks that exist only in the current process.

Place temporary frames, previews, logs, and check records in `/workspace/work/`, and save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Truthfully record software versions, actual devices, execution, rendering and encoding commands, directory mappings, actual random seeds, sources of self-created resources, check counts, and limitations. Do not infer from the settings interface that a particular GPU actually participated in rendering, and do not guess unknown hardware information.

Before completion, reopen the final project and verify the version, Cycles, dimensions, output scale, frame rate, camera, and animation evaluation. Fully decode the video and verify H.264, yuv420p, no audio track, 420 frames, constant frame rate, timestamps, and a 14-second duration, and use actual render records to confirm that no preview frames from other engines were mixed in. Verify that the source code is executable, resources are available, and the manifest matches the implementation. Truthfully record unconfirmed items and failures; do not mark incomplete work as complete.

## 3. Must preserve

### Field, furrows, ridges, and background proxies

The site is an open harvested field. Represent its space with coarse ground with height variations, strip-shaped ridge blocks, depressed channels, and a small number of soil clods of varying sizes. Do not substitute a single plane with scattered points.

- The left side and distance are unturned field surfaces, retaining strips and the rhythm of rows extending into the distance. Represent short stubble and broken straw with sparse short rods and a small number of rod bundles; do not reconstruct dense fine stems, fibers, or broken ends individually.
- The right side and foreground contain existing turned-soil ridges, extending toward the upper right along the tractor's direction of travel. Represent them with undulating strip-shaped blocks and coarse polyhedra of unequal sizes, preserving ridge height, occupied space, and occlusion. Do not create cracks, surface grains, or detailed cross sections.
- The central working area continuously forms newly lifted strips of soil, with a distinctly depressed furrow on their left. The furrow bottom is below the ground surfaces on both sides, and the furrow wall and bottom extend toward the lower image edge. Genuinely preserve the heights and boundaries between the new furrow, unplowed ground, and soil ridges.
- The distant view along the upper edge consists of simplified field geometry and a few plant canopy blocks; the sky does not enter the image. Retain the small silhouette at the extreme distance in the upper right at the start only as a tiny background block in its original occupied position, without defining it as a new vehicle or independent event.
- The field, existing soil ridges, and landed soil and straw remain fixed in the world. Tracking causes them to recede toward the bottom of the image; they must not move with the vehicle.

### Tractor proxy

Build the tractor from body blocks, rear housing blocks, a seat block, coarse fenders, and wheel cylinders. At the start, the rear of the vehicle is near the upper center, slightly to the right, and the front of the body extends toward the upper right. The upper portion is already cropped; do not pull the camera back to show the whole vehicle.

Retain both large rear wheels: the projected size of the right rear wheel nearest the camera is visibly larger than that of the far-side left rear wheel. A smaller narrow wheel is also partially visible farther forward on the right. Represent tires as thick cylinders or simple tori, preserving diameter, thickness, rolling axis orientation, ground contact, and occlusion; represent wheel rims only as coarse inner discs or central blocks. Remove chevron tread, tread grooves, shoulder details, wheel hub fasteners, and dust or dirt. The far-side tire remains the same corresponding component; do not duplicate extra wheel sets.

Represent fenders as broad thin plates with thickness or simple folded plates, maintaining their volume and occlusion above the tires. For the upper body, seat, and necessary rails and vertical rods, retain only simple blocks and rods contributing to coarse silhouettes or occlusion. Do not restore lamp interiors, reflectors, decorative parts, a cab, or a canopy.

Retain the towing connection between the center rear of the vehicle and the plow frame, composed of several coarse linkage rods and diagonal braces. Maintain each connection endpoint, necessary gaps, and the spatial distribution connecting the vehicle rear to the plow frame; do not replace all connections with a single straight rod. Merge visible bundled hoses or chain-like silhouettes into a small number of coarse bent rods; do not build chains link by link or create hose textures, pin clasps, or precision end fittings. The connections vibrate slightly with the undulations but remain closed at all times, without passing through tires or disconnecting.

### Plow proxy

There is only one plow assembly. The raised plow surface at the upper left and the working plow surface penetrating the soil at the lower center must belong to this same implement. Do not remove the raised part or separate it into a second independent plow assembly. "Steel surface" in this document refers only to the functional identity of the original part; its actual representation is a matte coarse curved plate, with no metal material required.

Build the plow frame from coarse square-section beams, coarse cylindrical transition sections, upright supports, and diagonal braces. The crossbeam extends from the left of the image toward the center rear of the vehicle, preserving its thickness, connection relationships, and frame gaps. The outer support plate beside the working plow surface may be represented as a coarse plate that is wider at the top and narrower at the bottom, connected below to a coarse bent upright. Necessary transition shafts retain only coarse shaft bodies. Do not create notches, lug plate details, fasteners, pin heads, emblems, labels, scratches, or stains; do not fill the frame openings with a single solid box.

Represent the raised plow surface at the upper left as a long coarse curved plate, preserving its coarse length-to-width ratio as it extends diagonally upward and its tapered end. Connect its underside to the left-extending frame with a support rod, preserving the open triangular relationship. It remains raised throughout and does not participate in overturning; later it only moves partially out of frame as the camera approaches.

Represent the central working plow surface as a thick coarse curved plate with curvature that supports soil and guides it sideways, wider at the top and penetrating the soil layer below. Do not replace it with a flat rectangular plate incapable of supporting the turning soil. Preserve its connections to the upright and frame, as well as the small rod extending diagonally toward the lower left of the image from the lower connection. The small rod must have readable coarse thickness, vibrating with the plow without disconnecting or floating; soil and straw may temporarily obscure it. Remove plate-surface fastening points, polished edges, and detailed connecting strips. The same working plate should still be revealed after the soil falls.

### Driver proxy

There is only one driver, seated on the seat with their back to the camera. Represent the driver with a head form without facial features, a torso block, a pelvis block, segmented limbs, and hand and foot blocks. At the start, only part of the upper body is at the top center; the head and most limbs are not discernible. Do not extend originally occluded arms or legs into the image to demonstrate human anatomy.

The driver bounces slightly in a seated pose with the vehicle, retaining necessary linked motion of the pelvis, torso, and joints, always supported by the seat rather than undergoing rigid whole-body translation. After the camera approaches, the driver leaves the view because of cropping at the upper edge, not by leaving the seat. There are no handheld objects. Do not add looking back, waving, or other performances. Remove facial features, fingers, hair strands, clothing layers, folds, printed text, and clothing materials.

### Continuous operation and contact

The tractor continuously moves forward, with tire rotation consistent with travel, maintaining ground contact with slight undulation, without sliding or floating. The plow is driven by the towing connection and maintains its soil penetration depth and continuous soil cutting.

The soil layer first rises and bends in the contact area of the working plate, then rolls over toward the right of the image, splits into coarse blocks of unequal sizes, lands on the new soil ridge, and stabilizes. Larger blocks retain rolling motion, and a small amount of coarse fragments falls from between blocks and from the furrow wall. Continuous soil strips may be represented with segmented thick bands or bendable coarse blocks. They must not become particle jets unrelated to the soil layer, cause the entire ground surface to undulate at once, or pass through the working plate.

Represent straw with coarse rods, a small number of segmented bent rods, and loose rod bundles. They rise, bend, and tip with the soil layer containing roots; some temporarily rest on the working plate or soil blocks, then slide off, spread out, or are pressed into the furrow edge. Preserve phases with locally denser rod bundles, long stems briefly standing upright, and then falling; do not restore fiber detail. Soil turns mainly toward the right, while also falling onto the furrow and ridge surfaces nearer the camera; after landing, it remains fixed in the world.

Represent low-lying dust with a small number of sparse matte coarse clumps or particles that intermittently appear, spread, and dissipate near the working plate and the right rear wheel's ground contact point. Retain only their local extent, rhythm, and light occlusion. Do not create transparent smoke, volumetric materials, or dense fine particles, do not use thick clumps to hide the plow, and do not add exhaust smoke.

## 4. Allowed reconstruction

Procedural modeling, simple rigs, constraints, instancing, geometry nodes, deterministic local deformation, keyframes, or coarse rigid-body animation may be used to implement proxy motion. Choose methods that can stably reconstruct contact and timing, without using complex simulations or large amounts of tiny geometry to rebuild detailed appearance. Animation and necessary caches must be baked or explicitly rebuildable from the delivered source code.

Occluded vehicle body, connection parts, and soil-penetrating portions may be continued with coarse geometry needed to maintain support and movement. Do not add unsupported interfaces, decoration, text, people, implements, or houses. All additional openings, rods, and moving parts should have an existing reason related to passage, connection, support, occlusion, or motion.

Soil blocks and rod bundles may use combinations of simple shapes in different sizes, avoiding orderly arrays of identical sizes. Continuous soil turning may use segmented generation and local deformation, but it must show the causal process of the soil layer being lifted in place, guided, rolled sideways, split, landed, and leaving a furrow. Moving soil must not appear or disappear without cause. Furrow walls, furrow bottoms, and turned-soil ridges must connect with the corresponding process; do not fake height with textures.

The camera may use an editable path and small perturbations for tracking. It must actually move forward and reduce its distance to the plow, rather than substituting subject scaling, background scaling, or focal-length changes alone. Always maintain a low viewpoint behind the vehicle, slightly toward the right rear wheel side. Do not orbit to the vehicle front, cut shots, or pass into entities. Retain slight vertical and lateral shake without hindering readability of the main structures and contact. After completing the main approach, maintain close-range tracking in the same direction. Do not add viewpoints, exaggerated depth of field, focus changes, lens flares, or transitions.

## 5. Shot plan and sound requirements

### [00:00.000–00:02.500] Starting rear medium shot, continuous towing and soil turning

Establish the first frame's L2 composition from the entities, proportions, positions, poses, and cropping in the sole input image. The tractor's coarse body is near the upper center, slightly to the right, with the driver cropped at the top. The right rear wheel and coarse wheel rim are clear, and the left rear wheel is partially visible. The plow frame spans the center-left, the raised long curved plate extends toward the upper left, and the lower part of the working plate is obscured by soil strips being lifted. The lower half contains soil ridges and a furrow with height differences; the left is unplowed field surface with straw rods, and the right contains existing soil ridges. Do not restore the input image's original colors, textures, or detailed parts.

The tractor continuously moves away from the camera with continuously rotating tires, without a pause before starting or sudden acceleration. The working plate lifts the soil layer containing straw rods in segments, coarse soil blocks roll and fall to the right, and the left furrow wall and bottom continuously form. The camera tracks from a low position and slowly approaches with small vertical and lateral shake. Part of the driver remains near the top, while the upper vehicle body is increasingly cropped.

### [00:02.500–00:04.500] Approach the hitch and plow frame, with the working steel surface gradually revealed

The camera continues to actually advance, shifting emphasis from the entire vehicle rear to the coarse towing connection, plow frame, and soil-penetrating parts. The driver, upper rails, and most of the upper body leave the upper edge, while the fenders and both rear wheels remain partially present. The plow frame, coarse bent tubes, and diagonal linkage rods grow larger in the image; do not add pin details, support plate notches, labels, or fasteners because of the approach.

Soil strips arch up at the center, split, and fall sideways, carrying short rods and longer straw rods. After some soil layers fall, the working plate's upper edge is intermittently revealed, and the lower small rod remains connected throughout. Sparse dust clumps near the right rear wheel's ground contact point intermittently spread and dissipate with the operation. The camera does not cut, and the ground and landed soil blocks fixed in the world recede toward the bottom of the image.

### [00:04.500–00:05.500] Advance to a close shot of the working plow

The camera's approach becomes more pronounced. The coarse support plate, downward-extending upright, and curved working plate occupy the center-left, while the right rear wheel enlarges and approaches the upper-right boundary. The upper vehicle body and background are greatly reduced, and part of the raised plow surface's silhouette is cropped at the upper left.

The back of the working plate, coarse connection relationships, and diagonal small rod are clearly visible, then partially obscured again by newly lifted soil. Soil blocks roll to the right along the plate's curved surface, a small amount of coarse fragments falls into the furrow, and straw rods are lifted from the soil layer and dragged along. Dust clumps below the right rear wheel briefly intensify, but must not obscure the entire working area. The close shot does not restore fastening points on the plate or material scuff marks.

### [00:05.500–00:07.500] Tight close-up tracking, continuous soil strips rolling over

The camera completes its main approach and switches to close-range tracking in the same direction. The curved working plate is slightly left of center, the frame crossbeam and support plate occupy the upper left, and the right rear wheel's coarse tire body and part of its rim remain at the upper right. The driver remains off-screen, and only cropped visible fragments of the raised left-side parts remain. Do not add other viewpoints or tire tread.

Newly cut soil forms thick curled strips on the right side of the working plate. Coarse blocks continuously rise and fall, overturn, and split, repeatedly obscuring and revealing the working plate and small rod. The deeper furrow wall on the left is distinct, with a small amount of loose soil falling along it. Straw rods rise with the soil layer; some long rods briefly stand upright, then bend in segments and fall to the right. Slight implement vibration, tire rolling, and small camera shake continue.

### [00:07.500–00:08.500] Denser straw covers a soil strip and rolls sideways with the soil

A section of soil carrying more straw rods is lifted, forming a loose covering of rod bundles in the upper center, and rolls to the right with the thick soil strip. Some rods sweep over the working plate's upper edge, then separate and scatter. The working plate is first hidden by larger soil blocks, then gradually revealed.

The camera maintains a tight close-up with only slight compositional sway and no further major approach. The right rear wheel continues rolling, with intermittent low dust clumps at its ground contact point. The highest part of the soil strip is formed by new soil continuously passing over the working plate, not a fixed soil pile.

### [00:08.500–00:10.000] Straw clumps fall to the right and nearer the camera

Denser rod bundles fall with the sideways-turning soil layer, forming loose straw clumps toward the lower right of the image, while a small number of short rods continue to be carried out and thrown down around them. The rod bundles lose support from the moving soil layer, contact the furrow edge and ridge surface, and some long rods spread out, without floating or sliding with the camera.

The working plate and small rod continue to be repeatedly revealed, with new soil rolling down from their right side. The upright remains beside the plate, with unchanged connection positions. Intermittent dust clumps remain at the right rear wheel's ground contact point and nearby ground surface. The camera continues tracking forward, causing landed straw and soil blocks to gradually recede toward the bottom of the image.

### [00:10.000–00:12.000] Continued close shot, foreground straw clumps gradually move downward

Cultivation continues without pausing or changing direction. The curved working plate, upright, and diagonal small rod slightly left of center are the main subjects, with the large rear wheel retained at the upper right. New soil layers curl up from the working area and fall to the right, and a small amount of loose soil falls along the left furrow wall; do not restore fasteners or other detailed mechanical structures.

Previously fallen straw rod bundles enter the lower foreground and move toward the lower edge because the camera and tractor advance. Some are covered by subsequently falling soil, while their loose, crossing coarse-rod relationships remain. New soil blocks sometimes obscure the middle and lower portions of the working plate, then roll down; do not allow the working plate to remain permanently buried. Near-ground dust clumps briefly cause local occlusion without changing the video's basic lighting.

### [00:12.000–00:14.000] Maintain the tight close-up and end during continuous operation

The camera maintains its tracking distance and low angle. The frame occupies the upper left, the curved working plate and small rod sit slightly left of center, and part of the right rear wheel remains at the upper right throughout. Foreground straw clumps move closer to the lower edge and partially leave the image. New soil blocks continue rolling out from the side of the working plate and landing on the new ridge to the right; loose soil and short straw rods continue falling into the furrow on the left.

The final segment maintains the same soil-turning intensity, tire rotation, implement vibration, and slight camera shake. Do not stop the vehicle, raise the plow, fade out, or switch views. Frame 420 still shows a final state of continuous operation, and the video ends naturally while motion is ongoing.

The entire video is silent, with no dialogue, music, sound effects, subtitles, or other added text.

Output specification:
{"duration_seconds": 14.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 420}
