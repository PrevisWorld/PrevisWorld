CASE_ID: youtube_zNZ3tUMjHS0_i2v
Target level: L2

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model animation** of a single humanoid robot performing a solo dance empty-handed in a studio set. This production render is the final video, with no subsequent video or appearance processing stage. Complete editable proxy geometry, joint animation, camera, simple matte materials, basic lighting, necessary checks and repairs, and the complete video.

Represent the robot using ellipsoids, boxes, cylinders, wedge blocks, and simple combinations, preserving the coarse proportions, placement, and pose specified by the input image, as well as the dance, support, and cinematographic relationships specified in this document; do not create instance-level mechanical appearance. Do not restore detailed visors, curved shells, mesh neck frames, mechanical internals, complete mechanical hands, cables, decoration, or surface details for close shots, visual appeal, or to make it "look more like the real object."

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, without the original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and starting composition at second 0; subsequent motion, cinematography, and timing are specified in this document. Representation granularity and appearance must follow the L2 requirements in this document; do not use the input image to restore colors, textures, materials, lighting and shading, or fine geometry removed at this level. All images, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, compositing input, or package it into the project.

Use Blender 4.5.3 LTS. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional scenes in the final video and the delivered project must use Cycles.

The production specifications are as follows:

- 1280x720 landscape, one hundred percent output scale.
- Constant 30 fps, 28 seconds, 840 frames in total, with the project range set to frame 1 through frame 840.
- Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to the valid frame range.
- The last frame starts at 27.967 seconds, and the ending pose must be reached at frame 840.
- Do not change the rhythm of the motion through frame-rate relabeling, overall speed changes, stretching, or repeated still frames.

Use only simple matte materials and stable neutral auxiliary colors to distinguish the subject, joints, floor, and background. Colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. The robot's main blocks may be light gray-white, with joints and connecting blocks in grays of different brightness; matching the input image's original colors is not required. Use basic lighting to keep shapes, contact, and occlusion readable; do not reproduce realistic metal, glossy black reflections, complex textures, studio light reflections, photographic lighting and shading, depth of field, or motion blur.

Remove ordinary text, trademarks, and decorative patterns; do not add any lettering in this case. Ignore unrelated overlays such as watermarks, account names, added subtitles, scrolling comments, and stickers: do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound; do not read or transcribe the audio track or use sound to supplement visual facts. The final video must have no audio track.

Final deliverables go to `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered using Cycles from the final project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: reopenable and replayable, retaining the final proxy geometry, animation, materials, basic lighting, camera, and necessary self-created resources and caches.
- `scene_manifest.json`: valid JSON consistent with the saved project and final video.
- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene, including the animation and required resources, without relying on temporary callbacks that exist only in the current process.

Place previews, temporary frames, and inspection records in `/workspace/work/`, and save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Truthfully record the actual software version, device configuration, evidence of rendering and encoding execution, sources of self-created resources, inspection history, findings, and repairs; do not guess unknown information or unconfirmed items, and do not mark unfinished work as complete.

## 2. Reference roles

The input image provides constraints only for the starting subject, coarse proportions, entity relationships, pose, and composition; it is not an appearance-reproduction target. This document specifies subsequent motion, joint and support relationships, camera changes, and timing. Extend unseen areas only to the minimum required for coarse volume, connections, and motion; do not invent hidden machinery, interfaces, equipment, rooms, or new subjects.

Use only procedural geometry for this case, simple materials, and general-purpose tools. Do not read other cases or supplementary visual references, or search for, download, or obtain ready-made models, textures, HDRIs, material packs, or videos through external generation services; do not circumvent these restrictions through webpage screenshots, caches, or third-party downloads. Scripts, projects, and inspection records created during production of this case may be used. Save necessary self-created resources and caches with the project and record their sources.

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; use the runtime definitions for full names, prefixes, and parameters. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and inspection. Connect only to this case's scene; do not inspect other concurrent cases. Select the actual rendering device according to the available environment and verify it from execution evidence; do not treat a saved GPU mode as proof that a GPU was actually used.

`scene_manifest.json` contains five main fields:

- `SCENE_TITLE`: scene title.
- `SCENE_SUMMARY`: summary of the final L2 proxy scene and principal actions.
- `SHOT_PLAN`: actual shot time intervals, camera, and necessary cinematographic notes; do not register action segments as cuts.
- `ENTITY_MANIFEST`: mapping between stable entities and actual object names in the project, using descriptions of coarse proxies and necessary moving parts; deleted appearance fields are not required.
- `KEY_EVENTS`: key event times and contact and support relationships.

All robot blocks and joints belong to the same continuous subject; parts revealed after a turn are not a new robot. The manifest cannot replace inspections; do not add appearance accessories or unverified evaluation conclusions.

Choose the fastest effective inspection method for each purpose: use numerical checks and animation evaluation to check specifications, joint motion, and contact; use the viewport, Workbench, or fast EEVEE checks for silhouettes, composition, occlusion, foot placement, and motion; finally, use necessary representative Cycles frames to confirm the readability of simple matte materials, auxiliary colors, basic lighting, and proxy forms. Focus on principal action states, single-leg support, overlapping arms, foot placement, and the final state, and consolidate repairs; rerendering the full video after every adjustment is not required.

For every inspection actually performed, record its purpose, time, scene version, engine, resolution and quality settings, findings, and repairs; record numerical checks separately from visual checks. There is no fixed number of inspection rounds. Do not repeat inspections that provide no new information, and do not calculate or verify hashes. Fast previews cannot prove that the production Cycles final video is correct, the viewport cannot replace the final video, and preview frames must not be mixed into the production video. Restore Cycles and the production specifications before final saving and rendering.

Before completion, reopen the final project and verify the actual Blender version, Cycles settings for all final-video scenes, dimensions, output scale, 30 fps, camera, and animation. Fully decode `scene.mp4` and verify 840 frames, 28 seconds, constant frame rate, encoding, pixel format, no audio track, and no unrelated overlays; use actual render records to confirm that no preview frames from other engines were mixed in. Verify that the source code is executable, resources can be rebuilt, and the manifest matches the actual implementation. Report only actual deliverables, technical results, inspection history, and limitations.

## 3. Must preserve

### Scene and stable entities

There is only one humanoid robot throughout, with no real humans, other robots, dance partners, or carried objects. The robot dances alone on a spacious, flat floor, with a large studio backdrop proxy behind it and sufficient surrounding clearance for arm extension, side steps, and knee raises.

Represent the floor with a plane or thick slab extending from the foreground to behind the robot. Preserve several long, straight, parallel, fixed floor markings, represented as simple gray surface strips; do not create surface stains or fine textures. They contribute to the starting composition and perspective changes after camera movement, and must not move or rotate with the robot. In the starting image, the markings slope downward from left to right, their spacing contracts in the distance through perspective, and some enter from the image edges; subsequent projection changes must result from actual camera repositioning.

Represent the studio backdrop with a large matte background panel or simple background blocks, maintaining a clear front-to-back relationship with the floor. Preserve only the necessary large structural placeholder silhouettes on the left and along the upper edge; remove folds, subtle patterns, and small studio components, and do not build a clearly defined room or identifiable equipment. The floor-backdrop boundary is behind the robot, initially approximately in the lower-middle part of the image; do not add a bright decorative border line.

Preserve a fixed hanging-line proxy above, represented by a thin straight rod or thick line geometry. It initially hangs down from the upper edge of the image slightly to image right of the robot's head, ending above the head. It does not touch the robot and is not a pull cord or safety support. Camera movement may change its image position, but the entity itself does not move.

### Robot proxy components and proportions

The robot retains slender human-like coarse proportions: shoulders wider than the waist, relatively long legs, and basic thickness differences between limb segments. It starts facing the camera frontally, centered, with the entire body visible from head to feet; its standing height occupies approximately sixty percent of the image height, with substantial background space above the head and on both sides and floor visible below the feet. The feet are approximately hip-width apart, the knees nearly straight, both arms hanging at the sides, and the hands lightly curled in a relaxed state.

Use the following proxy components:

- **Head and neck**: use a vertical ellipsoid or slightly tapered egg-shaped coarse block for the head, without facial features, eyes, a mouth, or an expression screen. Do not create a reflective visor, visor frame, or detailed curved head surfaces. Connect the head to the shoulders and chest with a short cylinder or a few simple connecting blocks for the neck; do not retain grid ribs or perforated structures.
- **Torso**: represent the chest with a box or wedge block wider at the top and narrower at the bottom, preserving shoulder and chest width and the narrowed waist; do not create armor seams, grooves, segmented panels, inserts, or localized openings.
- **Waist and pelvis**: preserve a narrow, relatively open connecting section between the chest and pelvis blocks, represented by a central short cylinder and a few coarse connecting blocks. Preserve waist narrowing, chest-to-pelvis spacing, and hip movement space; do not reconstruct mechanical internals through piles of rods. Represent the pelvis with a simple block, without reproducing shell wings, V-shaped armor, or mechanical holes.
- **Upper limbs**: use segmented cylinders or simple tapered cylinders for the upper arms and forearms, connected with spherical or short cylindrical shoulder, elbow, and wrist joints. Preserve differences in segment length, necessary thickness variations, and freedom of motion. Remove forearm frame channels, narrow internal rods, dark joint seams, and shell details.
- **Hands**: use palm blocks to express empty hands, palm orientation, and wrist flexion. Because this case explicitly includes open palms, spread fingers, and lightly curled finger gestures, the minimum movable coarse finger segments needed for these gestures may be added; do not create complete detailed five-finger mechanical hands, fingertip shapes, dark inter-segment seams, or tiny connections. Ordinary reaching and arm sweeps should primarily use palm-block trajectories and orientations.
- **Lower limbs**: represent the thighs and lower legs with segmented cylinders or simple tapered cylinders, preserving their relatively long, thin proportions and hip, knee, and ankle joints. Remove layered protective shells, rods along the legs, gaps, cables, and metal internals.
- **Feet**: use low wedge-shaped foot blocks extending forward, preserving basic thickness, wider fronts, narrower heels, and sole orientation; do not create sole textures or mechanical toes.

Preserve necessary gaps between the chest, pelvis, and legs and under the armpits so that arm raises, knee raises, and weight shifts work. All connections must remain continuous during motion, without disconnection, stretching or shrinking rigid blocks, or interpenetration.

### Motion and cinematography

The dance is performed jointly through the shoulders, elbows, wrists, neck, waist, hips, knees, and ankles; explicit open palms and lightly curled fingers are supported by the minimum coarse finger segments. Preserve continuous arcing arm sweeps, alternating left and right reaches and raises, retractions, knee raises, lateral foot placements, small forward extensions, and brief single-leg support. The motion has a mechanical character but must not teleport between segments; do not replace joint motion with whole-robot translation, rotation, or scaling.

During support phases, soles remain stably planted on the floor, without floor penetration, floating, or sliding. Release contact before lifting a foot and establish support after placing it; coordinate the waist, hips, and support leg with weight shifts. During arm overlaps, preserve real front-to-back occlusion and gaps among the hands, forearms, head, and chest block.

The entire video is one continuous shot, without cuts, split screens, black frames, or abrupt position jumps, and the full body and extremities of the motion must remain readable throughout. The camera is approximately at the robot's waist-to-chest height, nearly level and angled slightly downward toward the floor, with natural perspective rather than orthographic projection. The initial wide shot is nearly stationary, then becomes a slightly closer full-body composition through slow actual repositioning and a small approach; do not simulate camera movement with digital cropping or subject enlargement. The segments in section 5 indicate action phases only.

Basic lighting serves only to identify blocks, joints, foot-floor contact, and front-to-back layering. Do not reproduce the original image's visor highlights, metal edge reflections, or studio lighting and shading, and do not add colored emission, smoke, abrupt brightness changes, or focus changes.

## 4. Allowed reconstruction

You may choose the procedural proxy geometry, rig, constraints, IK, and animation implementation, but must preserve the specified proportions, contact, support, motion paths, and timing. Simple proxy-joint connection forms may be adjusted, but do not restore shell details, mesh frameworks, mechanical rods, cables, or complete mechanical hands that have no role in events.

Fill unseen areas only with the coarse volume necessary for motion and connections; do not add weapons, antennas, backpacks, colored lights, facial features, identifiers, or decoration.

You may adjust the uniform scene scale, basic lighting, and camera path without changing the input image's starting proportions and composition, to ensure subsequent full-body composition and motion clearance. Floor markings, background, and hanging line must remain fixed; do not change their entity positions to fake camera movement. Background details may be merged according to L2, but floor markings and the hanging line that contribute to composition or perspective changes must not be deleted.

Preserve the slight stabilizing adjustments already present in the specified motion; do not add large shaking, handheld wobble, new dance steps, or replacement actions. All animation, rigging, and resource organization must be replayable; read actual evaluated results at multiple times to confirm that joint motion really takes effect, rather than judging completion merely from the existence of animation curves.

## 5. Shot plan and sound requirements

The following is the sole timeline, continuously covering the entire video. Left and right directions refer to the image at that time; in the starting frontal pose, the robot's own right arm and right leg are on image left, and its own left arm and left leg are on image right. Maintain limb identities as the torso turns; do not swap left and right parts. Gestures must always be expressed using palm blocks and necessary coarse finger segments, without restoring detailed mechanical hands. The entire video is silent, with no subtitles or sound.

### [00:00.000–00:00.700] Frontal standing pose, initiating both arms

Start from the full-body frontal standing pose constrained by the input image, with both feet grounded approximately hip-width apart and both hands beside the outer thighs. First move both arms gently away from the torso, then bend the elbows and raise them in front of the body; the hands open slightly from their lightly curled state, with very slight loosening of the knees.

The camera is nearly stationary, the robot is centered, and the parallel floor markings slope toward the lower right of the image; the overhead hanging line is fixed. Preserve the input image's coarse proportions, relative positions, and empty space in the first frame, rendered from actual three-dimensional proxies.

### [00:00.700–00:02.450] Alternating hand extensions and retractions in front of the body

Both hands first move into the area from the waist and abdomen to in front of the chest. The left hand on image right rises higher and reaches forward, while the right hand on image left remains lower and then crosses the abdomen, forming forward-reaching poses at different heights. At approximately 1.750 seconds, the left hand is in front of the shoulders and chest, and the right hand crosses to the center of the waist and abdomen, with wrists and necessary coarse finger segments rotating with the motion.

Both arms then gradually lower, and the hands again approach either side of the abdomen and waist. Both feet remain grounded, with a slight lateral torso adjustment to shift weight. The camera makes only a very small, smooth repositioning, without sudden enlargement.

### [00:02.450–00:03.500] Low arm sweep toward image left

The right arm opens diagonally downward toward image left from in front of the body, gradually straightening the elbow and opening the palm; the left forearm remains across the lower front of the body, then begins lifting upward. The shoulders and chest rotate slightly with the sweep, while the head remains mainly facing the camera.

Both feet maintain support without lateral sliding. The robot remains near the image center, with full room for arm extension.

### [00:03.500–00:05.250] Raise the left arm, lift the left knee, then step down toward image right

The left hand on image right rises with a bent elbow to above and in front of the head and continues extending higher; the right arm remains extended diagonally downward toward image left, forming a high-low diagonal. Simultaneously lift the left knee forward, taking the left foot off the floor and transferring weight onto the right foot on image left; the support leg, waist, and hips make small stabilizing adjustments.

The left leg then transitions from a bent knee into a diagonal extension toward image right, with the sole approaching the floor and landing to form a wider stance. The left hand remains above the head, the right hand remains open, and then the right arm also opens upward. At approximately 5.250 seconds, both feet are grounded and both arms have opened to around shoulder level and above.

The camera repositions slowly. The floor markings still slope down to the right, but the slope begins to decrease.

### [00:05.250–00:07.350] Switch the raised hand, briefly extend the right foot forward

The right arm arcs upward from image left, bringing the right hand above and to the left of the head, then above and in front of the head; the left arm lowers from its high position to the front and side of the body. The waist and chest turn slightly toward image right, shifting weight onto the left leg.

The right foot on image left briefly lifts off the floor and extends forward with a bent knee, increasing how much the sole faces the camera; the left knee bends slightly to maintain support, without a jump. The right foot then lands back on image left, restoring the wide stance. By the end of the segment, the right hand reaches forward at shoulder-to-head height, with the left arm lower.

The camera continues repositioning slowly, with small left-right composition changes for the subject, but the robot remains in the central region.

### [00:07.350–00:09.450] Sweep across the front of the body, then raise a hand toward the upper right of the image

The right hand sweeps from its forward-reaching position across the front of the head and chest toward image right, with the arm briefly occluding the front of the head block. The left arm first hangs low, then extends forward toward image right, producing a period in which both arms sweep toward the same side.

The left arm then rises toward the upper right of the image, while the right hand lowers in front of the abdomen and chest, preserving changes in hand opening and closing and wrist flexion. Both knees loosen slightly, both feet are grounded, and the torso turns back toward a more frontal orientation with the arm sweep.

Actual camera repositioning makes the fixed hanging line gradually move toward image left in projection, while the floor markings become flatter.

### [00:09.450–00:11.550] Cross the raised arms, briefly lift a foot, restore the wide stance

The left arm sweeps from the upper right across the front of the head toward the upper left of the image, while the right arm crosses lower in front of the chest and abdomen, forming vertically layered crossings. The overlap occurs in front of the body, with gaps maintained between the hand blocks, forearms, and chest block.

The left foot briefly leaves the floor, with the body supported by the right foot, then the left foot lands toward image right. Both arms then lower together toward the lower front-left of the image, uncrossing and finally returning to a wide stance with both arms separated at low positions.

The camera approaches slowly, making the robot slightly larger in the image while keeping the entire head and feet visible.

### [00:11.550–00:13.000] Wide stance, open both arms from low positions

The robot maintains a stance wider than the hips, first opening both hands low at the sides. Both arms rise continuously outward, passing through diagonally downward extensions to near shoulder height, then forming a wide V angled slightly upward. Keep a slight bend in the elbows, with wrist rotation orienting the palms forward or slightly upward.

Both feet remain stationary, with slight sway in the waist and hips. The composition is closer than at the opening, with the robot's standing height occupying approximately nearly seventy percent of the image height, while retaining room for arm extension. The downward-right slope of the floor markings decreases further.

### [00:13.000–00:15.750] Bring both hands forward, alternate palm extensions

Bend the elbows from the open-arm pose to bring both hands in front of the body. The left hand is higher, close to the head and in front of the shoulder; the right hand first sits in front of the chest on image left, then moves toward the abdomen. The hands do not grasp each other.

Next, the right hand reaches forward toward the camera, first bending the wrist so that the ends of the coarse finger segments point downward, then rotating into a more squarely forward-facing extended-palm pose; the left hand lowers from in front of the head to near the chest and abdomen. The body shifts slightly from side to side, with both feet maintaining a wide stance. At approximately 15.750 seconds, the right arm is extended forward with the right hand near shoulder height, while the left hand is lower near the waist and abdomen.

The camera makes small, smooth movements; do not add reflections or other appearance changes as a substitute for camera movement.

### [00:15.750–00:17.850] Raise the right arm diagonally, open both arms, then switch sides

The right arm extends toward the upper left of the image, with the right wrist bent slightly downward, while the left arm lowers to a low position on image right. The right arm then gradually lowers to near shoulder height, and the left arm also opens outward, passing through a broad lateral pose with both arms.

Continue swapping the high-low relationship: the right arm lowers diagonally toward the lower left of the image, while the left arm rises on image right to shoulder height and slightly above. Maintain the wide stance, with slight knee and hip flexion and extension accompanying the lateral lean.

The camera repositions slowly, with the floor markings approaching horizontal and no cut.

### [00:17.850–00:20.000] Left arm high, briefly retract both hands, then raise the right arm

The left arm rises toward the upper right of the image with a slightly bent wrist, while the right hand stays near the abdomen and side of the body. The body leans slightly toward image right, with the left knee slightly bent and the right leg extended diagonally toward image left; both feet remain grounded.

Both hands then briefly retract in front of the chest, one higher and one lower, before the right arm opens toward the upper left of the image and the left arm lowers diagonally toward the lower right. Preserve the alternating arm-sweep rhythm; do not replace it with a continuously held pose.

The camera moves slightly, and the floor markings are now nearly horizontal.

### [00:20.000–00:21.700] Narrow the stance, sweep the left hand above and in front of the head

The right foot steps inward, narrowing the stance from wide to approximately hip-width. Release that foot's contact before the step, and stably plant both feet after landing; do not bring the feet together by sliding.

Both arms exchange high and low positions again: the left arm extends toward image right at shoulder height, while the right arm remains lower; the left elbow then bends, and the left hand sweeps from above to above and in front of the head block and then in front of it, while the right palm opens at the lower left of the image. The torso leans slightly, and the head turns gently with the gesture.

Maintain the closer full-body composition without cropping the feet.

### [00:21.700–00:23.500] Raise the right palm, then press forward and downward

The left hand lowers from in front of the head block to the chest and abdomen, while the right arm opens toward the upper left of the image, then bends at the elbow to bring the right palm in front of and slightly to the left of the head, facing the camera with coarse finger segments spread. The left hand stays lower in front of the waist and abdomen, with the palm facing slightly upward.

The right palm then slowly lowers to in front of the chest and extends forward, forming a clear forward-pushing pose, while the left hand remains lower. Both feet are grounded, with a slight lateral body lean.

The floor markings gradually change from nearly horizontal to sloping slightly upward toward image right, due to camera repositioning.

### [00:23.500–00:24.500] Lift the right knee into brief single-leg balance

The right hand rises from in front of the chest to above and in front of the head, with a bent elbow, while the left hand continues to stay lower in front of the waist and abdomen. Simultaneously raise the right knee on image left, lifting the thigh forward and upward, with the lower leg hanging naturally and the right foot clearly off the floor.

Transfer weight onto the left leg on image right, keeping the left sole stably grounded and making small ankle, knee, waist, and hip adjustments to maintain single-leg balance. At approximately 24.150 seconds, present a clear raised-knee pose; do not add hanging-line assistance, a jump, or both feet leaving the floor.

The camera must not approach suddenly; preserve full visibility of both the raised foot and the support foot.

### [00:24.500–00:26.250] Land the right foot, lower both hands from the chest and abdomen to low positions

Lower the right leg toward image left and ground the right foot again, first forming a slightly wide stance, then returning to approximately hip-width; when foot positions need to change, do so by lifting, moving, and landing again, without sliding a weight-bearing foot. The right hand lowers from above and in front of the head to below the head and in front of the chest, rotating the palm, while the left hand makes smaller coordinated retractions and extensions in front of the abdomen and waist.

Both hands then gradually lower and separate slightly toward the sides, with relaxed elbows and lightly curled hands, while the torso returns to a frontal orientation. By the end of the segment, both feet are stably grounded and both arms are low, preparing for the final arm opening.

The upward-right slope of the floor markings continues to increase slowly.

### [00:26.250–00:27.000] Open both arms to the sides

Both arms rise symmetrically outward from low positions, passing through diagonally downward extensions to a wide-open pose near shoulder height, with the palms gradually opening and wrists rotating naturally. At approximately 26.950 seconds, both arms are close to horizontal extension, with a slight height difference and without rigid locking.

Both feet remain grounded approximately hip-width apart, with the body mainly frontal. The robot is centered to slightly left of center, and the camera maintains slow, small movement and a closer full-body composition.

### [00:27.000–00:28.000] Raise both arms above the head and finish

Both arms continue upward and slightly forward from the sides, keeping a slight bend in the elbows. At approximately 27.650 seconds, both hands are already above the head, with palms open, necessary coarse finger segments spread, and a small natural height difference between the hands. Continue through the last frame, finally holding a balanced ending pose with both feet grounded and both hands raised above and slightly in front of the head; do not add a bow, hand retraction, turn, or exit from the image.

The camera continues repositioning smoothly, with the floor markings sloping upward toward image right and the studio backdrop and hanging line remaining fixed scene elements. Keep both raised hands and feet fully visible, reaching the last-frame state at frame 840, without a fade-out, cut, or subtitles.

Output specification:
{"audio": "silent", "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "duration_seconds": 28.0, "fps": 30.0, "orientation": "landscape", "shot_structure": "single", "end_frame": 840, "width": 1280, "height": 720}
