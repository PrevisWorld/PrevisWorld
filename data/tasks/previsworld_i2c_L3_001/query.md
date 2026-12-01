CASE_ID: youtube_v64sFPKGXfQ_i2v
Target level: L3

## 1. Target result

Independently complete an **L3 detailed-geometry clay model** 3D vehicle showcase video, including modeling, continuous animation, camera setup, inspection and repairs, and the final video. In an indoor showroom, a BMW two-door convertible sports car sits on a low circular turntable, with its fabric soft top fully closed and no people present throughout. The turntable smoothly rotates the entire car, presenting the initial rear three-quarter view, a direct rear view, a rear three-quarter view from the other side, and finally a nearly full side view with the front facing left and the rear facing right. The camera remains fixed throughout, in a single continuous shot. The formal target is the complete rendered final video for this task; there is no subsequent video processing or appearance-completion stage. Still frames, flat image cards, or basic geometric proxies must not be used as substitutes.

Preserve the vehicle's specific proportions, continuous body surfaces, panel boundaries, window and soft-top structure, light outlines, wheel-rim openings and brake components, as well as the raised diamond bands on the wall, turntable thickness, and support relationships. Use simple matte materials, stable auxiliary colors, and basic lighting to make this geometry legible. Do not reproduce original colors, paint highlights, fabric texture, wood grain, metal microsurfaces, or photorealistic cinematography, and do not simplify the scene into a few rounded boxes and solid disks.

Use Blender 4.5.3 LTS. **The Cycles engine must be used to render and finally export the clay model video**, and the entire 3D scene for the final video and the delivered project must use Cycles. Auxiliary colors must be applied to the Base Color of materials that actually participate in Cycles rendering, not merely to viewport display colors. Use stable auxiliary colors such as a gray-white body, slightly darker soft-top and glass regions, dark gray tires and fixed outer ring, and a lighter turntable and brake disks. Calipers, light interiors, and other components requiring differentiation may use a small number of matte auxiliary colors of different brightnesses. Color is used only to distinguish identity and structure, not to match the original colors in the input image.

Output is 1280x720 landscape, at one hundred percent output scale, constant 30 fps, with a duration of 17.8 seconds and a total of 534 frames. The project range is frame 1 through frame 534. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range. The last frame starts at 17.767 seconds, and the ending showcase state must be reached on that frame. Schedule actions in real seconds; do not change the encoding frame rate to alter the overall speed, stretch the duration, or repeat still frames to fill the duration.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare those materials, and do not read other cases, design observations, or additional scene descriptions. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and initial composition at 0 seconds; subsequent actions, photography, and timing are specified here. Representation granularity and appearance must follow the L3 requirements in this document. Do not use the input image to restore removed colors, textures, materials, or lighting effects. All output frames, including the first frame, must be actually rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, crop it for materials, or package it into the project.

Do not transcribe brands, trademarks, ordinary labels, or license plate text in the scene; retain only the carriers, thicknesses, grooves, and outlines explicitly required here. Ignore unrelated watermarks, account names, added subtitles, stickers, and other overlays. Do not model, texture, or composite them, or replace them with blank strips or color blocks used as covers. Unrelated text and red line overlay graphics in the input image must not appear in the final video; do not add camera movement or subject trajectories based on them in this case. Ignore sound, do not read or transcribe the audio track, do not infer additional visual facts from sound, and do not create dialogue, music, or sound effects. The final video has no audio track and no subtitles.

Use only procedural geometry and general-purpose tools, along with scripts, projects, and inspection records created during production for this case. Do not call external asset search, download, or generation services, and do not obtain external models, images, or supplementary visual references. Downloading color, normal, roughness, displacement, HDRI, environment maps, or material packs containing these resources from the internet is prohibited, as is obtaining them through webpage screenshots, caches, or third parties. Do not substitute textures or detailed materials for key structures. Save self-created resources and necessary caches with the project and record their sources.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete clay model video actually rendered through Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable, replayable project retaining the complete editable scene, animation, camera, simple matte materials, basic lighting, self-created resources, and necessary caches, without dependence on temporary files that may disappear.
- `scene_manifest.json`: Entity, shot, and event descriptions consistent with the final project and video.
- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the delivered scene, including the necessary animation, resource generation, and render/encoding orchestration, rather than isolated operations dependent on the current session.

Keep all temporary frames, previews, logs, and inspection records in `/workspace/work/`.

## 2. Reference roles

The sole input image determines the initial vehicle geometry, the scale relationship between the car and turntable, the layout of the diamond bands on the wall, camera perspective, and frame occupancy. This document determines the visible structures on the other side of the car, in the direct rear view, and in the final side view during the continuous showcase, as well as all action and photography requirements. Hidden structures neither shown in the input image nor explicitly specified here should be modeled only as reasonable geometric continuations; do not invent key interfaces, complex interiors, extra rooms, equipment, or new subjects.

The vehicle's persistent identity is `black_convertible`, the rotating platform is `silver_turntable`, the fixed outer ring is `turntable_rim`, the background diamond decorative wall is `diamond_wall`, and the foreground floor is `dark_floor`. These identifiers retain entity identity and do not require restoring the original colors or materials implied by their names. Each semantic entity may comprise multiple actual project objects. Parts must retain the same identity across time; do not mistake wheel rims, taillights, or doors newly revealed on the other side for newly added entities.

If the execution environment provides Blender MCP, the service name is blender. You may use `get_scene_info` to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used; choose according to the actual environment, without viewing sessions from other cases.

Choose the fastest effective inspection method for each issue: use numerical and animation-evaluation checks for dimensions, frame count, whether rotation is effective, the relative relationship between the car and platform, and tire support; use viewport, Workbench, or quick EEVEE previews to inspect silhouettes, composition, occlusion, part layering, and rotation direction. Quick previews cannot establish that the final Cycles clay model appearance has been confirmed. Before completion, inspect the initial state, direct rear view, rear three-quarter view from the other side, and final side view using the necessary Cycles sample renders from the final project. Confirm that the matte materials, auxiliary colors, basic lighting, body surfaces, internal wheel-rim structure, and contact relationships are legible, then formally render the complete video. Do not rerender the entire video after every local repair; not all previews are required to use Cycles.

Store previews and final frames separately. Inspection copies or temporary engine settings must not contaminate the delivered project, and the final video must not contain Workbench or EEVEE preview frames. Record the purpose, viewed time, scene version, engine, resolution, key quality settings, findings, and repairs for each inspection actually performed. Record numerical checks separately from visual checks. Images not viewed do not count as inspected. Do not repeat checks that provide no new information, and do not compute or verify hashes. Before final saving and rendering, restore Cycles and all formal specifications required in this document.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Verify the actual Blender version, formal Cycles engine, output dimensions, one hundred percent scale, frame rate, frame count, duration, actual rendering device, and execution evidence. Do not guess unknown hardware or unconfirmed items. Record the permitted scope of use of this query and the sole input image, sources of self-created resources, actual execution and encoding processes, and failures or limitations; do not write complete if unfinished.

Before delivery, reopen `scene.blend` and check the camera, animation evaluation, resources, and formal render settings. Fully decode `scene.mp4` and confirm H.264, yuv420p, 1280x720, constant 30 fps, 534 frames, 17.8 seconds, no audio track, and no unrelated overlay graphics, and verify that the source code can rebuild the project. Confirm against actual rendering records that the entire final video comes from Cycles, with no preview frames from other engines mixed in. Technical verification does not replace checks of geometry, composition, and continuous action, and the viewport cannot substitute for the final video.

`scene_manifest.json` needs only five main fields: `SCENE_TITLE` records the clay model scene title, `SCENE_SUMMARY` records a summary of the final scene and actions, `SHOT_PLAN` records the actual shot time intervals and camera, `ENTITY_MANIFEST` records the mapping between semantic entities and actual object names in the project, and `KEY_EVENTS` records key event times and contact and support relationships. The content should describe the actually implemented L3 clay model, not removed photorealistic reflections, textures, or photographic effects. Do not enter unverified "checks passed" conclusions or attach a separate appearance description in place of this document.

## 3. Must preserve

### Scene, count, and spatial relationships

The scene contains only one car, one circular display turntable, the background decorative wall, and the floor, with no people, other vehicles, personal props, or additional furnishings. The car is in the central region of the turntable, all four tires actually contact the rotating platform, and no part of the car extends beyond it. The wall is behind the car. The turntable and floor occupy the lower part of the frame, and the wall fills the rest of the background, with no outdoor scenery, windows, or ceiling visible.

The initial view is a full-vehicle rear three-quarter wide shot: the rear is on the left side of the frame and closer to the camera, while the front points right and away from the camera. The long near-side door and both front and rear wheel rims are visible. The vehicle occupies approximately seventy percent of the frame width, with the roof slightly above the middle of the frame and the underside and tires in the lower half; ample background wall remains visible. The circular turntable surface appears as a flattened ellipse in perspective, spanning almost the full frame width, with the front edge of the fixed outer ring near the bottom edge of the frame. The entire vehicle remains in frame throughout, without cropping the front, rear, tires, or soft top.

### Overall vehicle silhouette and panels

Preserve the low, wide-bodied, long-wheelbase BMW two-door convertible sports car form in the input image; do not make it an ordinary four-door sedan, a box-shaped body, or an open-top vehicle. The front is relatively long and low, with the hood gently descending toward the front. The cabin is compact, the windshield inclined, and the closed soft top forms a smooth, low arc. The rear luggage compartment is relatively short and wide, with full rear fenders. The wheels are relatively large with thin tire sidewalls, and the wheel arches sit close to the tires while retaining clearance. The front and rear bumpers, fenders, doors, side skirts, and trunk form continuous, complex surfaces; the vehicle must not be assembled from a few rounded blocks.

Use a gray-white matte material for the body and basic lighting to reveal curvature, concavities, and panel layering. Do not preserve black paint, studio-light highlights, environmental reflections, or cool-colored reflected light. Do not convert original reflections into white decals, surface bands, or emissive parts.

Preserve fine but legible panel seams, including the long door outlines, hood boundary, trunk boundary, bumper divisions, and wheel-arch edges; do not cut them into excessively wide, deep grooves. The side shoulder line extends from the front fender, past the door-handle area, to the rear fender. The middle and lower door panel tapers inward, forming a long, shallow concavity, with a low, outward-projecting side skirt along the bottom. On the rear fender of the initially visible side, retain the nearly square fuel-door seam with rounded corners. Retain only this observed location; do not duplicate the fuel door on the other side.

### Soft top, glass, and side components

The soft top remains fully closed throughout, using a slightly darker matte auxiliary color to distinguish it from the body. Preserve the low arc of the top surface, the descending curve at the rear sides, the junction line between its lower edge and the body, and visible seams; remove fine fabric texture. The rear window is horizontally elongated, rounded-cornered, and inclined, set into the rear of the soft top. Preserve its frame edges, glass thickness, and connection to the soft top; it is not a flat color block pasted onto a solid roof.

The front part of the side window is relatively long, and the rear part is a smaller curved side-window region, with a thin, narrow division between them. Use functionally simplified transparency and a darker, stable auxiliary color for the glass, retaining closed window surfaces, thickness, and front-to-back layering. Inside, show only indistinct cabin silhouettes; do not add people, clear interior details, or unsupported patterns. Realistic reflection, refraction, or tinted-glass appearance is not required, and closed windows must not be turned into holes to improve interior visibility.

A low, rounded door handle sits toward the rear above the door. Preserve its protruding thickness and gap from the door panel, and remove decorative bright edges. An exterior rearview mirror sits toward the front. Its housing and support must connect plausibly to the door and lower window edge, without floating. Preserve the housing outline and mirror-surface region; environmental imagery is not required.

Behind the front wheel and ahead of the door is a vertically elongated, narrow fender trim opening, wider at the top and tapering to a point below. Preserve the geometric layering of its recessed interior and edge bands, distinguishing them by brightness rather than reproducing bright metal trim. The side skirt extends along the underside of the car. Preserve its low, outward-projecting silhouette, remove fine surface texture, and do not add exaggerated aerodynamic wings.

### Direct rear view and rear details

The rear is wide and low. The upper edge of the trunk lid has a low, integrated upturned lip, not a separate high-mounted rear wing. Preserve the outline of the narrow horizontal light element near the top. The left and right taillights are wider at their outer ends and wrap onto the rear fenders, narrowing toward the center of the trunk. Preserve lens thickness, slender internal bands, and a few subdivisions, expressed with simple matte auxiliary colors. Do not make them solid rectangles, and realistic translucency, emission, or reflection is not required. Light states remain stable throughout, with no blinking, brake-light, or on/off events.

At the center of the trunk, preserve the circular emblem carrier and the shallow relief of its ring-shaped edge, removing the precise BMW logo pattern, original colors, and metallic sheen. On the right, preserve the size, position, and thin protrusion of the small performance emblem carrier, removing the tricolor diagonal pattern, M lettering, and other small characters.

The rear license plate is in the central recessed region below the two taillights. Preserve the horizontal rectangular plate surface, border, and thickness, distinguished with simple matte materials. Remove "SARCHIONE", "AUTO GALLERY", and all other license plate text and decoration, without adding a covering strip or a new plate panel.

On both sides of the rear bumper, preserve the vertical reflectors in the outer recesses, using stable auxiliary colors to show their positions and outlines. The lower diffuser retains its low central horizontal section, contoured sections on both sides, and actual thickness. There are four circular exhaust outlets, two on each side, at both ends of the lower bumper. Preserve the pipe openings, wall thickness, recessed interiors, and depth behind them, using dark inner surfaces for distinction. Do not substitute solid disks or reproduce metallic reflections. In the direct rear view, the relationships between the left and right rear tires, the two exhaust groups, license plate carrier, emblem carriers, and taillights are clear and nearly symmetrical.

### Tires, wheel rims, and brake components

All four wheels belong to the same car. Preserve the slender multi-spoke wheel rims with grouped, branching spokes. The rims have recessed depth, rim-edge thickness, actual openings between spokes, and internal layering; do not replace them with solid disks or a few thick rods. Preserve the small circular emblem carrier at the center, without reproducing the brand pattern or original colors. Both rims and spokes use simple matte materials; sharp highlights are not required.

The tires retain thin sidewalls, rounded shoulders, annular tire bodies, and legible main tread grooves. Remove dense fine patterns, small sidewall lettering, and microsurface appearance. Tire bottoms contact the platform naturally, without floating or penetrating it.

Behind the spokes, preserve circular brake disks, visible opening structure, and caliper outlines, without pursuing dense microholes or fine machining textures. Use stable auxiliary colors of different brightnesses for brake disks and calipers, ensuring that the brake components inside both near-side front and rear rims are distinguishable once the side view opens up.

The car is carried and rotated by the turntable, not driven under its own power. The wheels do not roll along the platform, spin independently at high speed, or change steering angle. The relative positions of the body, wheels, brake components, and soft top remain stable.

### Subsequently revealed opposite side and front edge

The other side continues plausibly along the same body, retaining one long door, a door handle and mirror housing of the same shape, closed side windows, the vertical front-fender trim opening, low side skirt, and matching front and rear wheel rims. Maintain corresponding wheel arches and shoulder surfaces; do not mirror-copy the fuel door visible only on the initial side.

In the final state, the front is on the left side of the frame, with the long hood and side of the front fender providing the main readable surfaces. At the front edge, reveal the narrow, slightly upswept headlight and its simplified internal structure, preserving the lens boundary and thickness. A vertical side reflector sits ahead of the front wheel, distinguished with an auxiliary color without reproducing the original amber color. Beneath the nose, preserve the intake edge and low lower lip. Do not rotate farther to a direct front view to display invisible areas, and do not invent complex hidden intake structures.

### Diamond decorative wall, turntable, and floor

The background wall retains a continuous, large-scale layout of nested diamond bands. Diamond centers and outward-expanding frames appear on the left, middle, and right of the image, with larger outer frames cropped by the top and side edges of the frame. Diagonal edges of adjacent groups intersect, forming a regular, dense rhythm of zigzag lines. Near the centers, retain vertical wall joins or slight faceting.

Band widths are relatively consistent, and the bands actually protrude from the wall, retaining flat faces, fine bevels, and clear angled joints. Use simple matte auxiliary colors of different brightnesses for the wall and bands, removing wood grain, original wood colors, and requirements for lighting-induced color changes. Do not turn the raised bands into flat diamond line art or remove them to leave a structureless background.

The turntable is a low circular structure. The rotating inner platform retains its circular boundary, thickness, main sector divisions, and visible seams, using a lighter matte auxiliary color. Remove fine anti-slip embossing, interlocking herringbone patterns, metallic reflections, and grain noise; do not substitute textures for platform divisions. The main sectors and seams rotate with the platform.

The fixed outer ring is a relatively wide annular structure. Preserve its segment seams, front thickness, and bottom edge, using dark gray matte material to distinguish it from the inner platform. Remove wear marks and small surface speckles. As the inner platform rotates, the fixed outer ring's seams, outer silhouette, and position remain stationary.

The foreground floor is a dark gray matte surface; do not add carpet or other floor coverings. Basic lighting creates sufficient light-and-dark layering to make tire contact, under-car space, and turntable thickness legible. Do not reproduce reflections of studio lights or the turntable on the floor, and matching the source-image shadows is not required.

### Photography and basic lighting

The camera is at body height or slightly above, looking nearly horizontally with a slight downward angle so the roof, trunk top, and turntable top are legible, without excessively exaggerated wide-angle perspective. Keep its position, orientation, focal length, and framing fixed. Do not translate, orbit, dolly, or zoom throughout, and do not substitute camera movement for vehicle rotation.

Use stable basic lighting to make the gray-white body's curvature, lighter and darker regions, wheel-rim openings, and raised wall bands clearly legible. Lights may be above and toward the front, and the light objects do not need to appear in frame. Studio-light reflection shapes, strong black-paint contrast, or showroom photography reproduction are not required. Keep the vehicle and background legible; depth of field, motion blur, volumetric effects, lens flares, and photorealistic shadows are not required.

## 4. Allowed reconstruction

You may use surface meshes created for this case, subdivision modeling, and procedural repeated structures to implement continuous body surfaces, panel seams, the soft top, glass boundaries, multi-spoke wheel rims, brake components, raised wall bands, and turntable divisions. Parts may be split for editability or use a reasonable animation parent-child structure, but the final geometry and motion must form one complete vehicle.

You may reconstruct necessary offscreen basic lighting and simple supports, complete occluded surfaces, and add reasonable geometry on the other side of the vehicle, provided this does not add visible new subjects or change the initial placement, vehicle proportions, background band layout, or turntable relationships constrained by the input image. Do not restore removed paint reflections, wood grain, fabric texture, metal embossing, brand patterns, or license plate text. Do not disguise the scene as 3D using an input-image plane, vehicle silhouette, texture projection, or scenic image cards.

The turntable rotates at a stable, slow, continuous speed, with the entire car moving in sync with the inner platform. There is no relative sliding between the car and platform, no suspension bouncing, drifting, or interpenetration. The fixed outer ring, wall, and floor do not rotate with the car. Do not open doors, windows, or the soft top, and do not add driving, light switching, people entering, smoke, or other undescribed events. Adjacent time intervals are simply stages of the showcase within the same shot, not shot cuts.

## 5. Shot plan and sound requirements

### [00:00.000–00:03.000] Initial rear three-quarter view opens toward the rear

Begin with the pose and composition constrained by the input image, with the rear on the left and the front facing right, the near-side door panel, fuel-door seam, and both wheel rims visible, and the soft top closed. The rotating inner platform immediately begins turning the vehicle at a slow, stable speed. The rear gradually turns toward the camera, the projected length of the initially visible side shortens, the relationship between the near-side rear wheel and the rear progressively opens up, and the front wheel and front become more occluded by the body.

The left and right taillights, central license plate carrier region, and four exhaust outlets become increasingly easy to see together. Body surfaces and panel boundaries remain legible as orientation changes, without moving reflections. The inner platform's main sectors and seams change orientation as they rotate; the wall, fixed outer ring, floor, and camera remain completely stationary.

### [00:03.000–00:05.500] Approaching the direct rear view

Continue rotating in the same direction with the same smooth motion, without pausing or cutting. The visible vehicle width gradually narrows, the rear bumper and trunk turn toward a nearly frontal rear view, and the initial side door and front wheel recede behind the rear silhouette. The two exhaust groups and both rear tires gradually form a nearly symmetrical relationship, both vertical side reflectors become visible, and the rear window changes from a narrow oblique shape to a more centered horizontal rounded-corner shape.

The rear license plate carrier, central circular emblem carrier, and small performance emblem carrier on the right face the camera more directly. Taillight outlines and internal band divisions remain stable, with no brake-light, blinking, or on/off events.

### [00:05.500–00:06.300] Centered direct rear showcase and continuous passage through it

At approximately 6 seconds, reach the centered state with the rear nearly facing the camera directly. The rear of the vehicle is centered, and the relationships between the left and right rear tires, left and right taillights, four exhaust outlets, central license plate carrier, trunk emblem carriers, low lip, and rear window are fully legible. Most of the original side is occluded, and only small portions of the two rearview mirrors are visible on either side of the cabin.

Maintain rotation without freezing or dwelling in the direct rear view. After passing this state, the other side begins to appear from the left side of the frame. The thickness, recesses, and divisions of the rear bumper and diffuser remain legible, tire contact with the turntable remains unchanged, and reflection changes must not introduce additional action.

### [00:06.300–00:10.000] Rear three-quarter view from the other side develops

The turntable continues rotating in the same direction. The rear gradually opens toward the right side of the frame, the front turns left, and the side windows, mirror housing, long door, and front and rear wheels on the other side become visible in sequence. The rear license plate carrier and exhaust outlets shift from a direct view to an oblique view, with the far-side exhaust group increasingly affected by bumper perspective and occlusion. The outer end of the near-side taillight, rear-fender curvature, and wheel arch become more prominent.

The visible area of the other-side door and front fender gradually increases, and the front wheel emerges from behind body occlusion. The inner platform's sectors and seams continue rotating in sync with the car, while the fixed outer ring's seams remain in their original positions. Keep the entire vehicle in frame; do not move the camera to follow the rear as it shifts right.

### [00:10.000–00:14.000] Side view gradually opens up

The vehicle enters a clear full-vehicle rear three-quarter view from the other side, with the front on the left and rear on the right. The projected lengths of the door and hood increase, while the visible area of the rear-facing surfaces continues to decrease. Both near-side front and rear multi-spoke wheel rims, brake disks, and calipers distinguished by auxiliary color become clearly visible. The vertical front-fender trim opening, door handle, side skirt, and lower door-panel concavity become the main details.

The soft top and side windows remain closed. As the viewing angle changes, the rear window gradually narrows and recedes toward the rear. Make the door panel, shoulder line, and rear fender legible through actual surfaces and stable basic lighting. Do not show studio-light reflections sweeping horizontally or add strips or blocks fixed to the door. The camera position and lighting setup do not change.

### [00:14.000–00:17.800] Ending in a nearly complete side view

Continue rotating slowly toward a nearly complete side view, with the front facing left and the rear facing right. The entire vehicle spans most of the frame width, occupying a little over eighty percent, while retaining margins at both ends. Both near-side wheel rims open up fully in the side view. The door outline, long low hood, windshield and soft-top arc, compact rear compartment, and full rear fender form a clear side silhouette.

At the left end, the front edge gradually reveals the narrow headlight, vertical side reflector, and lower intake edge. At the right end, only a small amount of the rear-facing surfaces remains visible, and the visible areas of the license plate carrier and four exhaust outlets decrease as they turn into a side view. Do not additionally show a direct front view or let the car drive off the turntable. The last valid output frame reaches the complete-vehicle showcase state in a near-side view, with the soft top closed and tires contacting the platform. The wall, floor, outer ring, and camera remain completely fixed, with no added ending pause or repeated still frames.

The entire video is silent, with no dialogue, music, sound effects, subtitles, or unrelated overlay identifiers.

Output specification:
{"duration_seconds": 17.8, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 534}
