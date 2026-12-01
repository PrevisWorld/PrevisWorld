# CASE_ID: youtube_bvp2q6tJUEs_i2v

## 1. Target result

Independently produce a 3D animation of a tractor pulling a plow through an open field, completing modeling, animation, cameras, necessary checks and repairs, and the final video, and deliver an editable, replayable Blender project. The target is **L3 detailed geometry clay model**: preserve the tractor's specific proportions, chevron tire lugs, fender folded edges, hitch connections, plow frame components, curved moldboards, soil cross-sections, solid straw, and continuous soil-turning contact. Use simple matte materials, stable auxiliary colors, and basic lighting, without reproducing the original colors, textures, paint gloss, rubber dust and dirt, steel wear marks, or live-action imaging effects, and without reducing the scene to a small number of basic geometric proxies.

In the image, the same tractor continuously travels away from the camera, with the same plow attached behind it. There is only one driver, seated on the vehicle facing away from the camera, initially only partially visible at the top. The plow continuously cuts into ground covered with dry straw, turning the soil layer and straw toward the right side of the image and leaving a furrow extending toward the foreground. The camera physically tracks forward from a low rear medium shot, gradually moving closer, and finally maintains a tight close-up of the working moldboard and small rod, with the large rear wheel still at the upper right. The entire video is a single continuous shot.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, photography, and timing are specified in this document. Representation granularity and appearance must follow the L3 requirements in this document; do not restore colors, textures, materials, or lighting and shading removed at this level based on the input image. **All output frames, including the first frame, must be actually rendered from the 3D scene; the input image must not be used as a texture, background, projection, or compositing input, and must not be packed into the project.**

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**, and all 3D scenes in the final video and the delivered project must use Cycles. Output is 1280x720, at one hundred percent output scale, constant 30 fps, 14 seconds, totaling 420 frames, with the project range set to frames 1 through 420. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range. The last frame starts at approximately 13.967 seconds, with an exact value of 419/30 seconds. Create the animation and encode according to this relationship; do not meet the specifications by relabeling the frame rate, repeating frames, or changing the overall speed.

Do not reproduce brands, trademarks, ordinary equipment text, or decorative patterns. Preserve the actual label substrates, light subdivisions, and mechanical component boundaries required by this document; do not invent characters or add blank covering strips. Ignore watermarks, account names, added subtitles, scrolling comments, and stickers: do not model, texture, or composite them, or replace them with occluders. Ignore sound and do not supplement visual facts based on an audio track; `scene.mp4` must have no audio track. The formal target is this rendered final video itself, without relying on subsequent video processing to improve its appearance.

## 2. Reference roles

### Input and production boundaries

The sole input image determines the starting entities and composition; this document determines the L3 geometric representation, persistent relationships, working process, camera approach, and ending state. Invisible backsides and occluded portions should receive only the geometric continuation needed to maintain known structures; do not invent key hidden mechanisms, new subjects, a cab interior, or off-screen surroundings. Maintain the stable identity of the same tractor, the same plow, and the same driver throughout.

Use only procedural geometry and general-purpose tools. Do not read or seek the original video, other source frames, contact sheets, other cases, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading models, textures, HDRIs, environment maps, and material packs is prohibited, and these restrictions must not be bypassed through webpage screenshots, caches, or proxy downloads. Scripts, projects, procedural materials, geometry caches, and check records created during production of this case may be used. Do not replace key structures with textures, external videos, or detailed materials.

### Tools and checks

If the execution environment provides Blender MCP, its service name is blender. You may use get_scene_info to query the scene, execute_blender_code to create or modify the scene, animation, materials, and cameras, and get_viewport_screenshot to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are subject to runtime definitions. Blender CLI and FFmpeg may also be used. Operate only within this case's workspace and scene; the actual directory mapping is provided by the execution context.

Choose the fastest effective check method for each issue: use numerical and animation evaluation checks for frame count, wheel rotation, ground contact, towing connections, and soil contact; use viewport, Workbench, or quick animation previews to check silhouettes, composition, occlusion, furrows, and motion; EEVEE may assist in checking subdivisions and basic lighting. Finally, use necessary representative Cycles frames to confirm the readability of matte materials, auxiliary colors, basic lighting, and detailed geometry. Paint, rubber, steel reflections, soil textures, and photographic effects are no longer acceptance check targets.

Before completion, actually inspect the necessary Cycles samples covering the starting composition, local structures after the approach, peak soil turning, straw falling, and the final state; make consolidated repairs before formally rendering the full video. Not all previews are required to use Cycles, and the full video should not be re-rendered after every adjustment; quick previews or viewports cannot replace the final video.

Save previews separately from final frames. For each check, record its purpose, time, scene version, engine, resolution and key quality settings, findings, and repairs; record numerical checks separately from visual checks. Restore Cycles and the final specifications before final saving and rendering; the final video must not mix in preview frames from other engines. Check according to actual issues, without a fixed number of rounds, without repeating checks that provide no new information, and without calculating or verifying hashes.

### Deliverables and records

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: the complete clay model animation actually rendered from the delivered project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: reopenable, retaining the final geometry, animation, cameras, matte materials, basic lighting, self-made resources, and necessary caches; resources must use reliable relative paths or packing, must not depend on volatile temporary files, and must not include the input image.
- `scene_manifest.json`: contains five main fields. SCENE_TITLE records the title; SCENE_SUMMARY records an overview of the L3 clay model actually implemented; SHOT_PLAN records shot time intervals and cameras; ENTITY_MANIFEST records the mapping between entities and actual object names in the project; KEY_EVENTS records key event times and contact and support relationships. The content must match the project and video; there is no requirement to record removed materials or imaging effects, and no unverified passing conclusions may be written.
- `generated.py`: complete Blender Python source code that can run independently and rebuild the delivered scene, including reconstructible animation and resource generation processes, without depending on temporary callbacks that exist only in the current process.

Place temporary frames, previews, logs, and check records in `/workspace/work/`, saving `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Accurately record the actual software version, actual device, execution, rendering and encoding commands, directory mapping, actual random seeds, self-made resource sources, number of checks, and limitations; do not infer from the settings interface that a particular GPU participated in rendering, and do not guess unknown hardware information.

Before completion, reopen the final project and verify the Blender version, final Cycles engine, dimensions, output scale, frame rate, camera, and animation evaluation; fully decode the video and check H.264, yuv420p, no audio track, 420 frames, constant frame rate, timestamps, and 14-second duration, and use actual rendering records to confirm that no preview frames from other engines were mixed in. Verify that the source code is executable, resources are available, and the manifest matches the implementation. Accurately record unconfirmed items and failures; do not mark incomplete work as complete.

## 3. Must preserve

### Clay model representation and basic lighting

All entities use simple matte materials. Use stable auxiliary subdivisions: light gray for the body and fenders, dark gray for tires, hoses, and some mechanical connections, low-saturation blue-gray for the plow frame, medium-dark gray for the moldboards, medium gray for the soil layers, and lighter gray for the straw. Distinguish wheel rims, lights, and body components using a small number of stable gray levels. Auxiliary colors must be applied to the Base Color of the materials actually used in Cycles rendering, not merely set as viewport display colors; these colors serve only identity and layering, not exact reproduction of the input image's color scheme.

Basic lighting should make tire tread, shell folded edges, connection gaps, moldboard curvature, furrow wall depth, and soil clod shapes legible. Matching strong sunlight, hard shadows, exposure, or the original footage's light-dark balance is not required; realistic reflection and refraction, PBR appearance, volumetric scattering, bloom, depth of field, and motion blur are not required. Preserve the small camera shake specified in the text, and do not use blur to conceal geometry or contact errors.

### Farmland and spatial relationships

The scene is an open harvested field covered with dry straw. The left side and distance are unturned field surface, including dense short stubble, straw fragments of varying lengths, and shallower soil clods, preserving the rhythm of strips and rows extending into the distance. Use slender solid geometry with thickness for straw, preserving crossings, bends, broken ends, local accumulations, and height differences; do not substitute flat textures, and individual fiber detail is not required.

The right side and foreground are already plowed ground, with existing soil ridges extending toward the upper right along the tractor's direction of travel. Preserve undulating ridge surfaces, irregular clods of different sizes, fractured faces, a moderate amount of small particles, and a little straw. New turned strips of soil continuously form in the central working area; to their left is a visibly recessed furrow, with walls consisting of freshly cut soil cross-sections and a bottom lower than the ground on both sides, extending toward the lower edge of the image. Soil ridges, unplowed ground, and the new furrow must have real height and boundaries, not be replaced by equally sized stones scattered on a plane.

Preserve simplified geometric silhouettes of the field and a few plants and trees along the distant upper edge of the image; the sky must not enter the image. The small light-gray and dark-gray silhouettes at the extreme upper-right distance at the start should remain only tiny, indistinct background relationships; do not elaborate them into clear new vehicle subjects or independent events. The field and existing ridges remain fixed in the world, with the ground receding from the working point toward the bottom of the image as the camera follows.

### Tractor

Initially, the rear of the tractor is above center and slightly right, with the front of the body extending toward the upper right of the image and the upper portion already cropped; do not pull the camera back to show the entire vehicle. The right rear wheel nearest the camera is noticeably larger in image projection than the far-side left rear wheel, and a smaller narrow wheel is also partially visible farther forward on the right.

The two large rear wheels retain substantial tire silhouettes, large diagonal interleaving chevron lugs, deep grooves, and rounded shoulders. Remove requirements for rubber appearance and surface dust and dirt. The outer rim of the right rear wheel is a recessed dish, preserving the rim lip, concave face, central hub, and discernible fastener layers; do not make a smooth cylinder or flat disc. Keep the far-side tire partially occluded by the plow frame, body, and perspective; do not duplicate extra wheel sets.

The rear fenders cover the tops of the tires and are broad, thin shells with thickness, folded edges, and changes of plane, not floating flat plates. Preserve rectangular tail lights with their two subdivisions at the rear edges on both sides; also preserve the circular light face and housing on the fender nearest the camera. Lights are non-emissive solid objects, with simple gray levels distinguishing subdivisions and housings. Preserve the mechanical housing at the center rear of the vehicle and the upward-pointing triangular plate below the seat; reflective materials are not required.

The body components, seat, tubular handrails, and vertical pipes visible at the upper right must maintain their component layering and occlusion relationships with the fenders; do not add a canopy or cab.

Preserve the actually visible hitch connections between the center rear of the vehicle and the plow frame: links, diagonal tie rods, chain links, curved bundles of hoses, connection ends, and a few pins and clips. Each component has reasonable thickness, connection ends, and gaps, connecting the rear of the vehicle to the plow frame, rather than being replaced by a single straight rod. They vibrate slightly with ground unevenness while always maintaining the towing connection, without passing through tires or detaching.

### Plow

There is only one plow, connected behind the tractor. The raised moldboard at the upper left and the working moldboard entering the soil at the lower center belong to the same implement; do not remove the raised components or create a second independent plow.

The plow frame crossbeam extends from the left side of the image to the center rear of the vehicle, preserving its square cross-section, thickness, and connecting lug plates. Preserve the thicker cylindrical transition section and prominent circular pin in the middle; the upright frame and diagonal braces extending upward toward the rear of the vehicle form the hitch structure. The outer support plate near the working moldboard is wider at the top and narrower at the bottom, with a curved inner edge, connecting downward to a curved upright. Preserve paired vertical elongated slots, fasteners, and pin heads on the support plate, and a short downward connecting lug beneath the right crossbeam. All components must maintain actual connections and gaps, rather than being replaced by a solid box.

Remove paint highlights, scratches, stains, mud textures, and decorative emblems. For the existing small labels on the cylindrical section and support plate, preserve only the substrate boundaries, positions, and layout; do not reproduce text or internal graphics, crop them from the input image, or add covering surfaces.

The raised moldboard at the upper left is a curved, long leaf-shaped plate, with its broad face extending diagonally upward and a narrowing end with a long, narrow projecting edge. Beneath it, a slender support rod connects back to the left-extending plow arm, forming a clear open triangular relationship. Use a dark-gray matte material without reproducing light-dark steel variations or soil-colored stains. This moldboard remains raised throughout and does not participate in turning soil; later, it is only partially cropped out because the camera moves closer.

The central working moldboard is close to the ground, retaining a curved plate body at the rear, a broad upper edge with approximately rounded corners, and a lower portion entering the soil. Preserve two fastener points near the top of the plate, a narrow strip-like connector, and a lower connection point. It must have curvature that supports the soil layer and turns it sideways, not be a flat rectangular plate. The plow frame upright extends downward along one side of it.

A slender small rod extends diagonally toward the lower left of the image from the lower connection on the working moldboard, vibrating with the implement while remaining connected. Soil and straw may briefly obscure it, but it must not disappear or turn into floating straw. The working plate repeatedly becomes visible and is obscured by soil during plowing, always remaining the same component; remove polished edges and scratch textures, and express occlusion through coverage by actual soil clods.

### Driver

There is only one driver, wearing a simple matte top, seated facing away from the camera. Initially, only part of the upper body is at the top center, with the head and most limbs outside the discernible area. There are no handheld objects; do not add a clear face, clothing print, looking back, waving, or other performance.

Preserve the visible upper-body proportions, clothing outline, and main folds. The driver moves forward with the vehicle, with slight seated bouncing, and is always supported by the seat; use reasonable human anatomy and joint structure to maintain the seated pose, rather than translating a rigid single-block human figure. Do not extend originally occluded arms or legs into the image to display joints, or invent invisible hand actions. After the camera approaches, the driver leaves the view due to upper cropping, not by leaving the seat.

### Operation and contact

The tractor travels forward continuously, with wheel rotation consistent with ground travel, tires in contact with the ground and rising and falling slightly over clods, without sliding or floating. The plow maintains its working depth and is continuously pulled by the tractor to cut through the soil layer.

The soil strip first rises and bends in the contact region in front of and behind the working moldboard, then turns sideways toward the right of the image, breaks into clods of different sizes, lands on the new ridge, and settles. Larger clods roll, a moderate amount of small particles scatter from between them, and the left furrow wall continually reveals fresh cross-sections. Do not replace soil turning with simple particle jets, make the entire ground surface undulate at once, or let clods pass through the moldboard.

Straw rises, bends, and tips with the rooted soil layer; some briefly rests on the moldboard or clods before sliding off, scattering, or being pressed into the furrow edge. Preserve locally denser straw clumps and their loose long-stem silhouettes. Soil turning is mainly to the right, while also naturally falling into the furrow and onto ridge surfaces nearer the camera. Landed soil and straw remain in the world rather than being dragged along with the vehicle.

Represent dust using sparse small particles and thin layered sheet geometry, preserving low-level intermittent rising, spreading, and dissipation near the moldboard and the right rear wheel's ground contact point. Sheets may use functionally simplified transparency to create limited local occlusion; do not pursue realistic dust haze, volumetric scattering, or photographic haziness, do not cover the implement with thick dust clouds, and do not add exhaust smoke.

## 4. Allowed reconstruction

Procedural modeling, appropriate subdivision, armatures, constraints, instancing, geometry nodes, local deformation, particles, or rigid bodies may be used to implement detailed geometry and motion. The specific implementation must conform to visible silhouettes, component layering, contact, and timing; simulations and animation must be baked or clearly reconstructible from the delivered source code. Photorealistic fluids, volumetric methods, or detailed microsurfaces are not needed.

Necessary geometric continuation may be added for small mechanical connections unclear in the input image, backsides of the vehicle body, and plow tips obscured by soil, but do not add unsupported interfaces, decorations, text, people, implements, or houses. Clothing retains only main folds and seated deformation, without adding woven texture; mechanical parts use geometry to express existing slots, connection ends, and fastener layers, without substituting random patterns or large quantities of screws for structure.

Soil clods, small particles, and straw may be generated from combinations of different shapes, preserving unequal sizes, fractured cross-sections, stems of different lengths, and bent silhouettes, while avoiding obvious arrays of repeated identical blocks. Deterministic local generation and deformation may be used for continuous soil turning, but must show the causal sequence of soil being lifted by the plow, turned sideways, broken, dropped, and leaving a furrow, without visible moving clods suddenly appearing or disappearing. After landing, preserve their positions, support, and subsequent covering relationships.

The camera may use an editable path and slight perturbations for tracking, but must physically move forward and reduce its distance to the implement, not substitute tractor scaling, background scaling, or focal-length changes alone. Maintain a low rear viewpoint slightly toward the right rear wheel side; do not circle to the front, cut shots, or pass through solids. Small vertical and lateral shake persists without interfering with viewing.

## 5. Shot plan and sound requirements

### [00:00.000–00:02.500] Starting rear medium shot, continuously towing and turning soil

Reconstruct the subject geometry and composition of the first frame according to the sole input image, using the clay model materials specified in this document: the tractor occupies the upper center-right, with the driver cropped at the top; the right rear wheel and recessed rim are clear, and the left rear wheel is partially visible. The plow frame spans the center-left, the raised long moldboard extends toward the upper left, and the lower portion of the working moldboard is obscured by soil being lifted. The lower half consists of undulating soil ridges and the furrow, with unturned straw-covered field on the left and existing ridges on the right.

The tractor continuously moves away from the camera, with tires rotating slowly and powerfully. The working moldboard lifts successive sections of soil containing straw, clods turn and fall to the right, and the left furrow wall and bottom continually form. The camera follows from a low position and slowly moves closer, with small vertical and lateral shake; there is no waiting before starting or sudden acceleration. The driver and triangular plate remain near the top, and the upper mechanical structure is gradually cropped.

### [00:02.500–00:04.500] Approaching the hitch and plow frame, with the working plate gradually revealed

The camera continues physically forward, shifting the visual emphasis from the overall rear of the vehicle to the hitch and soil-engaging components. The driver, upper handrails, and most of the upper body leave through the upper edge, while the fenders, tail lights, and both rear wheels remain partially present. The plow frame grows larger, and hoses, diagonal tie rods, pins, support plate slots, and existing label substrate boundaries become more apparent, without adding text or patterns.

The rising soil strip arches in the center, cracks, and falls sideways, with short stubble and long straw between the clods. As some soil falls, the working plate's upper edge and fastener points are intermittently revealed, with the small rod still connected below. Sparse low-level dust particles and sheets appear near the right rear wheel's ground contact point, dispersing in pulses with the work. There is no camera cut, and the ground and landed clods recede toward the bottom of the image.

### [00:04.500–00:05.500] Moving into a close-up of the working plow

The approach becomes more pronounced, with the plow frame support plate, downward-extending upright, and working plate occupying the left-center, while the right rear wheel grows larger and approaches the upper-right boundary. The upper vehicle body and background are greatly reduced, and part of the raised moldboard's outline is cropped at the upper left.

The back of the central working plate, upper connecting strip, fastener points, and diagonally projecting small rod are clearly visible, then are partially obscured again by newly lifted soil. Clods turn rightward along the plate's curved surface, small particles fall into the furrow, and straw is pulled out of the soil and trails along. The extent of dust particles and sheets below the right rear wheel briefly increases, but must not obscure the entire working area.

### [00:05.500–00:07.500] Tight close-up tracking, with continuous soil strips rolling

The camera completes its main approach and switches to close-range tracking in the same direction. The working plate is center-left, the plow frame crossbeam and support plate occupy the upper left, and the right rear wheel's large chevron lugs and part of its rim remain at the upper right. The driver remains off-screen, with only visible remnants of the raised components on the left; do not introduce other viewpoints.

Freshly cut soil forms a thick curling strip to the right of the working plate, with clods rising and falling, overturning, and breaking apart, repeatedly changing their occlusion of the working plate and small rod. The deeper left furrow wall is apparent, with fine soil falling along its face. Straw in a lighter auxiliary color rises with the soil, with some long stems briefly standing upright before bending and falling to the right. Implement tremors, tire rolling, and small camera shake all continue simultaneously.

### [00:07.500–00:08.500] Denser straw covers the soil strip and turns sideways with it

A section of soil containing more straw is lifted, with long and short stems forming a loose cover in the upper center, turning to the right with the thick soil strip. Some straw sweeps across the upper edge of the working plate before separating and scattering; the working plate is first obscured by larger clods, then gradually revealed.

The camera maintains the tight close-up, with only slight compositional sway and no further substantial approach. The right rear wheel continues rolling, with intermittent low-level dust particles and sheets at ground contact. The highest part of the soil strip is not a fixed mound, but new soil continually passing over the moldboard.

### [00:08.500–00:10.000] Straw clump falls to the right and nearby

The denser straw falls with the overturning soil, forming a loose clump toward the lower right of the image, while fine straw fragments around it continue to be carried out and dropped. The straw clump loses support from the moving soil layer, contacts the furrow edge and ridge surface, and spreads some of its long stems, without floating or sliding with the camera.

The working plate and small rod continue to be repeatedly revealed, with new soil rolling and falling on their right. The plow frame upright remains beside the plate, with connection positions unchanged; sparse dust particles and sheets remain near the upper-right tire and between it and the ground. The camera follows forward, making landed straw and clods gradually move toward the bottom of the image.

### [00:10.000–00:12.000] Close-up continues, with the foreground straw clump gradually moving downward

Plowing continues without pauses or changes of direction. The working plate, fasteners, plow frame upright, and diagonal small rod at center-left are the subjects, with the large rear wheel retained at the upper right. New soil curls up from the working area and falls to the right, while loose soil falls along the left furrow wall.

The previously fallen straw clump enters the lower foreground and moves toward the lower edge as the camera and tractor continue forward, with some of it pressed down by subsequent falling soil while retaining loose crossed stem segments. Newly turned clods sometimes obscure the middle and lower working plate before rolling off again; do not allow the working plate to remain permanently buried. Near-ground dust particles and sheets briefly create limited local occlusion; basic lighting remains stable, without using contrast, exposure, or focus changes to substitute for the continuous state during this interval.

### [00:12.000–00:14.000] Maintaining the tight close-up and ending during continuous operation

The camera maintains its tracking distance and low angle, with the plow frame occupying the upper left, the working plate and small rod at center-left, and part of the right rear wheel always at the upper right. The foreground straw clump moves farther toward the lower edge and partially out of frame; new clods continue turning off the side of the moldboard and landing on the new ridge to the right, while fine soil and straw fragments continue falling into the furrow on the left.

The final segment retains the same intensity of soil turning, tire rotation, implement vibration, and small camera shake, without stopping the vehicle, lifting the plow, fading out, or cutting to another image. Frame 420 shows the final state within this continuous operation, and the video ends naturally while motion is still ongoing.

The entire video is silent, with no dialogue, music, sound effects, subtitles, or other added text.

Output specification:
{"duration_seconds": 14.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 420}
