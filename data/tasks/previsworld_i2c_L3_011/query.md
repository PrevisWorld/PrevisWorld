# CASE_ID: youtube_hkX_JBgVWWU_i2v

## 1. Target result

Independently produce an **L3 detailed-geometry clay model** video of a three-dimensional scene: a pair of adult bare hands holds a building-block mecha in front of a tabletop, turns it to face forward, brings it closer to the camera to display its armor and weapons, pulls it back into a three-quarter side view, and finally turns it forward and holds it steady. The two small models at the rear right remain stationary throughout. Preserve the scale of a small assembled toy, identifiable parts, curved and faceted surfaces, joints, finger contact, continuous action, and fixed-camera composition. Use simple matte materials, stable auxiliary colors, and basic lighting to make the geometry clear. Do not reproduce the original color textures, metallic sheen, skin microdetails, realistic reflections, or shallow depth of field, and do not reduce it to a low-detail primitive-geometry proxy or a large real-world mecha.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and initial composition at second 0; subsequent action, photography, and timing are specified by this document. Representation granularity and appearance must follow the L3 requirements in this document. Do not use the input image to restore colors, textures, materials, or lighting effects removed at this level. All output frames, including the first frame, must be actually rendered from a three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project. Do not read or request other cases, external ready-made assets, or supplementary visual references.

Use **Blender 4.5.3 LTS** to complete the editable scene, detailed geometric models, hand joint animation, camera, simple materials, basic lighting, necessary checks and repairs, and complete video. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional scenes in the final video and the delivered project must use Cycles. This rendered final video is the final deliverable target; there is no subsequent material replacement, character refinement, or video processing stage.

The final video must be landscape **1280x720, one hundred percent output scale, constant 30 fps, 7 seconds, 210 frames**, with the project range set to frames 1 through 210. Frame 1 corresponds to time zero, and time t corresponds to frame round(t x 30)+1, clamped to the valid frame range when out of bounds; the start time of the last frame is 209/30 seconds, approximately 6.967 seconds. The final required state must be reached at frame 210. Preserve the action pacing specified here; do not change the overall speed, stretch the timing, or fill the duration with repeated still frames.

Do not reproduce brands, labels, or decorative patterns. Do not make the five-pointed star or fine trim on the shoulder armor; distinguish that shoulder armor through its domed shell silhouette, mounting relationship, and stable auxiliary color. Ignore overlays unrelated to the scene, such as watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model or composite them, or replace them with blank strips or color blocks. Ignore sound, do not use sound to supplement visual facts, and do not produce dialogue, music, or sound effects; the final video must have no audio track.

## 2. Reference roles

### Roles of the input image and the text

Use the input image to determine the silhouettes, composition, proportions, spatial relationships, cropping, and holding pose of the mecha, visible pair of hands, and two background models in the first frame. Implement clearly visible armor components, seams, holes, shell thickness, and joint layers that affect recognition, occlusion, or contact; merely making it "recognizable as a robot and hands" is insufficient. Do not recover precise colors, surface sheen, dense textures, decorative printing, or photographic effects from the input image. This document supplements the structures that must remain consistent when facing forward and being displayed at close range, as well as all actions, occlusions, and the ending composition.

Use only the same scene and the same fixed camera throughout the clip, in one continuous shot. The toy becomes larger or smaller in the frame because the hands bring it closer or pull it farther away, not because of camera travel, lens zoom, or post-production image scaling. Do not add key interfaces, a cockpit, hidden weapons, a room, or other subjects to the unseen back.

### Resources and production methods

Use only procedural geometry created specifically for this case, simple matte materials, procedural basic lighting, and general-purpose production tools. Downloading textures from the internet is prohibited, including color, normal, roughness, and displacement maps, HDRIs, environment maps, and textured material packs; do not obtain them indirectly through webpage screenshots, caches, or other services. Do not invoke external asset search, download, or generation services to obtain models, images, or supplementary visual references. Do not use textures or elaborate materials in place of key structures such as armor, hands, holes, and ribs. Scripts, projects, and check records created during production of this case may be used; self-created resources and necessary caches must be saved with the project, with their generation sources recorded.

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene; do not inspect other concurrent cases. The actual working-directory mapping is provided by the execution context.

### Deliverables and verification

Deliver the following four files in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can run independently and rebuild the final scene, including reproducible construction of the modeling, simple materials, basic lighting, camera, and animation.
- `scene.blend`: Must reopen and replay, preserving the final geometry, animation, materials, lighting, camera, self-created resources, and necessary caches; it must not depend on temporary files that will disappear.
- `scene.mp4`: The complete clay model video actually rendered from the delivered scene using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track; delivering only still frames, code, or explanations is not acceptable.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the clay model scene title; `SCENE_SUMMARY` records a summary of the actual scene and main actions; `SHOT_PLAN` records shot time intervals, the fixed camera, and composition; `ENTITY_MANIFEST` records the mapping between entities and actual object names in the project; `KEY_EVENTS` records key event times and contact and support relationships. The contents must match the final clay model implementation. There is no requirement to record removed metallic reflections, skin textures, or focus effects. Do not enter unverified "checks passed" conclusions, and do not create a separate appearance-description attachment in place of this document.

Save temporary frames, previews, logs, and check records together in `/workspace/work/`. First use numerical checks and animation evaluation to check the output specification, camera immobility, whether the animation actually takes effect, and key contact relationships. According to the purpose of each check, use the viewport, Workbench, EEVEE, or representative Cycles frames to check geometry, composition, occlusion, hand grip, movement, and the final state, then consolidate repairs. A quick preview cannot prove that the final Cycles clay model appearance is correct.

Before completion, use necessary Cycles sample renders from the final project to confirm the initial composition, front-facing structure, close-up armor and palm/finger contact, newly exposed side components, and final state. Check the simple matte materials, auxiliary colors, basic lighting, and geometric readability, then formally render the complete video. Auxiliary colors must be implemented in the Base Color of the materials actually used for Cycles rendering, not merely in viewport display colors. Do not re-render the entire clip after every adjustment. The final video must not contain preview frames, and the viewport cannot replace the final video. Restore Cycles and the formal specifications stated here before final saving and rendering.

Check records must state the purpose, viewed time, scene version, engine, resolution and key quality settings, findings, repairs, and items still unconfirmed. Record purely numerical checks separately from actual visual inspection. Retain checks after changes to the scene or imaging settings as new versions; do not overwrite history, repeat checks that add no information, or calculate or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record the real Blender version, actual device and rendering evidence, final Cycles engine, dimensions, output scale, frame rate, frame count, duration, number of checks, resource sources, and limitations. Do not treat saved GPU settings as evidence that the device actually participated in rendering. After completion, reopen the final project and verify the animation and formal settings of all scenes in the final video. Fully decode the video and check encoding, pixel format, absence of an audio track, constant frame rate, 210 frames, timestamps, and duration. Confirm from actual render records that the final video contains no preview frames from other engines. Confirm that the source code can rebuild the scene, resources are available, and the manifest agrees with the project. Truthfully record failures or unconfirmed items; do not write complete when unfinished.

## 3. Must preserve

### Scene, counts, and spatial relationships

The scene is a clean tabletop display environment. Use light neutral matte materials for the tabletop and rear background, with basic lighting distinguishing the support surface and depth layers; there is no clearly defined furniture, wall decoration, or hard horizon line. Reproducing the original light-to-dark gradient is not required. Do not make it a pure-white cutout, and do not add a room, pedestal, or display text.

The foreground contains only a mecha and the two hands of the same person. The hands hold the mecha suspended, with its feet not bearing weight on the tabletop. Two small background models stand at the rear right of the mecha, offset from each other, and never move. The foreground model occludes them as it approaches and reveals them again as it is pulled back; do not create this occlusion change by moving the background models.

Follow the input image for the initial composition: the mecha occupies most of the central frame height, its pointed top nearly touches the upper edge, and both feet are close to the lower edge. The horizontal silhouette including the weapons and side ribbed component occupies a little over half the width across the middle of the frame. The domed shoulder armor is on the left of the frame, and the folded-panel shoulder cover is on the right. The mecha is in a three-quarter pose turned toward frame right. The hands enter from the lower left and lower right, with palms and fingers naturally cropped by the bottom and side edges. The models at the rear right are visibly smaller; preserve their actual depth relationship rather than creating depth through defocus.

### Stable geometry and regions of the main mecha

The mecha is an assembled building-block toy with short legs, a wide torso, thick arms, and a tall pointed helmet. Use a medium-gray matte auxiliary color for the main armor, dark gray for internal joints, deep grooves, and connecting blocks, lighter gray for the domed shoulder armor, and darker gray for the other folded-panel shoulder cover. These regions remain stable throughout and serve only to clarify entities and layers, without aiming to reproduce the original precise near-black, gunmetal, or silver-gray colors or metallic effects.

Preserve armor-edge bevels, major assembly seams, grooves that establish layers, and actual thickness; remove dense molded markings, microsurface irregularities, wear, random decoration, and tiny dot patterns that do not affect shape. Do not add rust, battle damage, or decals.

- **Helmet and neck:** The head is distinctly tall and pointed, with a narrow, elongated, upward-tapering shield-shaped or spearhead-shaped hard shell. The front consists of left and right facets, a narrow ridge running through the center, and seams, with the lower portion also tapering to a point. Preserve the contribution of major branching fold lines and triangular recessed areas to the surface layers; do not create dense fine engraving or tiny decorative bumps. Side rotation must reveal real shell thickness and the rear-side faceted silhouette; it cannot be a single flat plane. Beneath the helmet is a dark-gray neck with multiple ring-like and rib-like layers, providing a clear structural separation. There is no identifiable human face, eyes, mouth, or glowing eye window; do not add them.
- **Chest:** The broad, thick upper torso is enclosed by multiple assembled armor surfaces. Around the neck, the upper chest forms a symmetrical, diagonally layered V-shaped structure, with several diagonal grooves and raised edges on both sides. A thick connecting strap runs from each shoulder root to the upper chest, with circular studs along it and paired small circular holes at its lower end. The upper left and upper right of the chest front each have small cylindrical or bolt-like protrusions arranged in diagonal groups. The main chest armor is a broad shell with curved and faceted surfaces, a longitudinal division in the center, and small oblique triangular recesses on both sides. Do not reproduce tiny dot patterns with no structural function. Each seam, groove, connecting strap, and hole must retain the same entity correspondence during rotation.
- **Waist, abdomen, and pelvis:** The lower edge of the chest armor has multiple shallow curved layers and gaps between them, with a slightly narrowed waist. The lower abdomen has a downward-tapering shield-shaped polygonal guard plate, with nested borders and a pair of small square notches near the top. Do not merge the chest, waist, and pelvis into a single unlayered block.
- **Asymmetrical shoulder armor:** The shoulder armor on the left of the initial frame is a lighter-gray domed shell with a rounded yet faceted top. Do not create the five-pointed star or fine edge decoration on its outer side. Dark-gray internal structure and gaps are exposed beneath the round shell, and the shoulder root has a disc-shaped pivot. The shoulder armor on the right of the initial frame is a darker-gray, broad, thick folded-panel cover, with a relatively flat outer side and a top that bends and wraps downward, exposing the joint on the inner side. The two sides must not use identical shoulder armor, and the entity identities of the domed shell and folded-panel cover must not swap during rotation.
- **Arms and weapons:** Both arms are thick and short, with elbows and forearms made up of circular joints, connecting blocks, and armor. The toy hands are thick segmented claw shapes, with bent square finger blocks and a central opening, not human hands with five slender fingers. On the outer forearm of the domed-shoulder side is a large guard plate with a circular pivot center; preserve a few discernible circular bumps along its edge as part layering. Mounted in front are two slender gun barrels arranged one above the other, with segmented collars and localized reinforcement structures. The other forearm carries a longer single gun barrel connected to a square gun body, with a collar near the root and a small muzzle at the tip. Preserve the correct mounting relationships between the barrels and claws; do not standardize both sides' weapons into the same model. No firing, shell casings, or muzzle flashes.
- **Ribbed flexible strap-like component:** Behind and outside the arm on the domed-shoulder side is a transversely ribbed strap-like component that bends downward into a folded-back arc, partially occluded by the arm and torso. Represent it as a solid strap with width, thickness, and transverse segments, preserving the discernible rhythm of repeated ribs and the bending relationship; these structures must be readable in the side display. Do not substitute a smooth round tube, and do not treat it as an independently floating object. Dense surface texture is not required.
- **Legs and feet:** Both legs are thick, short, and separated by a gap. Thighs, knees, and lower legs consist of internal structure, block-shaped armor, and transverse cylindrical joints, with concentric circular joint end faces preserved on the outer sides. The front has horizontal steps, assembly seams, and relatively narrow grooves. The feet are broad, thick building-block boot shapes extending forward, with stepped insteps, block seams at the toes, and a thin layered lower edge. Do not replace these joints and armor with two uniform cylinders and flat plates.

### Hands

Only the left and right adult bare hands of one person appear, with no sleeves, gloves, rings, watches, or other accessories, and no face or torso. Use a uniform light neutral matte auxiliary color for both hands. Do not reproduce precise skin colors, pores, fingertip-pad texture, nail-bed color layers, or the small red mark beside the right thumbnail.

Preserve adult palm volume, independent thumb and finger structures, knuckles, major joint creases, gaps between fingers, and visible nail outlines. Nails are short and naturally slightly convex; they may be distinguished using a simple matte surface in the same light color family. Do not create manicures, nail-surface reflections, or microdetails around the nails. Do not use a single rigid "hand-shaped" object.

The left hand enters from the lower left to support and pinch the leg on the left of the frame, and the right hand enters from the lower right to pinch the other leg. Both thumbs mainly rest against the front or front-outer side of the lower legs, while the index fingers and other fingers support from behind the legs and near the feet. Build thumb opposition, wrapping by the other fingers, natural bending, inter-finger occlusion, and actual contact surfaces. During movement, the finger joints make small adjustments, and fingertip pads flatten slightly with contact, without penetrating the armor or separating from the model and leaving it unsupported. The mecha is always supported by these hands; it does not walk by itself or float without support.

### Two small rear models

Both retain the positions, relative scales, and silhouettes shown in the input image and exist as actual three-dimensional geometry. Use simple matte materials and a few stable auxiliary-color regions; do not replace structure with a background photograph, blurred color blocks, or depth-of-field blur. Preserve only already identifiable components; do not invent indistinct facial features, text, or internal interfaces.

- The model nearer the center-right of the frame is a dark-gray upright small humanoid toy with a relatively narrow silhouette, a lighter-colored region on the head, and a small auxiliary-color region on the front of its body that differs from the main body. It is taller than the model to its right. Preserve the composition and silhouette of the head, torso, and visible limbs; do not create unknown facial features or complex interfaces.
- Farther right is a shorter small mechanical toy with an upper ring or circular opening, a circular region on the front of the body, a thin component extending sideways, and a broader lower support. Preserve the ring opening, support, and irregular silhouette. Its originally prominent color regions may be consolidated into a stable auxiliary color to distinguish the upper ring opening and front circular area. The original red-gray-black palette is not required. Do not add glow or halos, or replace it with an ordinary figurine.

### Camera, basic lighting, and geometric readability

The camera is roughly level with the toy, slightly lower, using the natural perspective of a close-range tabletop toy display. Keep the camera position, orientation, and lens angle of view fixed throughout, with no cuts, panning, translation, dolly movement, orbiting, digital zoom, or artificial shake.

Use stable, soft basic lighting to clarify facets, curves, holes, joints, and finger contact. The main light may be placed above and toward the front left, with moderate fill to keep structures readable. Do not reproduce the original product-photography highlights, reflection directions, or source-video shadows, and do not use hard spotlights, colored rim lights, or a dramatic black background.

Keep the geometry of the main chest armor, helmet, muzzles, claws, and grip areas identifiable, with depth layers for the background models arising from actual scale and distance. Depth of field, continuous focus tracking, motion blur, exposure changes, background bokeh, and realistic reflections are not required. Cropping, perspective changes, and background occlusion after the foreground approaches must result from real three-dimensional position changes, not from blur that conceals structure.

## 4. Allowed reconstruction

You may choose mesh construction, subdivision or hard-surface modeling methods, rigging and constraint setups, finger control methods, simple matte materials, and basic lighting organization, provided the result is editable and replayable and implements the L3 geometry, contact, and action defined here. The hands must have sufficient joint movement to pinch, hold, and rotate the object; do not reuse a low-granularity approach with "no joints, only whole-object translation."

The invisible back may only be a geometric continuation compatible with the visible shells, joints, and building-block structure. Indistinct internal connections may be adjusted to avoid intersections, but this must not change visible silhouettes, armor thickness, weapon count, shoulder asymmetry, or key contact relationships, or invent unconfirmed internal structure.

Dense micro-engraving, dot patterns, and surface decoration that do not affect identification or understanding of the action may be simplified, but armor layering, connecting straps, paired holes, movable joints, guard-plate pivots, barrel collars, segmented claws, the ribbed arc strap, and foot steps must be preserved. Being static or in the background is not a reason for deletion; do not reduce the two background models to blurred placeholder blocks.

Hand movement may include slight natural tremor and grip redistribution, while the mecha's joints undergo only very small passive changes accompanying the overall display. Do not add arm-swinging performances, stepping, releasing the toy, disassembly or assembly, weapon firing, or other events. Keep the tabletop, background, two rear models, and camera fixed. Follow the sole timeline below, without adding shots or transitions, or adding substitute actions because appearance has been simplified.

## 5. Shot plan and sound requirements

All segments below belong to the same continuous fixed-camera shot; the segmentation does not indicate cuts. Left and right refer to screen directions. The domed shoulder armor and twin-barrel weapon always belong to the same side, and their identities must not swap during rotation. All material auxiliary colors and basic lighting remain stable throughout.

### [00:00.000–00:00.300] Initial three-quarter pose

Start from the pose and composition constrained by the input image. The mecha is turned toward frame right, with the left domed shoulder armor, forearm guard plate, twin-barrel weapon, and rear-outer ribbed component more prominent; the right single gun barrel extends forward and to the right. The pointed top nearly touches the upper edge, while both feet remain visible below. Both thumbs and the fingers continuously pinch and support the legs, with only extremely slight holding micromovement. The two small background models remain stationary at the rear right, with layers formed by actual distance, smaller scale, and occlusion; defocus is not required.

### [00:00.300–00:00.800] Both hands turn the mecha forward

Both hands maintain leg contact and smoothly rotate the entire mecha together, gradually bringing the chest armor, pointed helmet's central ridge, and both legs toward the camera. In the later part of this segment, establish a clear front-facing close shot in which the asymmetrical shoulder structures and the distinction between twin barrels on one side and a single barrel on the other are readable at the same time.

The thumbs roll slightly on the armor while the rear fingers maintain support, without releasing or abruptly jumping from their original contact points to another position. The model does not walk by itself; both feet move with the overall rotation. The camera and background remain still.

### [00:00.800–00:01.600] Slightly past frontal to display the other side's thickness

Rotate slightly past fully frontal so the thickness of the folded-panel shoulder cover, joints, and single-barrel weapon on frame right becomes easier to see. The mecha's chest front remains the main display surface; do not turn to the back. Then pause briefly and make small angular adjustments.

The pointed top and feet remain largely in frame, and the hands provide stable support at the bottom. The domed shoulder armor recedes relatively toward the side, but must not disappear or change shape as a result. The chest V-shaped grooves, shoulder-root connecting-strap studs, and paired circular holes gradually reveal a more complete front-to-side relationship.

### [00:01.600–00:02.800] Both hands bring it closer to the camera

Both hands continuously carry the mecha closer to the camera, moving the subject from a close shot into a torso close-up. The chest armor, shoulder roots, forearms, and pelvis gradually grow larger. The upper tip of the helmet crosses the top edge first, while the feet and most of the palms are gradually cropped by the lower edge. Preserve real perspective changes; do not scale the model itself or move the camera.

The foreground mecha increasingly occludes the rear-right models, leaving only small portions of their silhouettes and local auxiliary-color regions visible in the background. Nearby barrels, claws, front chest armor, nested edge lines, holes, and joints must still be rendered according to actual geometry; depth-of-field softening is not required. The hands remain partially visible at the bottom, continuously holding the legs without touching the tabletop.

### [00:02.800–00:03.300] Turn back toward the domed-shoulder side at close range

At very close range, smoothly rotate the mecha back from its slight angle toward the other side, passing through frontal and bringing the domed-shoulder side closer to the camera again. The chest armor still occupies most of the center of the frame, while the helmet top and lower legs remain cropped.

As the whole object turns, the left twin-barrel gun changes its screen direction from diagonally forward to more nearly toward the camera, while the right single gun barrel gradually extends laterally toward frame right. This change comes from rotation of the entire toy, not independent barrel aiming or camera orbiting. Preserve the segmented structure and opening of the near-side claw; do not use blur to conceal armor or connection relationships.

### [00:03.300–00:04.400] Maintain a close-range side-detail display

Maintain a slight three-quarter pose with the domed-shoulder side more prominent, and tilt the model slightly. Display the curved and faceted surfaces of the domed shoulder armor, the circular pivot and few edge bumps on the large forearm guard plate, and the width, thickness, and segmented silhouette of the curved rear-outer ribbed component. The right single gun barrel extends toward frame right, with a clear connection preserved between the gun body and the thick claw.

The broad front chest armor, diagonal grooves, curved layered waist lines, and shield-shaped pelvic border remain at the center of the frame throughout. The lower legs and pointed helmet top remain partly cropped, while visible finger and nail outlines change naturally with the holding position. Simple matte materials and basic lighting remain stable. Do not create metallic shoulder highlights, the small red mark beside the nail, light flicker, or color changes.

### [00:04.400–00:05.500] Pull back while maintaining a three-quarter side view

Both hands pull the mecha away from the camera. The model gradually becomes smaller, and the pointed helmet top fully re-enters the frame, with empty space appearing above it. Maintain or slightly increase the three-quarter angle turned toward frame right; the subject may be slightly left of its final centered position.

The side relationships among the domed shoulder armor, twin-barrel gun, outer forearm guard plate, and ribbed arc strap become more complete. The two rear-right models reappear as occlusion is removed, retaining their positions and size relationship. The model's feet may still be close to or partly beyond the lower edge, while the palms and thumbs once again occupy a larger area at the bottom of the frame.

### [00:05.500–00:06.100] Turn forward again and adjust the grip

Continuously turn from the side back to frontal while returning the subject to the center. The pointed helmet's central ridge, V-shaped chest layer lines, pelvic guard plate, and gap between the legs gradually align in a frontal relationship. The domed shoulder armor returns to frame left, and the folded-panel shoulder cover is on the right, with both sides' weapons turning forward with the body.

Both thumbs settle securely back against the front-outer sides of their respective lower legs, while the other fingers extend slightly and adjust their support behind. Do not release, switch hands, or allow finger penetration. The two background models remain stationary at the rear right, preserving actual depth and occlusion relationships.

### [00:06.100–00:07.000] End held steady, frontal and centered

Maintain a frontal close shot with a small amount of light background above the pointed helmet top. The chest armor and both arms are fully readable, and both feet are close to the lower edge, with partial cropping allowed. The hands remain in the lower part of the frame, with thumbs steadily pinching the legs and other visible fingers naturally spreading toward the sides.

Retain only slight holding micromovement that gradually settles; do not continue approaching or make another large turn. The two small rear-right models remain in their original positions, and simple materials, auxiliary colors, and basic lighting remain stable. The last frame maintains this frontal display state, with no fade-out, cut to black, subtitles, or end credits.

Sound: Deliver the entire clip silent, with no music, dialogue, sound effects, or audio track.

Output specification:
{"duration_seconds": 7.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 210}
