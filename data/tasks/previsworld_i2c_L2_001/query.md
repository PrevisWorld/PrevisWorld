CASE_ID: youtube_v64sFPKGXfQ_i2v  
Target level: L2 basic geometric proxy clay model

## 1. Target result

Independently complete a three-dimensional vehicle proxy showcase video: in an indoor showroom, a rough proxy of a low, wide, long-wheelbase two-door convertible sits on a circular turntable, with its soft top closed throughout and no people at any time. The inner platform smoothly rotates the entire vehicle, showing the initial rear three-quarter view, the direct rear view, the opposite rear three-quarter view, and finally a nearly complete side view with the front facing left and the rear facing right. The camera remains fixed throughout, in a single continuous shot. The formal target is the complete rendered final video for this task; there is no subsequent video post-production stage.

Build the vehicle and environment from boxes, ellipsoids, cylinders, thin plates, and a small number of simple sloped surfaces, preserving subject counts, rough proportions, positions, orientations, support, occlusion, the rotation process, and composition, without reproducing the detailed appearance of the example. Do not restore detailed body surfaces, panel seams, wheel spokes, brakes, tire tread, logos, text, fabric textures, wood grain, embossed metal patterns, or other decoration because of the input image, close views, visual appeal, or a desire to make it "more realistic."

Use Blender 4.5.3 LTS. **The clay model video must be rendered and finally exported using the Cycles engine**, and all three-dimensional scenes for the final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting. Colors must be written to the Base Color of materials actually used in Cycles rendering, not just set as viewport display colors. Matching the original vehicle colors, realistic metal, reflections and refractions, complex textures, depth of field, motion blur, or studio reflections is not required.

Output in 1280x720 landscape format, at one hundred percent output scale, constant 30 fps, with a duration of 17.8 seconds and a total of 534 frames. The project frame range is frame 1 through frame 534. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range. The last frame starts at 17.767 seconds, and the ending display state must be reached on that frame. Schedule actions in real seconds. Do not change the overall speed by modifying the encoding frame rate, stretch the duration, or repeat still frames to fill time.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and initial composition at 0 seconds; subsequent action, photography, and timing are specified by this document. Representation granularity and appearance must follow this query's L2 requirements. Do not restore colors, textures, materials, lighting, or fine geometry removed at this level based on the input image. All output frames, including the first frame, must actually be rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, crop it for use in materials, or pack it into the project.

Use only procedural geometry and general-purpose tools. Do not read other cases or supplementary visual references, or obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services. Downloading color, normal, roughness, displacement, HDRI, environment maps, and material packs is prohibited, as is circumventing this restriction through screenshots, caches, or third parties. Scripts, projects, and inspection records created during production of this case may be used.

Remove logos, license plate text, and purely decorative patterns. Ignore platform watermarks, account names, added subtitles, stickers, and other irrelevant overlays. Do not model, texture, or composite them, or replace them with blank strips or color blocks that cover them. Any red lines in the input image are not entities, textures, or vehicle routes, must not appear in any rendered frame, and must not be used as a basis for adding camera movement. Ignore sound. Do not read or transcribe audio tracks, or infer visual facts from sound. The final video must have no audio track and no subtitles.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable, replayable project retaining the complete editable proxy scene, animation, camera, materials, lights, and necessary self-created resources, without dependence on temporary files that may disappear.
- `scene_manifest.json`: Entity, shot, and event descriptions consistent with the final project and video.
- `generated.py`: Complete Blender Python source code that can run independently and rebuild the delivered scene, including proxy geometry, animation, resource generation, and render/encoding orchestration, rather than isolated operations dependent on the current session.

Store all temporary frames, previews, logs, and inspection records in `/workspace/work/`.

## 2. Reference roles

The sole input image determines the initial rough vehicle volumes, the scale relationship between the vehicle and turntable, the spatial occupancy of the background wall and floor, the camera perspective, and frame coverage. This document specifies the continuous rotation, subsequent visibility relationships, and final state. Do not reproduce body details, diamond-pattern wooden strips on the wall, textures, or reflections in the input image that serve appearance alone. Hidden portions that are neither shown nor explicitly specified here should only continue the rough geometry; do not invent key interfaces, additional rooms, equipment, or new subjects.

Preserve the following persistent semantic identities. The names are only for object correspondence and do not require restoring the original colors or materials implied by the names:

| Semantic entity | L2 proxy and role |
| --- | --- |
| `black_convertible` | A complete vehicle proxy composed of a low, long body block, a long sloped front-compartment block, a short rear-compartment block, a compact enclosed cabin, a closed rough soft-top volume, and four wheel cylinders; attached locator blocks move with the same vehicle. |
| `silver_turntable` | A low cylindrical rotating inner platform supporting the entire vehicle; a small number of coarse sector panels and their boundaries may express the original platform divisions rotating with the platform. |
| `turntable_rim` | A fixed coarse outer ring, preserving its width, front-edge thickness, and the boundary between the inner and outer rings, without rotating with the inner platform. |
| `diamond_wall` | A large background wall plane or thick wall block, preserving background occupancy and occlusion extent, without diamond-pattern wooden strips, wood grain, or decorative joins. |
| `dark_floor` | A continuous floor plane around the turntable and in the foreground, providing turntable support and the lower composition. |

Each semantic entity may consist of multiple actual project objects. Wheels or attached blocks newly revealed on the opposite side still belong to the original vehicle and do not count as an additional vehicle. Use neutral matte materials and a small number of stable auxiliary colors to distinguish the vehicle, tires, window panels, turntable, and environment; matching the input image's original colors is not required.

If the execution environment provides Blender MCP, its service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, and `get_viewport_screenshot` to assist viewing; full names, prefixes, and parameters are subject to runtime definitions. Blender CLI and FFmpeg may also be used. Do not describe unknown tool or hardware states as configured, and do not view sessions from other cases.

Choose effective methods according to the inspection purpose:

- Use numerical checks and animation evaluation to inspect specifications, rotation, object membership, tire support, and relative transforms between the vehicle and platform.
- Use viewport, Workbench, or quick EEVEE previews to inspect rough silhouettes, composition, occlusion, continuous rotation, and the final state.
- Use necessary Cycles sample renders from the final project to inspect L2 matte materials, auxiliary colors, basic lighting, and form readability in the initial rear three-quarter view, direct rear view, opposite rear three-quarter view, and final side view, then formally render the entire video.
- Consolidate fixes after finding problems rather than rerendering the entire video after every local adjustment; viewport and quick previews cannot replace the final video.

Store previews separately from final frames. The final video must not contain Workbench or EEVEE preview frames. Record the inspection purpose, times actually viewed, scene version, engine, resolution, key settings, findings, and fixes. Record numerical checks separately from visual checks. Images not viewed do not count as inspected. Do not repeat checks that provide no new information, and do not calculate or verify hashes. Restore Cycles and all formal specifications in this document before final saving and rendering.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record the Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, actual rendering device, and execution evidence. Do not guess unknown hardware or unconfirmed items. Record the permitted scope of use of this query and the sole input image, the sources of self-created resources, actual execution and encoding processes, and failures or limitations. Do not write complete if unfinished.

Before delivery, reopen `scene.blend` to inspect the camera, animation evaluation, resources, and final settings. Fully decode `scene.mp4` to confirm H.264, yuv420p, 1280x720, constant 30 fps, 534 frames, 17.8 seconds, no audio track, and no irrelevant overlay graphics. Use actual rendering records to confirm that the entire final video comes from Cycles, and verify that the source code can independently rebuild the project. Technical verification and L2 visual inspection must both be truthfully completed; neither can replace the other.

`scene_manifest.json` must contain only five main fields:

- `SCENE_TITLE`: L2 proxy scene title.
- `SCENE_SUMMARY`: Summary of the final scene and continuous turntable showcase.
- `SHOT_PLAN`: Actual shot time intervals, fixed camera, and composition.
- `ENTITY_MANIFEST`: Mapping between the semantic entities above and actual project object names, describing the rough proxies and necessary components.
- `KEY_EVENTS`: Key event times, visibility and occlusion changes, and contact and support relationships among the vehicle, platform, outer ring, and floor.

Content must match the actual implementation. Do not include unverified conclusions that "checks passed." Removed appearance fields are not required.

## 3. Must preserve

### Scene, counts, and initial spatial relationships

The scene contains only one vehicle, one circular display turntable, a background wall, and a floor, with no people, other vehicles, personal props, or additional furnishings. The vehicle is in the central area of the turntable, with all four tire proxies actually contacting the inner platform and the entire vehicle within the platform bounds. The background wall is behind the vehicle. The turntable and floor occupy the lower part of the frame, and the wall fills the rest of the background, with no outdoor scenery, windows, or ceiling visible.

Start with a full rear three-quarter view of the complete vehicle: the rear is on the left of the frame and closer to the camera, while the front points right and away from the camera. The long near-side body and both front and rear wheel cylinders are visible. The vehicle occupies roughly seventy percent of the frame width, with its roof in the upper middle of the frame and its underside and tires in the lower half, leaving ample wall area visible. The circular platform appears as a flattened ellipse in perspective, spanning nearly the full frame width, with the front edge of the fixed outer ring close to the bottom frame boundary. Keep the entire vehicle in frame throughout, without cropping the front, rear, tires, or closed soft-top volume.

### Rough vehicle proxy

Preserve the vehicle's overall low, wide, long-wheelbase proportions: a relatively long, low front compartment, a compact cabin, a sloped windshield, a closed low-arched roof volume, and a relatively short, wide rear compartment. Express these with a small number of cuboids, sloped blocks, or ellipsoids, without pursuing a brand-specific silhouette. Do not turn it into a tall box-like body, an ordinary four-door car, or an open-top vehicle.

The body sides may be combined into continuous large blocks. Do not create separate door seams, handles, fuel doors, fender trim openings, side-skirt textures, or shallow recessed styling. The soft top is a closed rough roof volume preserving its low arch and rearward drop in the overall silhouette, without fabric, seams, or a folding mechanism.

Use simple matte thin plates distinct from the body to express the positions and slopes of the windshield, windows on both sides, and rear window. Preserve the rear window's rough wide rectangular proportions and the side windows' main coverage areas, without restoring narrow divisions. Window surfaces remain closed; do not cut openings to show the interior. Reflections, refractions, and interior decoration are not required, and no people may be added to the cabin.

Each side mirror retains only a small block and a necessary short connector, providing the original lateral silhouette and slight visibility from directly behind. Do not create mirror surfaces or detailed mirror housings.

Represent all four wheels with short cylinders or simple combinations of coaxial cylinders, preserving wheel diameter, wheelbase, track width, orientation, and ground contact. Wheel centers, rims, and tires may be distinguished with large color blocks. Do not create multi-spoke openings, center emblems, tire tread, sidewall text, brake discs, or calipers. Preserve the necessary rough wheel clearance above the tires so that large body blocks do not incorrectly obscure wheels that should remain visible.

### Minimum attached blocks required for orientation and occlusion

The following simple components may be retained to preserve the centered rear composition and visibility relationships during rotation:

- One thin taillight block on each side, locating both sides of the rear, without lamp cavities, light strips, transparent covers, or emissive effects.
- One blank rectangular license plate carrier panel at the rear center, preserving its centered position, without any text, frame details, or emblems.
- One vertical thin locator block on each side of the rear, corresponding to the original outer reflector positions, without requiring original colors or reflective materials.
- Two rough short exhaust cylinders on each side below the rear bumper, four in total, preserving their count, grouping, and occlusion; no pass-through or internal interaction, and no pipe-opening inner walls, metal rims, or deep cavities.
- A low thin block may express the original low lip at the upper edge of the rear compartment. Do not turn it into a high-mounted rear wing.
- Express the headlight, side marker, and lower intake positions revealed at the front edge in the final state with simple thin blocks or large color blocks, without restoring transparent optical parts, internal structures, fine grilles, or complex recesses.

These components serve only the existing composition and orientation relationships and must not be used to restore a fully detailed model. Remove all brand emblems, performance badges, ordinary text, and pure decoration.

### Turntable and environment

The inner platform is a low disc with actual thickness. Preserve a small number of coarse sector-panel boundaries to show the platform rotating in sync with the vehicle. Do not create metal anti-slip patterns, chevrons, fine embossing, or realistic reflections.

The outer ring is a separate fixed coarse ring volume, preserving front-edge thickness, inner and outer diameters, and its gap relationship with the inner platform. Neither the outer ring as a whole nor any retained coarse segment boundaries rotate. Do not create wear marks, spots, or tiny seams.

Express the wall and floor only with large surfaces or blocks. The diamond-pattern wooden strips on the wall are decorative: do not model, draw, or texture them. Do not create reflective textures on the floor. Preserve the spatial framing of the vehicle by the wall, floor, outer ring, and platform. Basic lighting must provide enough light-dark contrast and contact shadows to make tire contact and turntable support readable, without reproducing studio-light highlights or sliding body reflections.

### Motion and photography

The entire vehicle rotates while supported by the inner platform; it is not driving itself. Relative positions among the body, wheels, window panels, soft top, and attached blocks remain constant. There is no relative sliding between the vehicle and platform. Wheel cylinders do not roll along the platform, spin independently at high speed, or change steering angle. The body does not bounce, drift, or interpenetrate.

The inner platform rotates the vehicle around the vertical axis in one direction at a steady, slow, continuous speed. The rotation direction must match the reveal sequence in Section 5 and must not be achieved by mirroring or replacing the vehicle. The fixed outer ring, wall, and floor remain motionless throughout.

The camera is at body height to slightly above it, looking nearly horizontally with a slight downward angle so that the roof, upper rear-compartment surface, and platform top remain readable, without excessively exaggerated wide-angle perspective. Position, orientation, focal length, and crop remain fixed throughout: no translation, orbiting, dollying, or zooming. Do not substitute incorrect vehicle scaling, translation, or camera movement for turntable rotation.

## 4. Allowed reconstruction

Procedural primitives, simple meshes, parent-child hierarchies, or constraints may be used to complete the editable proxy scene. The body, roof volume, wheel cylinders, and necessary attached blocks may be split into multiple objects, but they must form the same stable, complete vehicle and maintain a unified rotational relationship with the inner platform.

Occluded surfaces and necessary rough geometry on the opposite side may be filled in to support continuous reveals of the side, rear, and final state. Do not add new subjects, equipment, or rooms not specified by the input image and this document. Self-created basic lighting outside the frame is allowed, without adding visible light fixtures. Do not use an input-image plane, vehicle silhouette, projection, or scenic image card to fake a three-dimensional scene.

Auxiliary colors serve only to separate rough forms, identities, and components, not to reproduce the original vehicle's or showroom's colors and materials. Do not restore complex body curvature, fine bevels, seams, emblems, wheel spokes, brake components, textures, or decorative walls on the grounds that "a clay model should still be refined."

Do not open doors, windows, or the soft top, or add driving, lighting changes, people entering, smoke, or other undescribed events. Adjacent time intervals are only stages of the showcase within the same continuous shot, not cuts. After reflections and decoration are removed, each segment must still preserve its original duration, vehicle pose, reveal sequence, and camera state, without added substitute actions.

## 5. Shot plan and sound requirements

### [00:00.000–00:03.000] Initial rear three-quarter view turning toward the rear

Begin with the rough pose and composition constrained by the input image, rear on the left and front pointing right, with the long near-side body and both front and rear wheel cylinders visible and the soft-top volume closed. The inner platform immediately begins rotating the vehicle at a slow, steady speed. The rear gradually faces the camera, the projected length of the initially visible side shortens, the spatial relationship between the near-side rear wheel and the rear progressively unfolds, and the front wheel and front end become more occluded by the body.

The left and right taillight blocks, central blank license plate panel, and four exhaust cylinders gradually become easier to see simultaneously. The coarse sector boundaries of the inner platform change orientation as it rotates. The wall, fixed outer ring, floor, and camera remain completely motionless. Do not create moving reflections as a substitute for rotation.

### [00:03.000–00:05.500] Approaching the direct rear view

Continue rotating in the same direction with the same smoothness, without pausing or cutting. The vehicle's visible width gradually narrows, the large rear surface turns to face the camera nearly squarely, and the initial side and front wheel recede behind the rear silhouette. The two groups of exhaust cylinders and the two rear wheel cylinders gradually form nearly symmetrical relationships. Both vertical side locator plates become visible, and the rear window panel changes from a narrow oblique shape to a more centered horizontal shape.

The central blank license plate panel faces the camera more directly. Do not create emblems, license plate text, or fine details, or schedule taillight switching or brake-light events.

### [00:05.500–00:06.300] Centered direct rear display and continuous passage beyond it

At approximately 6 seconds, reach the centered state with the rear nearly square to the camera. The vehicle's rear is centered, and the relative positions of the left and right rear wheel cylinders, left and right taillight blocks, four exhaust cylinders, central blank license plate panel, low lip, and rear window panel are fully readable. Most of the original side is occluded, with the two side-mirror blocks only slightly visible on either side of the cabin.

Maintain rotation without freezing or adding a hold at the direct rear view. After passing this state, the opposite side begins to emerge from the left of the frame. The tires remain in contact with the platform throughout, with contact shadows consistent with support positions.

### [00:06.300–00:10.000] Opposite rear three-quarter view takes shape

The inner platform continues rotating in the same direction. The rear gradually opens toward the right of the frame, the front turns left, and the opposite-side window panels, mirror block, long body side, and front and rear wheel cylinders become visible in sequence. The central license plate panel and exhaust cylinders shift from frontal to oblique views, and the far-side exhaust group becomes progressively occluded by the rear blocks. The near-side taillight block, rear-compartment volume, and rear-wheel position become more prominent.

The visible area of the opposite body side and front compartment gradually increases, and the front wheel emerges from behind body occlusion. The platform's coarse sector boundaries continue rotating with the vehicle, while the fixed outer ring and its retained coarse boundaries stay in place. Keep the entire vehicle in frame; do not move the camera to follow the rear as it shifts right.

### [00:10.000–00:14.000] Side view gradually opens out

The vehicle enters a clear full opposite rear three-quarter view, with the front on the left and rear on the right. The projected lengths of the long body side and front compartment increase, while the visible area of the rear-facing surface continues to decrease. The near-side front and rear wheel cylinders are clearly revealed, using stable simple color blocks to distinguish wheels from body. Do not restore multi-spoke rims, brake discs, calipers, or side trim.

The soft-top volume and side window panels remain closed. As the view changes, the rear window panel gradually narrows and recedes toward the rear. Preserve continuous vehicle rotation, occlusion changes, and the original showcase duration, without adding color-block animation to replace reflections. The camera position and basic lighting do not switch.

### [00:14.000–00:17.800] Ending in a nearly complete side view

Continue rotating slowly to a nearly complete side view, with the front facing left and the rear facing right. The entire vehicle spans most of the frame width, roughly a little over eighty percent, with margins still present at both ends. The near-side front and rear wheel cylinders are fully separated in the side view. The long, low front compartment, compact cabin, sloped windshield, closed low-arched roof volume, short rear compartment, and low body together form a clear rough side silhouette.

At the leftmost front edge, the headlight thin block, side marker block, and large color block locating the lower intake gradually become visible. At the right end, only a small amount of the rear-facing surface remains visible, while the visible areas of the central license plate panel and four exhaust cylinders diminish in the side view. Do not additionally show the direct front view or let the vehicle drive off the turntable.

The last valid output frame reaches the complete vehicle display state in a near-side view, with the soft top closed and all four wheel cylinders remaining in contact with the platform. The wall, floor, outer ring, and camera remain completely fixed.

The entire video is silent, with no dialogue, music, sound effects, subtitles, or irrelevant overlay markings.

Output specification:
{"duration_seconds": 17.8, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 534}
