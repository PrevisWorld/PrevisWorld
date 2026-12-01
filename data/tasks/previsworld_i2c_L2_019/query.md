# CASE_ID: youtube_uC4feMThqk4_i2v

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model video** of a choreographed fight between two people in an elevator lobby. Two adult characters first face off, then perform baton attacks and defenses, a baton takeover, a kick that knocks the weapon away, a rear body grab, a lift and throw, and a ground leg lock with rolling. Preserve the character count and persistent identities, coarse body proportions, spatial relationships, key contacts, action phases, pacing, and continuous camera movement; do not reproduce the specific characters' appearance, detailed clothing, textures, realistic materials, or photographic lighting effects.

Represent the characters with featureless head forms, torso and pelvis blocks, segmented limbs, and hand and foot blocks; build the lobby and props from boxes, cylinders, thin panels, and simple combinations. Do not create detailed category-specific silhouettes merely under the label of "low-poly," and do not restore facial features, finger detail, hair strands, muscles, clothing folds, tattoos, decoration, or complex equipment because of close-ups, visual appeal, or a desire to make things "look more like real objects."

Production includes an editable three-dimensional proxy scene, necessary rigging, animation, cameras, simple matte materials, basic lighting, inspection and repair, a replayable project, and the complete final video. The delivered `scene.mp4` is the final video; there is no subsequent video processing stage.

Use **Blender 4.5.3 LTS** for production. **Rendering and final export of the clay model video must use the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles. Output at **1280x720, one hundred percent output scale, and a constant 30 fps**, with **705 frames** in total, a project range from frame 1 to frame 705, and a video track duration of **23.5 seconds**. Frame 1 corresponds to time 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range. The last frame begins at 23.466667 seconds, approximately 23.467 seconds, and the ending state must be reached within that valid frame. Do not change the pacing by relabeling the encoded frame rate, changing the overall playback speed, adding still frames to extend the duration, or stretching the video.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at time 0 seconds; subsequent actions, cinematography, and timing are specified by the text. Representation granularity and appearance are governed by this query's L2 requirements; do not use the input image to restore colors, textures, materials, lighting and shading, or detailed geometry removed at this level. Every output frame, including the first frame, must be actually rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, and do not package it into the project.

Use only procedural basic geometry and general-purpose production tools. Do not read other cases or supplementary visual references, and do not obtain models, textures, images, or videos from external assets, download sites, or generation services. Do not download HDRIs, environment maps, or material packs. You may continue to use scripts, projects, proxy resources, previews, and inspection records created by you during production of this case.

Remove ordinary text, trademarks, and decorative patterns. Ignore unrelated overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound, do not infer additional visual facts from an audio track, and do not generate dialogue, music, or sound effects. The final video has no audio track.

## 2. Reference roles

### Roles of the input image and text

Use the input image only to determine the woman's coarse body proportions, rear three-quarter pose, head and low-bun placeholder, torso-to-pelvis proportions, cropping, and the positions, scales, and occlusion relationships among the elevator, sign carrier, light rods, and subject in the starting view. Base the man, the woman's front view, other doors and walls, and subsequent actions not shown in the image on this document. Unseen portions should be only simple geometric continuations needed for action and occlusion; do not add hidden rooms, complex interfaces, or new subjects.

Maintain the equal-width black vertical borders on both sides seen in the input image throughout the video, each approximately one eighth of the total image width, with the three-dimensional scene image in the central region. The black borders are only the final video's framing boundaries, not physical lobby entities; implement them with purely procedural masking, not by extracting them from the input image. Do not change the specified output dimensions for this reason.

### Tools and project

The execution environment is Blender 4.5.3 LTS. If Blender MCP is provided, its service name is blender; you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's workspace and Blender scene.

Deliver in `/workspace/exports/`:

- `scene.mp4`: The complete L2 clay model video actually rendered through Cycles from the final project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable project retaining the proxy character rigs, animation, architecture, the unique baton, materials, basic lighting, cameras, and necessary resources created for this case. It must not depend on deleted temporary files or callbacks that exist only in the current process.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, without depending on another undelivered template.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the L2 proxy scene title; `SCENE_SUMMARY` records a summary of the actual space and actions; `SHOT_PLAN` records shot time intervals and actual cameras; `ENTITY_MANIFEST` records the correspondence between coarse proxy entities such as characters, architecture, and props and the actual object names in the project; `KEY_EVENTS` records key events and contact or support relationships such as grips, load-bearing, foot placement, and landing. Do not require removed appearance fields or enter unverified passing conclusions.

Use stable identities for the two characters, the architecture, and the single baton; multiple components may belong to the same entity. Reflected proxy views do not count as additional real people or additional light fixtures. Do not misrecord action segments as cuts in the manifest.

### Inspection and truthful records

Place all temporary frames, previews, logs, and inspection records in `/workspace/work/`. Choose the fastest effective inspection method for each issue:

- Use numerical checks and animation evaluation to verify specifications, frame count, whether animation is active, baton uniqueness, grip ownership, foot placement, load-bearing, and key contacts.
- Use the viewport, Workbench, or fast EEVEE checks to inspect coarse silhouettes, composition, occlusion, gait, baton handling, weapon transfer, the lift and throw, and ground grappling.
- Use necessary representative Cycles frames from the final project to confirm L2 matte materials, stable auxiliary colors, basic lighting, and form readability. Not all previews need to use Cycles, and a full rerender is not required after every adjustment; fast previews cannot replace formal Cycles confirmation.

Inspections must cover the first frame, the man's exit from the elevator, the full two-person face-off, the woman's front view and coarse leg-side blocks, the baton takeover, the baton drop, the airborne lift and throw, the ground leg lock, and the final rolling segment. Check the establishment and release of grips and supports, paying particular attention to the weapon not teleporting, the lift and throw not floating unsupported, and ground action not showing obvious penetration. After actually viewing the results, record the scene version, inspection purpose, time, engine, resolution and quality settings, findings, and repairs; record purely numerical checks separately from visual inspections. No fixed number of inspection rounds is required. Do not repeat checks that add no new information, and do not calculate or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in the working directory. Truthfully record the Blender version, final engine, output scale, dimensions, frame rate, frame count, duration, device, actual rendering and encoding configuration, and verifiable sources of resources created for this case; do not guess unknown information. Save preview frames separately from final frames; the final video must not contain preview frames from other engines.

Restore Cycles and the specified final settings before final saving and rendering. Before delivery, reopen `scene.blend` and verify cameras, rigs, animation evaluation, resources, and final settings; fully decode `scene.mp4` and verify 705 frames, constant 30 fps, 1280x720, 23.5 seconds, H.264, yuv420p, no audio track, and continuous timestamps, and confirm from actual rendering records that the final frames came from Cycles. Confirm that the source code is executable and can rebuild the scene, and that the manifest matches the saved project. Truthfully record failures, limitations, and unconfirmed items; do not mark incomplete work as complete.

## 3. Must preserve

### Lobby space and architectural proxies

The lobby has a relatively low ceiling and is open but not spacious, with enough continuous space for two people to step, kick, circle around each other, perform a lift and throw, and roll on the ground. Apart from the two characters and one baton, there are no other active subjects; do not add spectators, furniture, clutter, or unsupported decoration.

Use large matte planes or thick rectangular panels for the walls, ceiling, and floor, preserving room proportions, corners, movement areas, and perspective relationships as the camera circles around. Remove surface information such as mottled concrete, pores, stains, fine panel seams, mounting holes, floor scuffs, and repair patches. Small ceiling light devices, detectors, speakers, surveillance cameras, and control panels with no role in events need not be made separately.

Slightly left of center in the starting view is a two-panel center-opening elevator door, represented by a thick rectangular frame, an upper lintel, and two horizontally sliding door panels. The doors already have a narrow vertical gap in the first frame; they must not be fully open or clearly reveal the man early. Retain the elevator car's floor, side walls, rear wall, and enough real interior depth to accommodate the man standing and stepping continuously across the threshold; do not create precise internal mechanisms or reflective metal details.

Retain the vertical sign to the left of the elevator as a simple thin panel, maintaining its starting position, coarse dimensions, and occlusion relationships; remove all text, evacuation diagrams, fine subdivisions, and decoration. Remove other small markings and display content that do not serve the action.

Retain only the coarse rod structures of wall light fixtures that determine spatial positioning and composition, represented by stable light-colored matte rod blocks; emission, halos, or illumination of the environment are not required:

- On the wall to the left of the elevator, retain a right-pointing angle bracket made of two relatively thick straight rods, with its tip pointing toward the elevator.
- On the narrow wall to the right of the elevator, retain a V-shaped rod group above and an inverted V-shaped rod group below. Keep the two groups separate, with wall space between them; do not merge them into a large solid X.
- On the other wall revealed during the orbit, retain the coarse positions and footprints of the corresponding bent-line and angle-bracket-shaped rods.
- Rod blocks have simple thickness and remain fixed to their respective walls, never moving with the camera.

On the adjacent wall to the right of the elevator, retain the coarse frame of a set of double doors with fixed glass areas on both sides. Door frames, fixed dividers, and door-leaf boundaries must retain their actual positions; the closed boundaries of the double doors must not disappear through proxy simplification. There is no door-opening event; do not create detailed handles, locks, or metal fittings. As the camera circles around, this door set moves from the right of the image into the background and then to the left; do not make the doors move with the camera.

On the other side, retain light-framed double doors and narrow glass areas at the sides, using coarse frames, door-panel boundaries, and simple horizontal bars to represent the main outlines. Behind the doors, extend only the necessary dark space; do not add recognizable new rooms or people.

Glass areas do not require realistic transparency, refraction, or mirror materials. For portions that serve the repeated visibility, direction, and compositional relationships of characters and light rods, use synchronized coarse proxy views of the same scene, with view content derived only from this case's three-dimensional scene, without reading external images or videos. Character proxy views must synchronize with the corresponding entities' actions, and light-rod proxy views must correspond to existing light rods, without adding real people or a second set of light fixtures. Preserve the closed, blocking, and contact boundaries of doors and walls; do not invent openings to display the interior. Real floor reflections, elongated lighting highlights, and other purely appearance-related effects are not required to be reproduced.

### Woman proxy

An adult woman with an overall compact, slender build, with coarse proportions based on the input image. Represent her with a featureless head form, torso block, pelvis block, segmented limbs, and hand and foot blocks, retaining freedom of movement at the shoulders, elbows, wrists, hips, knees, and ankles. A small coarse block low on the back of the head may represent the low-bun placeholder in the input image, solely for the first-frame silhouette and identity correspondence; do not create hair strands, flyaway hair, or a detailed hairstyle.

Preserve the input image's coarse proportions and divisions among the torso, waist and abdomen, and pelvis; do not model collars, horizontal bands, openings, clothing folds, fabric layers, or clothing seams. Retain the pouch behind the waist and equipment on the outer right thigh only as a few attached blocks that affect silhouette, occlusion, and occupied space during rotation; the right-leg side block is not a long stocking and is not an additional handheld weapon. Use coarse joints or knee blocks for kneeling support contacts, and foot blocks with sufficient length and thickness for the feet; do not create shoelaces, tongues, insignia, straps, or accessory details.

Remove facial features, skin textures, jewelry, and micro-expressions. In segments that originally involve exertion, an open mouth, or hair covering the face, preserve only the existing head orientation, torso pose, action, and duration; do not add nodding, head shaking, or hand raising to substitute for expressions.

Initially she has her back to the camera, turned slightly toward the elevator, with the top of her head and the right side of her body cropped and most of her body below the pelvis outside the frame. Use stable auxiliary grayscale or low-saturation auxiliary colors throughout the video to identify the woman; restoring the input image's original colors is not required.

### Man proxy

An adult man, taller and broader than the woman, with greater coarse volume in the shoulders, back, and upper arms. Use a featureless head form, torso block, pelvis block, segmented limbs, and hand and foot blocks, retaining necessary joint coordination and center-of-mass changes. Clothing is reflected only in coarse volume divisions; the trouser legs are wider in volume than the woman's legs, and the foot blocks retain relatively thick coarse proportions.

Retain equipment at the waist only as simple attached blocks when it affects the outer silhouette or occlusion. Remove muscle definition, facial features, beard, hair strands, necklaces, tattoos, pockets, binding straps, long webbing straps, shoelaces, white labels, and clothing folds. Distinguish his identity with stable auxiliary grayscale or low-saturation auxiliary colors different from the woman's, without relying on removed tattoos or clothing details.

Preserve the initial diamond hand gesture with the fingertips of both hands touching: provide only the minimum thumb and index-finger segments or equivalent coarse contact pieces needed for this gesture, so that a readable diamond-shaped gap forms between the hands. Do not expand this into a complete detailed hand model; all other ordinary grips are expressed with hand blocks and wrist orientation.

### The unique baton and contact relationships

There is only one side-handled baton throughout the video, consisting of one long, slender coarse cylindrical main shaft and one short perpendicular side handle, preserving a clear offset T-shaped structure and its scale relative to the characters. Use a simple matte material; the original color, edge highlights, and surface details are not required.

The baton is first held in the woman's right hand, transfers to the man's left hand after close-range control, and is then kicked away by the woman and lands on the floor. Do not duplicate a second baton, make it disappear and reappear during hand transfer, or remove the side handle to turn it into an ordinary straight rod.

The baton lands on the midground floor near the junction of the double doors and the light-rod wall to the right of the elevator, with a visible gap from the main area where the two characters roll. Preserve rotation, ground contact, and a brief bounce or slide as it falls, then maintain a fixed world position. After the camera circles around, it may project into the upper or upper-left portion of the image; do not make it drift across the floor to maintain a fixed screen position.

Express ordinary baton handling and grips through hand-block contact, clamping relationships, and wrist orientation, without detailed palms or a full set of fingers. Blocks, shoulder pressure, arm control, waist grabs, load-bearing on shoulders and back, and knee or hand-block contact with the ground must all be established and released continuously. Both feet must lift and land, with weight shifts and actual placement; walking, stepping, kicking, and rolling must not be performed merely by translating the entire character.

The lift and throw must show readable support and weight transfer, not unsupported floating. Ground grappling must preserve necessary joints, contacts, and spatial gaps; limbs must not substantially penetrate bodies or the floor.

### Clay model presentation and continuous cinematography

All materials use only simple matte surfaces, stable auxiliary colors, and basic shading to distinguish forms and identities. Write colors into the Base Color of the materials actually used for Cycles rendering, not only into viewport display colors. Use basic lighting and necessary contact shadows to make foot contact, support, landing, and entanglement relationships readable.

Realistic metal, glass reflection and refraction, complex textures, emissive lighting, glare, depth of field, motion blur, or detailed cloth and hair simulation are not required. Do not use blur to conceal contact, penetration, or animation problems.

Maintain a single continuously moving shot, with a relatively wide field of view and close-range action framing. The camera must actually move forward, backward, sideways, around the subjects, and vertically; do not substitute character scaling or incorrect translation for camera movement, and do not introduce hidden cuts. Preserve brief tilts, rapid directional corrections, and moderate handheld inertia, without continuous random shaking or exaggerated fisheye distortion. Removing optical blur requirements does not mean removing fast camera movement or changing its pacing.

## 4. Allowed reconstruction

Based on the input image and this document, you may determine actual spatial dimensions sufficient to support the action, combinations of basic geometry, rigging and joint control methods, constraints, contact animation, auxiliary colors, basic lighting, and slight secondary camera motion. Unseen portions must be only simple, necessary geometric continuations.

You may merge surface structures that do not serve action, contact, occlusion, or composition, and remove decoration, text, and small devices. Retained attached blocks, frames, rods, door gaps, and gesture components must have clear functions; do not reconstruct a detailed model by piling up large numbers of tiny primitives.

Do not change the two characters' identities, count, coarse body proportions, first-frame pose and cropping, fixed relationships of doors and light rods, order of entering and leaving the frame, holding sequence of the unique baton, landing location, or the sequence of the lift and throw and leg-lock rolling. Doorways must have real traversable space; elevator opening and closing, baton contact transfer, and support relationships in the lift and throw must not be concealed solely through screen occlusion.

Do not add bloodstains, wounds, sparks, glass breakage, wall damage, smoke, slow motion, subtitles, or new events. Do not invent actions to compensate for removed micro-expressions, clothing, or hair detail. The entire video must be completed directly with a three-dimensional proxy scene at this level, without depending on subsequent detail restoration or video processing.

## 5. Shot plan and sound requirements

The following sections are action and cinematography segments within the same continuous shot, not cuts. Sound is ignored throughout, and the final video is silent. All characters use the L2 proxy representations described above; close-ups in the time intervals do not justify restoring detailed appearance.

### [00:00.000–00:01.100] Rear close-up push-in, elevator opens

Build the three-dimensional proxies for the first frame according to the input image constraints: the woman is in the right foreground, facing the elevator in a rear three-quarter view, with coarse proportions maintained for the head form and low-bun block, torso, and waist-abdomen divisions, and with the right side of her body and lower body cropped; the elevator is slightly left of center, the doors have only a narrow gap, and the man is not yet discernible. The left angle-bracket rods, thin sign panel to the left of the doors, and two upper and lower bent-rod groups to the right of the doors retain the relative proportions and occlusions in the input image. Reproducing the original image's surfaces or floor light patches is unnecessary.

The camera slowly pushes forward from behind the woman and probes slightly toward the opening view of the elevator. The two door panels slide apart to the sides, gradually revealing the depth of the elevator car. The man stands in the center of the car, with his hands in front of his abdomen, using minimal finger segments touching to form a diamond, his head form facing the woman, maintaining a composed standing posture. The woman moves forward and toward screen right, gradually clearing the line of sight to the man.

### [00:01.100–00:02.500] Man steps out, woman temporarily leaves frame

Maintaining the diamond hand gesture, the man steps continuously across the threshold, placing his front foot on the lobby floor and then bringing his rear foot out. Preserve hip, knee, and ankle coordination and weight transfer; do not slide him out of the elevator as a whole. The doors are fully open, with the car walls, floor, and necessary depth visible behind him.

The camera continues pushing forward and passes through the foreground previously occupied by the woman. The woman exits along the right edge of the frame and no longer obscures the man by the end of the segment. The man becomes the central main subject, with the elevator and thin sign panel still behind him. The double-door frame begins to appear from the right; necessary synchronized proxy views of light rods within it must not be mistaken for additional physical light fixtures.

### [00:02.500–00:04.400] Stance adjustment, woman returns to the right foreground

The man settles outside the elevator, separates his hands, squares his shoulders and moves his shoulders and arms, briefly tightens his torso and adjusts his arms and stance, then raises both fist blocks in front of his head form and chest, with his feet staggered and knees slightly bent. A medium full shot gradually reveals the man's shoulders and back, waist, wider trouser-leg volumes, and foot blocks; do not create tattoos or clothing details.

The woman reenters from the right, still presenting her back and side-back to the camera, facing the man, bending her knees into a wide stance and raising both arms. Her right hand holds the same side-handled baton, which gradually becomes visible near her guard and body; do not add an exaggerated weapon-drawing display.

The camera moves slightly backward and sideways to form a two-shot with the man on the left and the woman on the right, widening enough to make their leg stances readable. The elevator behind them remains open.

### [00:04.400–00:06.000] Face-off and probing steps

Both maintain springy fighting stances. On the left of the image, the man performs short forward and backward step changes and probing guard movements; on the right, the woman adjusts her weight within a wider stance, with the baton-holding hand raised near her guard. Preserve head forms oriented toward the opponent, preparatory shoulder motion, and foot contact points; do not create synchronized mechanical fist swinging.

The camera follows slowly sideways and pulls back slightly, retaining both complete upper bodies and the main portions of their legs. The double-door frame is more fully visible in the right background; necessary synchronized proxy views change their positional relationships with the camera angle, without requiring realistic reflections.

### [00:06.000–00:07.500] Close-range exchange, camera rapidly circles in

The man suddenly steps toward the woman and swings a large horizontal arm attack; the woman turns to evade, using her forearm and baton-holding hand in close-range blocking and counterattacking. Their distance closes rapidly, arms cross at head and shoulder height, torsos rotate, and footwork changes from facing off to circling around each other.

The camera accelerates along the woman's side into a close side view, then passes behind the man. His shoulders and back may briefly occupy the foreground, after which the camera circles to the other side where the woman's front is visible. Preserve rapid lateral movement, circling, and directional corrections; motion blur is not required, and poses before and after contact must remain distinguishable.

After the man exits, the elevator doors close as the camera circles away. The next time the elevator is clearly visible, it is already closed; do not add a door-closing close-up.

### [00:07.500–00:09.100] Woman controls shoulder while holding baton, raises leg to counterattack

The woman's front becomes visible, with the featureless head form maintaining the corresponding orientation and the torso, pelvis, and attached block on the right leg readable. She grips the baton in her right hand, while her other arm presses against or controls the man's head and shoulder area; the man bends down and raises his arms defensively.

The woman raises a leg to kick the man's upper body or near his shoulder, first drawing in the knee and then extending it, before retracting the leg and returning it to the ground. The man turns his head form and bends his torso sideways in response to the hit or evasion; do not merely translate his entire body backward.

The camera follows the raised leg and body rotation in a relatively low close-up, with the light-framed double doors and another bent-rod wall entering the background.

### [00:09.100–00:10.600] Man circles to the rear side and establishes upper-body control

The man rises out of his bent posture, turns closely along the woman's side to her rear side, sweeps his arms past her head and shoulders, then tightens them into control of her shoulder-neck area and upper arm. The woman twists her upper body and raises her arms to resist, while the baton in her right hand continues moving with her arm.

The camera continues circling tightly, moving from a side view of the pair into an upper-body close-up. The man's forearm lies across the woman's shoulder-neck area, and her head form and controlled upper body become the foreground focus. Remove facial expressions, tattoos, and flyaway hair without adding substitute actions. Background door frames and light rods shift from one side to the other because of the actual camera orbit.

### [00:10.600–00:12.400] Waist grappling, forcing woman down and taking baton

The man's control continues from the woman's upper body to the side of her waist, as both cross-step and twist to struggle free. The woman is briefly pulled into a forward bend, with her feet spread for support and one arm extended for balance; the man stands to her rear side, pressing down on her shoulders and back and controlling her baton-holding wrist.

During the continuous grappling, the same baton transfers from the woman's right hand to the man's left hand. Show the hand blocks approaching, contact control, the woman's release, and the man's acceptance; the baton must maintain a continuous spatial trajectory throughout, without teleporting. The woman then breaks away to the right, and the man widens his stance again.

The camera first circles past the pair with the close-range action, then retreats slightly into a readable medium full two-shot. The elevator returns to the background and is now closed, with the double-door frame on one side behind them.

### [00:12.400–00:14.300] Man holds baton, woman kicks it away

The man stands in a wide stance on the left, holding the side-handled baton in his left hand in front of and to the side of his body, with the other fist block maintaining his guard. The woman recovers her stance on the right and raises a leg to kick toward his extended baton-holding hand and the nearby baton shaft.

The kick deflects the man's baton-holding hand, and the baton leaves his grip, rotating as it flies downward. The woman finishes retracting her leg, and the man's upper body turns in response. Preserve the sequence of kick contact, grip release, and the baton beginning independent movement.

The camera maintains a relatively low two-shot, rises slightly with the kick, and corrects quickly, keeping the raised leg, weapon release, and man's reaction within the same continuous movement, without inserting a weapon close-up.

### [00:14.300–00:15.700] Baton lands, spinning attack and defense

The baton lands on the midground floor near the junction of the double doors and light-rod wall, briefly bouncing or sliding on contact before coming to rest. No one picks it up afterward, and it maintains a fixed world position.

The man follows with a spinning horizontal kick or swinging leg pursuit; the woman turns to evade and continues circling toward his rear side. The torso, pelvis, and segmented legs rotate continuously, and the foot blocks have explicit lift-off and landing phases; webbing or hair simulation is unnecessary.

The camera retreats slightly while maintaining a relatively low viewing height, briefly containing the main portions of both characters' legs and the fallen baton behind them at the same time. Do not omit the weapon's landing and replace it with a suddenly appearing stationary object.

### [00:15.700–00:17.200] Woman grabs from behind, man struggles to break free

The woman closes in behind the man, wrapping both arms around his waist and abdomen, with her chest and shoulders near his back, knees bent as she follows his steps. The man steps forward and tightens his body, trying to break the grab through arm and torso twisting; the woman maintains her grip and is carried along, with both feet showing continuous following placements.

The man then spreads his arms and rotates his shoulders and back, and the woman's control shifts upward toward his shoulders. The camera circles closer to their front side, first showing the man's head-form orientation, exertion posture, and arms, then revealing the woman's posture behind him. Do not complete the entire segment by fixing the woman's model rigidly to the man's back.

### [00:17.200–00:18.500] Counter-lift, woman rotates into an inverted hang

The man bends his knees and lowers himself, then drives upward to stand, lifting the woman off the ground. Her body rotates around his shoulders and back and across his front, with her head lowered, pelvis raised, and both legs spread upward, creating a clearly readable brief inverted silhouette; the man actually supports her torso and the side of her leg with his arms, shoulders, and back.

The lift must involve continuous weight transfer, with the woman's feet clearly leaving the ground and support contacts changing reasonably during rotation. The coarse right-leg side block maintains its attachment and movement with the corresponding leg; do not add cloth or hair simulation.

The camera rapidly circles closer from a relatively low position. The woman's raised legs and pelvis block may briefly occupy the near foreground, while the man's head form and load-bearing posture remain visible behind them. The double-door frame gradually shifts to one side, and the light-framed doors enter the background on the other side.

### [00:18.500–00:19.800] Descending throw, both roll onto the ground

After carrying the woman through a rotation, the man bends his knees and descends, bringing her toward the ground, while also losing his upright stance and tumbling down with her. The woman's torso transitions from airborne to progressive ground contact through her shoulders and back, hand blocks, or knees; the man's legs and foot blocks briefly rise during the tumble.

Both pass through continuous ground rolling, ending with the man lying partly on his side and back and the woman moving above him, supported on hand blocks and knees while maintaining control of his arm.

The camera rapidly lowers with the throw and tilts slightly, maintaining a near-ground view. Their bodies may briefly obscure each other, but complete occlusion or blur must not conceal the landing. The light-framed double doors and another door frame form the main background, with basic contact shadows helping make the body-to-floor relationships readable.

### [00:19.800–00:21.200] Woman steps across to control arm, sits back into leg lock

The woman raises her body from kneeling support, with one hand block having supported her on the ground, then grips the wrist and forearm of one of the man's arms with both hands. She steps across near his head and shoulders, briefly half-standing or half-squatting, then sits backward and reclines, carrying the controlled arm in front of her chest.

The woman's legs lift in sequence over the man's shoulder-neck region, while he remains on the floor, struggling with his other arm and both legs. The action must include continuous stepping, sitting, hip rotation, and legs passing around; do not jump directly from kneeling into the final lock.

The camera circles past their side close to the ground, then begins rising, gradually transitioning from eye-level to a downward view. The unique baton remains in its original location and may shift to the upper part of the image because of the camera orbit.

### [00:21.200–00:22.700] Overhead view shows arm grip and both legs locking head and neck

The woman lies on her back, angled partly to one side, using both hands to pull the man's controlled wrist toward her chest, with both legs clamping around his shoulder-neck region and near his head form, and knees and foot blocks crossing to form a clear locking relationship. The man's head is near the space between her legs, with one side of his head form pressed and turned toward the camera, his body extending along the floor toward the other side, and his free arm and bent legs continuing to struggle.

The camera continues rising into a clearly oblique overhead view and circles around them, aiming to make the woman's hands, the gripped arm, the clamping legs, and the man's upper body readable together. The controlled arm is the same persistently corresponding arm, without relying on tattoos for identification. The stationary T-shaped side-handled baton and its spatial relationship to the floor are visible in the background; do not restore floor repair textures or reflections.

The leg clamp, wrist grip, and the two bodies must have actual contact; do not make this a posed arrangement with no contact.

### [00:22.700–00:23.500] Another roll within the lock, rapid whip toward bodies to finish

The man swings both legs and twists his hips, and the pair begin another sideways roll while maintaining the arm grip and leg entanglement. The man's broader leg blocks and foot blocks rise toward the camera, briefly obscuring much of the woman and floor; the woman tightens her body and rotates her shoulders and back with him.

From the overhead view, the camera rapidly follows this roll and whips downward toward the bodies, preserving clear directional change, tilt, and brief inertia; optical motion blur is not required. End the image on the still-entangled bodies and raised legs, without returning to standing, adding a victory or defeat display, or fading out. The elevator and fixed light rods may briefly sweep through the background during the whip movement.

The baton continues to remain in its original location, and must not move with the characters even when temporarily out of frame. The last valid output frame maintains a continuous state within this roll.

Output specification:

{"duration_seconds": 23.5, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 705}
