# CASE_ID: youtube_uC4feMThqk4_i2v

## 1. Target result

Independently produce a choreographed fight video between two people in an elevator lobby, targeting **L3 detailed-geometry clay model**. Preserve human proportions and identifiable components, clothing layers, architectural structure, precise hand contact, continuous action, and complete camera movement, presented with simple matte materials, stable auxiliary colors, and basic lighting. This is not a reproduction of photorealistic materials, nor a basic proxy demonstration made from boxes, cylinders, featureless heads, and hand blocks.

Two adults first face off, then perform baton strikes, a baton disarm, a kick that knocks the weapon away, a rear body clinch, a lifting throw, and ground leg-lock rolling. The producer must complete an editable three-dimensional scene, character models and rigs, clothing and hair-clump geometry, animation, cameras, basic materials and lighting, necessary checks and repairs, and the formal video. The delivered `scene.mp4` is the final video; there is no subsequent material enhancement or video-processing stage. Do not independently restore the photorealistic appearance excluded by this query.

Officially use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**, and all three-dimensional scenes in the formal final video and the delivered project must use Cycles. Output dimensions are **1280x720, one hundred percent output scale, constant 30 fps**, with **705 frames** in total. The project range is frame 1 through frame 705, and the video track duration is **23.5 seconds**. Frame 1 corresponds to second 0; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The last frame starts at 23.466667 seconds, approximately 23.467 seconds, and the ending state must be reached within this valid frame. Do not alter the pacing by relabeling the encoded frame rate, changing the overall playback speed, padding with still frames, or stretching.

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent action, photography, and timing are specified by this query. Representation granularity and appearance must follow the L3 requirements in this query. Do not use the input image to restore colors, textures, materials, or lighting and shading removed at this level. All output frames, including the first frame, must actually be rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, and do not pack it into the project.

Use only procedural geometry and general-purpose production tools. Do not read the source video, other source frames, contact sheets, other cases, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading textures, HDRIs, environment maps, material packs, models, or images is prohibited, as is circumventing this through screenshots, caches, or third-party retrieval. Scripts, scenes, geometry, previews, and inspection records created during production of this case are allowed.

Ignore irrelevant overlays such as platform watermarks, accounts, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or cover them with blank bars or color blocks. Convert in-scene signs, display windows, and panels to simple geometry and layout divisions as described below, without reproducing brands, slogans, or small text. Ignore sound, and do not use the audio track to infer additional visual facts; visible expressions, mouth opening, and body actions must still be represented. The final video has no audio track.

## 2. Reference roles

### Roles of the input image and text

The input image constrains the woman's rear three-quarter pose, low bun, cropped top, waist-to-hip proportions, and the elevator, light strips, signs, architectural panel seams, and subject occlusion relationships in the starting view. Use only this geometry and composition information, without reproducing surface color variations, photorealistic reflections, textures, or lighting from the image. The woman's front, the man, the glass-door wall, and subsequent action not shown in the image are governed by the text. Unseen portions should only be reasonable geometric continuations; do not add hidden rooms, complex interfaces, or new subjects.

Maintain the equal-width black vertical margins on both sides from the input image throughout the video, each approximately one eighth of the total image width, with the three-dimensional scene image in the central area. The black margins are only framing boundaries of the final video, not physical objects in the lobby; implement them with purely procedural masking, without extracting them from the input image. Do not change the specified output dimensions because of the black margins.

### Tools and project

Blender MCP may be used, with the service name blender: `get_scene_info` queries the scene, `execute_blender_code` creates or modifies the scene, animation, materials, and cameras, and `get_viewport_screenshot` obtains auxiliary viewport screenshots. Full names, prefixes, and parameters are governed by the runtime tool definitions. Blender CLI and FFmpeg may also be used. Operate only within this case's workspace and Blender scene.

Deliver in `/workspace/exports/`:

- `scene.mp4`: The complete L3 clay model video actually rendered from the final project using Cycles, encoded with H.264, in yuv420p pixel format, with no audio track.
- `scene.blend`: The final project that can be reopened, retaining character rigs, animation, architecture, the sole side-handle baton, materials, lights, cameras, and necessary resources and caches created for this case. It must not depend on deleted temporary files or callbacks existing only in the current process, and must not contain the input image.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, without depending on another undelivered template.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the title; `SCENE_SUMMARY` records a summary of the actual clay model scene and actions; `SHOT_PLAN` records shot time intervals and the actual camera; `ENTITY_MANIFEST` records the mapping between entities such as characters, architecture, and props and their actual object names in the project; `KEY_EVENTS` records key events and contact or support relationships such as grips, load bearing, foot placement, and landing. The contents must agree with the final project and video. There is no requirement to record removed photorealistic materials, tattoo patterns, reflective qualities, or photographic effects, and unverified passing conclusions must not be entered.

Use stable entity identities for the characters, architecture, and sole baton; multiple components may belong to the same entity. Action segments within the shot must not be incorrectly recorded as cuts in the manifest. Synchronized geometric images in the glass do not count as additional characters, lights, or weapons.

### Checks and truthful records

Place temporary frames, previews, logs, and inspection records together in `/workspace/work/`. Choose the fastest effective method for each inspection purpose: use numerical checks and animation evaluation to verify dimensions, frame count, animation taking effect, and key contacts; use the viewport, Workbench, or fast EEVEE to inspect silhouettes, composition, occlusion, gait, baton holding, the lifting throw, and rolling; then use necessary representative Cycles frames from the final project to confirm the readability of simple matte materials, actual auxiliary colors, basic lighting, and geometric layers. Auxiliary colors must be implemented in the Base Color of materials actually used for Cycles rendering, not merely as viewport display colors.

Checks must cover the first frame, the man exiting the elevator, the full two-person face-off, the woman's front and thigh-mounted holder, the baton disarm and drop, the airborne lifting throw, the ground leg lock, and the final rolling section. Gripping areas must be checked for palm surfaces, opposing thumb grip, wrapping of the remaining fingers, wrist direction, and establishment and release of contact. Throws and ground actions must be checked for load-bearing points, mutual body occlusion, and interpenetration.

After actually viewing the results, record the scene version, inspection purpose, time, engine, resolution and quality settings, findings, and repairs. Record purely numerical checks separately from visual inspections. No fixed number of inspection rounds is specified. Do not repeat inspections that provide no new information, and do not calculate or verify hashes. Re-rendering the entire video after every adjustment is not required; viewport or fast previews cannot replace the formal final video.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in the working directory. Truthfully record the Blender version, final engine, output scale, dimensions, frame rate, frame count, duration, device, actual rendering and encoding configuration, and confirmable sources of resources created for this case. Do not guess unknown information. Save previews separately from formal frames; the final video must not contain preview frames from other engines.

Restore Cycles and the specified formal settings before final saving and rendering. Before delivery, reopen `scene.blend` and check the camera, rigs, animation evaluation, resources, and formal settings. Fully decode `scene.mp4` and check 705 frames, constant 30 fps, 1280x720, 23.5 seconds, H.264, yuv420p, no audio track, and timestamp continuity, and confirm from actual render records that the formal video comes entirely from Cycles. Confirm that the source code can execute and rebuild the scene, and that the manifest agrees with the saved project. Truthfully record failures, limitations, and unconfirmed items; do not mark incomplete work as complete.

## 3. Must preserve

### Lobby space and architectural entities

The lobby has a relatively low ceiling and is open but not spacious, with enough room for both people to stride, kick, circle each other, and roll on the ground. Apart from the two characters and one baton, there are no other moving subjects. Do not add spectators, furniture, scattered clutter, or unsupported decoration.

Retain the large-panel construction, fine panel seams, wall corners, and a small number of regularly spaced mounting-hole geometries on the walls and ceiling panels. Panel seams are fine but distinct, not heavy brick joints. Use light-gray to medium-gray matte divisions to distinguish walls, ceiling, and door surrounds, removing concrete mottling, fine pore-dot textures, stains, and wear. Retain the visible small circular recessed lights and circular detector in the ceiling; retain the small rounded-corner speaker high in the wall corner, and the small hemispherical surveillance camera above the area near the glass doors. Retain their visible silhouettes, mounting positions, and volumes without adding complex exposed wiring or conduits.

Use a medium-gray matte plane distinguishable from the walls for the floor, maintaining continuous passage and support relationships. Near the glass doors, retain the broad outline of a light-gray, irregular, roughly circular repair patch, represented by a simple, stable material division, without stains, scuff marks, or uneven gloss. Use basic lighting and moderate contact shadows to make foot placement, knee pads, and palms touching the floor readable; polished reflections or light-strip reflections are not required.

In the starting view, the double center-opening elevator doors are slightly left of center. Retain the substantial rectangular door surround, door-panel thickness, header, central seam, and left-right sliding structure. Use a simple gray matte material for the door panels, without reproducing metallic reflections. In the first frame, the doors have only a narrow vertical gap; they must not be fully open or clearly reveal the man prematurely.

On the wall to the left of the elevator, retain the actual substrate, thickness, and position of the vertical rectangular safety sign. Represent its face with three simple matte layout divisions: a narrow information area at the top, a large rectangular diagram area in the middle, and a horizontal strip at the bottom. Do not reproduce "EMERGENCY EVACUATION PLAN", "ELEVATOR 5", or other text, and do not create tiny evacuation-diagram lines. Near the elevator's right door surround, retain the small floor-marker substrate; retain the narrow rectangular display window above and to the right, and the outer frame, panel thickness, and necessary divisions of the call or card-reader panel lower on the right wall. Distinguish them with simple color blocks. Do not reproduce "B1", or add a console or extra information board.

Inside the elevator car, retain horizontal wall-panel divisions, a waist-high handrail, a small ceiling light, and a floor that can support standing, creating real spatial depth sufficient for the man to stand, step out, and be visible as the doors open. The interior may be slightly darker than the lobby, with stable grayscale separation between foreground and background. Blue lighting or reflective metal is not required.

The wall-mounted strip lights must always remain in fixed positions:

- On the wall to the left of the elevator is a right-pointing chevron-shaped light composed of two relatively thick straight strips, with its point facing the elevator.
- On the narrow wall to the right of the elevator is an upper V-shaped light that visually opens downward, and an inverted V-shaped light below. The two groups are separate, with wall visible between them; they must not merge into a large solid X.
- After the camera circles around, zigzag and chevron-shaped lights on another wall become visible.
- All light strips retain real thickness, straight-strip silhouettes, and darker sides, with light-colored matte light faces making their shapes readable. Do not substitute textures; halos, glare, or emitted light illuminating the environment are not required.

On the adjacent wall to the right of the elevator, retain the structure of dark metal-framed glass double doors and fixed glass on both sides. Retain the two long, narrow vertical pull handles near the central door seam, the small circular lock fitting below, narrow mullions or door frames, and the distinction between fixed glass and door leaves. The glass must be closed surfaces with boundaries and thickness, not passable openings. As the camera circles, these doors move from the right of the image into the background and to the left, while their world position remains fixed.

On the other side, retain the light-framed glass double doors, horizontal metal push bars, and narrow side glass. Do not reproduce indistinct light-colored lettering, and do not add identifiable new rooms or people behind the doors.

Represent the glass with functionally simplified transparency and clear boundaries to convey the necessary front-to-back layers. Realistic reflection, refraction, or smoked-glass appearance is not required. For the original image relationships of people, light strips, and related scenery in the glass, use synchronized simplified geometric views restricted to each glass surface, maintaining corresponding orientation, position, and occlusion as the camera angle changes, without pursuing optical reflection reproduction. The people, lights, and baton in these images all correspond to the same scene entities. Do not add another set of subjects or lights capable of affecting the scene, and do not treat the glass images as space behind the doors.

### Woman

An adult woman with a firm, slender, athletic build. Retain head-to-body proportions, waist, abdomen, and hip curves, and shoulder-elbow-wrist and hip-knee-ankle structure. Do not make the limbs segmented cylinders. Use a light-gray matte auxiliary color for skin, without reproducing skin tone, pores, or photorealistic skin layers.

Her hair forms a small, short low bun toward the lower back of her head. Retain the main loose hair clumps and silhouettes beside the ears, at the forehead, and at the nape. Summarize them with solid hair clumps, not individual strands. As the action intensifies, longer front clumps swing toward her face, while the low bun and loose hair show moderate follow-through; they must not form a fixed, smooth helmet.

At the start, she faces away from the camera, turned slightly toward the elevator, with the top of her head and the right side of her body cropped, and most of her body below the hips outside the frame.

Retain the fitted long-sleeved cropped top and exposed waist and abdomen. The back of the top is simple; the front has a relatively low V neckline, a thin horizontal strap across the chest, and a small narrow opening or separated horizontal edges at the lower front. The top has independent fabric thickness, main folds at the sleeves and elbows, and stretching changes as the arms rise and the body twists; it is not a color block painted directly onto the body.

Retain high-waisted fitted shorts, a belt, simplified fasteners, and a relatively flat zippered waist pouch at the lower back. On the outside of the right thigh, retain a rectangular thigh-mounted holder with angled corners, some shell thickness, and securing straps. It is not a long stocking or an additional handheld weapon. Retain the slightly projecting front and wraparound side structure of both knee pads, removing emblem-like decorative patterns. Most of the lower legs are exposed. Short tactical boots retain the lacing area, tongue, main seams, boot shaft, and thick-sole silhouette, without reproducing leather or fabric textures.

Use stable dark-gray to medium-gray matte divisions for clothing, protective gear, the holder, and boots so their boundaries and layers remain distinguishable; the original precise color scheme is not required. The belt, waist pouch, and holder maintain their ownership and positions throughout the video.

Retain natural facial proportions and the eye, nose, mouth, eyebrow, and jaw contours needed for the action. When her front is visible, show concentration, clenched teeth, or brief mouth opening. Retain gaze tracking and head and neck rotation during action, without adding photorealistic micro-acting. Retain the thin necklace and small pendant as simplified line geometry and a small geometric block; metallic sheen is not required.

### Man

An adult man, taller and broader than the woman, with clear muscular contours at the shoulders, back, and upper arms. Retain natural torso, joint, and facial proportions, expressed with matte neutral auxiliary colors, without reproducing natural skin tone or skin microdetails.

His hair is shorter on both sides and longer on top, gathered backward; retain the hairstyle with solid hair clumps. After fighting, some clumps loosen and fall toward the forehead. Represent fine, short facial hair and the relatively narrow mustache with simplified contours and a few matte divisions, not individual hairs. Retain visible expression changes from calm and provocative to exertion, impact-induced frowning, and mouth opening.

The fitted sleeveless tank top retains its neckline, armholes, garment thickness, and thin inner-layer straps visible at the sides. Retain a wide belt or close-fitting equipment belt from the abdomen to the waist. The cargo pants are relatively loose; retain thigh and knee pockets, seams, reinforced areas, straps, and main folds. A few long webbing straps sway with follow-through. Retain equipment pouches at the sides of the waist, removing small brand-like marks on the pants. Tactical boots retain their height covering the ankles and part of the lower legs, lacing areas, and thick soles. Retain thin chains as simplified geometry, without requiring gold coloring or metallic sheen.

Distinguish the tank top, pants, bags, and boots with stable dark-gray and medium-gray matte divisions; they must not blur into a single block because of matching colors. Remove the exact curves, dense patterns, and skin-conforming textures of the complex tattoos on both arms. A few broad, simple, stable auxiliary-color divisions may be used on the upper arms, forearms, and wrists to retain recognizable differences between the arms and help read wrist control and arm grips. Do not paint an entire arm solid black or generate new decorative patterns.

### Sole side-handle baton and contact relationships

There is only one side-handle baton throughout the video. Its main shaft is straight and slender, with a short perpendicular side handle forming a clear offset T-shaped structure. Use a dark-gray matte material; edge highlights are not required. It is first held and used in the woman's right hand, transfers to the man's left hand after close-range control, and is then kicked away by the woman and falls to the floor. Do not duplicate it, and do not make it disappear or reappear during the hand transfer.

The baton lands on the midground floor near the junction of the dark glass doors and the light wall to the right of the elevator, with visible separation from the pair's main rolling area. Its fall includes rotation, floor contact, and a brief bounce or slide, after which its world position remains unchanged. After the camera circles around, it may project into the upper or upper-left part of the image; it must not drift to maintain a fixed screen position.

All grips retain palm surfaces, opposing thumb grip, wrapping of the remaining fingers, knuckle bending, and wrist direction. Blocks, shoulder pressure, arm control, waist clinching, shoulder and back load bearing, and knee-pad and palm contact with the floor must all be established and released continuously. Both feet must show lifting and placement, sole support, and weight transfer in the gait; do not translate entire characters instead of making them walk. The airborne lifting throw must have clear load-bearing points and weight transfer, not unsupported floating. Ground grappling must retain effective contact, without limbs substantially penetrating bodies or the floor.

### Clay model lighting and camera

Use basic overhead and fill lighting to make characters, clothing folds, the holder, door frames, light-strip thickness, and spatial layers readable, maintaining stable illumination. All auxiliary colors must be implemented in the Base Color of formal Cycles materials. Skin subsurface effects, PBR appearance, microsurfaces, realistic reflection and refraction, mirror-like floor reflections, volumetrics, halos, horizontal glare, depth of field, and motion blur are not required. Do not use any blur effect to conceal modeling or contact problems.

Maintain a single continuously moving shot with close-range action framing and a relatively wide field of view. The camera must actually move forward, backward, laterally, around the subjects, and vertically. Do not substitute subject scaling or translation for camera movement, and do not create hidden cuts. Retain brief tilts, quick whips, and limited handheld inertia caused by the action, but not continuous irregular shaking, and do not use exaggerated fisheye distortion. Fast movement must still be expressed through actual camera paths and continuous body action, without relying on photographic blur.

## 4. Allowed reconstruction

Based on the starting geometric constraints of the input image and the text, independently determine real spatial dimensions sufficient to support the action, character rigging and joint-control methods, clothing deformation, secondary movement of solid hair clumps, basic lighting, and limited handheld secondary movement. Recognizable curved surfaces, major clothing folds, openings, layers, palms and fingers, and precise contact must be retained; do not reduce them to a small number of primitive proxies.

Backs, soles, and architectural rear surfaces not shown in the input image may reasonably continue existing structures. Unseen clothing interiors, holder interiors, spaces behind doors, and elevator mechanisms are not to be expanded into key content. Do not invent certainty about concealed structures or add causes for the action.

Signs, panels, and display windows retain their original substrates and main layout divisions, without reproducing text or adding blank signs or masking bars. Complex tattoos, dense clothing textures, decorative logos, concrete microsurfaces, steel-door reflections, and floor reflections are not production targets; the corresponding physical geometry, ownership, spatial layers, and necessary glass image relationships must still be implemented as specified in section 3.

Do not alter the two people's persistent identities, main body proportions, clothing and equipment structures, first-frame composition, fixed door-to-light relationships, order of entering and leaving the frame, holding sequence and landing location of the sole side-handle baton, or the sequence of the lifting throw, leg lock, and rolling. Do not remove the thigh-mounted holder, waist pouch, knee pads, door pull handles, physical strip lights, or sign substrate to reduce production difficulty.

Do not add bloodstains, wounds, sparks, shattered glass, wall damage, smoke, slow motion, subtitles, or new events, and do not append a display of victory or defeat.

## 5. Shot plan and sound requirements

The following sections are action and photography segments within the same continuous shot, not cuts. Sound is ignored throughout, and the final video is silent. All intervals use the matte clay model, auxiliary colors, and basic lighting specified in section 3, without restoring photorealistic textures, original colors, reflections, or photographic blur.

### [00:00.000–00:01.100] Rear close-up push-in, elevator opens

Reconstruct the first frame according to the input image constraints: the woman is in the right foreground, facing the elevator in rear three-quarter view, with her low bun, cropped top, and exposed waist and abdomen clear, while the right side of her body and her lower body are cropped. The elevator is slightly left of center, with only a narrow gap between its doors, and the man is not yet identifiable. The left chevron light, sign to the left of the doors, and upper and lower zigzag light groups to the right retain the geometric proportions and occlusion of the input image. Do not reproduce the original bright reflective patches on the floor.

The camera slowly pushes in from behind the woman and probes slightly toward the elevator area she is clearing. The double doors slide to both sides, gradually revealing the darker car. The man stands in the center of the car, with both hands in front of his abdomen and fingertips touching to form a diamond, looking toward the woman with a calm posture. Retain fingertip contact; do not merge the hands into hand blocks. The woman moves forward and toward the right of the image, gradually clearing the view of the man.

### [00:01.100–00:02.500] Man steps out, woman temporarily leaves the frame

Maintaining the fingertip-touching gesture, the man continuously steps across the threshold, placing his front foot on the lobby floor and then bringing his rear foot out. The doors are fully open, and the horizontal wall-panel divisions, handrail, and interior floor of the car are visible behind him.

The camera continues pushing in, passing the foreground originally occupied by the woman. She exits along the right edge of the image and no longer occludes the man toward the end of this interval. The man becomes the central main subject, with the elevator and sign still behind him. The dark-framed glass doors begin to appear from the right, and the simplified light-strip images in them correspond to the same fixed lights, without adding entities.

### [00:02.500–00:04.400] Adjusting guard, woman returns to the right foreground

The man plants himself outside the elevator, separates his hands, raises his shoulders and loosens his shoulders and arms, briefly tightens his waist and abdomen, adjusts his arms and stance, then raises both fists in front of his face and chest. His feet are staggered, knees slightly bent, and shoulder, elbow, wrist, and weight changes are continuous. His arm color divisions, waist equipment, pants straps, and boots become progressively clear in the medium full shot.

The woman re-enters from the right, with her back and side-back toward the camera, facing the man, bending her knees into a wide stance and raising both arms. She holds the same side-handle baton in her right hand; it gradually becomes visible near her guard and body, without adding an exaggerated weapon-drawing action.

The camera moves slightly backward and sideways to form a two-person composition with the man on the left and the woman on the right, widening enough to read their leg stances. The elevator behind them remains open.

### [00:04.400–00:06.000] Face-off and probing steps

Both maintain springy fighting stances. The man, on the left of the image, takes brief forward and backward steps and probes with his boxing guard. The woman, on the right, adjusts her weight with a relatively wide stance, raising her baton hand near her guard. Retain gaze tracking, preparatory shoulder movement, and foot placement; they must not simultaneously pump their fists mechanically.

The camera slowly tracks laterally and pulls back slightly, retaining complete upper bodies and the main portions of their legs. The dark-framed glass double doors and long pull handles become more complete at the right rear. The simplified synchronized images within the glass change with the actual viewing angle, while the floor remains matte without added reflection changes.

### [00:06.000–00:07.500] Close-range exchange, camera quickly circles inward

The man suddenly strides toward the woman and swings a broad horizontal arm attack. The woman turns and evades, using her forearm and baton hand in close-range blocking and counterattack. Their distance closes rapidly, their arms cross at head and shoulder height, their bodies rotate, and their footwork shifts from facing off to circling each other. Retain the attack's approach, blocking contact, and poses after separation.

The camera accelerates inward along the woman's side to a close side view, then sweeps behind the man. His shoulders and back briefly occupy the foreground, after which the camera circles to the other side where the woman's front is visible. Express the pass with actual fast camera movement; whip-pan blur is not required, and poses before and after contact must be readable.

After the man leaves, the elevator doors close while the camera circles away. The next time the elevator is clearly visible, it is already closed; do not add a door-closing close-up.

### [00:07.500–00:09.100] Woman controls the shoulder while holding the baton and raises a leg to counterattack

The woman's front is revealed, with solid front hair clumps swinging and the neckline strap, cropped top hem, shorts, and thigh-mounted holder clearly visible. She grips the baton in her right hand, while her other arm presses against or controls the man's head and shoulder area. The man bends down and raises his arms to protect himself.

The woman raises a leg to kick toward the man's upper body or near his shoulder. The knee first draws in and then extends, after which she retracts the leg and returns it to the floor. The man tilts his head and bends sideways in response to the hit or evasion; do not merely translate his entire body backward.

The camera follows the lifted leg and body rotation in a relatively low close shot. The light-framed glass double doors and another zigzag-light wall enter the background.

### [00:09.100–00:10.600] Man circles to the rear side and establishes upper-body control

The man rises from his bent position and turns closely along the woman's side to her rear side. His arm passes across her head and shoulder, then tightens into control of her shoulder, neck, and upper arm. The woman twists her upper body and raises her arms in resistance, with a clear expression of exertion. The baton in her right hand continues moving continuously with her arm.

The camera continues circling closely, moving from the pair's side into an upper-body close-up. The man's forearm lies across the area near the woman's shoulder and neck, and her face and gaze, partly obscured by hair clumps, become the foreground focus. Background door frames and light strips move from one side to the other because of the actual circling camera; the architecture itself does not move.

### [00:10.600–00:12.400] Waist grappling, pressing the woman down and taking the baton

The man's control continues from the woman's upper body to the side of her waist, while both cross-step and twist to break free. The woman is briefly pulled into a forward bend, spreading her feet to maintain support and extending one arm for balance. The man presses down on her shoulder and back from her rear side while controlling the baton-holding wrist.

During continuous grappling, the same baton transfers from the woman's right hand into the man's left hand. Clearly show his palm approaching, his thumb and fingers establishing a grip, her fingers releasing their wrap, and the completion of the holding relationship transfer. The baton must not teleport. The woman then breaks away toward the right, and the man widens his stance again.

The camera first circles past both people with the close-range action, then retreats slightly into a readable medium full two-person shot. The elevator returns to the background and is now closed, with the dark-framed glass doors on one side behind them.

### [00:12.400–00:14.300] Man holds the baton, woman kicks it away

The man stands wide on the left, holding the side-handle baton in his left hand to the side and in front of his body, while his other fist maintains his guard. The woman recovers her stance on the right and raises a leg to kick toward his extended baton hand and the area near the baton shaft.

The kick deflects the man's baton hand, his fingers release, and the baton rotates as it flies downward. The woman completes her leg retraction, and the man's upper body turns in response. The camera maintains a relatively low two-person shot, rises slightly with the kick, and quickly corrects, keeping the leg lift, weapon release, and man's reaction within the same continuous movement. Do not insert a weapon close-up.

### [00:14.300–00:15.700] Baton lands, spinning attack and defense

The baton lands on the midground floor near the junction of the dark-framed glass doors and the light wall, briefly bouncing or sliding on contact before coming to rest. No one picks it up afterward.

The man follows with a spinning horizontal kick or sweeping leg attack, while the woman turns to evade and continues circling toward his rear side. Their waist pouches, the long webbing on the pants, and the main loose hair clumps swing with follow-through from the sharp turns.

The camera pulls back slightly, maintaining a relatively low observation height and briefly including the main portions of both people's legs and the fallen baton behind them. Do not omit the weapon landing and replace it with a suddenly appearing static object.

### [00:15.700–00:17.200] Woman clinches from behind, man struggles free

The woman closes against the man's back, wraps both arms around his waist and abdomen, brings her chest and shoulders close to his back, and follows with bent-knee steps. The man strides forward, tightens his body, and twists his arms and torso to try to break the clinch. The woman maintains her grip while being carried along, with continuous following foot placements and palm and finger contact adjusting against his waist and abdomen as they move.

The man then spreads his arms and rotates his shoulders and back, shifting the woman's control upward toward his shoulders. The camera circles closer to their front side, first showing the man's exerted face and arms, then revealing the woman's posture behind him. Do not complete the entire action by fixing the woman's model to the man's back.

### [00:17.200–00:18.500] Counter-lift, woman turns upside down

The man bends his knees and lowers himself, then drives upward to stand and lift the woman off the floor. Her body rotates over his shoulders and back and around in front of him, her head lowers, her hips rise, and her legs spread upward, forming a clearly readable brief inverted silhouette. The man actually supports her torso and the side of her leg with his arms, shoulders, and back.

The lift includes continuous weight transfer, and both of the woman's feet clearly leave the floor. Major clothing folds, solid hair clumps, and the thigh-mounted holder change correspondingly with the rotation, while the holder remains strapped to the outside of her right thigh.

The camera quickly circles closer from a low position. The woman's raised legs and shorts briefly occupy the near foreground, while the man's expression of exertion remains visible behind them. The dark-framed glass doors gradually shift to one side, and the light-framed doors enter the background on the other side.

### [00:18.500–00:19.800] Descending throw, both tumble to the ground

After rotating with the woman carried over him, the man bends his knees and descends, bringing her toward the floor while also losing his upright stance and tumbling with her. The woman's hair clumps whip upward, and her torso transitions from airborne to progressive shoulder, back, palm, or knee contact with the floor. The man's pant legs and boots briefly lift during the rotation. Retain continuous changes in support from load bearing through descent to landing.

Both go through continuous ground rolling, ending with the man lying partly on his side and back and the woman turning above him, supported by her palms and knee pads while still controlling his arm.

The camera quickly lowers with the throw and tilts slightly, maintaining a near-ground view. Their bodies may briefly occlude one another, but do not conceal landing with complete defocus or blur. The light-framed glass double doors and dark-framed doors form the main background, with floor contact relationships and basic shadows on the matte floor making the landing readable.

### [00:19.800–00:21.200] Woman steps across while controlling the arm, sits back into a leg lock

The woman raises her body from a supported kneeling position, with one hand having supported her on the floor, then grips the wrist and forearm of one of the man's arms with both hands. She steps across near his head and shoulders, briefly half-standing or half-squatting, then sits backward and reclines, bringing the controlled arm in front of her chest.

The woman's legs lift in sequence over the man's shoulder and neck area. The man remains on the floor, struggling with his other hand and both legs. The action includes a continuous process of stepping across, sitting down, rotating the hips, and bringing the legs around; do not jump directly from kneeling to the final lock. Both hands' palm surfaces and fingers continually adjust their grip around the controlled wrist and arm.

The camera circles past their side close to the floor, then begins rising, gradually changing from eye level to a downward view. The sole baton remains where it landed and may move to the top of the image due to the circling camera.

### [00:21.200–00:22.700] Overhead view of arm grip and both legs locking the head and neck

The woman lies on her back, slightly turned to one side, pulling the man's controlled wrist toward her chest with both hands. Her legs clamp around his shoulder, neck, and head area, with knee pads and boots overlapping to form a clear locking relationship. The man's head is near the space between her legs, with one side of his face pressed and turned toward the camera. His body extends along the floor to the other side, while his free arm and bent pant legs continue struggling.

The camera continues rising into a clearly oblique overhead view and circles around both people, trying to show the woman's hands, the gripped arm, the clamping legs, and the man's upper body together. The stationary T-shaped side-handle baton and light-gray floor repair patch are visible in the background; floor reflections of the light strips are not required.

The leg lock must have actual close contact, pressure direction, and gripping support, not be a staged pose in which the bodies do not touch.

### [00:22.700–00:23.500] Rolling again within the lock, fast whip toward the bodies to finish

The man swings his legs and twists his hips. Both maintain the arm grip and leg entanglement and begin rolling sideways again. The cargo-pant legs and boots lift toward the camera, briefly and substantially occluding the woman and floor. The woman tightens her body in response and rotates her shoulders and back, with solid hair clumps whipping.

The camera rapidly follows the roll from overhead and whips downward toward the bodies, retaining a clear movement direction, rapid viewpoint changes, and tilt; motion blur is not required. The image ends on their still-entangled bodies and raised legs, without returning to standing, adding a display of victory or defeat, or fading out. The elevator and fixed light strips may briefly sweep through the background during the whip.

The baton remains in place, even when temporarily outside the frame, and does not move with the characters. The final valid output frame maintains a continuous state within this roll.

Output specification:

{"duration_seconds": 23.5, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 705}
