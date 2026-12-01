# CASE_ID: youtube_hkX_JBgVWWU_i2v

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model 3D video**: two partial hand proxies belonging to the same person grip and support a small mecha toy proxy, turn it to face front, bring it closer to the camera, pull it back into a three-quarter side view, and finally turn it frontward and hold it steady. The two small model proxies behind and to the right of the mecha remain stationary throughout. Preserve the toy's scale relative to the hands, subject count, coarse proportions, grip relationships, action timing, changes in occlusion, and fixed-camera composition, without reproducing the example's detailed appearance.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent actions, cinematography, and timing are specified in this document. Representation granularity and appearance must follow the L2 requirements in this document. Do not use the input image to restore removed colors, textures, materials, lighting and shading, or fine geometry, including skin texture, fingernails, armor engravings, seams, and decoration. The first frame must also be actually rendered from the 3D scene; the input image must not be used as a texture, background, projection, compositing input, or packed into the project.

Use **Blender 4.5.3 LTS** to complete the editable proxy scene, necessary hand joint animation, camera, simple matte materials, basic lighting, checks and repairs, and complete video. **Cycles must be used to render and finally export the clay model video**, and all 3D scenes for the final video and the delivered project must use Cycles. This render is the final video; there is no subsequent material replacement, model refinement, or video processing stage.

The final video is landscape **1280x720, one hundred percent output scale, constant 30 fps, 7 seconds, 210 frames**, with the project range set to frames 1 through 210. Frame 1 corresponds to time zero, and time t corresponds to frame round(t*30)+1, clamped to the valid frame range when out of bounds; the start time of the last frame is 209/30 seconds, approximately 6.967 seconds. The required final state must be reached at frame 210. Do not change the overall speed, stretch the timing, or fill the duration with repeated still frames.

Use only simple matte materials, stable auxiliary colors, and basic light-dark differentiation to distinguish forms and identities; auxiliary colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Metallic-looking plastic, realistic skin, reflection and refraction, complex textures, depth of field, motion blur, or photorealistic product photography are not required. Remove the five-pointed shoulder armor star, ordinary text, and other purely decorative graphics. Ignore irrelevant overlays such as watermarks, account names, added subtitles, scrolling comments, and stickers; do not model or composite them, or replace them with blank strips or color blocks. Ignore sound, do not infer additional visual facts from the audio track, and deliver the final video without an audio track.

## 2. Reference roles

### Roles of the input image and the text

The input image is used only to establish the initial spatial relationships and L2 coarse geometric proportions, not to recover local appearance. The foreground mecha, two hands, and two rear models must have the required counts, relative sizes, orientations, frame-entry boundaries, grip relationships, and occlusion relationships. This document specifies the proxy composition, subsequent actions, and ending composition; the producer does not need to read other queries, skills, templates, or intermediate files.

Use the same scene and the same fixed camera throughout, in a single continuous shot. The subject becomes larger or smaller in the frame because the hands physically move the toy closer or farther away, not because of camera movement, zooming, model scaling, or post-production image scaling. Do not add a cockpit, hidden weapons, key interfaces, or other subjects to the unseen back.

### Resources and production methods

Use only procedural basic geometry, simple matte materials, and basic lighting created specifically for this case. Do not obtain models, textures, images, videos, or supplementary visual references from external asset searches, downloads, or generation services; downloading color, normal, roughness, or displacement maps, HDRIs, environment maps, or material packs is prohibited, and these restrictions must not be bypassed through webpage screenshots, caches, or other services. Scripts, projects, and check records created during production for this case may be used. Necessary self-created resources and caches must be saved with the project and their sources recorded.

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene and animation, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on this case; do not inspect other concurrent cases.

### Deliverables and verification

Deliver the following four files in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can run independently and rebuild the final scene, including proxy modeling, materials, lighting, camera, and animation.
- `scene.blend`: Reopenable and replayable, retaining the final animation, camera, materials, lighting, self-created resources, and necessary caches, without dependence on temporary files that may disappear.
- `scene.mp4`: The complete video actually rendered from the delivered scene using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track; do not deliver only still frames, code, or explanations.
- `scene_manifest.json`: Valid JSON containing the five main fields `SCENE_TITLE`, `SCENE_SUMMARY`, `SHOT_PLAN`, `ENTITY_MANIFEST`, and `KEY_EVENTS`, respectively recording the title, a summary of the actual proxy scene and actions, shot timing and fixed camera, the correspondence between entities and actual project object names, and key event times and contact/support relationships. Entity descriptions must use coarse proxies and necessary components, without restoring removed appearance fields; do not enter unverified conclusions that checks have passed.

Save temporary frames, previews, logs, and check records together in `/workspace/work/`. First verify specifications, the fixed camera, animation validity, and key contacts through numerical checks and animation evaluation; choose representative frames in the viewport, Workbench, EEVEE, or Cycles according to the purpose of each check to inspect coarse proportions, composition, cropping, occlusion, grip, and main states, and consolidate repairs. Before formally rendering the complete video, use necessary Cycles sample renders to confirm the initial state, front view, local composition after the move closer, coarse components newly exposed in the side view, and final state, as well as matte materials, basic lighting, and form readability. It is not necessary to re-render the whole video after every adjustment; the viewport cannot replace the final video, and preview frames must not be mixed into the final video.

Check records must state the purpose, viewed time, scene version, engine, resolution, key quality settings, findings, repairs, and unconfirmed items; record purely numerical checks separately from actual visual inspections. After changing the scene or imaging settings, retain a new version record without overwriting history. Do not repeat checks that add no new information, and do not compute or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record the Blender version, actual device and rendering evidence, final Cycles engine, dimensions, output scale, frame rate, frame count, duration, number of checks, resource sources, and limitations. Do not treat saved GPU settings as evidence that the device actually participated in rendering. Restore Cycles and the formal specifications in this document before the formal save and render. After completion, reopen the project and verify the animation and all formal settings; fully decode the video and check H.264, yuv420p, no audio track, constant 30 fps, 210 frames, timestamps, and duration, and confirm from actual rendering records that no preview frames from other engines were included. Confirm that the source code can rebuild the scene, resources are available, and the manifest matches the project. Truthfully record failed or unconfirmed items, and do not write complete if unfinished.

## 3. Must preserve

### Scene, counts, and spatial relationships

Represent the environment with a light-colored matte tabletop and a simple light-colored background. Do not add a room, furniture, plinths, display text, or irrelevant decoration. Basic lighting only needs to make proxy forms, contacts, and front-to-back relationships clear, without reproducing the original tonal gradients or photographic gloss.

The foreground contains only one mecha toy proxy and the left and right partial hand proxies of the same person; do not add a face, torso, or complete person. The mecha is held suspended by both hands throughout, with neither foot bearing weight on the tabletop. The two small background models are placed behind and to the right of the mecha, staggered relative to one another, and remain motionless throughout. They are occluded as the subject moves closer and reappear as it is pulled back; do not move the background models to create occlusion changes.

Follow the input image for the starting composition: the mecha is central and occupies most of the frame height, with its pointed top nearly touching the upper edge and its feet close to the lower edge; the horizontal silhouette formed by the weapons and rear-side curved band occupies more than half the width across the middle of the frame. The mecha is turned toward screen right in a three-quarter pose. The hands enter from the lower left and lower right, with palm blocks and gripping components naturally cropped by the bottom and side boundaries. The two rear models are distinctly smaller, with depth conveyed through real spatial placement and occlusion, not defocus.

### Main mecha proxy

Construct the mecha from boxes, ellipsoids, cylinders, cones, plates, and a few coarse assemblies, retaining the proportions of short legs, a wide torso, thick arms, and a tall pointed head. Required components are as follows:

- **Head and neck:** Use a narrow elongated tapered solid with real thickness or a combination of elongated cones for the tall pointed helmet, preserving its orientation and side thickness; place a short neck cylinder below it to separate head and chest. Do not model engraved lines, a fine central ridge, bumps, a face, eyes, a mouth, or a glowing eye window.
- **Chest, waist, and pelvis:** The chest is a broad, thick block, the waist is a narrower connecting block, and the pelvis is a coarse block tapering downward. Keep the three as distinct tiers with their relative proportions; do not merge them into an undivided box. Do not restore fine V-shaped grooves, layered edge lines, bumps on connecting straps, bolts, circular holes, or armor patterns.
- **Asymmetric shoulders:** Use the fixed names side A and side B. Side A is the rounded shoulder on the left of the starting image, made from a hemisphere or ellipsoid combined with a few blocks; side B is the broad, thick folded-plate cover on the right of the starting image, made from thick plates or box blocks. Preserve the volumes, coverage, and necessary gaps of both sides, without swapping identities during rotation. Distinguish them with stable auxiliary colors or grayscale; do not create a five-pointed star or its outlines.
- **Arms and claws:** Represent the two short, thick arms with coarse upper arms, forearm blocks, and necessary joint cylinders. The toy claws may use a few bent blocks to form coarse gripping silhouettes, without complete detailed finger blocks. Retain a larger guard plate and necessary coarse cylindrical connection on the outside of the side A forearm, maintaining its side-view spatial presence; do not create patterns on the axle end face or small dots along the edge.
- **Weapons:** Retain two slender cylindrical barrels stacked vertically in front of side A, and one longer cylindrical barrel with a box-shaped weapon body on side B. Preserve their lengths, directions, spacing, and mounting relationships to the forearms; do not make the weapons on both sides identical. Remove collars, reinforcing patterns, barrel interiors, and other fine parts. The barrels rotate only with the whole toy, with no independent aiming and no firing.
- **Rear-side curved band:** Retain a coarse band proxy behind and outside the side A arm, with width and thickness, curving downward and folding back; it may be connected from a few broad, thick segments. It must connect to the main body and remain partially occluded by the arm and torso. Preserve the overall arc, without dense ribbing, and do not replace it with a smooth round tube or an independently floating object.
- **Legs and feet:** The legs are short and thick with a gap between them, represented by thigh blocks, lower-leg blocks, and necessary knee joint cylinders; both feet are broad, thick blocks extending forward. Preserve the relative scale and orientation of legs and feet, and the lower-leg regions that the hands can grip. Remove stepped armor details, assembly seams, concentric circular end faces, and thin layered soles; do not use the close-up to restore detailed building-block construction.

Maintain the same set of entities and component correspondences throughout. The main display motion comes from the whole toy moving and rotating with the hands; mecha joints may undergo only very small passive changes, with no autonomous walking.

### Two partial hand proxies and grip

Use a palm block, necessary wrist, and the minimum movable gripping segments for each hand. Each hand must retain at least one thumb gripping segment, along with opposing supporting segments behind the leg and near the foot; the remaining ordinary fingers may be merged into coarse support blocks. Add a few coarse segments only when truly needed to express the specified support adjustments and final spreading pose, without creating a complete detailed five-finger hand model.

The left hand grips and supports the leg on the left of the starting image from the lower left, and the right hand grips and supports the other leg from the lower right. The two thumb gripping segments primarily contact the front or outer-front surfaces of their respective lower legs, while the opposing supporting segments sit behind the legs and near the feet. Preserve necessary bending, front-to-back occlusion, wrist follow-through, and contact surfaces; do not merely translate two rigid palm blocks and lose the grip relationship.

During rotation, moving closer, pulling back, and grip adjustments, the gripping components should continuously roll or bend slightly while maintaining support, without penetrating armor, abruptly switching contact positions, or releasing the grip. Skin compression does not need to be simulated. Remove skin texture, joint creases, fingernails, nail beds, skin-tone variations, and small red marks; do not add sleeves, gloves, rings, watches, or other accessories.

### Two small rear model proxies

Both are actual 3D proxies, retaining their positions, relative scales, orientations, and occupied space from the input image; do not replace them with photographs or background images.

- **BG1:** A taller, narrower upright small humanoid nearer the middle-right of the frame, represented by a head block, torso block, and a few limb or support blocks. Do not restore facial features, interfaces, local bright colors, or reflections.
- **BG2:** A shorter small mechanical model farther to the right, represented by a main box block, a short upper cylinder or coarse block, necessary coarse rods extending sideways, and a wider lower support. Preserve its overall silhouette and width-to-height relationship distinct from BG1; do not create decorative rings, red circular faces, fine holes, or other local appearance details.

### Camera and basic imaging

Place the camera approximately level with the toy, slightly lower, preserving the natural perspective of a close-range tabletop demonstration. Keep its position, orientation, and lens angle of view fixed throughout, with no cuts, pans, tilts, dollies, orbits, zooms, digital scaling, or artificial shake.

Use stable basic lighting to make coarse forms, hand contacts, weapon mounts, and necessary occlusions readable. The original metallic highlights, skin rendering, shallow depth of field, focus tracking, softly luminous reflections, or optical bokeh are not required; do not add light flicker, exposure changes, or a dramatic background.

## 4. Allowed reconstruction

You may choose the basic geometry combinations, armature, parent-child hierarchy, constraints, and keyframe approach, provided the scene is editable and replayable and preserves the specified coarse proportions, component identities, contacts, and camera relationships. The hands should have the joint degrees of freedom needed for gripping and small support adjustments, but must not reconstruct detailed hand or armor models by piling up large numbers of tiny primitives.

The unseen back should be only a simple continuation compatible with the visible volume. Indistinct internal connections may be adjusted to avoid intersections, but do not change the visible outer silhouette, shoulder asymmetry, the count and ownership of the three barrels, band connection, gap between the legs, or gripping positions. The background models must be retained, not removed because depth of field is no longer used or because they are occluded.

The original very slight holding micro-movements, continuous grip adjustments, and very small passive changes in mecha joints are allowed; do not add arm swinging, stepping, release, hand switching, disassembly or assembly, shooting, or other events. The tabletop, background, two rear models, and camera remain fixed throughout. All actions follow the sole timeline in Section 5, with no added shots or transitions.

**Do not restore fingernails, skin texture, complete detailed fingers, armor grooves, bolts, dense ribbing, assembly seams, fine bevels, decoration, realistic materials, or original image colors because of the close-up, visual appeal, ease of recognition, or being "more like the real object".**

## 5. Shot plan and sound requirements

The following segments belong to the same continuous fixed shot; segment boundaries are not cuts. Left and right refer to screen directions throughout; the side A rounded shoulder, twin-barrel weapon, forearm guard plate, and rear-side curved band always belong to the same mechanical side and must not swap identities during rotation.

### [00:00.000–00:00.300] Starting three-quarter pose

Begin with the pose and composition constrained by the input image. The mecha is turned toward screen right, with the side A rounded shoulder, forearm guard plate, twin-barrel weapon, and rear-side curved band more prominent, and the side B single barrel extending forward-right. The pointed top is nearly against the upper edge, and both feet remain visible below.

The hands' thumb gripping segments and rear supporting segments continuously grip and support the legs, with only extremely slight holding micro-movements. The two background proxies remain stationary at the rear right, retaining their smaller spatial scale.

### [00:00.300–00:00.800] Both hands turn the mecha to face front

Maintaining contact with the legs, both hands smoothly rotate the entire mecha together so that the chest block, the main facing direction of the pointed head, and the legs gradually face the camera. By the latter part of this segment, establish a clear frontal close-up in which the asymmetric shoulder volumes and the twin barrels on one side and single barrel on the other are simultaneously readable.

The thumb gripping segments roll slightly along the lower-leg surfaces while the rear supporting segments maintain support, with no release or abrupt change of contact. The feet turn with the whole toy without stepping independently. The camera and background do not move.

### [00:00.800–00:01.600] Slightly past front to show the other side's thickness

Rotate slightly past a fully frontal view to make the thickness of the side B folded-plate shoulder cover, coarse joints, and single-barrel weapon easier to see; the chest remains the main display surface, without turning to the back. Then pause briefly and make small angular adjustments.

The pointed top and feet remain mostly within the frame, with the hands providing steady support at the bottom. The side A rounded shoulder recedes relatively toward the side, but does not disappear or change geometry. The shoulders, chest block, and connections present consistent front-to-side relationships as the toy turns, without restoring fine grooves, bumps, or holes.

### [00:01.600–00:02.800] Both hands bring the toy toward the camera

Both hands continuously carry the mecha toward the camera, taking the subject from a close-up into a torso close-up. The chest block, shoulders, forearms, and pelvis progressively grow larger; the upper end of the pointed head passes beyond the upper edge first, and the feet and most of the palm blocks are gradually cropped by the lower edge. Use real 3D translation to produce perspective changes, without scaling the model or moving the camera.

The mecha gradually occludes the rear-right models, leaving only small portions of proxy silhouettes in the background. Keep the nearby weapons, claws, torso divisions, and joints readable as coarse forms; do not use blur to conceal geometry problems. Parts of the hands remain visible at the bottom of the frame, continuously gripping the legs, and the mecha does not touch the tabletop.

### [00:02.800–00:03.300] Turn back toward side A at close range

At very close range, smoothly turn back from the slight side B angle, passing through front so that the side A rounded shoulder moves closer to the camera again. The chest block still occupies most of the center of the frame, while the top of the pointed head and lower legs remain cropped.

The side A twin barrels turn with the whole toy, changing their screen direction from diagonally forward to more nearly facing the camera; the side B single barrel gradually extends laterally toward screen right. This change comes from turning the whole toy, not independent aiming or a camera orbit.

### [00:03.300–00:04.400] Maintain the close-range side presentation

Maintain a slight three-quarter pose with side A more prominent, and tilt the model slightly. Show the rounded shoulder volume, the large forearm guard plate and coarse connection, and the width, thickness, folded-back arc, and occlusion relationships of the rear-side curved band. The side B single barrel extends toward screen right, with its weapon body correctly connected to the coarse claw.

The broad chest block, narrower waist block, and pelvis block remain at the center of the frame. The lower legs and pointed top remain cropped, with only local hand movements arising from the grip. Materials and basic lighting remain stable, without added color changes or flickering.

### [00:04.400–00:05.500] Pull back while maintaining a three-quarter side view

Both hands pull the mecha away from the camera, and the subject gradually becomes smaller with distance. The pointed top fully reenters the frame, leaving empty space above. Maintain or slightly increase the three-quarter turn toward screen right; the subject may be slightly left of its final central position.

The side relationships of the side A rounded shoulder, twin barrels, forearm guard plate, and curved band become more fully visible. The two rear-right proxies reappear as the occlusion clears, with their positions and relative size relationships unchanged. The feet may still be close to or partially beyond the lower edge, while palm blocks and thumb gripping segments again occupy more area at the bottom.

### [00:05.500–00:06.100] Turn frontward again and adjust the grip

Continuously turn back from the side to the front while recentering the subject. The main facing direction of the pointed head, chest-waist-pelvis divisions, and gap between the legs gradually establish frontal relationships. The side A rounded shoulder returns to screen left, and the side B folded-plate shoulder cover is on the right, with the weapons on both sides turning frontward with the body.

Both thumb gripping segments settle securely against the outer-front surfaces of their respective lower legs, while the rear supporting segments extend slightly and adjust support. Do not release, switch hands, or penetrate. The two rear models remain stationary.

### [00:06.100–00:07.000] End held steady, centered and facing front

Maintain a frontal close-up with a small amount of light-colored background above the pointed top, the chest block and both arms fully readable, and the feet close to the lower edge with partial cropping allowed. Both hands remain in the lower part of the frame, the thumb gripping segments steadily gripping the legs, and the other visible supporting segments retaining a coarse pose naturally spread toward both sides.

Retain only slight holding micro-movements that gradually settle, without continuing closer or making another large turn. The two rear-right models remain in place, with materials and basic lighting stable. Frame 210 maintains this frontal display state, with no fade-out, cut to black, subtitles, or end card.

Sound: Deliver the entire video silent, without music, dialogue, sound effects, or any audio track.

Output specification:
{"duration_seconds": 7.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 210}
