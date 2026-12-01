CASE_ID: youtube_zNZ3tUMjHS0_i2v
Target level: L3

## 1. Target result

Independently produce a 3D animation of a single humanoid robot dancing solo, empty-handed, in a studio set, meeting the **L3 detailed geometry clay model** requirements. This production render is the final video, with no subsequent video processing stage. Complete editable geometry, joint animation, cameras, simple matte materials, basic lighting, necessary checks and repairs, and the complete video. Preserve the specific silhouettes, shell surfaces, mechanical layers, openings, five-finger structure, coordinated joint motion, and continuous actions specified in the text; do not replace them with a generic robot or proxies made from a few primitives.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and starting composition at 0 seconds; subsequent actions, photography, and timing are specified by the text. Representation granularity and appearance must follow this query's L3 requirements; do not use the input image to restore colors, textures, materials, lighting, or shading removed at this level. All output frames, including the first frame, must actually be rendered from the 3D scene; do not use the input image as a texture, background, projection, compositing input, or package it into the project.

Use Blender 4.5.3 LTS. **The Cycles engine must be used to render and finally export the clay model video**, and all 3D scenes in the final video and the delivered project must use Cycles. Output is 1280x720 landscape, at one hundred percent output scale, constant 30 fps, 28 seconds, totaling 840 frames, with a project range from frame 1 to frame 840. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The last frame starts at 27.967 seconds, and the ending pose must be reached at frame 840. Do not alter the action rhythm by relabeling the frame rate, changing the overall speed, stretching, or repeating still frames.

Use simple matte materials and stable auxiliary colors: light gray-white for shells, dark gray for the faceplate, dark joint gaps, and cables, and medium gray for exposed rods, brackets, and mechanical connections; use light gray for the floor, with darker gray regions for floor markings, the studio backdrop, and the hanging line. Auxiliary colors must be applied to the Base Color of materials actually used for Cycles rendering, not merely set as viewport display colors. Distinguish shells, the faceplate, and mechanical structures primarily through real geometry and stable color blocks. Original colors, glossy black paint, silver metallic appearance, reflections, microsurfaces, or reproduction of source-image light and dark values are not required. Use basic lighting to make forms, openings, and front-to-back layers readable; depth of field, motion blur, realistic reflection and refraction, volumes, bloom, and source-video shadows are not required.

The robot in this case has no legible lettering that needs to be reconstructed; do not add brands, labels, or decorative patterns. Ignore unrelated overlays such as watermarks, account text, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound; do not read or transcribe the audio track, infer additional scene facts from sound, or produce dialogue, music, or sound effects. The final video must have no audio track.

Final deliverables go in `/workspace/exports/`:
- `scene.mp4`: The complete video actually rendered with Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the final geometry, animation, materials, lights, cameras, and necessary self-created resources and caches.
- `scene_manifest.json`: Valid JSON consistent with the saved project and final video.
- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene, including animation and required resources, without depending on temporary callbacks that exist only in the current process.

Place previews, temporary frames, and check records in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` there. Record the actual software version, device configuration, rendering and encoding execution evidence, sources of self-created resources, check history, findings, and repairs; do not guess unknown information or unconfirmed items, and do not mark unfinished work as complete.

Choose the fastest effective checking method for each purpose: use numerical and animation evaluation checks for specifications, whether animation takes effect, and contact relationships; use the viewport, Workbench, or fast EEVEE checks for silhouettes, composition, occlusion, foot placement, and motion; use necessary representative Cycles frames from the final project to confirm matte materials, auxiliary colors, basic lighting, and the readability of shells, openings, and mechanical layers. Fast previews cannot prove that the final Cycles clay model appearance is correct; do not rerender the entire video after every change. Check key states, transitions between action phases, support-foot contact, and the final state, then perform consolidated repairs before the production render.

For every actual check, record its purpose, time, scene version, engine, resolution and quality settings, findings, and repairs. Record numerical checks separately from visual checks. There is no fixed upper limit on review rounds; do not repeat checks that yield no new information, and do not compute or verify hashes. Preview settings must not contaminate the production project; restore Cycles and the production specifications above before the final save and render. Preview frames must not enter the final video, and viewport output cannot replace the final video.

Before completion, reopen the final project and verify the actual Blender version, Cycles settings for all final-video scenes, dimensions, output scale, 30 fps, cameras, and animation. Fully decode `scene.mp4` and verify 840 frames, 28 seconds, constant frame rate, encoding, pixel format, no audio track, and no unrelated overlays; use actual rendering records to confirm that no preview frames from other engines entered the final video. Verify that the source code is executable, resources can be reconstructed, and the manifest matches the actual implementation. Report only actual deliverables, technical results, check history, and limitations; do not record unverified passing conclusions.

## 2. Reference roles

The input image is used only to establish the visible subject, entity count, geometric proportions, local structures, relative positions, pose, and composition of the first frame; it does not impose L4 requirements for materials, exact colors, textures, or reproduction of lighting and shading. This text specifies L3 geometric representation, stable auxiliary colors, action order, support relationships, subsequent composition, and camera movement. For unrecognizable internal parts, retain only the visible mechanical layers without inventing functions; the back should only be a reasonable geometric continuation consistent with the visible structure, without adding key hidden interfaces, new equipment, rooms, or new subjects.

Produce the scene using only procedural geometry for this case, simple material nodes, a basic environment and lights, and general-purpose tools. Do not read other cases, historical models, design observation records, or additional visual references, and do not call external asset search, download, third-party download services, or image generation services. Downloading textures, HDRIs, models, and material packs is prohibited, including color, normal, roughness, displacement, and environment maps; do not obtain supplementary materials through webpage screenshots or caches. Do not substitute textures, external video, or elaborate materials for key structures such as shells, mechanical openings, rods, fingers, and floor markings. Scripts, projects, caches, and check records created during production of this case may be used; save necessary self-created resources with the project and truthfully record their sources. The actual working-directory mapping is provided by the execution context.

If the execution environment provides Blender MCP (service name blender), `get_scene_info` may be used to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters follow the runtime definitions. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and checking. Connect only to this case's scene, and do not inspect other concurrent cases. Select the actual rendering device according to the available environment and verify it from execution evidence; do not treat a saved GPU mode as proof that a GPU was actually used.

`scene_manifest.json` contains five main fields: `SCENE_TITLE` records the clay model scene title, `SCENE_SUMMARY` records a summary of the actually implemented scene and main actions, `SHOT_PLAN` records actual shot time intervals, cameras, composition, and camera movement, `ENTITY_MANIFEST` records the mapping between stable entities and real object names in the project, and `KEY_EVENTS` records key event times and contact and support relationships. Although the robot consists of many parts, it remains the same subject; parts must belong to a stable identity, and parts revealed after a turn must not be recorded as a new robot. The manifest describes the actually implemented L3 geometry, actions, and relationships; it need not record removed reflections, realistic materials, or focus effects, and must not add appearance accessories or unverified evaluation conclusions.

## 3. Must preserve

### Scene and stable entities

There is only one humanoid robot throughout, with no real people, other robots, dance partners, or carried objects. The robot dances solo on a spacious light gray floor, with a dark gray studio backdrop behind it and enough surrounding clearance to extend its arms, step sideways, and raise its knees.

The floor extends from the foreground to behind the robot and is a flat matte light gray surface; do not reproduce small light and dark marks. Several long, straight, parallel thin dark gray lines cross the floor; nearer lines appear thicker in perspective, and some enter from the image edges. Represent the fixed markings with narrow strip geometry or geometric color blocks actually located on the floor; they must not move or rotate with the robot. Initially, the lines slope downward from left to right in the image, with spacing compressed by perspective into the distance; later directional changes must result from actual camera repositioning, not movement of the markings.

The rear studio backdrop is broad; use a matte dark gray curved surface to preserve its main vertical undulations and folds, without reproducing fine dark patterns. Retain the existing faint outlines of dark studio structures at the left side and upper edge, without expanding them into a clearly defined room or adding recognizable equipment. The floor-backdrop boundary lies behind the robot, initially roughly in the lower-middle part of the image; preserve their positional relationship without adding a bright strip to emphasize the boundary.

A thin dark line hangs motionless overhead, initially slightly to image right above the robot's head, descending from the upper edge and ending above the head; it does not touch the robot and is not a pulling line or safety support. Its horizontal position in the image changes later as the camera repositions, while the entity itself remains fixed.

### Overall robot proportions and head and neck

The robot is slender and human-proportioned, with shoulders wider than its waist and long legs; its limbs are not simple constant-diameter cylinders. At the opening, it faces the camera from the center of the image, with its entire head and feet visible; the standing subject occupies about six tenths of the image height, with substantial background space above the head and on both sides, and floor visible below the soles. The feet are about hip-width apart, the knees nearly straight, the arms hanging naturally at the sides, and the mechanical hands slightly relaxed and curled.

The head is vertically ovoid, rounded at the top and gradually tapering toward the bottom. Its front is a continuous smooth dark gray matte faceplate, with no visible human facial features, eyes, mouth, or expression screen; do not reproduce studio-light reflections. A relatively narrow light gray-white outer frame encloses both sides and the lower edge of the head, narrowing toward the neck; do not replace it with a head with facial features or an ordinary sphere.

The neck is slender, with a light gray-white open external framework extending from the base of the head to the upper shoulder and chest edge. Thin, narrow curved ribs enclose multiple dark openings of different sizes, shaped as rounded triangles and ovals. Preserve real holes and dark layers inside them rather than substituting a flat printed grid. Both sides of the neck base form a sloping shoulder collar; maintain real rib thickness and a plausible head-neck connection during head turns.

### Chest, abdomen, pelvis, and local limb structures

The chest shell is light gray-white matte rigid armor, broad at the shoulders and chest and tapering at the lower edge; its front surface combines gentle curves and faceted shaping rather than being a pure box. A fine central vertical seam runs downward along the chest, with a small, narrow dark slot-like structure in the middle; diagonal boundaries on the left and right of the lower half form an approximately segmented structure. The bottom edge of the chest shell has recesses and variations that clearly expose the mechanical waist structure. Retain small dark holes or inserts on the upper chest near the shoulder collar only at the visible locations described; do not add labels or decorative patterns.

The abdomen and waist have no fully enclosing shell. Between the chest shell and pelvis, a section of medium gray and dark gray mechanical layers is exposed: paired cylindrical components on the left and right, a central dark block, transverse brackets, narrow rods, connectors, and a few dark cables, forming upper and lower layers with depth. Preserve the open waist appearance, paired parts, and color-block separation between shells and internal structures; do not depict them as an abdominal texture or replace them with a single thin column.

The upper pelvic edge has light gray-white shell wings spreading to the left and right. Front components form a V-shaped contour tapering to a point at the lower center, with a central dark opening and mechanical connections; joints remain exposed below the hips. Maintain real gaps between the abdomen, pelvis, and both legs.

The shoulders have rounded light gray-white caps and joint seams separating them from the upper arms. Upper-arm shells swell slightly before tapering, and the elbows have circular or curved connectors and dark gaps. The forearms are relatively long and slender, with light gray-white outer shells forming distinct elongated rounded openings or frame slots along their length; medium gray narrow rods and dark mechanical layers are exposed inside, and the wrists taper further. Dark structures exposed at the armpits, inner elbows, and forearm openings must remain present when the arms rise, rather than being black strips drawn on closed surfaces.

Both hands are five-finger mechanical hands composed of light gray-white palm and finger shells and medium gray connectors, with distinct palm blocks, independent thumbs, and four segmented fingers. Fingers consist of narrow rigid segments with dark seams and small connections between segments, and rounded blunt tips. Preserve palm surfaces, independent motion of the thumb and other fingers, bending finger joints, and visible joint layers. Actions include open palms, slight finger curls, palm rotation, and wrist flexion; do not make all hands into grippers, glove blocks, or stationary fists. The hands remain empty throughout.

The fronts of the thighs consist of medium gray slender mechanical components and light gray-white side shells, wider at the hip ends and tapering toward the knees, with visible longitudinal rods, segmented edges, and dark seams. The knees are distinctly separate mechanical joints, exposing narrow connections, gaps, and dark interiors. The lower legs are long and thin, with light gray-white front guards tapering toward the ankles and medium gray rod-like components on the sides; a few short curved dark gray cables appear behind the knees and along the lower-leg sides, without adding long cables trailing on the floor. Mechanical components and shells maintain the same layout across actions and must not become new structures as the viewpoint changes.

Both feet are low, forward-projecting light gray-white wedge-shaped foot plates, with rounded blunt, slightly wider toe ends, narrower heels, and thin dark ground-contact edges underneath. Ankle joints are slender and rotatable, and the feet have real thickness. The sole direction must be apparent when a foot is raised; when standing and stepping, soles must not penetrate the floor, float, or slide during fixed-support phases.

### Actions and continuous camera

Actions are performed jointly by the shoulders, elbows, wrists, fingers, neck, waist, hips, knees, and ankles, with a mechanical character but without rigid stepwise teleportation. Arms sweep continuously in arcs, with the hands alternately extending, rising, and retracting; the legs perform knee lifts, lateral foot placements, small forward extensions, and brief single-leg support, while the waist and hips shift the center of gravity accordingly. Do not substitute whole-robot translation, overall rotation, or model scaling for joint-based dancing. Rigid shells must not stretch, parts must not disconnect, and overlapping arms must have real front-to-back occlusion without penetrating the chest shell.

The video is one continuous single shot, maintaining full-body readability throughout, with no cuts, split screens, black frames, or sudden position jumps. The camera is roughly at the robot's waist-to-chest height, nearly horizontal with a slight downward view of the floor, using natural perspective rather than orthographic projection. The initial wide shot is nearly stationary, followed by slow actual repositioning and a small approach to create a slightly closer full-body composition. Do not simulate camera movement with digital cropping or subject enlargement. The segments below are action phases, not cut points.

Basic lighting should stably reveal the head frame, chest-shell surfaces, open neck, waist and leg mechanisms, and palm and finger actions, while keeping the dark faceplate distinguishable from the backdrop. Simple contact shadows may help assess foot placement, but do not match source-image cast shadows, metallic highlights, faceplate bright spots, or floor brightness gradients. Do not introduce abrupt changes in exposure, color temperature, or focus.

## 4. Allowed reconstruction

You may choose modeling, rigs, constraints, IK, and mechanical-connection implementations consistent with the detailed silhouettes and actions above, using procedurally generated shells, rods, joints, cables, and fingers. Unrecognizable regions should only reasonably continue the visible shell thickness, connections, and dark layers, without inventing functions or key hidden structures, or adding weapons, antennas, backpacks, colored lights, facial features, extra markings, or decorations.

Scene scale, basic light positions, and camera paths may be adjusted slightly to maintain the initial geometric projection constrained by the input image, subsequent full-body composition, and clearance for all actions; do not alter the robot's relative proportions, initial entity positional relationships, or specified camera movement direction. Do not change the physical positions of floor lines, the backdrop, or the hanging line to fake camera movement, and do not remove described visible geometric features because the background is dark or the structure does not participate in the action.

Small cable bends consistent with joint motion, slight finger-joint adjustments, and small stabilization corrections may be added, without unsupported large shaking or handheld wobble. All baking, animation binding, and resource organization must be replayable; read actual evaluated results at multiple times to confirm that the actions genuinely take effect, rather than judging only from the existence of animation curves.

Simple material regions and basic lighting may enhance necessary layers, but must not restore L4 exact colors, realistic surfaces, reflections, textures, or photographic effects, or reduce detailed mechanical geometry to L2 proxies.

## 5. Shot plan and sound requirements

The following is the sole timeline and continuously covers the entire video. Left and right directions refer to the image at that time; the robot's own right arm and right leg are on image left in the initial front-facing pose, and its own left arm and left leg are on image right. Maintain limb identities as the torso turns; do not swap left and right parts. The entire video is silent, with no subtitles or sound.

### [00:00.000–00:00.700] Front-facing standing pose, initiate both arms

Begin from the full-body front-facing standing pose constrained by the input image, with both feet on the floor about hip-width apart and the hands outside the thighs. First move both arms gently away from the torso, then bend the elbows and raise them in front of the body; the fingers open slightly from their relaxed curl, and the knees loosen very slightly.

The camera is nearly stationary, the robot is centered, and the parallel floor lines slope toward the lower right of the image; the thin overhead hanging line is fixed in the studio set. Preserve the first frame's geometric proportions and front-to-back layers of shells, faceplate, and exposed waist and leg structures, using the matte auxiliary colors specified here rather than reproducing the input image's gloss or light and dark values.

### [00:00.700–00:02.450] Alternate extending and retracting both hands in front of the body

First move both hands into the waist-abdomen to chest area. The left hand on image right rises higher and extends forward, while the right hand on image left stays lower and then crosses the abdomen, forming a forward-reaching pose with staggered heights. At about 1.750 seconds, the left hand is in front of the shoulder and chest, and the right hand crosses to the center of the waist and abdomen, with wrists and fingers rotating along with the action.

Then gradually lower both arms until the hands again approach the sides of the abdomen and waist; both feet remain on the floor, and the torso makes a slight lateral weight adjustment. The camera makes only a very small, smooth repositioning, without sudden enlargement.

### [00:02.450–00:03.500] Low arm sweep toward image left

Extend the right arm diagonally downward from in front of the body toward image left, gradually straightening the elbow and opening the palm; the left forearm remains across the lower front of the body, then begins to lift. The shoulders and chest rotate slightly with the sweep, while the head remains mainly facing the camera.

Both feet remain supporting the body without sliding sideways. The robot stays near the center of the image, with full arm-extension clearance visible.

### [00:03.500–00:05.250] Raise the left arm, lift the left knee, then step down toward image right

Bend the elbow of the left hand on image right to raise it near the forehead, then continue extending it higher, while the right arm remains extended diagonally downward toward image left, forming a high-low diagonal. Simultaneously raise the left knee forward, lifting the left foot off the floor and shifting weight to the right foot on image left; the support leg, waist, and hips make small stabilizing adjustments.

The left leg then transitions from a bent knee to a diagonal extension toward image right, with the foot approaching and landing on the floor to form a wider stance. The left hand remains above the head, the right hand stays open, and then the right arm also opens upward. At about 5.250 seconds, both feet are on the floor and both arms have opened to around shoulder height and above. The camera slowly repositions; the floor lines still slope down to the right, but their slope begins to decrease.

### [00:05.250–00:07.350] Switch the raised hand, briefly extend the right foot forward

Arc the right arm upward from image left, bringing the right hand to the upper left of the head and then in front of the forehead; lower the left arm from its high position to the front and side of the body. Rotate the waist and chest slightly toward image right, shifting weight to the left leg.

Briefly lift the right foot off the floor from image left and extend it forward, with a bent knee and the sole facing the camera more; the left knee bends slightly to maintain support, without a jump. Then return the right foot to the floor on image left, restoring the wide stance. By the end of the segment, the right hand extends forward at shoulder height, and the left arm is lower. The camera continues slowly repositioning, with small left-right compositional changes of the subject while it remains in the central region.

### [00:07.350–00:09.450] Sweep across the front of the body, then raise a hand toward the upper right of the image

Sweep the right hand from its forward-reaching position across the head and chest toward image right, with the arm briefly occluding the dark gray faceplate. The left arm first hangs low, then extends forward toward image right, creating a phase in which both arms sweep toward the same side.

Then raise the left arm toward the upper right of the image and lower the right hand in front of the abdomen and chest, keeping palm and finger opening and closing and wrist flexion readable. Both knees loosen slightly, both feet remain on the floor, and the torso turns back to a more frontal orientation with the arm sweep. Actual camera repositioning gradually shifts the hanging line's projection toward image left and brings the floor lines closer to level; the hanging line and floor-line entities remain fixed.

### [00:09.450–00:11.550] Cross the high arms, briefly lift a foot, restore the wide stance

Sweep the left arm from the upper right across the front of the head toward the upper left of the image, while the right arm crosses lower in front of the chest and abdomen, creating layered high-low crossing; the overlap occurs in front of the body, preserving gaps between the hands, forearms, and chest shell.

The left foot briefly leaves the floor, with the body supported by the right foot, then lands toward image right. Both arms then descend together toward the lower front-left of the image, uncrossing and finally returning to a wide stance with both arms separated at low positions. The camera slowly approaches, making the robot slightly larger in the image while keeping its entire head and feet visible.

### [00:11.550–00:13.000] Wide stance, open both arms from low positions

The robot maintains a stance wider than its hips, with both hands initially low at its sides and palms and fingers open. Continuously raise both arms outward, passing through downward-diagonal extension to near shoulder height, then forming a broad V angled slightly upward. The elbows are not completely rigid, and the wrists rotate so the palms face forward or slightly upward.

The feet do not move, and the waist and hips sway slightly. The composition is now closer than at the opening, with the standing robot occupying about nearly seven tenths of the image height and still leaving arm-extension room. The floor lines' downward-right slope weakens further.

### [00:13.000–00:15.750] Bring both hands forward, alternate extending palms

From the open-arm pose, bend the elbows to bring both hands in front of the body. The left hand is higher, close to the face and front of the shoulder; the right hand is initially in front of the chest on image left, then moves toward the abdomen. The hands do not grasp each other.

Next, extend the right hand forward toward the camera, first bending the wrist so the fingertips point down, then rotating into a more forward-facing extended-palm pose; lower the left hand from in front of the face to the chest-abdomen area. The body shifts slightly left and right, while both feet maintain the wide stance. At about 15.750 seconds, the right arm extends forward with the right hand near shoulder height, and the left hand is lower near the waist and abdomen. The camera moves slightly and smoothly, maintaining readable occlusion relationships among the faceplate, hands, and chest shell; faceplate highlight changes are not required.

### [00:15.750–00:17.850] Raise the right arm diagonally, open both arms, then switch sides

Extend the right arm toward the upper left of the image, with the right wrist folded slightly downward, while lowering the left arm to a low position on image right. Then gradually lower the right arm to near shoulder height and open the left arm outward as well, passing through a broad lateral pose of both arms.

Continue exchanging their high-low relationship: lower the right arm diagonally downward on image left, and raise the left arm to shoulder height and slightly above on image right. Maintain the wide stance, with slight knee and hip flexion and extension accompanying the side lean. The camera slowly repositions, bringing the floor lines close to horizontal, without a cut.

### [00:17.850–00:20.000] High left arm, briefly retract both hands, then raise the right arm

Raise the left arm toward the upper right of the image, with a slightly bent wrist, while the right hand stays near the abdomen and side of the body. Lean the body slightly toward image right, bend the left knee slightly, and extend the right leg diagonally toward image left, with both feet still on the floor.

Then briefly bring both hands to the chest, one higher and one lower, before extending the right arm toward the upper left of the image and lowering the left arm diagonally downward on image right. Preserve the rhythm of alternating arm sweeps rather than turning this segment into a continuously fixed pose. The camera moves slightly, and the floor lines are now nearly horizontal.

### [00:20.000–00:21.700] Narrow the stance, sweep the left hand across the forehead

Take an inward step with the right foot, narrowing the stance from wide to nearly hip-width; release that foot's contact before the step and establish stable contact with both feet after landing, rather than narrowing the stance by sliding the foot.

Exchange the arms' high-low relationship again: extend the left arm toward image right at shoulder height while the right arm stays lower; then bend the left elbow and sweep the left hand from above to in front of the forehead and faceplate, while opening the right palm at the lower left of the image. The torso tilts slightly, and the head turns gently with the gesture. Maintain the closer full-body composition without cropping the feet.

### [00:21.700–00:23.500] Raise the right palm, then press forward and downward

Lower the left hand from in front of the faceplate to the chest and abdomen, and extend the right arm toward the upper left of the image; then bend the elbow to bring the right palm slightly left of the face, with the palm facing the camera and all five fingers open. The left hand is lower in front of the waist and abdomen, with its palm facing slightly upward.

Then slowly lower the right palm to chest height and extend it forward, creating a readable forward-pushing pose, while the left hand remains lower. Both feet remain on the floor, and the body leans slightly sideways. The floor lines gradually change from nearly horizontal to sloping slightly upward toward image right, due to camera repositioning.

### [00:23.500–00:24.500] Lift the right knee into a brief single-leg balance

Raise the right hand from the chest to near the forehead, with a bent elbow, while the left hand remains low in front of the waist and abdomen. Simultaneously lift the right knee on image left, raising the thigh forward and upward while the lower leg hangs naturally, with the right foot clearly off the floor.

Shift weight to the left leg on image right, with the left foot stably planted and small ankle, knee, waist, and hip adjustments to maintain single-leg balance. At about 24.150 seconds, present a clear raised-knee pose; do not add hanging-line assistance, a jump, or both feet leaving the floor. The camera does not suddenly approach and fully preserves both the raised foot and support foot.

### [00:24.500–00:26.250] Land the right foot, lower both hands from chest and abdomen to low positions

Lower the right leg toward image left and return the right foot to the floor, first forming a slightly wide stance and then bringing it back to nearly hip-width. Lower the right hand from in front of the forehead to below the face and in front of the chest, rotating the palm, while the left hand performs smaller coordinated retractions and extensions in front of the abdomen and waist.

Then gradually lower both hands and separate them slightly toward the sides, relaxing the elbows and maintaining natural mechanical finger curvature, while the torso returns upright. By the end of the segment, both feet are stably on the floor and both arms are low, preparing for the final arm opening. The floor lines' upward slope toward image right continues to increase slowly.

### [00:26.250–00:27.000] Open both arms to the sides

Raise both arms symmetrically outward from their low positions, passing through downward-diagonal extension into a broad pose near shoulder height, with the palms gradually opening and the wrists rotating naturally. At about 26.950 seconds, both arms are nearly extended laterally, with a slight height difference and no rigid locking.

Both feet remain on the floor, the stance is nearly hip-width, and the body is mainly front-facing. The robot is centered to slightly left of center, while the camera maintains slow, slight movement and a closer full-body composition.

### [00:27.000–00:28.000] Raise both arms above the head, finish

Continue raising both arms upward and slightly forward from the sides, keeping a slight bend in the elbows. At about 27.650 seconds, both hands are already above the head, with palms open and fingers spread, and a small natural height difference between the hands. Continue through the last frame, ending with both feet on the floor, the body balanced, and both hands raised above and slightly in front of the head; do not add a bow, hand retraction, turn, or exit from the image.

The camera continues smooth repositioning, the floor lines slope upward toward image right, and the backdrop and hanging line remain fixed studio-set elements. Fully preserve both raised hands and feet. The last-frame state must be reached at frame 840, with no fade-out, cut, or subtitles.

Output specification:
{"audio": "silent", "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "duration_seconds": 28.0, "fps": 30.0, "orientation": "landscape", "shot_structure": "single", "end_frame": 840, "width": 1280, "height": 720}
