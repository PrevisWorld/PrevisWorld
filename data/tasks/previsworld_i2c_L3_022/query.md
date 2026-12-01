# CASE_ID: i2c_47f997acf5081f5ada80

## 1. Target result

Independently produce an **L3 detailed-geometry clay model 3D scene video** of a street horizontal-bar competition beneath a canopy: a man wearing short-sleeved athletic clothing and wrist wraps on both wrists starts with his arms raised, jumping to grasp the bar. On the same front horizontal bar of a fixed frame, he performs continuous swings, rotations around the bar, brief releases with body turns and regrasping, and finally rotates up above the bar, gradually entering a near-horizontal face-down hold with straight-arm support, maintaining it until the end. Rear barriers, spectators, a seated viewer, staff, equipment with weight plates, building walls and windows, and a perforated canopy together form the venue. The entire video is a single continuous handheld-style tracking shot, with no cuts.

Complete editable detailed geometry, character joint animation, palm and finger grasping, major clothing folds and secondary deformation, simple matte materials, basic lighting, a camera, necessary checks and repairs, and the complete final video. This rendered video is the final target; there is no later processing to fill in the scene. Characters must have recognizable body shapes, necessary facial features, solid hair clumps, complete palms and fingers, and coherent joint motion; the bar frame, barriers, equipment, and building must retain the components and spatial layers specified here, and must not be reduced to faceless humanoids, hand blocks, and a few generic geometric proxies.

Use a simple matte clay model appearance dominated by gray and white. A small number of stable auxiliary colors may distinguish the bar frame, weights, banners, and character identities, but do not reproduce the input image's exact colors, textures, brand graphics, skin appearance, metallic reflections, or on-site lighting and shadows. The bar frame may use a low-saturation red auxiliary color to correspond clearly to the "red posts" in the text; the weight plates may use a low-saturation blue auxiliary color. All auxiliary colors must be applied to the Base Color of materials actually used for Cycles rendering, not just set as viewport display colors. Distinguish character clothing, skin, and hair with a small number of matte grayscale values, and keep the background geometry readable.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all 3D scenes in the final video and the delivered project must use Cycles.

Output at 1280x720, one hundred percent output scale, constant 30 fps, with a duration of 22.7 seconds and 681 frames in total; the project range is frame 1 through frame 681. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t x 30)+1, clamped to the valid frame range if outside it; the last frame starts at 22.667 seconds. The final state must be reached at frame 681. Do not change the overall playback speed, stretch the duration, or alter the motion speed by relabeling the encoded frame rate.

The valid venue image in the input image is a relatively narrow central vertical window, with large solid-black bars on the left and right. Still deliver the final video on a landscape canvas, but preserve this framing relationship: the central venue occupies a little over forty percent of the full frame, and the black bars remain throughout. Do not stretch the venue horizontally or invent additional space on either side. The black bars may be implemented using solid-black masks generated for this case; all scene content in the center, including the first frame, must come from 3D rendering.

Do not transcribe or reproduce clothing lettering, brand logos, banner text, ordinary advertising graphics, or decorative equipment markings. Preserve the geometry of the clothing, banners, flags, walls and windows, or equipment to which they originally belong, without adding blank strips or occlusion blocks. Ignore overlay elements unrelated to the venue, such as platform watermarks, account text, added subtitles, scrolling comments, and stickers: do not model, texture, or composite them, or replace them with color blocks. Ignore sound; do not transcribe or produce dialogue, music, or sound effects, and do not infer off-screen facts from sound. The final video must have no audio track.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the complete clay model video actually rendered from the final project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: a reopenable file retaining the final scene, animation, camera, matte materials, basic lighting, and necessary resources and caches created specifically for this case.
- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene, without depending on objects or callbacks that exist only in the current session.
- `scene_manifest.json`: valid JSON containing five main fields. SCENE_TITLE records the title, SCENE_SUMMARY records a summary of the final clay model scene and actions, SHOT_PLAN records the actual shot time intervals and camera, ENTITY_MANIFEST records the mapping between each entity and actual object names in the project, and KEY_EVENTS records key event times and grasping, contact, and support relationships. The content must match the final project and video, must not record deleted realistic materials or photographic effects, and must not assert unverified passes.

Place previews, temporary frames, self-created production resources, and inspection records in `/workspace/work/`; they must not be mixed into the final video. The actual working-directory mapping is supplied by the execution context.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not be required to view, retain, or compare against such materials. The input image constrains the subject, entity counts, geometric proportions, relative positions, pose, and initial composition at 0 seconds; subsequent actions, camerawork, and timing are specified by the text. The representation granularity and appearance are governed by this query's L3 requirements; do not use the input image to restore colors, textures, materials, or lighting and shadows removed at this level.

**The input image is only for observation and modeling constraints. The first frame and all subsequent output frames must actually be rendered from the 3D scene; do not use the input image as a texture, background, projection, or compositing input, or package it into the project.** Do not read or request observation history, other cases, additional visual descriptions, or external supplementary references. Scripts, projects, and inspection records created during production of this case may be used.

If the image contains an additional red guide line, it is not an entity, surface texture, or the athlete's movement path, and must not appear in any rendered frame. No separate frozen camera movement clause is provided for this case; do not add trajectory constraints yourself. The red posts themselves are actual scene components and must be preserved with the detailed geometry and auxiliary color specified here.

The input image governs the first-frame occlusion between the man and red post, the height of his raised arms, his palms not yet closed around the bar, his distance from the mat, the crowd behind the barriers, and the proportions of the venue window. Do not show the input image before transitioning to animation, or create a similar still image and only begin 3D rendering from the second frame.

Use only procedural geometry and general-purpose tools. Downloading textures from the internet is prohibited, including color, normal, roughness, and displacement maps, HDRIs, environment maps, and material packages containing these files; do not obtain them indirectly through webpage screenshots, caches, or other services, and do not obtain models, images, or supplementary references from external asset search, download, or generation services. Do not create textures or elaborate materials to restore removed clothing graphics, flag text, wall advertisements, wear, or microsurface detail. Necessary structures must be implemented with geometry, and regions and identities distinguished using simple matte materials.

If the execution environment provides Blender MCP, the service is named blender. You may use get_scene_info to query the scene, execute_blender_code to create or modify the scene, animation, materials, and camera, and get_viewport_screenshot to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used for modeling, rendering, encoding, and checks; connect only to this case's scene.

## 3. Must preserve

### Venue and fixed structures

The venue is beneath a large canopy along the exterior edge of a building, not an enclosed gym. In the foreground is the horizontal-bar activity area covered with rubber mats; behind it are barriers and standing spectators, with the building facade farther back. Preserve the mat seams, the boundaries of individual sections, and the thickness at the front edge, expressed in matte gray; remove scuffs, worn color patches, and rubber microtexture, but do not lose the mat thickness or segmentation when removing textures.

The bar frame uses slender posts with square cross-sections. In the first frame, a very close front-left post clearly obscures part of the left side of the athlete's head and body; another front post is on the right, and a rear post is visible behind the man, nearer the center. The post faces have circular holes spaced evenly along their height, and as the view turns, rows of holes are also visible on adjacent faces. The post tops extend slightly above the horizontal bar. Preserve the post edges, hole depth, and visible connectors; do not make them round tubes or hole-free rectangular blocks. All posts use the same stable, low-saturation red matte auxiliary color; no painted finish, bright edges, or wear is required.

The front horizontal bar used by the athlete is a relatively thin round rod spanning the two front posts and crossing the image diagonally in perspective. Its ends have connecting plates, supports, and visible fastening areas attached to the posts; fixed crosswise and depthwise braces also connect the front and rear frames. Maintain these components' thicknesses, positions, and front-to-back layers. Use different grayscale values for the front horizontal bar and rear bars to make depth clear; metallic reflections are not required. All grasps and regrasps return to the same front horizontal bar; do not switch bars during the action or move the entire frame.

The canopy consists of large panels, with panel seams and many regularly repeated clusters of small circular holes; each cluster consists of several circular holes arranged in a flower-like or diamond-like rhythm. Wide beams run between the panels, with additional transverse structure. As the upward viewing angle increases, the perforations, beams, and panel divisions become the main background and must be preserved; do not replace them with a uniform ceiling or a single hole texture. Distinguish the panels, wide beams, and transverse structure with stable matte grayscale values; there is no need to reproduce their original colors or surface lighting and shadows.

Preserve the rear building's wall panels and horizontal and vertical seams, with a tall, deep glazed or clad area in the center and clearly divided window surfaces below. Preserve window frames, panel seams, and known surface layers, expressed in matte grayscale; do not create outdoor reflections, tree shadows, stains, or random light and dark patches. Do not reproduce the lettering or background colors of the original advertisements in the rear-right window area, and do not add new signboards or masking panels. Unsupported interior spaces and off-screen rooms do not need to be made.

### Barriers, flags, and equipment

Spectators stand behind low metal crowd-control barriers with thin frames and feet resting on the ground. Several fabric banners hang side by side on the barriers, with the farther-right banner partly out of frame; preserve their count, dimensions, positions, front-to-back occlusion, and edges connecting them to the barriers as shown in the input image. The banners have natural drape, slight undulations, and major folds; do not make them floating planes. They may be distinguished with a small number of stable matte grayscale values or low-saturation auxiliary colors. Remove brands, letters, C-shaped marks, and other decorative patterns, without adding new coverings.

Behind the frame are two tall, narrow feather-style vertical flags, with rounded curved tops and thin poles and feet supporting their bases. The nearer flag is close to the rear post, and the farther one is at the rear right. Preserve the varying flag widths, curves, supporting poles, and ground supports, using simple matte materials. Remove crown-shaped or helmet-like logos, large vertical lettering, and small text. The athlete occludes the flags during rotations; their positions and identities remain unchanged.

On the ground at the rear right are an upright equipment frame and two groups of weight plates close to the ground. Preserve the plates' thickness, central holes or visible center components, and stacked or leaning relationships; do not guess the number of stacked plates where unclear. The two groups of weights use a stable low-saturation blue matte auxiliary color, while the equipment frame uses grayscale. Remove reflective arcs and white decorative markings. The equipment remains outside the swing area and must not slide with the character's actions.

### Athlete geometry and starting pose

There is only one athlete. The man has a lean build, with clearly defined muscular contours in his shoulders and arms and natural proportions for his exposed forearms and lower legs. Preserve head-to-body proportions, shoulders and chest, elbows and wrists, waist and hips, knees and ankles, and foot shapes; skin pores, subsurface appearance, and fine muscular surface detail are not required.

The hair is very short on both sides, with longer short hair on top swept back. Use solid hair clumps to summarize the hairstyle on top and at the back; the rear short-hair silhouette lifts slightly during fast rotations, without individual hair strands. Preserve recognizable nose, brows, eyes, ears, mouth, and jaw contours, along with a basic expression of focus and exertion; do not substitute a featureless sphere. The gaze turns with grasping, rotations, and the final forward lean, without adding fine micro-acting.

He wears a short-sleeved crew-neck athletic T-shirt, with sleeves close to the upper arms and a slightly loose body. Preserve the round collar, sleeve hems, shirt hem, clothing thickness, and major folds. The shirt folds during hanging, inversion, and airborne motion, with the hem rolling up slightly to briefly expose the waist and abdomen; its front and back always belong to the same shirt. Remove all branding, shield-shaped and helmet-like graphics, and text blocks on the chest, shoulders, and back, and use a stable matte gray for the clothing. Throughout the timeline, distinguish front and back by body and facial orientation, not clothing graphics.

The athletic shorts are loose, ending above the knees, and gathered at the waist. Preserve leg openings, major folds, and slight swinging motion, and remove decorative markings. Both feet wear close-fitting sock-shoe-style footwear, with sock shafts above the ankles. Preserve sock cuffs, thin soles, and the close-fitting silhouette; use a small number of grayscale values to distinguish soles from uppers, without adding bulky running-shoe shapes, conspicuous laces, or other components.

Both wrists have wide wrist wraps. Preserve their wrapping layers, thickness, and small folds, and they may be distinguished with a lighter matte grayscale value. Remove forearm tattoo patterns without changing the forearm contours. Both hands must have palm surfaces, thumbs, other fingers, and bent finger joints, capable of wrapping around the thin round bar. During grasping, the thumbs oppose the other fingers around the bar; during release, the open palm shape must be visible.

In the first frame, the man is below the front bar, with both arms raised, elbows still slightly bent, both palms open toward the horizontal bar, head lifted, legs nearly straight, and toes pointing down, at the start of jumping to grasp the bar. The front-left post retains the partial occlusion shown in the input image; do not add an obvious preparatory squat, or change the first frame directly into a hanging pose with both hands already closed around the bar.

### Spectators and staff

Approximately twelve distinguishable spectators crowd along the barriers in the back row; use the independent heads and bodies in the input image to determine specific occlusion boundaries. For parts hidden by posts or other people, only reasonably continue their bodies; do not add new rows or extra spectators.

Preserve the distinguishable back-row individuals' positions, body shapes, hairstyles, clothing silhouettes, and accessory differences: several long-haired women are on the left, with short-haired men among them; the center includes older or light-haired spectators and a spectator wearing sunglasses with light-colored frames; other spectators are farther right, some wearing hats or sunglasses. Distinguish clothing with stable grayscale values and a small number of low-saturation auxiliary colors, without seeking the original orange, orange-red, or other exact colors, and without reproducing lettering or patterns. Preserve hat brims, glasses frames, and necessary facial contours with geometry.

Several people rest both forearms on the barriers, and several hold small phones aimed toward the athlete. Preserve forearm contact with the barriers, palm support, and fingers grasping phones. Preserve phone case thickness and simple screen surfaces, without fine interface text. The crowd must not enter the swing area. Small amounts of looking up, head turning, phone raising, and clapping-like hand changes are allowed, but do not have everyone wave their arms in sync.

Behind the frame near the rear post is a short-haired viewer seated on the ground, with both knees bent and arms resting in front of the knees or holding a support near the post. Preserve the seated pose, main clothing contours, and thin shoe components, expressed in matte grayscale. This person remains the seated viewer throughout and must not be mistakenly modeled as a new standing spectator when the camera view changes.

Outside the activity area on the right are two staff members wearing short-sleeved T-shirts and long trousers, with lanyard credentials; one is farther forward and the other slightly behind. Preserve their separate identities, clothing contours, hanging lanyards, and credential holder thickness. Remove clothing graphics and credential text, and distinguish them with stable grayscale values. The staff look toward the athlete and do not touch or lift his body.

In the later footage, a man wearing a cap also appears along the lower edge, with his brim, short beard, and shoulder contours visible. Keep his identity distinct from the seated viewer and the two staff members on the right; build only the necessary parts that are exposed, using simple matte materials. A long-sleeved foreground arm also briefly enters later. Preserve its cuff and sleeve-arm silhouette, bending, and clothing folds, using a light-dark grayscale difference between cuff and sleeve to aid recognition; model only the visible sleeved arm, without extending it into an unseen complete person.

### Clay model materials, basic lighting, and contact

Use simple matte materials and stable basic lighting to make the characters, bar frame, and background geometry readable. Main illumination may come from the open side outside the canopy, with necessary basic fill lighting so that the crowd under the canopy, walls and windows, canopy hole clusters, and hand contacts are readable, but do not match the input image's realistic light and dark values, on-site shadows, or photographic appearance. Do not turn the scene into stage spotlighting or neon, or erase the venue structures through overexposure or an all-white background.

Skin appearance, metallic bright edges, plastic highlights, glass reflections, realistic reflection and refraction, volumetrics, bloom, depth of field, and motion blur are not required. Express fast actions through continuous poses and clear silhouettes; during the slow support stage, wrists, elbows, muscular contours, and large clothing folds must be readable.

The athlete's body swings primarily forward and backward perpendicular to the horizontal bar, interspersed with visible body turns. Shoulders, elbows, wrists, spine, hips, knees, and ankles must participate coherently; do not substitute rotation of an entire rigid humanoid. When both hands grasp, palms and fingers wrap around the bar surface and bear the hanging load or downward support force; during single-hand transitions, the other hand must clearly separate; during brief two-hand releases, do not retain an invisible fixed attachment.

For regrasping, first bring palms and fingers close to the same bar, then close them and bear weight, followed by the shoulders and arms absorbing the downward momentum. Do not pass through the bar, collide with posts, pass through clothing, or let feet contact spectators behind. The final face-down hold is supported only by both hands; the abdomen and feet must not secretly rest on other bars.

## 4. Allowed reconstruction

Based on the input image and this text, you may reconstruct the character skeletons, muscular contours, necessary facial features, solid hair clumps, clothing layers and major folds, post holes and connecting plates, mat sections, flags and barrier banners, equipment, and recognizable geometry of the building walls and windows. Rear or occluded surfaces should only be reasonable geometric continuations; do not add hidden interfaces, extra equipment, rooms, new subjects, or unseen decorations. Do not restore removed tattoos, clothing graphics, flag text, advertisements, scuff marks, glass reflections, or realistic materials.

Joint rigs, grasp constraints, finger animation, secondary clothing deformation, and necessary caches or baking are allowed; the implementation choice is up to you, but contact and poses must actually evaluate and replay. Reasonable brief single-hand transitions described here are allowed during fast actions; do not remove airborne motion, body turns, or regrasping events for technical convenience. Do not fake the final horizontal hold with a hidden platform or a changed gravity direction.

The camera must actually move laterally, move closer or farther away in the scene, and adjust its upward angle and orientation. Changes in character scale and parallax among posts, flags, and canopy must come from camerawork, not overall subject scaling, sliding backgrounds, or 2D deformation. Small handheld jitter and following lag may be added, but do not use continuous violent shaking to hide model or animation problems.

Choose the fastest effective check for each issue: first use numerical checks and animation evaluation to confirm specifications, timing, joint animation, and contact, then use the viewport, Workbench, or fast EEVEE previews to check silhouettes, occlusion, composition, swing clearance, and camera movement. Finally, use necessary representative Cycles frames from the final project to confirm matte materials, actual auxiliary colors, basic lighting, and geometric readability, then render the final video with Cycles. Fast previews cannot prove that the final Cycles clay model appearance has passed, and the viewport cannot replace the final video.

Checks must cover the starting state, inversion, the back of the shirt and rolled-up hem, release and regrasping, final straight-arm support and horizontal hold, transitions between action stages, and the final state. After repairs, focus rechecks on affected areas; there is no need to rerender the entire video each time.

For every check, record its purpose, viewed time points, scene version, engine, resolution and key quality settings, actual findings, and repairs. Record numerical checks separately from visual viewing; generated images that have not been viewed do not count as inspected. Use a separate directory or restorable settings for previews so they do not contaminate the final project; the complete final video must not include preview frames from other engines. Before final saving and rendering, restore Cycles and the formal specifications given here. There is no fixed number of inspection rounds. Do not repeat checks that yield no new information, and do not compute or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the actual Blender version, final engine, dimensions, output scale, frame rate, frame count, duration, actual number of checks, device configuration, and verifiable execution and rendering evidence; whether a device actually participated in rendering must be based on actual logs, not inferred solely from saved settings. Record the input boundaries of this query and the sole input image, sources of self-created resources, actual commands, random seeds, and limitations; do not guess unknown facts.

Before completion, reopen `scene.blend` and confirm that all 3D scenes in the final video use Cycles, specifications are correct, animation and necessary caches replay, the source code can rebuild independently, and the manifest matches actual objects and events. Fully decode `scene.mp4`, checking 681 frames, constant 30 fps, 1280x720, 22.7 seconds, H.264, yuv420p, no audio track, and continuous timestamps, and confirm from actual rendering records that the final video contains no preview frames from other engines. Record failed or unconfirmed items truthfully; do not write complete if unfinished.

## 5. Shot plan and sound requirements

The following is a single continuous timeline; each segment is only an action stage within the same shot, not a cut. The central vertical venue window and black bars on both sides remain throughout. The camera starts at spectator height in front of the frame, with an oblique low-angle full-body shot, gradually moving laterally, moving in and out, and tilting upward, then shifting to a tighter, more side-on full-body shot in the final segment. Background entities continue to exist and leave the frame only because of camera position and occlusion changes; do not delete objects. All stages use the L3 detailed geometry, matte materials, and basic lighting specified here; do not restore fine textures or realistic imaging effects as the camera moves closer.

### [00:00.000–00:00.334] Raise arms, jump, and establish a two-hand grasp

Start from the raised-arm jumping pose specified by the input image. The man's palms move upward toward the front horizontal bar, his fingers close around it, and his thumbs oppose the other fingers to establish the grasp. His hands are approximately shoulder-width apart, his feet leave the mat, and his body drops into a hang with both arms extended overhead. Initially, the front-left post obscures part of his body; the camera then moves slightly right and tilts upward so that the hands and head become more clearly visible. The barriers, seated viewer, barrier banners, and weight plates remain in the lower background.

### [00:00.334–00:01.001] Build swing from a hang and raise the knees forward

Both hands continue grasping the same bar. The body first develops a small forward-backward swing, the shoulders open, then the waist and abdomen tighten, both knees lift forward, and the feet swing toward the front-right of the image. The man's chest faces the camera, his face points upward and forward, and his elbows bend slightly with the swing. The camera continues adjusting right and moves slightly closer, bringing the front-left post toward the left edge of the venue window and increasing the athlete's scale.

### [00:01.001–00:01.669] Raise the legs into inversion

The man raises both legs farther, bringing his feet above the horizontal bar's height, leaning his torso back, and bringing his hips close beneath the bar. His knees gradually straighten from a bent position, forming an inverted pose with feet high and head low, exposing the thin soles toward the camera. Both hands maintain their grasp; do not let the bar pass through the wrists or chest. The camera tilts upward to follow the feet, the mats gradually leave the frame, and the canopy panels and wide beams occupy more of the image.

### [00:01.669–00:03.004] Tuck the legs, rotate around the bar, and establish support above it

The body continues rotating around the fixed front bar, both knees tuck toward the torso, and the hips turn over near the bar, briefly revealing the back of the shirt and rolled-up hem. The head turns from a lower position back above the bar, while the arms gradually press down and straighten from a bent, load-bearing position. By the end of this segment, the man's chest and head are above the bar, both hands press-grip near his hips, and both legs hang down again, establishing clear support above the bar. The camera continuously follows upward, retaining the red posts on both sides and the horizontal-bar connections.

### [00:03.004–00:03.672] Lean forward from support and drop into the next swing

Without touching the ground, the man keeps bearing weight through both hands, leans forward, bends his elbows, and throws both legs backward. His upper body lowers near the bar, his body extends into a diagonal, nearly horizontal pose, and then drops into a swing beneath the bar. The camera pulls back slightly and adjusts its upward angle to avoid completely losing the hands as the athlete rises and falls, while retaining parallax of the rear flags and crowd.

### [00:03.672–00:05.675] Large body swing, body turn, and brief release and regrasp

The swing amplitude increases, and the athlete swings outward from beneath the bar, extending his torso and legs on one side of the horizontal bar. As he turns, the back of the shirt faces the camera, the knees briefly bend, and the feet stagger; his hands visibly release and reach toward the bar again, and his body briefly rotates airborne without a grasp. Both hands then grasp the same front bar again, palms and fingers close and bear weight, and the shoulders and arms lengthen and absorb the downward momentum. The segment ends back in a swinging hang with both arms extended overhead. Do not lock both hands into a fixed grasp throughout the entire body-turn stage.

The camera adjusts right more quickly and moves in and out with the swing, with a little natural lag in its vertical following. Feet or legs may briefly cross the right edge of the central venue window; the staff and equipment on the right become more visible, while the barrier banners remain in the lower background.

### [00:05.675–00:07.010] Rise again, turn with open palms, and return to a hang

The athlete swings high toward the other side, bends his knees, turns his shoulders, and raises his body near the bar. Near the middle of this segment, both palms clearly open and leave the bar, his arms extend outward, and his legs briefly separate, with one leg more extended and the other more bent, completing a fast airborne turn. Both hands return to the front bar in time and close around it as the body falls. By the end of the segment, he hangs with his chest facing the camera again and begins raising his knees. The camera tilts upward and then slightly back down, keeping the release and regrasp readable; do not let the posts obscure the key contacts for their entire duration.

### [00:07.010–00:09.013] Continuous large swings and directional transition

Both knees first lift high forward, then the legs extend toward the upper right of the image as the torso leans backward. The body briefly extends almost horizontally, with the feet passing beyond the right side of the venue window. As he swings back, loosening grips and changes of hand orientation accompany the torso turn; the body passes through a more upright position below the bar, then extends backward. Maintain sequential force generation through shoulders, hips, and legs, rather than uniform circular rotation.

The camera continuously tilts up and readjusts down to follow the character's height, with slight lateral movement. Changes in the relative occlusion of the left red post and rear feather flag are clear, while the spectators remain concentrated mainly along the lower edge.

### [00:09.013–00:11.016] Raise legs into inversion, pass over the bar, and fall back

Continuing from the preceding swing, the man raises his legs, bends his knees, and brings his feet up and head down into a clear inversion. His hips continue rotating over the bar, then his upper body comes above it, chest and abdomen facing down, elbows bent, and legs extended backward, briefly forming a face-down pose passing over the bar. His body then descends beneath the bar again, arms gradually lengthening, with his back toward the camera.

The camera follows upward through the inversion and passage over the bar, with the perforated canopy becoming a large background area. As the character drops, tilt down moderately, but do not restore the opening wide view of the entire mat.

### [00:11.016–00:12.351] Tuck the legs, rotate airborne, and regrasp the bar with both hands

From the hang with his back toward the camera, the man continues generating force to rise airborne. He tucks both legs, raises his body above the horizontal bar, and takes a compact rotating pose with hips and knees flexed, feet staggered, and one arm higher than the other. The grasp transitions from both hands to a brief single-hand or released state, followed by reaching open palms back to regrasp. By the end of this segment, the man's chest faces the camera again, both hands firmly grasp the front bar, both arms are straight, and his body is below the bar. The shirt hem, solid short-hair clumps, and shorts edges show slight lag with the fast movement.

The camera maintains a relatively high upward angle, tilting slightly higher as he rises and slightly lower as he falls, without cutting.

### [00:12.351–00:13.687] Swing high, rotate, and throw the legs downward

Continue swinging from a two-hand hang. Both legs rise substantially toward the upper right, the torso leans back, and the back of the shirt and waist exposed by the rolled-up hem become visible again. After rotating past the high point, the body falls back, the chest turns toward the camera, and the legs separate as they swing down in succession, with one thin sole briefly facing the lens. Both hands return to a clear two-hand grasp during this stage, maintaining the same bar. The camera follows relatively quickly; the feet may briefly leave the window, while the background crowd remains low in the image.

### [00:13.687–00:15.022] Release, turn, and regrasp

Using the swing amplitude, the man rises near the bar, turns his back toward the camera, briefly takes both arms away from or loosens them from the bar, staggers his legs, and changes direction airborne. Both hands then regrasp the front bar, his shoulders lengthen, and his legs descend, returning to a front-facing hang by the end of the segment.

The capped man begins appearing along the lower edge, with his brim, head, or shoulders visible, moving along the edge of the activity area without entering the athlete's swing clearance. The camera continues slight lateral movement and upward tilting; do not mistake him for a new athlete.

### [00:15.022–00:17.025] Final large swing and inversion, rotating into straight-arm support

The athlete swings high outward from the hang, extending his legs and torso toward the upper right, then raises both legs together upward into an inversion with feet high and head low. He then flexes his hips and rotates around the bar back upright, presses down with both hands, gradually straightens his elbows, and lets his legs hang down again. By the end of the segment, the man is stable above the bar, shoulders higher than the grip points, arms nearly straight, both legs hanging together, and feet adjacent.

The camera continuously follows upward and moves slightly closer, while the movement rhythm begins shifting from fast rotations to stable support. The capped man is visible only briefly along the lower edge; the background staff remain outside the activity area.

### [00:17.025–00:18.360] Stabilize support above the bar and begin leaning forward

The man keeps both hands pressing down around the bar, with straight arms and legs initially hanging vertically downward. His shoulders gradually move forward of the grip points, his head and chest lean toward the right side of the image, his hips rise with them, and both feet begin moving backward, toward the left side of the image. His face shows a basic expression of focus and exertion, with his gaze forward and downward.

The camera moves closer and toward a more side-on low-angle position that makes the body's forward-backward extension clearer. Near the end of the segment, a long-sleeved arm enters from the left foreground, with the cuff distinguished in a lighter grayscale value, partially obscuring the left background and area near the post without touching the athlete.

### [00:18.360–00:19.696] Raise and extend the legs backward into a near-horizontal face-down hold

The foreground sleeved arm quickly exits; do not extend it into a new complete person. The athlete continues moving his shoulders and chest toward the right side of the image, with both hands pressing steadily on the bar, wrists bearing weight, and elbows remaining straight. Both legs gradually rise from hanging downward toward the rear left, the knees straighten, and the feet draw together; the hips and torso gradually form a long, nearly horizontal line. This transition is a slow, controlled lift, with no further airborne rotations.

The camera maintains a low camera position looking upward and moves slightly closer from the side. The ground and most of the crowd leave the window below, while the canopy perforations and red posts become the main background. Maintain visible clearance between the body and rear bars.

### [00:19.696–00:22.700] Maintain the near-horizontal straight-arm face-down hold and finish

The man maintains a near-horizontal face-down hold: his head is on the right side of the image, legs and feet extend toward the rear left, chest and abdomen face downward, shoulders reach forward, both arms extend straight downward, and both hands continuously grasp the same front horizontal bar. The back, hips, and legs form a generally continuous long line. Slight torso movement from breathing, small support tremors, head adjustments, and changes in major clothing folds are allowed; realistic muscular micro-acting is not required. Do not allow obvious sagging at the waist, bent knees, ground contact, or a transition to resting the abdomen on the bar.

The camera slowly continues its lateral adjustment, making the front-left red post gradually more prominent in the image. The post may partially obscure both feet, while the head remains on the right. The front horizontal bar crosses the lower image diagonally in perspective, with the rear horizontal bars remaining distinct in depth. End with a relatively tight side-on low-angle full-body composition, with the perforated canopy, wide beams, and red posts framing the horizontally extended body. Frame 681 still maintains this support state; do not add a dismount, celebration, fade-out, or cut.

Sound: the entire video is silent, with no music, dialogue, sound effects, subtitles, or other added prompts.

Output specification:
{"duration_seconds": 22.7, "fps": 30.0, "audio": "silent", "width": 1280, "height": 720, "end_frame": 681, "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "orientation": "landscape", "shot_structure": "single"}
