CASE_ID: youtube_q4qlnSi2m7Q_i2v

## 1. Target result

Independently produce an **L3 detailed-geometry clay model 3D animation** of an off-road climb out of a muddy ditch in a leafless forest: an open tube-frame off-road vehicle, distinguished by a blue auxiliary color and carrying the only visible driver, climbs a steep dirt slope from a shallow muddy ditch in the foreground with its nose held high. All four large tires rotate continuously and dig into the soil, while the suspension moves independently over the uneven ground on both sides. A UTV distinguished by local red panels remains parked behind the trees at the crest, another dark UTV travels leftward in the distance, and a dark UTV with green auxiliary-color regions on its sides subsequently enters from the right and passes leftward along the road at the crest. The entire video is a single shot, maintaining a slightly upward view from the same position beside the ditch, with slight handheld-style framing adjustments.

Complete editable detailed geometry, articulated driver animation, vehicle motion and suspension, simple matte materials, basic lighting, a camera, geometric soil spray effects, and the necessary checks and repairs. Preserve the frame and mechanical components, deep tire treads, terrain cross-sections, vegetation silhouettes, palm and finger structure, and continuous contact relationships; do not reduce them to a few boxes, cylinders, and an unarticulated human figure, and do not pursue the colors, textures, materials, or photographic effects of a photorealistic example. This production render is the final video; there is no subsequent video processing to make up for missing geometry or motion.

Use **Blender 4.5.3 LTS**. **Cycles must be used to render and finally export the clay model video, and the entire 3D scene for the final video and the delivered project must use Cycles.** Output at 1280x720, one hundred percent output scale, constant 30 fps, 3.8 seconds, totaling 114 frames, with the project range set to frames 1 through 114. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid project range. The last frame begins at 113/30 seconds, approximately 3.767 seconds, and the required ending state must be reached in the last frame. Do not change the overall speed, stretch the action, or merely change the encoding frame rate.

Do not reproduce ordinary brands, text, decals, or nonfunctional decorative graphics in the scene, and do not guess illegible characters. Preserve the actual thickness and contours of the components bearing the original panels, signs, or markings; do not add blank strips or extra objects to cover them. Ignore unrelated overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers: do not model, texture, or composite them, or create replacement occluders. Ignore sound, do not infer off-screen events from sound, and do not produce dialogue, music, or sound effects. The final video must have no audio track.

Use only procedural geometry and general-purpose tools. Do not read other cases, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading textures from the internet is prohibited, including color, normal, roughness, displacement maps, HDRIs, environment maps, and textured material packs; do not obtain them indirectly through webpage screenshots, caches, or third-party services. Key structures must be implemented with geometry, not replaced with textures or detailed materials. Scripts, projects, and inspection records written during production of this case may be used; save necessary self-made resources and animation caches with the project and record their sources.

Deliver in `/workspace/exports/`:

- `scene.mp4`: a 114-frame video fully rendered using Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: a reopenable project retaining the production scene, animation, simple matte materials, basic lighting, camera, and necessary self-made resources and caches, without dependencies on temporary files that no longer exist.
- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene.
- `scene_manifest.json`: valid JSON containing five main fields. SCENE_TITLE records the title, SCENE_SUMMARY records a summary of the clay model scene and actions actually implemented, SHOT_PLAN records the actual shot time intervals and camera, ENTITY_MANIFEST records the mapping between entities and real object names in the project, and KEY_EVENTS records key event times and contact and support relationships. The contents must match the final project and video. There is no need to record deleted textures, reflections, or photographic effects, and do not enter unverified "passed" conclusions.

Place previews, temporary frames, and inspection records in `/workspace/work/`.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not read, seek, or request to view, retain, or compare against those materials, and do not request design observations, other cases, additional scene descriptions, or supplementary visual references. Reading scripts, scenes, resources, renders, and inspection records generated during production of this case is allowed. The actual working-directory mapping is supplied by the execution context.

The input image constrains the subject, entity count, geometric proportions, relative positions, poses, and initial composition at 0 seconds; subsequent action, photography, and timing are specified by this document. Representation granularity and appearance must follow the L3 requirements of this query. Do not restore precise colors, textures, materials, lighting, or decoration removed at this level on the basis of the input image. **All output frames, including the first frame, must actually be rendered from the 3D scene; the input image must not be used as a texture, background, projection, or compositing input, or packed into the project.** Do not substitute a static image for animation.

The first frame should retain the image's layout: the main vehicle is below and slightly left of center, its nose points uphill and away from the camera, and the lower tires are partly cropped by the bottom edge of the frame. The thick trunks at the crest, the parked UTV behind the trees, the erosion gully on the right, and the distant road should have corresponding projected positions and occlusions. The equal-width black side margins in the input image are part of the framing proportions, not scene entities. Preserve this framing relationship, which may be achieved through output-frame settings for the self-rendered image. Do not use input-image content as a compositing source, and do not use black margins to conceal scene areas that should be reconstructed.

For unseen backs and interiors, create only reasonable geometric continuations needed for visible structure and motion; do not invent important interfaces, additional subjects, or complex hidden structures. Do not turn the driver's head type, the specific function of visible mechanical assemblies, or the presence of people in background vehicles into definite facts for modeling convenience.

## 3. Must preserve

### Site, terrain, and vegetation

The scene is a muddy ditch and dirt slope in a deciduous forest, not a desert, lawn, or level racecourse. The lowest foreground contains shallow muddy water and wet silt, with distinctly raised dirt walls forming the ditch banks. Represent the muddy water with simple matte liquid-surface geometry, preserving its visible extent, the low-lying water level, the bank interface, and low-level disturbances as the vehicle passes; realistic reflection or refraction is not required.

The central climbing face is steep, uneven, and broken. Preserve longitudinal wheel ruts, loose soil clods, locally exposed dirt-wall cross-sections, and their connection to the gentler ground at the crest. Do not make the terrain on both sides into a single smooth sloping slab. Terrain undulations and cross-sections must be sufficient to create real wheel contact, height differences, occlusions, and suspension travel.

A deeper erosion gully lies at center-right, extending from beside the main vehicle toward the upper right. Preserve its irregular opening, projecting dirt lip, collapsed gaps, and depth layers below the surrounding ground. The main vehicle climbs along the relatively narrow central strip, with its right tires close to the deep gully edge; the left and right tires are not always at the same height. The wheels must contact the actual slope surface: do not leave the entire vehicle floating or allow tires to pass through the dirt lip or gully wall.

Retain patches of fallen leaf flakes, thin twigs, sparse dry grass, and dead stems across the ground, summarized with a limited amount of solid geometry at different scales; individual fine leaves or dense surface textures are not required. A long, thin, forked branch lies across the left side of the slope; another thicker dead diagonal branch extends down-left from near the trees at the crest. Both branches remain fixed to the terrain and do not move with the vehicle. Sparse upright thin grass stems and small shrubs stand along the right slope edge, with a few dry leaves or seed heads on some dead branch tips; preserve their main clump shapes and silhouettes. Soil clods, fallen leaf flakes, and dry grass stems should have different geometric scales; do not cover the entire surface with a single uniform noise pattern.

A group of closely spaced thick trunks stands slightly left of center at the crest. Preserve variations in thickness, branching silhouettes, root shapes, surrounding fallen leaves and dry grass clumps, and uneven earth mounds; do not reproduce fine bark texture. The thick trunks conceal much of the parked UTV and serve as a stable reference to the left of the main vehicle's uphill endpoint.

Retain dense but unevenly distributed leafless thin trees, shrubs, and more distant forest layers in the background. Establish depth through solid trunks, main branches, and variations in density, without requiring every fine twig. A simple sky background is exposed at the top. A dirt road extends laterally along the crest, more clearly visible on the right; retain its spatial connection to the slope opening and background vehicle routes. Distinguish near and far forest through scale, occlusion, and simple auxiliary colors, not by replacing geometry with depth-of-field blur or realistic volumetric dust haze.

### Main tube-frame off-road vehicle

The same long, narrow, open, high-clearance four-wheel tube-frame vehicle appears throughout, distinguished by a stable blue auxiliary color. Its nose points toward the crest, and the camera mainly sees its downhill-facing end, cockpit, and extensive exposed undercarriage. In the first frame, the body pitches sharply upward, with the front wheels high and rear wheels low, visually close to standing upright, but it must not become a completely vertical rigid column.

Preserve the small body panels with curved thickness, narrow cockpit, and rounded front cowling. The uphill-end cowling is relatively high, with a dark central recess; the downhill end has a broad, flat transverse panel with rounded corners. Use the same blue auxiliary color for the panels. Do not reproduce small decorative edge markings, decals, or text, and do not add masking strips.

Circular-section tubes connect the cockpit sides and outer edges. Distinguish components using long tubes in a light-gray auxiliary color and cross tubes in a blue auxiliary color, preserving real thicknesses, connection points, and continuous structure. A slanted rectangular frame outline is visible at the top, with a crossbar spanning above the driver; the side tube frame continuously connects the front and rear chassis. Do not draw the tubes as lines pasted onto the body. The cockpit has no fully enclosed doors or large glass windows; do not add these components.

The end facing the camera has a clearly exposed mechanical assembly, with a housing resembling a vertical block with rounded corners. Preserve visible protrusions, openings or recesses, and surrounding tubing, without reproducing nonfunctional surface graphics. Below and on both sides, retain long struts, triangular connection relationships, axles, and the more bulbous housing at the center of the axle. Reconstruct only visible structure; do not turn uncertain functions into new complex devices.

The spring dampers are slender. Preserve recognizable helical springs, inner rods, and their connections to the frame and wheel ends; do not replace them with single solid columns. Compression and extension must actually change the lengths and positions of the corresponding components in the animation.

All four tires are very large, with a track width clearly wider than the cockpit and tall sidewalls. Use a dark-gray matte auxiliary color for the tires, preserving the rims, bulging sidewall contours, and sparse but very deep, clearly directional large diagonal chevron mud-tread blocks. Do not replace them with the small, dense tread of ordinary road tires. Preserve the long exposed frame span between the front and rear wheels. The wheels must truly rotate, with rims, sidewalls, and tread blocks rotating consistently together; tread blocks passing through the contact points must correspond to soil-digging events. Remove rubber appearance, paint reflections, metallic sheen, and fine mud textures.

Keep the frame, mechanical housings, tubing, and tires readable through stable matte auxiliary colors and basic lighting; matching the original footage's brightness and reflections is not required. Do not add unsupported light strips, license plates, armor, decorative screws, or racing decals.

### Driver

Only one visible driver appears, seated in the main vehicle's central seat, reclining with the tilted seat inside the tube frame. The head has a dark, nearly round silhouette, without a definite distinction between short hair and dark headgear. Do not add a conspicuous new helmet, complex equipment, or a distinctive hairstyle. Preserve a reasonable human head shape, with only a simple facial contour appropriate to its visibility; do not add clear expressions or exaggerated facial features.

Use a light matte auxiliary color for upper-body clothing and a darker auxiliary color for the lower body, preserving clothing volume, layers, and main folds, without requiring the original color scheme or fabric texture. Do not represent the driver as a single unarticulated proxy block: preserve reasonable structure for the head, torso, upper arms, forearms, palms, thumbs, remaining fingers, and legs.

The arms extend toward the forward control position inside the vehicle, with neither hand holding an object; maintain palm orientation, wrist angles, and naturally bent fingers. Do not invent unconfirmed control structures or gripping actions. Keep the legs inside the cockpit, not extending out of the vehicle. Maintain continuous support between the body and seat. The shoulders, elbows, wrists, and head make slight coordinated adjustments with the vehicle's jolts; the arms maintain their operating posture without passing through the tube frame, exaggerated waving, standing up, or leaving the seat.

### Three background UTVs

There are three background vehicles, making four vehicles including the main vehicle. Do not add a fourth background vehicle or any other identifiable people. Each background vehicle retains a continuous identity; do not count edge fragments, parts revealed after occlusion, or the same vehicle at different times as new vehicles.

- **Red-section UTV**: the red-and-black UTV parked behind the trees, positioned behind and slightly left of the thick trunks at the crest. Preserve its roof, roll cage, dark body, local red auxiliary-color side panels, and coarse-tread tires; the remaining parts stay obscured by trunks, diagonal branches, and dry grass. Its position does not change, and trees must not be moved to display the whole vehicle.
- **Dark UTV**: a short-nosed off-road vehicle using a dark-gray matte auxiliary color, with a flat roof, open frame, side openings, and four large tires. The small roof and frame outlines at the extreme left edge of the initial composition belong to this vehicle. It is briefly obscured by the frame edge and geometric dust, then becomes more fully visible on the left side of the crest and drives leftward. Do not add another vehicle to explain edge fragments or show an unsupported off-screen out-and-back route.
- **Green-section UTV**: the existing dark UTV with green side graphics, whose visible side is longer than that of the dark UTV. Preserve its open cabin frame below the roof, side panels, and large tires. Use a dark-gray matte auxiliary color for the main body and a few broad green auxiliary-color blocks on the sides to maintain identity and lateral divisions, without reproducing finely outlined patterns, characters, or lettering. It enters from the right, facing left, and travels leftward along the road at the crest, always in the more distant space behind the main vehicle. Retain only visible seats and structural layers inside the cabin; do not add a clearly visible driver or passengers.

### Materials, basic lighting, and geometric effects

Use an L3 clay model presentation throughout: simple matte materials, stable auxiliary colors, and basic lighting. The main vehicle's blue, the parked vehicle's local red, and the moving vehicle's green sides serve only to distinguish identities. Use a limited set of neutral auxiliary colors for terrain, tires, trees, tube frames, and clothing to establish component layers; the exact input-image color scheme is not required.

Auxiliary colors must be assigned to the actual material Base Color used for Cycles rendering, not merely to viewport display colors. Use basic lighting to make terrain cross-sections, layers inside the ditch, exposed undercarriage, and component occlusions readable. Do not reproduce subtle natural-light variations, original-footage shadows, thin sky clouds, metal reflections, muddy-water gloss, depth of field, motion blur, or photographic imperfections. Do not add sunset lighting, dramatic backlighting, or colored lights.

Represent action-related soil churning, flying soil, and dust using visible soil clods, sparse particles, and simplified layered thin surfaces or blocks, preserving emission positions, movement directions, spread, falling back, and necessary occlusions. Realistic volumetric scattering or dense microparticles are unnecessary; do not remove the relationship in which dust temporarily obscures tires, dirt walls, or background vehicles.

## 4. Allowed reconstruction

Use detailed procedural geometry to reconstruct terrain, wheel ruts, cross-sections, fallen-leaf clusters, branches and trunks, tire treads, frame, mechanical assemblies, and suspension. Reasonable continuations of unseen backs are allowed as needed for structure and motion, but do not invent complex hidden structures. Animation and necessary simulation must be bakeable or explicitly reconstructable from source code, not dependent solely on temporary state in the current session.

Soil spray originates at the actual tire contact points and includes soil churning close to the ground, small ejected soil particles, and simplified dust layers spreading backward and downward, then falling, dispersing, or dissipating. When tire positions and orientations change, emission positions and directions must change accordingly. Do not replace this with a fixed smoke column or a cloud that always follows the body. At the beginning, retain only a small amount of low-level mud disturbance near the muddy water, which may be expressed with local liquid-surface undulation and a few geometric mud droplets. Do not add fountain-like large splashes; realistic fluid materials are not required.

The vehicle's uphill path, pitch changes, side-to-side roll, tire rotation, and suspension compression must be coordinated. Joints, constraints, procedural controls, or baked animation may be used, but do not substitute whole-object translation and scaling for real driving. Tire support must be driven by actual terrain heights and gully-edge relationships, and the driver's position relative to the seat and tube frame must remain coordinated to avoid body or arm intersections.

The camera's shooting distance remains essentially unchanged, with no dolly movement, orbit around the vehicle, or cuts. The main vehicle becomes smaller in the frame primarily because it moves away toward the crest; do not scale the model or use sudden zooms to fake this recession. Achieve handheld-style adjustments through small camera orientation changes and slight drift; do not move the terrain, trees, or background vehicles as a substitute for camera movement.

If the execution environment provides Blender MCP (service name blender), get_scene_info may be used to query this case's scene, execute_blender_code to create or modify the scene, animation, materials, and camera, and get_viewport_screenshot to assist with viewport inspection; full names, prefixes, and parameters are governed by their runtime definitions. Blender CLI and FFmpeg may also be used.

Use the fastest effective inspection method for each purpose: numerical and animation-evaluation checks for specifications, animation taking effect, tire contact, suspension travel, and seat support; viewport or Workbench checks for detailed silhouettes, composition, occlusion, and motion; EEVEE may assist with checking color blocks and basic lighting trends. Inspect the first frame, key states of each action phase and adjacent phase boundaries, and the final state in which the vehicle has not fully reached the top. After a focused repair pass, use necessary representative Cycles frames from the final project to confirm matte materials, auxiliary colors, basic lighting, muddy-water boundaries, geometric dust, and overall geometric readability.

Not all previews need to use Cycles, and the entire video need not be rerendered after every change. Fast previews do not establish that the final Cycles appearance has been confirmed; the viewport cannot replace the final video, and the production video must not contain preview frames from other engines. Restore Cycles and all production specifications in this document before final saving and rendering.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. For every inspection, truthfully record its purpose, viewed times, scene version, engine, resolution and quality settings, findings, and repairs; record numerical checks separately from visual checks. There is no fixed maximum number of rounds. Do not repeat inspections that provide no new information, and do not calculate or verify hashes.

Before completion, reopen the final project and verify the actual Blender version, Cycles settings, dimensions, output scale, frame rate, animation, and self-made resources. Fully decode the video and check H.264, yuv420p, no audio track, 114 frames, timestamps, and a 3.8-second duration, and use actual render records to confirm that the final video contains no preview frames from other engines. Record actual hardware, execution, and rendering evidence; do not treat saved GPU settings as proof that a GPU was actually used. Truthfully state incomplete, failed, or unconfirmed items.

## 5. Shot plan and sound requirements

The entire video contains only one continuous shot. The camera is beside the ditch at approximately human eye height, looking slightly upward at the slope. It begins in a medium-wide shot, with the main vehicle below and slightly left of center and the crest trunks above and slightly left of center. Subsequently, make only slight upward framing adjustments with small handheld-style drift to keep the climbing vehicle readable; the final section becomes more stable, revealing more sky and the road at the crest. The following segments are action phases within the same shot, not cuts.

### [00:00.000–00:00.600] Steep-slope start and tires digging into soil

Begin in the pose constrained by the input image: the main vehicle's front wheels are already high on the dirt slope, its rear wheels are near the shallow muddy water at the bottom of the ditch, and the body is pitched sharply upward, with part of the downhill rear wheels beyond the bottom edge of the frame. The vehicle travels upward along the central climbing strip, away from the camera; the front wheels continue seeking higher contact surfaces, while the rear wheels rotate and begin visibly digging into the soil.

The body makes brief vertical jolts and slight side-to-side rocking movements; the four wheels' suspension must not compress and extend in sync. The driver remains reclined against the seat, with the head and upper body moving slightly with the vibration and the shoulders, elbows, and wrists adjusting in coordination, while both hands maintain the forward operating posture inside the vehicle. Low-level soil disturbance appears beneath the tires, with geometric soil fragments thrown downhill; only a small amount of low-level disturbance occurs near the muddy water.

The red-section UTV remains parked and obscured by the thick trunks. Retain only a tiny cropped silhouette of the dark UTV at the extreme left edge, without emphasizing it as a new subject. The camera remains essentially still.

### [00:00.600–00:01.800] Rear wheels leave the ditch bottom as the vehicle continues climbing

The main vehicle climbs continuously to the middle of the slope, with the rear wheels gradually leaving the lowest muddy-water area and all four wheels and the long axles entering the frame more fully. The nose remains high, but as the front wheels enter the gentler upper ground, the body's pitch begins to ease gradually rather than suddenly leveling out.

The left and right wheels contact ruts at different heights, producing slight frame roll, with the spring dampers alternately compressing and extending in response to height differences. Rotation of the large tread blocks remains readable. The rear wheels continuously throw geometric soil particles and simplified dust layers backward and downward, leaving two relatively clear disturbed strips on the slope; represent these strips through soil-clod displacement within the ruts and shallow geometric changes, not texture painting.

The driver maintains seat support inside the cockpit, with secondary body motion consistent with undercarriage movement, while palms, fingers, and arms maintain the operating posture. The red-section UTV and the trees at the crest remain fixed. The dark UTV does not yet form a clear, complete silhouette.

The camera remains nearly stationary in the first half, then begins extremely slight handheld-style drift and upward framing adjustment in the second half, without changing shooting distance or zooming.

### [00:01.800–00:02.450] Approaching the slope opening to the right of the trees as the left background vehicle becomes visible

The main vehicle continues upward to the lower right of the thick trunks, with its front wheels approaching the crest edge while the rear wheels remain on the steep climbing strip. After slight rocking and bouncing, the vehicle regains tire support. Its right tires remain close to the erosion gully and must not pass through the dirt lip or slide sideways into the trunks.

The main vehicle gradually recedes, becoming naturally smaller in the frame; the exposed mechanical assembly facing the camera, blue auxiliary-color downhill-end panel, and two rear wheels remain clear. Geometric flying soil continues, but more of it falls along the ruts. Simplified dust layers briefly partially obscure the low tires and dirt wall; do not express this through motion blur or depth of field.

The dark UTV becomes clear to the left of the thick trunks at the crest and moves slowly leftward along the distant road. Its body and roof pass through the simplified dust layer's occlusion area, maintaining a separate identity from the stationary red-section UTV.

The camera adjusts slightly upward, increasing the visible sky and crest road while retaining the central climbing route. At the end of this segment, the front of the green-section UTV begins to appear at the extreme right edge.

### [00:02.450–00:03.200] Green-section UTV enters from the right as the main vehicle's front wheels cross onto higher ground

The main vehicle's front wheels enter the higher, gentler ground at the slope opening one after the other, while the rear wheels continue climbing along the ruts. The body's upward pitch decreases further, but it remains clearly in an uphill posture. The left and right suspension continue moving asymmetrically, with particularly noticeable vertical travel as the right tires pass over the gully-edge height difference. The body makes only small directional corrections required by the route and does not drive to the left of the trees.

The green-section UTV gradually enters fully from the right and travels leftward along the crest road, retaining its roof, dark side panels, and broad green auxiliary-color regions. It remains behind the main vehicle, does not collide with it, and does not descend to join the climb. Its tires raise a simplified dust layer spreading along the road; the dust originates at road contact points and is not fixed to the entire vehicle.

The dark UTV continues leftward, gradually approaching the left edge; the red-section UTV remains stationary behind the trees. The camera completes its main upward composition adjustment, with slight drift diminishing and no cuts or obvious push-in or pull-out.

### [00:03.200–00:03.800] Main vehicle reaches the slope opening to the right of the trees, ending without fully reaching the top

The main vehicle climbs a short distance farther to reach the slope opening on the right side of the thick trunks. Its front wheels are near the upper ground, while the rear wheels remain on the slope and in the ruts; in particular, the relationship between the right rear wheel and the deeper gully edge remains readable. The vehicle is not in a state where all four wheels have already driven steadily onto a level road, and it does not proceed into driving along the crest.

The body continues to show slight suspension movement and upward traction, with the driver maintaining support within the seat. Tire-thrown soil gradually weakens rather than stopping abruptly, residual simplified dust layers disperse, and small soil clods fall into the ditch. The main vehicle is near the central slope opening in the frame, smaller and higher than at the start, with the crest road and sky occupying more of the image.

The green-section UTV travels leftward to slightly right of center, farther behind the main vehicle. It may be partially occluded by the main vehicle, trunks, and thin shrubs, but its green side auxiliary-color regions remain identifiable. The dark UTV approaches or gradually exits the left edge rather than disappearing without cause; the red-section UTV remains obscured by the crest trees and does not change position.

The camera is essentially stable in the final section, maintaining continuous on-site framing, with no fade-out or freeze-frame padding. The ending state in which the vehicle has not fully reached the top must be reached in the last frame.

Sound requirements: the entire video is silent, with no dialogue, music, sound effects, or added subtitles.

Output specification:
{"duration_seconds": 3.8, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 114}
