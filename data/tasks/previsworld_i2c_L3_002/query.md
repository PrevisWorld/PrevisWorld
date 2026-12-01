CASE_ID: youtube_ZDfVw1O9PrA_i2v  
Target level: L3 detailed geometry clay model

## 1. Target result

Independently produce a showcase short film of the same two-door mid-engine sports car continuously driving on suburban roads, highways at the edge of a desert city, and freeways. The target is **L3 detailed geometry clay model**: preserve the main car's specific proportions, continuous curved surfaces and sharp faceted surfaces, internal light assembly structures, intake depth, wheel assemblies and brake components, side skirts, rear wing, and geometry in the roads and backgrounds that affects silhouettes, spatial depth, occlusion, and understanding of the driving. Complete modeling, animation, cameras, inspection and repairs, and the final video; do not substitute a generic sports car or a small set of basic geometric proxies.

Use simple matte materials, stable auxiliary colors, and basic lighting throughout. Do not reproduce the original paint color, carbon-fiber weave, metallic sheen, glass reflections, microsurfaces, or photorealistic automotive photography effects. The video actually rendered in this production is the final video, with no subsequent appearance-processing stage.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All three-dimensional imagery in the final video and the delivered project must use Cycles.

The final video is 1280x720, landscape, at one hundred percent output scale, constant 30 fps, 22 seconds, totaling 660 frames, with the project range from frame 1 to frame 660. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, capped at frame 660 when it exceeds the endpoint; the last frame starts at 21.967 seconds. Create the animation and editing according to the seconds specified in the text. Do not change the overall speed, stretch the duration, or alter the pacing by relabeling the encoding frame rate.

Ignore overlays unrelated to the scene, such as watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Do not reproduce brand badges, body lettering, window stickers, or text on brake components within the scene. Preserve the physical carriers and necessary layout divisions of road signs, but do not generate readable place names. Ignore sound; do not read or transcribe the audio track, infer visual events from sound, or create dialogue, music, or sound effects. `scene.mp4` has no audio track.

Use only procedural geometry, simple materials, basic lighting, and general-purpose tools. Searching, downloading, or obtaining models, textures, material packs, HDRIs, environment maps, or supplementary image references through external assets or generation services is prohibited. Do not bypass this through screenshots, caches, or downloads by third parties. Do not replace key structures with textures, external video, or detailed materials. Scripts, projects, and inspection records created during this case's production are allowed; save necessary self-made resources and caches with the project.

Deliver in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the delivered scene, including necessary geometry, animation, cameras, simple materials, lighting, and render organization.
- `scene.blend`: The final project, which can be reopened and replayed, retaining animation, shots, materials, lighting, and necessary self-made resources and caches, without depending on temporary files that will be deleted.
- `scene.mp4`: The complete 660-frame video actually rendered from the delivered project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene_manifest.json`: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, recording respectively the title, a summary of the final clay model scene and actions, shot times and cameras, mappings between entities and actual project object names, and key event times and contact or support relationships. Its contents must agree with the project and video. Do not record deleted photorealistic materials, reflections, or blur effects, enter unverified passing conclusions, or add a separate appearance-description attachment in place of this document.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, or read or search for observation records, other cases, additional scene descriptions, or supplementary visual materials. The execution context provides the actual working-directory mapping.

The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent actions, photography, and timing are specified by the text. Representation granularity and appearance must follow this query's L3 requirements. Do not restore colors, textures, materials, or lighting and shading removed at this level based on the input image. **All output frames, including the first frame, must be actually rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, or package it into the project.**

This document supplements structures visible later, including the sides, rear, and wheel assemblies, and fully specifies actions, photography, and timing. It is always the same main car and the same driver across shots; do not treat newly exposed components in detail shots as new entities. For unseen backs and interiors, provide only reasonable geometric continuation; do not invent hidden interfaces, additional spaces, or new subjects.

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to assist viewport inspection. Full names, prefixes, and parameters are as defined at runtime. You may also use Blender CLI and FFmpeg for modeling, rendering, encoding, and inspection. Connect to and inspect only this case's project.

Choose the fastest effective inspection method for each issue: use numerical and animation-evaluation checks for specifications, animation taking effect, wheel rotation, fixed calipers, tire-ground contact, and cameras; use the viewport, Workbench, or quick previews to inspect silhouettes, layout, occlusion, motion, contact, both sides of cuts, and the final state; EEVEE may be used for auxiliary previews of simple color blocks and basic lighting. Finally, use necessary representative Cycles frames from the delivered project to confirm matte materials, auxiliary colors, basic lighting, and geometric readability. Quick previews cannot replace confirmation of the final Cycles appearance. After a consolidated repair pass, inspect the affected parts. Do not rerender the entire video after every adjustment or repeat inspections that provide no new information.

Keep previews, temporary frames, and inspection records in `/workspace/work/`, separate from final frames. For each inspection, record its purpose, time, scene version, engine, resolution and key quality settings, findings, and repairs, distinguishing numerical checks from actual image inspection. Preview copies or temporary engine settings must not contaminate the final project. Restore Cycles and the final specifications in this document before final saving and rendering; the final video must not include preview frames from other engines.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record the actual Blender version, rendering device and backend, execution and encoding evidence, sources of self-made resources, random seeds, actual inspection count, and unconfirmed matters. Do not guess hardware or unverified results, or compute or verify hashes.

Before completion, reopen `scene.blend` and verify the final Cycles setting, dimensions, output scale, camera, animation, and frame range. Fully decode `scene.mp4` and verify H.264, yuv420p, 30 fps, 660 frames, 22 seconds, continuous timestamps, and no audio track. Use actual rendering records to confirm that the final video contains no preview frames. Confirm that the source code can rebuild the scene, resources are available, and the manifest is synchronized. Truthfully record incomplete work or failed checks; do not mark complete.

## 3. Must preserve

### The main car's stable identity and overall proportions

There is only one two-door mid-engine sports car serving as the showcase subject. Preserve Corvette C8 Z06 shape characteristics; reproduction of brand markings is not required. It has an extremely low, wide, flat nose, a short front overhang, a wide track, distinctly bulging front and rear wheel arches, a low, compact two-seat cockpit, and broader rear fenders and an engine area behind the cockpit. In side view, the car's length is a little more than three times its height, the wheel diameter is close to half the overall body height, and the gaps between tires and wheel arches are very small. Do not turn it into a long, slender front-engine coupe or a high-clearance vehicle.

The body surface combines continuous curves with sharp creases; do not use only a smoothly rounded capsule silhouette. Use a uniform light-gray matte material for the body and roof, and darker stable auxiliary colors for the window areas, glass edges, and aerodynamic components. The body may darken when occluded, but must not change material identity or switch paint colors.

### Nose, light assemblies, and aerodynamic components

Preserve the central hood ridge converging toward the nose, and long, clear raised contours, recessed creases, and panel boundaries on both sides. Remove the decorative hood badge; do not add a substitute plate or occluding block.

The two headlights have slanted, elongated wedge-shaped covers tapering to points inward, with higher outer ends and inner ends tapering downward toward the nose. Preserve cover shell thickness and closed boundaries, using functionally simplified transparency to make the internal structures visible, without pursuing realistic refraction or environmental reflections. Preserve partitioned light cavities, projector-light geometry, and slender light strips inside the covers. The strips extend inward along the upper edges, with an additional short, nearly vertical segment at the outer ends. Distinguish the small outer areas of the light assemblies with a stable auxiliary color; do not simplify the assemblies into flat triangles.

The upper front bumper has a broad dark horizontal area, with a low, wide central intake below and a taller, approximately trapezoidal intake on each side. Pointed body-colored dividers separate the central and side openings. Preserve recessed dark cavities, horizontal grille bars, and diagonal mesh within each opening. Close shots should make the depth relationships between the mesh, horizontal bars, and cavity behind them readable; do not replace them with solid dark flat panels.

The lower edge of the nose has a very thin dark front splitter with real thickness, spanning the width and projecting at both ends. There are also narrow upturned winglets at the outer sides. Use simple dark matte materials for the splitter and side skirts, preserving edge thickness and layering while removing carbon-fiber weave and reflective effects.

### Sides, window areas, and rear

There is only one large door on each side. The front edge, lower edge, and rear edge curving and converging toward the area ahead of the rear wheel form clear seams. The central door panel is relatively flat, with an inward-curving surface and diagonal facets below. A dark side skirt runs continuously beneath the door.

Behind the door and ahead of the rear wheel is a prominent dark side intake. Its upper edge resembles a pointed wing extending forward, widening rearward into a broad opening, while its front lower edge slopes downward, forming an approximately Y-shaped or flying-wing-shaped boundary. Preserve the opening's depth and the recessed creases in the surrounding body; do not substitute a dark triangle pasted onto the door. Remove the small lettering below the intake; do not add a blank label.

The side window is a narrow, elongated area, meeting the steeply raked windshield at the front and a small pointed triangular window at the rear. Remove the decorative X-shaped decal on the rear side window, but preserve the physical small window, glass boundaries, and its occlusion relationships. Exterior mirrors project to both sides, with faceted housings and dark supports and undersides. Preserve physical mirror surfaces and frames; environmental reflections are not required.

The body above the rear wheels is full and broad, with a circular fuel door and fine seam visible on the side. Build only the rear contours exposed by the shots: the rear bumper, angular taillights, dark lower portion, and elevated rear wing above the tail. Distinguish the taillights with simple auxiliary colors. The rear wing spans the tail, held up by separate supports, with a relatively thin wing surface and upturned or nearly vertical endplates at both ends. Close shots must show that the wing surface, endplates, and supports are separate components. Do not add rear mechanical details not shown by the shots.

### Wheel assemblies, brakes, and ground contact

The main car has four tires. The tires are dark low-profile forms, with sidewalls separate from the light-gray rims. The wheels have genuinely recessed centers, multiple or split spokes, outer rim rings, and darker interiors. Rims, spokes, hubs, and internal brake components all use solid geometry. At highway speed, the wheel assemblies must actually rotate; do not make them stationary discs or fake geometric wheel assemblies by rotating only wheel textures. Motion blur or circumferential trails are not required.

Preserve the small circular center-cap outline, using a simple matte color block without reproducing the central brand graphic. Inside each wheel are a brake disc and a relatively large fixed caliper. Preserve both components' thickness, outer contours, and front-to-back occlusion with the spokes. Remove brand text and small lettering on the calipers; do not add substitute labels.

Rims, tires, center caps, and brake discs rotate with the wheels, while calipers remain fixed relative to the body and must not rotate with the spokes. All four wheels continuously support the body and maintain rolling contact with the road, with correct track width, wheelbase, and ground clearance. Make support relationships clear through geometric contact and basic contact shadows. No floating, road penetration, or sliding; reproduction of the source's shadow shapes or density is not required.

### Driver and traffic

Inside the main car is only one adult-looking driver, seated in the driver's seat, facing the direction of travel, with both arms reaching toward the steering wheel. Initially, only limited head, arm, and steering-wheel contours are visible through the dark windshield. Do not clarify clothing, carried items, or identity. Preserve the glass's closed boundaries and thickness; functionally simplified transparency with low visibility may be used to show these contours, but the windshield must not simply be removed.

In the brighter final section, physical short-hair clumps, dark sunglasses, and facial contours may be faintly discernible. Clothing remains a simple dark form with unclear details. Preserve natural head-to-body proportions, shoulder-elbow-wrist relationships, basic facial features, nose and mouth relief, and seated posture; do not add changes in expression. Hands must retain palm surfaces, opposing grips between thumbs and other fingers, bent finger joints, and wrapping contact around the steering wheel; do not replace them with hand blocks. Very small road responses are allowed. The driver does not exit or wave; do not add a passenger or pedestrians.

Normal traffic separate from the main car appears on later roads, without forming a side-by-side racing formation. Behind and to the left in the freeway lead shot is a dark off-road vehicle with an upright body, vertical grille, round lights, and higher ground clearance. There is also a light-colored boxy passenger car and more distant small light and dark vehicle silhouettes. In the final section, a dark passenger car or SUV is visible behind and on the right of the frame, with light-colored vehicles and a boxy truck silhouette farther away.

Clearly visible nearby cars must have separate bodies, window areas, tires, and headlights, preserving silhouette differences between vehicle types. Distant vehicles should be represented according to their actual small silhouettes; do not make them copies of the main car or add discernible occupants. Traffic maintains lanes, spacing, and independent motion without colliding with the main car. Do not additionally fix or expand unspecified distant vehicle counts.

### Roads and environment

The beginning is on a broad suburban road. Use a simple medium-gray matte road material, removing fine asphalt grains and dense color variation, while preserving white dashed lane markings and necessary road boundaries. The main car is centered, occupying approximately half the frame width, with its top near the middle of the upper half and its front splitter in the lower half. Nearby road occupies a large foreground area, and the nose is not cropped. The first frame's subject, road, and background geometric composition is constrained by the input image; copying source shadows is not required.

On the left are a curb, sidewalk, low rounded shrub masses, tree canopies, and some palm-leaf shapes. Small rectangular road signs are mounted on slender poles; preserve sign faces and supports without generating text. On the right are a curb, a long low wall, tree canopies and low buildings behind the wall, and vertical utility poles with horizontal and diagonal wires crossing the sky. A pointed mountain and lower ridges are visible in the distance toward the left. Reconstruct these entities' relative positions, sizes, and occlusion in the first frame according to the input image. Plants retain branches, main leaf clusters, and the spreading silhouettes of palm leaves, without individually detailing fine leaves or surface textures.

The side-view highway background is desert sloping terrain. Preserve slope undulations, scattered low shrubs and small trees, and a low fence or metal mesh fence near the road. A long low industrial building is visible on the slope, with dark windows, openings, and a relatively flat roof. Some areas also contain small low buildings and slender pole installations; do not add indiscernible text or hidden interiors. Preserve fence posts, horizontal connections, and visible mesh layering; do not substitute a single background texture.

The freeway environment has a lighter road surface, long seams, white lane markings, and a yellow shoulder line. Represent marking layouts with simple stable color blocks, without pursuing road-surface material detail. On the right is a slope with a retaining wall extending along its top, with only sparse small trees and shrubs on the slope. Roadside corrugated guardrails retain their corrugated cross-sections, thickness, and repeated support posts; other sections use concrete barriers. Slender tall streetlights, traffic-light crossbars, and very small road-sign shapes are visible far behind.

In the wide side shot, a highway sign sits in the upper left on a curved support pole. Use a medium-gray sign face and a few light layout blocks, without reproducing specific words or exact coloring. Low tree canopies or occasional palm silhouettes appear above the background wall.

The final highway section has layered barren mountains in the distance, with irregular pointed peaks and slopes rather than orderly cones. At their bases are pale barren land, sparse vegetation, and very distant electrical infrastructure silhouettes. A continuous light-colored barrier runs along the road. The source of the broad shaded area in the final section may be implemented off-screen; do not add an unseen bridge or tunnel because of it.

### Clay model representation and photography relationships

Use light gray for the body; dark gray for tires, intake cavities, side skirts, and the rear wing; and distinguishable medium-to-light grays for wheels and light assembly partitions. Use a small number of stable auxiliary colors for the road, walls, slopes, vegetation, and distant mountains to distinguish depth layers. Auxiliary colors must be applied to the actual material Base Color used for Cycles rendering, not just viewport display colors. Light strips are normally light-colored; preserve the single-sided orange change during the specified period as an event, without extending it to the body or the other light assembly.

Use basic ambient illumination and a simple key light to make curved surfaces, recessed cavities, wheel arches, and contact clear, avoiding loss of internal structure in dark components. Realistic reflection or refraction, metal or rubber appearance, volumetric scattering, halos, emission illuminating the environment, depth of field, motion blur, or reproduction of source shadows is not required. Keep the sky as a simple background providing open space, without reproducing cloud bands or weather textures.

Cameras are mainly at low camera positions near bumper or wheel-axle height, looking slightly upward, with actual leading or parallel tracking movement. The subject remains relatively stable while road surfaces, markings, trees, walls, and poles pass continuously, with distant scenery moving more slowly to create reasonable parallax. Preserve continuous driving and rolling wheels; do not hide driving with a static background or fake camera movement by scaling the whole body.

Use multiple hard cuts between whole-car and detail shots, with only one dissolve at the specified transition from the side shot to a wide shot. Both dissolve layers must come from three-dimensional rendering and be two shots of the same main car, not two physical cars. Do not add subtitles, opening or closing sequences, conspicuous shake, or flare.

## 4. Allowed reconstruction

You may determine real-world scale, road length, driving speed, and camera paths so that the screen directions, compositions, parallax, tire rolling, and contact specified in the text hold true; preset absolute spatial coordinates are not required. Separate road segments or scenes may organize different backgrounds, but the main-car instance, auxiliary colors, components, and driver identity must remain consistent through the edit.

Build the body surfaces, intake cavities, grilles, light cavities, wheel assemblies, brake components, rear wing, road infrastructure, and main backgrounds with procedural geometry. Repeated structures may be organized reasonably, but do not remove mesh, spokes, supports, door seams, or openings that serve identification, depth, and occlusion in close shots. Undescribed hidden surfaces should only continue reasonably; do not add unsupported screws, patterns, kits, text, or decorations.

Car windows and light covers may use only functionally simplified transparency to maintain internal visibility relationships. Preserve closed boundaries, thickness, and front-to-back layering without pursuing realistic glass appearance. Exterior mirrors do not carry necessary reflected-image events; simple matte mirror surfaces are sufficient. Do not fake structures with input-image projection, reflection textures, or composited imagery.

Use an editable character structure for the driver, showing seated posture, head, physical short hair, sunglasses, arms, palms and fingers, and steering-wheel grip relationships. Fine sculpting outside the frame is not required, but necessary posing must not be replaced by translating the entire person as a whole. Very small suspension responses and secondary driver motion may be added, but do not turn the action into jumping, drifting, sharp turns, hard braking, or door opening.

Preserve the continuous state relationship of the car entering and then exiting a broad shaded area in the final section. Basic lighting and off-screen light blocking are sufficient to form simple, readable light-dark layers; do not reproduce the original paint hue, exposure response, or complex shadow details. The body material remains unchanged throughout, and the light assemblies, grilles, window areas, and body boundaries remain visible in the dark. Do not replace entry into the shaded area with a full-screen fade, turning off all ambient illumination, or covering the image with black blocks.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Time divisions do not automatically indicate cuts; change shots only where a hard cut or dissolve is explicitly marked, with continuous movement elsewhere. The entire video is silent.

### [00:00.000–00:01.500] Suburban frontal lead shot, gradually revealing the side

The first frame starts from the low-camera-position frontal composition specified by the input image: the main car is centered, with both headlights and all three front intake areas fully visible, while only limited driver contours are visible behind the windshield. Curbs, trees, poles, low walls, wires, and the mountain peak toward the left retain their starting relationships. Present geometry with a light-gray body, dark components, and basic lighting, without copying the input image's original colors, reflections, or long car-shadow appearance.

The main car continuously drives forward, and the camera moves in the same direction ahead of it. The camera gradually shifts to one side; the car becomes slightly larger in the frame and shifts toward the right, revealing the front wheel, side intake, and rear-wing edge on the left of the image, changing from a frontal to a front three-quarter view. The car does not pass through the camera; the sense of approach comes from changing the relative distance between the main car and camera. White dashed lines and nearby road pass toward the foreground, while trees, walls, and utility poles recede toward the sides. Light-colored strips on both sides remain visible.

### [00:01.500–00:03.500] Hard cut to a complete right-facing side tracking shot

Hard cut to low parallel tracking, with the nose facing frame right and the tail on the left, the whole car fully visible, and the subject mainly occupying the middle-lower area. The camera matches the car's speed and moves slightly closer, so the complete side gradually occupies more horizontal space.

Show actually rotating wheel assemblies, dark side skirts, door-panel recessed creases, the flying-wing-shaped side intake, dark window areas, and the small rear triangular side window. The rear wing is visible above the tail, and the geometric gaps between wheel arches and tires remain stable. The background consists of desert slopes, scattered shrubs and small trees, a low fence, and a long low building on the slope. Nearby vegetation and poles pass rapidly sideways, while the distant building moves more slowly. The main car does not change lanes, and the driver remains obscured by dark glass. Do not restore window stickers or body lettering.

### [00:03.500–00:05.500] Hard cut to a wider freeway front three-quarter shot, main car approaching

Hard cut to a lead shot on the freeway. Initially, the main car is slightly right of center, relatively small, with more road space around it. Independent traffic appears behind on the left: a taller dark off-road vehicle, a light-colored boxy passenger car, and more distant small vehicle silhouettes. The right-side slope, light wall along its top, slender tall light poles, yellow shoulder line, and guardrail establish the new environment.

The camera continues leading and shifts sideways, while the main car gradually catches up and grows larger in the image, exposing the wheel assemblies and side intake on the left of the image, with the nose still oriented toward the lens and frame right. The guardrail and subsequent light-colored concrete wall pass rapidly backward along the right background. Basic lighting keeps the front fender, lower door, and rims volumetrically readable; do not create moving highlights. Following cars maintain road spacing and do not catch up alongside the main car.

### [00:05.500–00:06.000] Hard cut to a close-up of the front wheel, light assembly, and bumper

Hard cut to very close front-side detail. The rotating front wheel occupies the left of the image, the elongated slanted headlight is above it, and the nose, dark side intake grille, and front splitter occupy the middle-right, with the whole car cropped by the frame.

The camera stays close and tracks at the vehicle's speed, clearly showing the long light strip and short vertical segment inside the cover, the outer auxiliary-colored light area, the rim ring, actually rotating spokes, the wheel arch, and the outer winglet. The light-cover boundary and internal cavities retain front-to-back layering, and the winglet retains thin-sheet thickness, without carbon-fiber texture or spoke trails. Road flows rapidly below, with the tire continuously grounded. Do not let the camera penetrate the tire or bumper.

### [00:06.000–00:08.000] Hard cut to a left-facing close shot of the front wheel and door

Hard cut to a close side view on the other side of the vehicle, with the nose facing frame left. The front wheel is in the left half, while the long door and narrow dark window area extend to the right; the tail is outside the frame or only the intake edge is exposed.

The camera tracks parallel along the car's side, gradually tightening on the front wheel and forward door area. Keep the mirror housing facets, dark support, door-front seam, lower door crease, and side skirt clear. The small rear side window is visible initially, then leaves the right edge as the composition tightens. Slopes, slender fencing, and shrubs continuously pass sideways; background motion blur is not required. The wheel continues rotating, the caliper remains fixed, and the door stays closed.

### [00:08.000–00:10.000] Hard cut to the rear wheel, rear fender, and rear wing

Hard cut to a close shot of the rear half, also with the nose facing left, the front cropped by the left edge, and the tail on the right. The rear wheel occupies the lower center, with the rear fender, circular fuel door, angular taillight, and elevated rear wing clearly visible.

The camera moves parallel very close to the rear half and adjusts composition slightly toward the tail. Preserve the physical boundaries of the side intake's rear edge and the small triangular window. The small window may gradually be cropped on the left as the shot adjusts; do not add lettering or window stickers. The rear wing's thin surface, supports, and outer endplate have independent silhouettes and thickness, while the rear wheel spokes continuously rotate in geometry. The background consists of desert slopes, sparse vegetation, fencing, and distant small light-colored buildings. The car does not stop or swing its tail out.

### [00:10.000–00:11.600] Hard cut to a complete right-facing side view

Hard cut to complete side tracking on the freeway, with the nose facing right and the tail left. The body occupies most of the image horizontally, but both front and rear bumpers remain fully visible. The camera remains low, with a viewpoint near wheel-center height emphasizing the low proportions.

The background consists of a continuous light-colored concrete wall and simple sky, with only very distant tree canopies visible above the wall. Basic lighting clearly separates the body and background layers, and the small auxiliary-colored outer front-light area is visible. The main car moves steadily forward, wheel assemblies rotate rapidly, and side creases, dark intake, small window, side skirt, and rear wing form stable silhouettes.

### [00:11.600–00:12.600] The sole dissolve, from a close side shot to a wide shot

Dissolve the preceding complete side shot into a more distant parallel side tracking shot. The noses in both layers face right, with the same direction of motion. During the transition, a larger semitransparent main car is seen first, then gradually replaced by a smaller complete main car in the middle-lower area, with the wall and sky transitioning in sync.

This is only a dissolve between three-dimensional render results from two cameras; the scene still contains only one main car. Do not replace the transition by duplicating physical vehicles or directly shrinking the body geometry. After the dissolve ends, retain only the wide side shot.

### [00:12.600–00:13.500] Hold the wide side shot, highway sign exits frame left

In the wide side shot, the main car sits in the middle-lower image, occupying approximately less than half the frame width, facing right, with the full body and tires visible. The camera continues parallel tracking without abruptly moving closer; a large expanse of sky, a light-colored barrier, and the road establish broad space.

The highway sign and curved support pole in the upper left pass leftward and leave the frame. Use simple auxiliary colors and light layout blocks on the sign face, without adding readable place names. Long nearby road seams and markings move rapidly sideways; wheels remain grounded, and basic cast shadows move with the vehicle, without needing to match source shadow shapes.

### [00:13.500–00:16.000] Hard cut to an extreme close-up of the rotating wheel

Hard cut to an extreme wheel-assembly close-up, with the rim nearly filling the image, part of the outer circle cropped, and only a very small amount of body-colored wheel arch remaining at the top or side. The camera stays close with the car; slight compositional drift is allowed, but do not leave this wheel assembly.

The light-gray rim, recessed hub, and multi-spoke structure actually rotate at high speed. The circular center cap rotates with the wheel, without reproducing the brand logo. The dark-gray caliper stays fixed near the left of the image, with its physical shape and position more stable than the rotating spokes; the brake disc rotates behind. Maintain the layering of caliper, brake disc, and hub through spoke gaps. Do not add caliper text or rely on metallic flashes or circumferential trails to show rotation. The dark tire and wheel arch form the perimeter; do not make the entire interior a transparent disc without structure.

### [00:16.000–00:18.000] Hard cut to a front three-quarter medium shot with mountains, continuously approaching

Hard cut to low front three-quarter tracking on an open freeway, with the nose facing frame left and the door, dark intake, and rear wheel shown on the right. The shot begins with the main car fully visible, layered mountains extending in the distance, a light-colored barrier between mountains and road, and the sky serving as a simple open background.

The camera continuously moves in the same direction ahead and to the side of the car, gradually approaching the nose. The front wheel, light assembly, and bumper occupy increasing proportions, while the tail gradually approaches or passes beyond the right edge. Nearby road seams pass diagonally. Basic lighting makes the hood, wheel arches, and door facets clear; light-colored strips and the small outer auxiliary-colored light area are visible. The vehicle continues at a steady speed. Do not substitute body scaling for camera approach; reproduction of car-shadow direction or narrow bright reflections is not required.

### [00:18.000–00:19.400] Hard cut to a slightly higher nose close-up, beginning to widen

Hard cut to a nearly frontal nose close-up, with the camera slightly higher than in the previous shot, showing the central hood ridge, both lights, three dark intake areas, and the spanning front splitter. Initially, the nose almost fills the image horizontally, while most of the roof and rear are cropped. Do not reproduce the hood badge.

The camera leads and slowly increases distance, keeping the nose as the subject while gradually allowing more windshield and road into the image. Preserve visible road seams without creating dense longitudinal surface texture. Hood facets, thick light covers, internal light cavities, intake mesh, and splitter edges retain clear layering; do not flatten intake areas into dark blocks with no detail.

### [00:19.400–00:21.300] Continuously enter a broad shaded area, widen and reveal traffic behind

No cut. The main car enters a broad shaded area spanning the road, with the hood, window areas, bumper, and grilles gradually darkening. Parts of the road and distant traffic in the background remain brighter, preserving dark-foreground and bright-background spatial layers. The body continues using the same light-gray matte material, without changing to the original paint hue. Express entry into the dark area with basic light blocking, not a full-screen fade, shutting off all ambient illumination, or adding a visible bridge or tunnel.

The camera continues leading, widening, and moving slightly sideways, allowing traffic behind and on the right into view: a nearby dark passenger car or SUV stays in the adjacent lane, while distant light-colored passenger cars and a boxy truck maintain driving spacing. The main subject's silhouette and intake-cavity boundaries remain discernible in the shaded area.

When darker, the long strip in the headlight on the left of the image briefly changes to amber orange, while the strip on the right remains pale white. Represent this through a simple color-block state change in the actually rendered material; emission illuminating the environment or producing a halo is not required. Orange belongs only to that light assembly; do not change both lights to red or recolor the whole car. The driver remains only a faint contour behind the dark glass.

### [00:21.300–00:22.000] Continuously exit the shaded area, finish in a front three-quarter medium shot

The main car continuously exits the shaded area, with the body, hood facets, intake mesh, and rims becoming brighter and discernible again. The left-side light strip returns to pale white, retaining the small outer auxiliary-colored area. The camera completes its widening and slight lateral adjustment, forming a centered front three-quarter medium shot, with the nose oriented toward frame left and a stretch of body, front and rear wheels, and rear wing visible on the right.

The main car is still driving, and the dark vehicle behind on the right and more distant traffic remain present without suddenly disappearing. Through the windshield, the facial contours of the driver wearing dark sunglasses, a dark upper body, and arms holding the steering wheel are faintly visible. Preserve palm-and-finger contact without adding character actions. Basic cast shadows and tire contact remain readable, and the background retains slopes, walls, tree canopies, and distant mountains. Frame 660 reaches this brighter centered front three-quarter ending state, then ends directly without a black screen or an extended freeze.

Output specification:
{"duration_seconds": 22.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 660}
