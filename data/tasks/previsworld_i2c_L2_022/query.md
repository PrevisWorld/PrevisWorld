# CASE_ID: i2c_47f997acf5081f5ada80

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model video** of a street horizontal-bar competition under a canopy: only one athlete, starting in a raised-arm jumping pose with both hands not yet securely gripping the bar, continuously swinging, rotating around the bar, briefly releasing to turn and regripping on the same front horizontal bar of a fixed frame, finally rotating into support above the bar, gradually entering a near-horizontal face-down hold with straight-arm support, and maintaining it until the end. Preserve the coarse volumes, spatial layers, and occlusion relationships of the rear barriers, spectators, seated viewer, staff, weight equipment, building walls and windows, and overhead canopy. The entire video is a single continuous tracking shot with a handheld feel, without cuts.

The formal target for this task is the complete L2 rendered final video, with no subsequent video-processing stage. Complete editable basic geometric proxies, joint animation, gripping and release, camera, necessary checks and repairs, and the full video. Represent the subjects using a small number of boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations. Do not create instance-level appearance, and do not merely remove materials from detailed models and pass them off as L2.

**Cycles must be used to render and finally export the clay model video.** Use **Blender 4.5.3 LTS**, with Cycles for all three-dimensional scenes in the formal final video and the delivered project. Materials must use only simple matte surfaces, predominantly white and gray, with a small amount of stable auxiliary color. Auxiliary colors distinguish entities and layers; reproducing the original colors of the input image is not required. Colors must be written into the material Base Color actually used in Cycles rendering, not only set as viewport display colors. Use basic lighting that clearly reveals forms, contact, and spatial relationships. Realistic metal, glass reflection and refraction, skin, fabric, textures, depth of field, and motion blur are not required.

Output at 1280x720, with a one hundred percent output scale, constant 30 fps, a duration of 22.7 seconds, and 681 frames in total. The project frame range is frame 1 through frame 681. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t*30)+1, clamped to the valid frame range when outside it; the start time of the final frame is 22.667 seconds. The final state must be reached at frame 681. Do not globally change playback speed, stretch the duration, or change action speed by relabeling the encoded frame rate.

The valid on-site view in the input image is a relatively narrow central vertical window, with large solid-black borders on both sides. The final video must still be delivered on a landscape canvas, with the central on-site view occupying slightly more than forty percent of the full width and black borders maintained throughout. Do not stretch the on-site view horizontally or invent additional grounds on either side. The black borders may be implemented using solid-black masks generated for this case. All content in the central scene, including the first frame, must come from actual rendering of the three-dimensional scene.

Final deliverables in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered through Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable file retaining the final scene, animation, camera, simple matte materials, basic lighting, and necessary resources and caches created for this case.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, without depending on objects or callbacks that exist only in the current session.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the final proxy scene and action; SHOT_PLAN records the actual shot time intervals and camera; ENTITY_MANIFEST records the mapping between each coarse proxy entity, its necessary parts, and the real object names in the project; KEY_EVENTS records key event times and gripping, contact, release, and support relationships. The contents must match the final project and final video. Deleted appearance details do not need to be recorded, and unverified pass conclusions must not be entered.

Place previews, temporary frames, resources created during production, and check records in `/workspace/work/`; they must not be mixed into the formal video.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subject, number of visible entities, geometric proportions, relative positions, pose, and starting composition at 0 seconds. Subsequent action, cinematography, and timing are specified by this query.

Representation granularity and appearance are governed by the L2 requirements of this query. Do not restore colors, textures, materials, lighting and shading, or fine geometry removed at this level merely because some details are visible in the input image, including facial features, finger details, clothing folds, hair strands, muscles, tattoos, logos, and decorations.

**All output frames, including the first frame, must be actually rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, or pack it into the project.** Do not display the input image first and then transition into animation, or create a separate still frame first and begin three-dimensional rendering only from the second frame.

The input image governs the local occlusion between the athlete and front post in the first frame, raised-arm height, the state in which neither hand has established a closed grip, the person's distance from the mat surface, the barrier crowd, and the proportions of the central on-site window. These relationships must be achieved through actual proxy geometry and the camera.

No separate frozen camera movement clauses are provided for this case. Follow Section 5 for camera movement, without adding trajectory constraints on your own. If an additional red annotation line is present in the image, it is not an entity, surface texture, or athlete route and must not appear in any rendered frame. Posts actually present in the image are scene components and must retain their occupied space and occlusion relationships.

Use only procedural geometry and general-purpose tools to produce this case. Do not read other cases or supplementary visual references. Do not obtain ready-made models, textures, images, or videos from external assets, search, downloads, or generation services; do not download or fetch color, normal, roughness, or displacement maps, HDRIs, environment maps, or material packs. Scripts, projects, caches, and check records created during production of this case may be used. Clothing graphics, advertisements, flag text, or other decorative images do not need to be drawn.

Ignore unrelated overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Text, trademarks, and decorative graphics originally present on site are also removed from the L2 representation, but retain coarse proxies of their fabric panels, flag surfaces, advertising carriers, and similar supports if they contribute to layout or occlusion. Sound is not a source of visual facts.

If the execution environment provides Blender MCP, the service name is blender. get_scene_info may be used to query the scene, execute_blender_code to create or modify the scene and animation, and get_viewport_screenshot to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and checks. Connect only to the scene for this case, and do not assume unverified tool states or hardware configurations.

## 3. Must preserve

### Site, fixed frame, and building proxies

The site is beneath a large canopy along the outer edge of a building, in an activity area open to the outdoors, not an enclosed gym. The spatial order is: the horizontal-bar activity area and mat surface in the foreground, barriers and standing spectators behind them, and the building facade farther back; the canopy and beams are overhead. Preserve the relative distances, layers, and passage relationships of these areas. Do not construct off-screen rooms or additional grounds.

- **Mat surface**: Represent it with a flat plate of slight thickness, preserving the extent of the activity area, the footing plane, and the front edge. Remove rubber texture, wear marks, scuffs, and tiny seams that do not participate in events.
- **Fixed-frame posts**: Use slender square posts. In the first frame, preserve the very close left front post, the right front post, and the rear post visible behind the athlete near the middle. Build other necessary connections only according to visible relationships in the input image and reasonable geometric continuation; do not invent additional frame structures. The post tops are slightly higher than the horizontal bar. The left front post must create the local occlusion specified by the input image, after which its screen position changes with real camera movement. Remove evenly spaced small holes, narrow bright edges, wear, screws, and tiny metal connectors. Do not replace the posts with thick round pipes.
- **The front horizontal bar being used**: Represent it with a relatively thin cylinder spanning the two front posts and crossing the image diagonally in perspective. Preserve its actual grippable diameter, length, height, and connection positions on the posts. Retain only coarse connection blocks needed to express the fixed relationship at the joints; do not make fasteners.
- **Other fixed connecting bars**: Use necessary lateral and depthwise members to preserve the frame's front-to-back relationships, occlusion, and movement clearance. The front horizontal bar and rear members must have a clear depth distinction. Every grip and regrip returns to the same front horizontal bar, and the entire frame must not move with the athlete.
- **Canopy**: Represent it with large thin plates and a small number of wide beams. Preserve the broad panel layout, beam directions and thicknesses, overhead coverage, and low-angle perspective. Remove dense perforations, clusters of holes, fine panel seams, and surface textures. Do not reconstruct the original canopy by piling up tiny geometry.
- **Building facade**: Represent it with wall panels, large vertical volumes, and rectangular window-surface plates. Preserve the tall, relatively dark central region, the lower window region, and the occupied space of the advertising carrier at the rear right. Window surfaces must be simple matte planes, without glass reflections, tree shadows, or interior spaces. Remove wall stains, fine subdivision seams, advertising letterforms, and decorations.

The fixed frame, mat surface, and background may use different stable gray values or low-saturation auxiliary colors solely to clarify entity relationships, not to reproduce the original site's color scheme or photographic lighting and shading.

### Barrier, fabric-panel, vertical-flag, and equipment proxies

- **Barriers**: Preserve the continuous layout of the low barriers in front of the spectators, necessary frame bars, and ground-standing feet, using a small number of coarse rods and thin plates. Spectators must not pass through the barriers into the swing area.
- **Barrier fabric panels**: Preserve the four originally side-by-side hanging fabric-panel carriers, of which the one on the right is only partially visible. Use thin plates or a small number of coarse curved surfaces connected to the barriers to represent their extents and front-to-back layers. Stable auxiliary gray values may distinguish them. Remove all letters, trademarks, graphics, and fine folds. Do not make the panels into floating luminous planes.
- **Two tall, narrow vertical flags**: Preserve their number, aspect ratios, and relative positions near the rear post and farther to the right. Construct them from slender flag-surface blocks, necessary poles, and feet. Retain only a roughly rounded curved outline at the flag tops; the flag surfaces may have a simple overall curve. The athlete must correctly occlude the flag surfaces during rotations. Remove flag text, crown or helmet logos, fabric texture, and reflections.
- **Rear-right equipment**: Use necessary coarse rods to form an upright frame, preserving its occupied space outside the action area. Do not add precise internal mechanisms.
- **Two groups of weight plates**: Represent them as combinations of cylindrical discs with thickness, maintaining the relative positions of the two groups, visible stacking and leaning relationships, and height above the ground. Build only the visible plate counts supported by the input image; do not guess the number of hidden stacked plates. Remove markings, curved highlights, and fine hole structures with no event function. The equipment and weights must not slide with the athlete's action.

### Athlete proxy and starting pose

There is only one athlete, whose identity remains consistent throughout the video. Use a featureless head volume, torso block, pelvis block, segmented upper arms and forearms, thighs and lower legs, hand blocks, and foot blocks. Preserve coarse proportions such as the lean build, limb lengths, and shoulder width. Joints must support coordinated shoulder, elbow, wrist, spine, hip, knee, and ankle motion.

Clothing is represented only by the coarse volumes of a short-sleeved upper garment and above-knee shorts, without a separate detailed clothing layer. Use simple foot blocks that are thin and closely follow the foot shape, without adding bulky shoes. Stable auxiliary colors may distinguish the head volume, torso, and limbs, but the original skin tone or clothing colors are not required. Remove facial features, ear and nose details, hair strands, beard, muscle definition, tattoos, layered wrist wraps, clothing lettering, graphics, neckline and cuff details, shorts-hem details, sock-top markings, and clothing folds.

Represent ordinary gripping with hand blocks. Open palms, wrapping grips, and release are expressed through hand-block orientation, gaps from the horizontal bar, contact, and the establishment and removal of grip constraints. Do not make fully detailed fingers, nails, or palm lines. Two-handed gripping, one-handed transitions, and both hands off the bar must be distinguishable. Do not fake release with hand blocks that remain permanently fixed to the bar.

In the first frame, the athlete is below the front bar, with both arms raised, elbows slightly bent, hand blocks not yet in a closed grip, head volume facing upward, legs nearly straight, and feet pointing downward, at the beginning of the jump to catch the bar. Preserve the local occlusion by the left front post from the input image. Do not add an obvious preparatory crouch or change the first frame to an already established two-handed hang.

### Spectator and other person proxies

All people use basic segmented humanoids or visible partial blocks, without facial features, hair strands, clothing textures, or fine accessories. Distinguish identities through persistent numbering, coarse volumes, stable auxiliary colors, and positions. Reproducing original clothing colors is not required.

- **Rear-row spectators**: Approximately twelve distinguishable spectators crowd against the barriers. The counts of independent heads and bodies and their occlusion boundaries are governed by the input image. Parts hidden by posts or other people receive only reasonable continuation; do not add rows or extra spectators. Preserve the coarse volume differences and standing positions of the left, middle, and right groups. Some forearms rest on the barriers, and some hold small phone blocks aimed toward the athlete. If hair or hats are needed to match coarse silhouettes, retain only a single placeholder block; do not make recognizable hairstyles, thin sunglasses frames, or accessories. A small amount of looking up, head turning, phone raising, and applause-like hand-block changes is allowed, but not synchronized arm-waving by everyone.
- **Seated viewer**: One independent person behind the frame near the rear post, with both knees bent up and arms resting in front of the knees or maintaining the original support relationship beside the post. This remains the same seated person throughout and must not be rebuilt as a new standing spectator when the camera changes.
- **Two staff members**: Outside the action area on the right, one farther forward and one slightly behind, remaining standing and facing the athlete. Represent them with two coarse segmented humanoids, without clothing graphics, lanyards, or identification-card details. They do not touch or lift the athlete.
- **Man wearing a hat at the lower edge in the later portion**: A distinct identity from the seated viewer and the two staff members. Build only necessary parts that actually appear, such as the head block, coarse hat block, and shoulders. Do not add beard details or expand him into a complete new person occupying the image.
- **Foreground sleeved arm in the later portion**: Build only the visible forearm, sleeve volume, and necessary coarse hand block. Do not expand it into a complete person who has not been shown. Preserve its brief entry into and exit from the frame and local occlusion. It does not touch the athlete.

### Action, contact, and clearance

The athlete swings mainly forward and backward in the direction perpendicular to the horizontal bar, interspersed with visible body turns. Swings, inversions, and rotations into support must be performed jointly by the segmented torso and limbs, not replaced by uniform rotation of a single rigid humanoid.

During gripping, the hand blocks establish contact with the same front horizontal bar and carry hanging or downward-pressure support. During one-handed transitions, the other hand must clearly leave the bar; during two-handed release, no invisible fixed attachment may remain. Regripping must show hand blocks approaching, establishing contact, and taking load, followed by the shoulders and arms absorbing downward momentum.

The body must not pass through the bar, hit posts, pass through other entities, or let the feet contact the rear spectators. Maintain necessary clearance throughout all swings. The final near-horizontal face-down hold is supported only by both hands; the abdomen, hips, and feet must not secretly rest on other members or hidden platforms.

## 4. Allowed reconstruction

Based on the input image and this document, reconstruct L2-appropriate basic geometry, segmented character skeletons, joint animation, grip constraints, simple materials, basic lighting, and an actual three-dimensional camera. Back or occluded surfaces receive only reasonable geometric continuation needed to maintain volume and action. Do not add hidden interfaces, extra equipment, rooms, new subjects, or decorations.

Joint rigging, inverse kinematics, contact constraints, animation baking, and necessary caches may be used. The implementation choice is up to the executor, but all poses, contacts, and movements must actually evaluate and replay. The existing brief one-handed transitions, two-handed releases, airborne phases, turns, and regrips in fast actions must all be preserved, not removed for technical convenience. Do not fake the final horizontal hold through hidden supports or changing the direction of gravity.

**Do not restore fine geometry or appearance because of close shots, visual appeal, or being "more like the real object."** Do not restore faces, detailed finger models, hair strands, muscles, clothing folds, clothing graphics, post hole rows, canopy perforations, trademarks, advertising text, or realistic reflections. Close shots only improve the readability of basic forms and contact relationships.

The camera must actually move laterally, approach, or retreat within the three-dimensional scene, and adjust its upward angle and orientation. Changes in the person's scale and the parallax of posts, flag surfaces, and canopy must come from camera relationships, not global scaling of the subject, sliding backgrounds, or two-dimensional deformation. Small handheld jitter and follow lag may be added, but sustained violent shaking must not be used to hide animation problems.

Choose the fastest effective checking method for each purpose:

- First use numerical and animation-evaluation checks for specifications, timing, joint poses, grip constraints, release, and support.
- Viewport, Workbench, or quick EEVEE representative frames may be used to check silhouettes, occlusion, composition, swing clearance, and camera movement.
- Use necessary representative Cycles frames from the final project to confirm simple matte materials, auxiliary colors, basic lighting, and form readability. Viewport and quick previews cannot replace formal Cycles appearance checks.
- Checks must cover the initial ungripped state, inverted hanging, front and back body orientations, release and regrip, final straight-arm support, and horizontal hold, with attention to entry into and exit from the frame, occlusion changes, and the final state. After discovering problems, make repairs together and recheck affected parts; the entire video does not need to be rerendered each time.

For each check, record its purpose, viewed times, scene version, engine, resolution, key quality settings, actual findings, and repairs. Record numerical checks and visual inspections separately; generated images that have not been viewed do not count as checked. Use separate directories or restorable settings for previews so they do not contaminate the formal project. Preview frames must not be mixed into the formal video. There is no fixed number of check rounds. Do not repeat checks that provide no new information, and do not calculate or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the real Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, actual number of checks, device configuration, and confirmable execution and rendering evidence. Whether a device actually participated in rendering must be established from actual logs, not inferred solely from saved settings. Record the input boundary of this query and the sole input image, sources of self-created resources, actual commands, random seeds, and limitations. Do not guess unknown matters.

Restore Cycles and all formal specifications in this query before formal saving and rendering. Before completion, reopen `scene.blend` and confirm that all three-dimensional scenes in the final video use Cycles, animation and necessary caches can replay, the source code can independently rebuild the scene, and the manifest matches actual objects and events. Fully decode `scene.mp4` and verify 681 frames, constant 30 fps, 1280x720, 22.7 seconds, H.264, yuv420p, no audio track, and continuous timestamps. Use actual render records to confirm that no preview frames from other engines were mixed in. Record failed or unconfirmed items truthfully; do not write complete if unfinished.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Its segments are only action phases within the same shot, not cuts. Maintain the central vertical on-site window and black borders on both sides throughout. The camera starts in an oblique low-angle full-body shot at spectator height in front of the frame, gradually moves laterally, pushes in and pulls back, and tilts upward, then shifts to a tighter, more side-on full-body shot in the final portion. Background entities persist throughout; they leave the image only because of camera position and occlusion changes, not object deletion.

All people retain L2 coarse proxy representation. Descriptions involving front, back, head direction, and sole orientation are expressed through the orientations of the torso, head volume, and foot blocks. Do not use these moments to restore clothing graphics or facial details.

### [00:00.000–00:00.334] Raise hands, jump, and establish a two-handed grip

Start from the raised-arm jumping pose specified by the input image. Both of the athlete's hand blocks approach the front horizontal bar from below, changing from not yet touching it to establishing a grip. The hands are approximately shoulder-width apart, the feet leave the mat surface, and the body settles into a hang with both arms extended upward.

Initially, the left front post hides part of the body. The camera then moves slightly to the right and tilts upward so the hands and head volume become more clearly visible. The barriers, seated viewer, barrier fabric panels, and weight plates remain in the lower background.

### [00:00.334–00:01.001] Build swing from the hang and raise knees forward

Both hands continue gripping the same bar. The body first develops a small forward-backward swing, the shoulders open, and then the torso and hips drive both knees upward in front, with both feet swinging toward the front right of the image. The front of the torso faces the camera, the head volume faces upward and forward, and the elbows bend slightly with the swing.

The camera continues correcting to the right and moves slightly closer. The left front post moves toward the left edge of the on-site window, and the athlete increases in screen size.

### [00:01.001–00:01.669] Raise legs into inversion

The athlete raises both legs farther, with both feet moving upward past bar height, the torso leaning backward, and the hips approaching the underside of the bar. The legs gradually straighten from bent knees, producing an inverted pose with feet high and head low, with the bottoms of the foot blocks facing the camera.

Both hands maintain their grip. Do not let the bar pass through the wrists or chest. The camera tilts upward to follow the feet, the mat gradually leaves the image, and the large canopy panels and wide beams occupy a larger proportion of the view.

### [00:01.669–00:03.004] Tuck legs, rotate around the bar, and establish support above it

The body continues rotating around the fixed front bar, with both knees drawn toward the torso, the hips rotating past the vicinity of the bar, and the back of the torso briefly facing the camera. The head volume rotates from a lower position back above the bar, and both arms gradually press down and straighten from a bent, load-bearing state.

By the end of this segment, the athlete's chest and head volume are above the bar, both hands press-grip near the sides of the hips, and both legs hang downward again, forming clear support above the bar. The camera continuously follows the rise, retaining the connections between the horizontal bar and the front posts on both sides.

### [00:03.004–00:03.672] Lean forward from support and drop into the next swing

Without landing, the athlete keeps both hands load-bearing, leans forward, bends the elbows, and throws both legs backward. The upper body lowers to the vicinity of the bar, and the body opens into a diagonal, nearly horizontal pose before dropping into a swing beneath the bar.

The camera pulls back slightly and adjusts its upward angle to avoid completely losing the hands as the athlete rises and falls, while retaining parallax between the rear vertical flags and crowd.

### [00:03.672–00:05.675] Large body swing, turn, and brief release and regrip

The swing amplitude increases. The athlete swings outward from beneath the bar, with the torso and both legs extended on one side of the horizontal bar. During the turn, the back of the torso faces the camera, the knees briefly bend, and the feet separate into staggered positions. The hand blocks go through releasing the grip, leaving the bar, and reaching back toward its surface, while the body briefly rotates airborne without a grip.

Both hands then catch the same front bar again. The shoulders and arms lengthen and absorb downward momentum, returning by the end of the segment to a hanging swing with both arms extended upward. Do not lock the entire turning phase into a fixed two-handed grip.

The camera corrects to the right more quickly and pushes in and pulls back with the swing, with a small amount of natural lag in vertical following. Feet or legs may briefly pass beyond the right edge of the central on-site window. The right-side staff and equipment become more exposed, while the barrier fabric panels remain in the lower background.

### [00:05.675–00:07.010] Rise again, turn with open palms, and return to hanging

The athlete swings high toward the other side, bends the knees, turns the shoulders, and rises near the bar. Near the middle of this segment, both hands clearly release their grips and leave the bar, expressing the open-palm state through hand-block orientation and visible gaps. The arms extend, and the legs briefly separate, one more extended and the other more bent, completing a rapid airborne turn.

Both hands return to the front bar in time and reestablish their grips as the body descends. By the end of the segment, the athlete hangs with the front of the torso facing the camera and begins raising the knees.

The camera tilts upward and then adjusts slightly downward, keeping release and regrip readable. Do not let the posts hide the key contacts for their entire duration.

### [00:07.010–00:09.013] Continuous large swings and directional transitions

Both knees first lift high in front, then both legs extend toward the upper right of the image, the torso leans backward, and the body briefly approaches a horizontal extended pose, with the feet moving beyond the right side of the on-site window. On the return swing, loosening the hands' grip and changing direction accompany torso rotation. The body passes through a relatively upright position beneath the bar and then extends backward.

Preserve sequential force initiation by shoulders, hips, and legs; do not use uniform circular rotation. The camera continuously tilts up and readjusts with the person's height, with small lateral movements. Changes in the relative occlusion of the left front post and rear vertical flag are clear, and the spectators remain mainly along the lower edge of the image.

### [00:09.013–00:11.016] Raise legs into an inverted hang, pass over the bar, and drop back

Continuing from the preceding swing, the athlete raises the legs with bent knees, feet pointing upward and head downward, forming a clear inverted hang. The hips continue rotating over the bar, after which the upper body comes above the bar with chest and abdomen facing downward, elbows bent, and both legs extended backward, briefly forming a face-down pose passing over the bar.

The body then lowers beneath the bar again, both arms gradually extend, and the back of the torso faces the camera. The camera follows the inverted hang and passage over the bar upward, with the large canopy panels and beams becoming a broad background. It adjusts downward appropriately as the person drops, but does not restore the opening wide view of the entire mat.

### [00:11.016–00:12.351] Tuck legs for an airborne rotation and regrip the bar with both hands

From a hang facing away from the camera, the athlete continues exerting force to rise. Both legs tuck as the body rises above the horizontal bar into a compact hip-and-knee-flexed rotating pose, with staggered feet and one arm higher than the other. The grip transitions from both hands to a brief one-handed or loosened state, then the hands reach back to regrip.

By the end of this segment, the front of the athlete's torso faces the camera again, both hands firmly grip the front bar, both arms are straight, and the body is below the bar. Do not create fine secondary movement of hair or clothing edges.

The camera maintains a relatively high upward angle, tilting slightly higher with the rise and slightly lower with the drop, without cutting.

### [00:12.351–00:13.687] Swing high, rotate, and whip the legs downward

Continue swinging from the two-handed hang. Both legs rise substantially toward the upper right, the torso leans backward, and the orientations of the body's back and waist change clearly. After rotating through the high point, the body drops back, the front of the torso turns toward the camera, and the legs separate as they whip downward in sequence, with the bottom of one foot block briefly facing the camera.

During this phase, both hands return to a clear two-handed grip on the same bar. The camera follows relatively quickly, and the feet may briefly move beyond the window boundary, while the background crowd remains low in the image.

### [00:13.687–00:15.022] Release, turn, and regrip

Using the swing amplitude, the athlete rises near the bar and turns with the back toward the camera. Both hands briefly leave or loosen from the bar, the legs stagger, and the body changes direction while airborne. Both hands then catch the front bar again, the shoulders lengthen, and the legs descend, returning to a front-facing hang by the end of the segment.

The man wearing a hat begins to reveal his coarse hat block, head volume, or shoulders along the lower edge, moving along the edge of the activity area without entering the athlete's swing clearance. The camera continues small lateral movements and upward tilting. Do not mistake him for a new athlete or merge his identity with the seated viewer or staff.

### [00:15.022–00:17.025] Final large swing into inversion and rotation into straight-arm support

From the hang, the athlete swings high outward, with legs and torso extending toward the upper right. Both legs then come together and rise upward into an inverted pose with feet high and head low. The athlete then flexes the hips and rotates around the bar back to upright, pressing down with both hands as the elbows gradually straighten and both legs hang down again.

By the end of this segment, the athlete is stable above the bar, with shoulders higher than the grip points, both arms nearly straight, both legs together and hanging downward, and both feet adjacent.

The camera continuously follows the rise and moves slightly closer. The movement rhythm begins shifting from rapid rotations to stable support. The man wearing a hat is visible only briefly along the lower edge; the background staff remain standing outside the action area.

### [00:17.025–00:18.360] Stabilize support above the bar and begin leaning forward

The athlete keeps both hands pressing down while gripping the bar, both arms straight, and both legs initially vertical downward. The shoulders gradually move ahead of the grip points, the head volume and chest lean forward toward the right of the image, the hips rise with them, and both feet begin moving backward toward the left of the image. The head volume faces forward and downward. Do not create facial expressions or add a new action as a substitute for expression.

The camera moves closer and toward a side-on low-angle position that makes the body's forward-backward extension easier to read. Near the end of this segment, a foreground sleeved arm enters from the left, locally obscuring the left background and the area near the post, without touching the athlete.

### [00:18.360–00:19.696] Raise and extend legs backward into a near-horizontal face-down hold

The foreground sleeved arm quickly exits, without expanding into a new complete person. The athlete continues moving the shoulders and chest toward the right of the image, with both hands pressing steadily on the bar, wrists taking load, and elbows remaining straight. Both legs gradually rise from hanging downward toward the rear left, knees straighten, feet come together, and the hips and torso gradually align into a nearly horizontal long line.

This transition is a slow, controlled lift, without additional airborne rotations. The camera maintains a low camera position looking upward and moves slightly closer from the side. The ground and most of the crowd leave below the window, and canopy panels, wide beams, and posts become the main background. Maintain visible clearance between the body and rear bars.

### [00:19.696–00:22.700] Maintain a near-horizontal straight-arm face-down hold and finish

The athlete maintains a near-horizontal face-down hold: the head volume is on the right side of the image, both legs and feet extend toward the rear left, chest and abdomen face downward, shoulders are shifted forward, both arms extend straight downward, and both hands continuously grip the same front horizontal bar. The back, hips, and legs form a largely continuous long line.

Slight torso rise and fall and small head-volume adjustments within the established pose are allowed, without muscle trembling or clothing-fold details. Do not noticeably sag at the waist, bend the knees, land, or transition to resting the abdomen on the bar.

The camera slowly continues its lateral correction. The left front post gradually becomes more prominent in the image and may partially occlude the athlete's feet, while the head volume remains on the right. The front horizontal bar crosses the lower image diagonally in perspective, with rear members retaining a depth distinction from it. Finish with a relatively tight, side-on low-angle full-body relationship, with the large canopy panels, wide beams, and posts framing the horizontally extended body.

Frame 681 still maintains this support state. Do not add a dismount, celebration, fade-out, or cut.

Sound: The entire video is silent. Do not add music, dialogue, sound effects, subtitles, or other added cues, and do not supplement visual facts from an audio track. The final video has no audio track.

Output specification:
{"duration_seconds": 22.7, "fps": 30.0, "audio": "silent", "width": 1280, "height": 720, "end_frame": 681, "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "orientation": "landscape", "shot_structure": "single"}
