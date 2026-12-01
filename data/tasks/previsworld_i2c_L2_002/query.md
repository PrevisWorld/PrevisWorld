CASE_ID: youtube_ZDfVw1O9PrA_i2v
Target level: L2

## 1. Target result

Independently produce a multi-shot showcase short of a low, wide, flat rough sports-car proxy continuously driving on suburban roads, highways at the edge of a desert city, and expressways. Complete the scene, animation, cameras, inspection and repairs, and full final video as an **L2 basic geometric proxy clay model**. Preserve the continuous identities of the main car and driver, entity counts, rough proportions, spatial relationships, driving and tire rolling, shot composition, camera movement, editing, and key light-dark changes, without reproducing the detailed contours or instance-specific appearance of a particular brand or model. The video actually rendered for this task is the official final video, with no subsequent video processing stage.

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**; all three-dimensional scenes in the official final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms and identities. The main car uses a light matte body, while the tires, window regions, and necessary recessed regions use matte auxiliary colors of different brightnesses; the original car's blue-cyan color, realistic car paint, and environmental reflections are not required. Colors must be written into the Base Color of the actual materials used for Cycles rendering, not merely set as viewport display colors.

The final video is 1280x720, landscape, at one hundred percent output scale, a constant 30 fps, and 22 seconds long, totaling 660 frames, with the project range from frame 1 to frame 660. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t*30)+1, clamped to frame 660 when beyond the end; the starting time of the last frame is 21.967 seconds. Create the animation and editing according to the seconds specified in the text. Do not globally change playback speed, stretch the duration, or change the rhythm by relabeling the encoding frame rate.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. Do not read or search for the source video, other source frames, contact sheets, observation records, other cases, or additional scene descriptions, and do not request supplementary visual materials. The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent actions, photography, and timing are specified by this document. The representation granularity and appearance must follow this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting and shading, or fine geometry removed at this level, including facial features, fingers, clothing folds, hair strands, and decoration. All output frames, including the first frame, must be actually rendered from a three-dimensional scene; do not use the input image as a texture, background, projection, compositing input, or pack it into the project.

Use only procedural geometry and general-purpose production tools. Do not obtain ready-made models, textures, material packs, HDRIs, environment maps, videos, or supplementary visual references from external assets, search and downloads, or generation services, and do not bypass this through screenshots, caches, or downloads by a third party. Scripts, projects, necessary self-made resources, and inspection records created during production of this case may be used. The actual working-directory mapping is provided by the execution context.

Ignore unrelated overlays such as watermarks, accounts, added subtitles, bullet comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Remove body emblems, trademarks, text on equipment, window decals, and other purely decorative patterns. Ignore sound, do not read or transcribe audio tracks, do not infer visual events from sound, and do not produce dialogue, music, or sound effects; `scene.mp4` has no audio track.

Deliver in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, including the necessary proxy geometry, animation, cameras, matte materials, basic lighting, and rendering organization.
- `scene.blend`: The final project, which can be reopened and replayed, retaining animation, shots, materials, lighting, and necessary self-made resources and caches, without depending on temporary files that will be deleted.
- `scene.mp4`: The complete 660-frame video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene_manifest.json`: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, recording respectively the title, a summary of the final scene and actions, shot times and cameras, the correspondence between entities and actual project object names, and key event times and contact or support relationships. Entity descriptions must use rough proxies and parts necessary for events, with content consistent with the project and video. Removed appearance fields are not required. Do not enter unverified pass conclusions or add a separate appearance-description attachment in place of this document.

## 2. Reference roles

The input image is used only to determine the subjects' rough volumes, entity counts, road layout, relative positions, poses, occlusion, and composition in the starting image. This document specifies the composition of the L2 proxies and the subsequent actions, photography, editing, and timing. The same main car and the same driver persist across shots; parts newly revealed in local close-ups are not new entities. Unseen back sides and interiors require only reasonable continuation necessary to maintain volume and support relationships. Do not invent hidden interfaces, extra spaces, or new subjects.

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist with viewport inspection; full names, prefixes, and parameters are subject to runtime definitions. You may also use Blender CLI and FFmpeg for modeling, rendering, encoding, and inspection. Connect to and inspect only this case's project.

Choose the fastest effective method according to the inspection purpose:

- Use numerical and animation evaluation checks for official specifications, functioning animation, cameras, wheel rolling, tire-ground contact, part ownership, and fixed or rotating relationships.
- Use the viewport, Workbench, EEVEE, or other suitable previews to inspect rough contours, layout, occlusion, motion, parallax, editing, and the final state. Inspect key states, both sides of hard cuts, both layers of the dissolve, and light-dark transitions. Focus repairs on affected parts rather than rerendering the entire video after every adjustment.
- Finally, use necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic lighting, and readability of proxy forms. Fast previews cannot replace official Cycles confirmation, and the viewport cannot replace the final video.
- Before official saving and rendering, restore Cycles and all official specifications in this document. Preview frames must not be mixed into the official video.

Place previews, temporary frames, and inspection records together in `/workspace/work/`, separate from official frames. For each inspection, record its purpose, time, scene version, engine, resolution and key quality settings, findings, and repairs, distinguishing numerical checks from actual image viewing. Preview copies or temporary engine settings must not contaminate the final project.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Truthfully record the actual Blender version, rendering device and backend, execution and encoding evidence, sources of self-made resources, random seeds, actual inspection counts, and unconfirmed matters; do not guess hardware or unverified results, and do not calculate or verify hashes. Before completion, reopen `scene.blend` and verify the final Cycles engine, dimensions, output scale, camera, animation, and frame range; fully decode `scene.mp4` and verify H.264, yuv420p, 30 fps, 660 frames, 22 seconds, continuous timestamps, and no audio track. Use actual rendering records to confirm that the official final video contains no preview frames from other engines. Confirm that the source code can rebuild the scene, resources are available, and the manifest is synchronized. Truthfully record incomplete work or failed checks, and do not mark complete.

## 3. Must preserve

**Main car count, rough proportions, and proxy composition**

The showcase subject is only one low, wide, flat two-door sports-car proxy. Build it from a low body wedge block, a compact cabin block, a wider rear block, and four wheel cylinders, without pursuing fine category-specific curved surfaces. Preserve the short front overhang, wide track, low nose, low cabin, and wider rear volume behind the cockpit. In side view, the car length is a little more than three times its height, the wheel diameter is close to half the total body height, and the gap between the tires and the body blocks above them is small. Do not turn it into a slender front-engine coupe or a high-clearance vehicle.

The body may be connected with a few sloped faces and simple coarse curved surfaces; do not pile up large numbers of tiny primitives to reconstruct detailed sculpture. Preserve a closed single-door side region on each side, without door gaps, handles, panel seams, or fine crease lines; the doors never open. Keep the same body dimensions, part ownership, and stable auxiliary colors across shots. Do not simulate shot changes by scaling the body.

**Necessary rough structures of the nose, sides, and rear**

Represent each of the two front lights with a coarse wedge block and a visible light-strip color block. Preserve the positions and orientations of both lights and the late single-sided light-strip color-change event; do not make transparent lamp covers, reflector cavities, projection structures, detailed light-strip segmentation, or internal optical parts.

Represent the three main front intake regions with a few rough recesses or frame blocks with depth, preserving the low, wide center and taller regions on both sides, as well as the front-to-back layering in the front-side close-up. Do not make horizontal grilles, mesh, or tiny internal components. Preserve a thin plate with thickness along the lower edge of the nose to carry the rough front-splitter silhouette; use long strip blocks along the lower sides to represent side skirts. Remove carbon-fiber textures, sharp thin winglets, and trim strips.

Represent the side intake region behind the cockpit and ahead of the rear wheel with a rough recessed space and necessary boundary plates, preserving its position, occupied space, and side-view occlusion, without replicating detailed flying-wing-shaped boundaries or surrounding surfaces. Keep the cabin window regions as low, narrow, elongated rough volumes, preserving the relationship between the front windshield region and rear side-window region, without detailed window frames or glass edges.

At the rear, preserve a wide, thick body block, simple taillight blocks, and a high-mounted wing spanning the rear of the car. Represent the wing with a thin plate and separate coarse support rods; necessary end contours may be expressed with simple endplates, without decoration, connectors, or detailed airfoil profiles. Remove the fuel cap, brand badges, X-shaped window decals, rearview mirror details, and other small parts not involved in events.

**Wheel assemblies, rotation, and ground contact**

The main car has four tires, each represented by a short cylinder or simple ring form. Each wheel assembly retains a tire, rim, a few coarse spokes, a simple hub, a brake disc, and a coarse caliper block. The coarse spokes are used to make high-speed geometric rotation readable in whole-car views and extreme close-ups; the original wheel design, detailed spoke count, metallic highlights, and tire tread are not required.

The rim, tire, hub, and brake disc rotate with the wheel; the caliper remains fixed relative to the body. Rotating structures and the fixed caliper must remain distinguishable in extreme close-ups. Do not make the entire wheel interior a stationary disc, blank disc, or transparent disc. Remove the center logo and all text on the calipers. Realistic circumferential smearing or motion blur is unnecessary, but continuous high-speed driving must be expressed through actual wheel-assembly geometry rotation, not merely rotating textures.

All four wheels continuously support the body and roll in contact with the road. Track, wheelbase, ground clearance, and wheel rotation speed must remain consistent with distance traveled, with no floating, road penetration, or sideways sliding. Local shots must still photograph the main car's original wheel assemblies, without adding independent display wheels.

**Driver**

There is only one adult-scale driver proxy inside the car. Use a featureless head form, torso and pelvis blocks, segmented limbs, and hand and foot blocks, maintaining a seated driving pose, facing the direction of travel, with both arms extending toward the steering wheel and hand blocks in contact with it. Represent the steering wheel with a simple ring or coarse frame.

The window regions may use coarse frames, necessary thin sheets, and simplified visibility treatment to preserve the interior silhouettes; glass reflection or refraction is not required. Do not invent openings to display the driver, change the window boundaries, or let limbs pass through closed boundaries. At the start and during the shadow section, only faint outlines of the driver's head form, arms, and steering wheel are needed; in the final section, the outlines become easier to see as brightness returns. Do not make facial features, hair, sunglasses, clothing layers, fingers, or identifying features, or restore these details because of close-ups. The driver does not get out or wave; do not add a passenger or pedestrians.

**Other traffic**

Normal traffic separate from the main car appears on subsequent roads, without forming a side-by-side racing convoy. In the expressway lead shot, a taller dark off-road vehicle proxy and a light boxy passenger-car proxy are behind on the left, with small vehicle silhouettes farther away. In the final section, dark passenger-car or SUV proxies are behind and on the right side of the image, with light passenger-car and box-truck silhouettes farther away.

Build nearby traffic from body blocks, cabin blocks, and wheel cylinders, preserving independent bodies, window-region volumes, tire-ground contact, and rough orientations; represent distant cars with smaller simple vehicle assemblies. The off-road vehicle retains only a taller, more upright volume, without distinctive grilles, round lights, or chassis details. Traffic maintains lanes, spacing, and independent driving, without colliding with the main car, being duplicated into main cars, or adding discernible occupants. Do not forcibly interpret background vehicles without explicitly specified correspondence between successive shots as new narrative subjects.

**Road and environment layout**

- The starting setting is a broad suburban road, represented with planes, curb strip blocks, and coarse lane markings. The main car is centered, occupies about half the image horizontally, has its top around the middle of the upper half of the image and its lower front edge in the lower half; the nearby road occupies a large foreground area, and the nose is not cropped. Preserve the rough extent of the car shadow extending toward the left of the image, without reproducing the input image's detailed shadow appearance.
- On the left of the starting image, preserve the curb, sidewalk, low shrub-crown blocks, tree-crown blocks, a few palm placeholder forms, and poles with small sign boards. On the right, preserve the curb, a long low wall, tree crowns and low building blocks behind the wall, and vertical utility poles; preserve overhead connections with a few coarse line segments only where they contribute to the starting composition, without replicating a fine wire network. Preserve the rough outer edges of a taller mountain and lower ridges in the distance toward the left. Determine each entity's starting relative position, size, and occlusion from the input image.
- Represent the side-view highway background with large slope blocks, scattered shrub-crown blocks, and small tree blocks. Preserve the spatial boundary of a low roadside fence or coarse mesh frame, along with a long low building on the slope, a few other low buildings, and poles. Buildings retain only their main volumes and necessary large openings, without window grids, mesh wires, or architectural finishes.
- Preserve the expressway road plane, long seams, lane markings, shoulder boundaries, the slope on the right, a long wall at the top of the slope, a few tree and shrub blocks, and roadside guardrails. Represent guardrails with long beams and necessary repeated posts, while other road sections use continuous barrier-wall blocks; do not make corrugations or connectors. Represent distant streetlights, traffic-light crossbars, and small road signs with coarse poles and sign boards.
- At the upper left of the wide side view, there is a highway sign board supported by a curved coarse support pole. Preserve its position, size, support, and movement out of the image, without text, place names, or blurred letter shapes.
- In the final distant view, preserve layered mountain forms, a large ground plane at their foot, sparse vegetation, and a few distant facility placeholder blocks. Form the mountains' varying heights with a few coarse sloped faces or simple blocks, without arranging them into neat, equally sized cones. The continuous roadside barrier wall preserves its original occlusion layers.
- Plants use only trunk rods and a few crown blocks; buildings, mountains, walls, and roads all use rough matte volumes. Do not restore leaves, bark, asphalt grains, masonry joints, or detailed ground textures.

**Cameras, sense of driving, and light-dark events**

Cameras are mainly low, near bumper or wheel-axle height, looking slightly upward, leading the car or tracking parallel to it. Preserve the specified shot sizes, orientations, left-right subject positions, cropping, front-to-back layers, and the camera's approach or withdrawal relative to the car. The subject remains relatively stable while the road surface, markings, walls, plants, and poles continuously sweep past, with distant scenery moving more slowly to create reasonable parallax; do not conceal driving with a static background.

Use basic lighting throughout to ensure proxy forms are readable. Automotive advertising photography, realistic hard sunlight, the original sky color, car-paint highlights, reflections, depth of field, glare, and motion blur are not required. Preserve the final event in which the main car enters a broad shadow and then drives out, the dark-foreground/bright-background spatial relationship, and the brief color change of one light strip. Light-dark changes may be expressed through simple light blocking or coarse brightness control, without changing the main car's identity color, fading out the entire screen, switching off all ambient light, or adding an unseen bridge or tunnel to create the shadow.

Hard cuts occur only at explicitly specified timeline positions; there is only one dissolve where the side close-up transitions to the wide view. Both dissolve layers are three-dimensional rendered views of the same main car, not two physical cars. Do not add extra subtitles, an opening or ending title sequence, or obvious shake.

## 4. Allowed reconstruction

You may determine real-world scale, road length, driving speed, and camera paths so that the screen directions, composition, parallax, tire rolling, and contact specified in this document are satisfied; predetermined absolute spatial coordinates are not required. Independent road sections may be used to organize different backgrounds, but the main car, driver, rough part relationships, and stable auxiliary colors must remain consistent through the editing.

All proxies may be built from combinations of boxes, spheres or ellipsoids, cylinders, cones, thin plates, simple rods, and a few coarse curved surfaces. Necessary recesses, window regions, wheel-interior gaps, and wing supports must not be swallowed by undifferentiated solid bounding boxes; retain only the minimum parts needed to express depth, visibility, support, and relative motion.

Simple matte auxiliary colors may distinguish the body, tires, rims, window regions, light strips, other traffic, and environment, without matching the instance-specific colors of the original car or background. Do not restore detailed body creases and facets, lamp-cover interiors, grille mesh patterns, carbon fiber, metal, real glass, reflections, tire tread, trademarks, text, decorative window decals, human facial features, fingers, hair strands, clothing folds, or small connectors in order to make things "more like the real object," clearer in close-ups, or attractive. Close-ups and extreme close-ups still use the same L2 rough proxies, without temporary replacement by detailed models.

Use an editable simple segmented structure for the driver, maintaining seated support and hand contact with the steering wheel, without disrupting the pose by translating the entire rigid body. Very slight body response to the road and corresponding driver motion are allowed, without changing the action into jumping, drifting, sharp turns, hard braking, door opening, or new gestures.

The final light-dark changes may be implemented with offscreen light blocking or simplified brightness control that does not change spatial relationships. When the main car and foreground road become dark, the lit road and traffic behind must still exist; readability of the light matte forms returns after leaving the shadow. The light-strip color change may simply use a coarse color-block change, without realistic emission illuminating the environment. Do not replace the local shadow area with a black full-screen occlusion or uniform darkening of the entire scene.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Time-segment divisions do not automatically indicate shot cuts; shots change only where a hard cut or dissolve is explicitly marked, with continuous movement elsewhere. The entire video is silent, and all images are actual three-dimensional renders of L2 rough proxies.

### [00:00.000–00:01.500] Suburban frontal lead shot, gradually revealing the side

The first frame starts with the low-camera-position frontal composition specified by the input image. The light main-car proxy is centered, with both coarse light blocks, the three groups of front recessed regions, and the lower-edge thin plate fully visible; only a faint driver silhouette is visible behind the window region. The rough extent of the car shadow on the left, along with the curbs, tree-crown blocks, poles, low wall, necessary overhead connections, and mountain forms toward the left, maintains the starting relationships.

The main car continues driving forward, while the camera moves in the same direction ahead of it and gradually shifts toward one side. The body becomes slightly larger in the image and moves toward the right, revealing the front wheel, side recessed region, and wing edge on the left of the image, changing from a frontal to a front-side view. The car does not pass through the camera; the sense of approach comes from actual changes in relative distance. White dashed lane markings and the nearby road sweep into the foreground, while trees, walls, and utility poles recede toward both sides. Both light strips remain visibly light-colored.

### [00:01.500–00:03.500] Hard cut to a complete right-facing side tracking shot

Hard cut to low parallel tracking, with the nose facing image right and the rear on the left. The entire car is visible, and the subject mainly occupies the middle-lower part of the image. The camera matches the car's speed and moves slightly closer, so the complete side view gradually occupies more horizontal space.

Preserve continuous rotation of the wheel assemblies visible in side view among the four wheels, and the layout of the lower-edge long strip blocks, closed door region, coarse recess behind the door, narrow elongated window region, and high-mounted wing. Do not make window decals, badges, or fine door-panel facets. The background consists of a large slope, scattered plant blocks, a low fence, and a long low building on the slope; nearby plants and poles sweep quickly sideways, while the distant building moves more slowly. The main car does not change lanes, and the driver remains a faint silhouette behind the window region in the original seated pose.

### [00:03.500–00:05.500] Hard cut to a wider expressway front-side view, main car approaching

Hard cut to a lead shot on an expressway. At the start, the main car is slightly right of center, smaller in the image, with more surrounding road space. Independent traffic appears behind on the left: a taller dark off-road vehicle proxy, a light boxy passenger-car proxy, and smaller vehicle silhouettes farther away. The slope on the right, long wall at the slope top, tall slender light poles, shoulder line, and guardrail establish the new environment.

The camera continues leading and shifts sideways, while the main car gradually catches up and grows larger in the image, revealing the wheel assemblies and side recess on the left of the image, with the nose still oriented toward the camera and image right. The guardrail and subsequent continuous barrier wall recede quickly along the right background. Use basic light and shade to keep the body's rough sloped faces and rims readable, without moving paint highlights. Cars behind maintain road spacing and do not catch up alongside the main car.

### [00:05.500–00:06.000] Hard cut to a close-up of the front wheel, light block, and bumper

Hard cut to a very close front-side detail. The rotating front wheel occupies the left of the image, with the coarse wedge-shaped front light block above it. The nose, side front recess, and front lower-edge thin plate occupy the middle-right, and the full car is cropped by the frame.

The camera stays close and tracks at the same speed as the vehicle. Show the spatial layering among the coarse light strip, rim, a few rotating spokes, the body block above the wheel arch, and the lower-edge thin plate, without adding internal lamp structures, orange decorative subdivisions, mesh, or carbon fiber. The road flows rapidly underneath, and the tire stays in contact with it. The camera must not penetrate the tire or bumper.

### [00:06.000–00:08.000] Hard cut to a left-facing close-up of the front wheel and door

Hard cut to a side close-up on the other side of the car, with the nose facing image left. The front wheel is in the left half, while the long door region and narrow window region extend to the right. The rear is outside the image or reveals only the edge of the side recess.

The camera tracks parallel along the car's side and gradually tightens onto the front wheel and front portion of the door. Maintain the relative relationships among the front wheel, rough door surface, lower-edge long strip block, and window region; the rear side-window region visible at the start leaves the right edge of the frame as the composition tightens, without decorative decals. The slope, coarse fence, and plant blocks sweep quickly sideways. The wheel assembly continuously rotates, the caliper stays fixed relative to the body, and the door remains closed throughout.

### [00:08.000–00:10.000] Hard cut to the rear wheel, rear block, and wing

Hard cut to a close-up of the rear half of the car, still with the nose facing left. The front is cropped by the left edge of the frame, and the rear is on the right. The rear wheel occupies the lower middle, with the rough rear-fender block, simple taillight block, and high-mounted wing clearly visible.

The camera moves parallel, close to the rear half of the car, and adjusts the composition slightly toward the rear. Preserve the relative positions of the trailing edge of the side recess, rear side-window region, and rear wheel; the rear side-window region may gradually be cropped on the left. The wing thin plate, coarse supports, and necessary endplates maintain distinct silhouettes, and the rear-wheel spokes continuously rotate rapidly. Do not make a fuel cap, badges, window decals, or detailed reflections. The background consists of a large slope, sparse plant blocks, a fence, and distant low building blocks. The car does not stop or swing its tail out.

### [00:10.000–00:11.600] Hard cut to a brighter complete right-facing side view

Hard cut to a brighter complete side tracking shot on the expressway, with the nose facing right and the rear left. The body occupies most of the image horizontally, but both front and rear bumpers are fully visible. The camera remains low, with the view near wheel-center height, emphasizing the low proportions.

The background consists of a continuous light barrier wall and simple sky background, with only very distant tree-crown blocks visible above the wall. Basic lighting keeps the whole car and wheel assemblies clear. The main car advances steadily, the wheel assemblies rotate rapidly, and the coarse side recess, window region, lower-edge strip blocks, and wing form stable contours. Do not add decorative light subdivisions, window decals, or fine body facets.

### [00:11.600–00:12.600] The only dissolve, from a close side view to a wide view

Dissolve the previous complete side shot into a parallel side shot from farther away. The nose faces right in both layers, and their movement directions match. During the transition, a larger semitransparent view of the main car is seen first, then gradually replaced by a smaller complete view of the main car in the middle-lower image, with the wall and sky transitioning at the same time.

Both layers are three-dimensional renders of the same main-car proxy, and there is still only one subject car in the scene. Do not create the dissolve by duplicating physical vehicles, shrinking body geometry, or using the input image. After the dissolve ends, retain only the wide side view.

### [00:12.600–00:13.500] Hold the wide side view, highway sign exits the left frame

In the wide side view, the main car is in the middle-lower image, occupying somewhat less than half the image width, with its nose facing right and its complete body and tires visible. The camera continues parallel tracking without suddenly moving closer; a large area of sky, the continuous barrier wall, and the road establish a broad space.

The highway sign board and curved coarse support pole at the upper left sweep left and leave the frame, without text or markings. Long seams and markings on the nearby road move quickly sideways, and the main car's coarse cast shadow travels with it.

### [00:13.500–00:16.000] Hard cut to an extreme close-up of a rotating wheel assembly

Hard cut to an extreme close-up of a wheel assembly. The rim nearly fills the image, with part of its outer circumference cropped by the frame, leaving only very little body block at the top or side. The camera maintains close distance with the car, allowing slight compositional drift without leaving this wheel assembly.

The rim, simple hub, and a few coarse spokes continuously rotate at high speed, with the brake disc behind rotating with the wheel. The coarse caliper stays fixed near the left of the image, and its stability relative to the body must be clearly distinguishable from the rotating spokes. Keep a rough darker area around the tire and wheel arch, without making the wheel interior a blank or transparent disc. Do not make metallic materials, a center logo, caliper text, or detailed wheel structures, or restore these details because of the extreme close-up.

### [00:16.000–00:18.000] Hard cut to a front-side medium shot with mountains behind, continuously approaching

Hard cut to low front-side tracking on an open expressway, with the nose facing image left and the rough door surface, side recess, and rear wheel shown on the right of the image. The shot starts with the main car fully visible. Layered mountain blocks extend across the distance, with the continuous barrier wall between the mountains and road.

The camera continuously moves in the same direction ahead and to the side of the car, gradually approaching the nose. The front wheel, light block, and bumper occupy increasing proportions of the image, while the rear gradually approaches or passes beyond the right edge. Nearby road seams sweep diagonally past, and the car shadow extends toward the front-left of the image. Keep both coarse light strips and the main sloped body faces readable, without narrow bright car-paint reflections. The vehicle continues forward at steady speed, without using body scaling in place of camera approach.

### [00:18.000–00:19.400] Hard cut to a slightly higher nose close-up, beginning to widen

Hard cut to a nearly frontal nose close-up, with the camera slightly higher than in the previous shot. The rough hood wedge surface, both light blocks, the three main front recesses, and the continuous lower-edge thin plate are visible. At the start, the nose nearly fills the image horizontally, while most of the roof and rear are cropped.

The camera leads and slowly increases its distance, still keeping the nose as the subject while gradually allowing more windshield region and road into the image. The road retains only large seams and necessary markings, without dense fine textures. Use simple matte light and shade to show the depth of the nose, recesses, and thin plate, without adding badges, transparent lamp covers, mesh, or carbon-fiber details.

### [00:19.400–00:21.300] Continuously enter a broad shadow, widen and reveal traffic behind

No cut. The main car drives into a broad shadow spanning the road. The hood and main body gradually shift from a brighter light appearance to a darker appearance of the same matte material, and the window region and front recesses also darken. Parts of the road behind and distant traffic remain brighter, creating clear dark-foreground/bright-background layering. Do not fade out the entire screen or switch off all ambient light.

The camera continues leading, widening, and moving slightly sideways, bringing traffic behind and on image right into view: a nearer dark passenger-car or SUV proxy stays in the adjacent lane, while distant light passenger-car and box-truck proxies maintain driving spacing. The subject's rough silhouette remains discernible in shadow.

When the shadow is deeper, the coarse strip of the front light on image left briefly changes to an amber-orange color block, while the strip on image right remains light-colored. This change affects only that side's light strip, without turning both lights red, changing the entire car's identity color, or requiring realistic emission. The driver remains only a faint rough silhouette behind the window region, without new actions.

### [00:21.300–00:22.000] Continuously leave the shadow, finish in a bright front-side medium shot

The main car continuously drives back into a brighter area. The light matte body blocks, rough hood surface, front recesses, and rims become clearly visible again, and the light strip on image left returns to its light color. The camera completes its widening and slight sideways adjustment to form a centered front-side medium shot; the nose points toward image left, and a section of the body, front and rear wheels, and wing are visible on the right of the image.

The main car is still driving, and the dark vehicle behind on the right and farther traffic continue to exist without suddenly disappearing. Through the window region, the silhouettes of the driver's featureless head form, torso, and arms in contact with the steering wheel are easier to see than during the shadow section, but facial, sunglasses, hair, or clothing details are not restored, and no new character actions are added. The car shadow is clearly cast onto the road on the left again, and the background retains slopes, walls, tree-crown blocks, and distant mountain blocks. Frame 660 reaches this brighter centered front-side ending state and ends directly, without a black screen or extended freeze.

Output specification:
{"duration_seconds": 22.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 660}
