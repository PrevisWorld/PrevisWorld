# CASE_ID: i2c_344968872f6ff3a1a869

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model animation** of an indoor rhythmic gymnastics ribbon performance, completing the scene, articulated character animation, apparatus animation, camera, necessary checks and repairs, and the complete final video. Deliver an editable, replayable Blender project and an actually rendered video. This rendered video is the official final video, with no subsequent video processing stage.

Use a small number of boxes, spheres or ellipsoids, cylinders, thin plates, and simple combinations to represent the athlete, slender stick, continuous long ribbon, and venue. Preserve the subject count, rough proportions, relative positions, starting pose, and composition established by the input image, as well as all actions, contacts, supports, movement directions, timing, and photographic relationships specified in this document. Do not restore facial features, finger details, muscles, clothing layers, folds, hair strands, shiny costume decorations, printed patterns, or detailed apparatus structures for the sake of close shots, visual appeal, or "greater realism."

The final video is 1280x720, landscape, at one hundred percent output scale, constant 30 fps, lasting 28 seconds and totaling 840 frames. The project outputs frames 1 through 840. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t*30)+1, clamped to valid frames when outside the output range. The last frame starts at 27.967 seconds, and the ending pose must be reached at frame 840. Maintain the action durations and shot rhythm specified in the text; do not change the overall speed, stretch the timing, or alter playback speed by relabeling the encoding frame rate. The entire video is a continuous single shot with no cuts.

The scene contains only one athlete, one slender stick, and one long ribbon continuously connected to the stick tip. The athlete begins in a toe-supported standing split while holding her raised leg, lowers the leg into continuous single-foot rotations with a bent raised leg, travels toward screen left, holds the ribbon tail, releases the stick and catches it again, continues into a run-up and airborne split leap, then turns back and returns toward the right, and finally bends backward, raises the rear leg, and enters a single-foot balance while holding the foot. The camera pans left and then right from a fixed position at the edge of the floor, tracking her while continuously widening and tightening the framing.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional frames of the official final video and the delivered project must use Cycles. Intermediate checks may use the viewport, Workbench, EEVEE, or Cycles according to their purpose; previews from other engines must not be mixed into the official video or replace the final confirmation of the Cycles clay model appearance.

Materials use only simple matte surfaces, a few stable auxiliary colors, and basic lighting to distinguish entities and spatial layers. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not merely set as viewport display colors. There is no requirement to reproduce the input image's original colors, gradients, textures, realistic materials, shiny silver decorations, or photographic lighting effects. Do not use complex reflection or refraction, emission that illuminates the environment, depth of field, motion blur, volumetric effects, or detailed fluid or cloth simulation.

Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Remove ordinary competition text, trademarks, floral prints, and costume decorations, retaining only necessary carriers, placeholders, and occlusion relationships. Ignore sound; do not supplement visual facts based on an audio track, and do not create music, dialogue, or sound effects. `scene.mp4` has no audio track.

Use only procedural geometry and general-purpose tools. Do not obtain ready-made models, textures, HDRIs, material packs, images, or videos from external asset searches, downloads, or generation services, and do not supplement visual references through webpage screenshots, caches, or third-party download services.

## 2. Reference roles

### Sole input and usage boundaries

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and starting composition at 0 seconds; subsequent actions, photography, and timing are specified by the text.

Representation granularity and appearance are governed by this query's L2 requirements. Do not restore colors, textures, materials, lighting and shading, or detailed geometry removed at this level based on the input image, including facial features, fingers, clothing folds, hair strands, and decorations. The first frame must also be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project.

Do not read or search for the source video, other source frames, contact sheets, other cases, or supplementary visual material. Scripts, projects, caches, renders, and inspection records generated during production of this case may be read; when taking over production, continue based on the same query and these records. The actual working-directory mapping is provided by the execution context.

### Production, deliverables, and manifest

Complete natively editable L2 character proxies, apparatus, venue blocks, animation, camera, matte materials, and basic lighting. The character uses a featureless head form, torso and pelvis blocks, articulated limbs, and hand and foot blocks, retaining shoulder, elbow, wrist, hip, knee, and ankle articulation, as well as the torso and neck coordination needed for backward bending. Do not replace rotations, jumps, or leg-holding actions with whole-body translation or an assembly of immobile limbs. Ordinary stick grips, foot holds, ribbon-tail holds, and stick catches are expressed through hand-block contact, without complete finger models.

Deliver the following in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene, including necessary geometry, animation, resource generation, and rendering and encoding orchestration.
- `scene.blend`: Reopenable, retaining the final three-dimensional scene, animation, camera, materials, lights, and necessary caches, without depending on temporary files that will disappear.
- `scene.mp4`: The complete 840-frame video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the L2 proxy scene title; `SCENE_SUMMARY` records a summary of the actual scene and main actions; `SHOT_PLAN` records shot time intervals and the camera; `ENTITY_MANIFEST` records the mapping between rough proxy entities, necessary parts, and actual object names in the project; `KEY_EVENTS` records key event times and grip, contact, and support relationships. The contents must match the final project and video. Appearance fields that have been removed are not required. Do not enter unverified "passed" conclusions or add a separate appearance attachment.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`, separate from official frames. Maintain stable identities for the athlete, slender stick, long ribbon, carpeted competition area, outside border strip, background wall, and each facility at the edge of the floor; the same entity may consist of multiple project objects.

### Tools and checks

The execution environment is Blender 4.5.3 LTS. If Blender MCP is provided, the `get_scene_info` tool under service name blender may be used to query the scene, `execute_blender_code` to edit the scene, animation, materials, and camera, and `get_viewport_screenshot` to assist viewing; full names, prefixes, and parameters are governed by the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene; do not inspect other concurrent cases.

First use numerical checks and animation evaluation to check the official specifications, whether the animation actually takes effect, the camera, key contacts, and apparatus connections. Use the viewport, Workbench, or quick previews to check rough silhouettes, poses, composition, occlusion, foot placement, airborne states, and ribbon trajectories; use EEVEE previews for basic materials and light-dark layout if necessary. Before official rendering, use necessary Cycles sample renders from the final project to confirm L2 matte materials, auxiliary colors, basic lighting, and form readability, make consolidated repairs and recheck affected states, then render the entire video. Rerendering the entire video after every adjustment is not required.

Checks must cover the main action states, release of the foot hold, ribbon-tail holding and release, the stick leaving the hand and being caught again, airborne jumps and landings, the camera's change of direction, and the final state. For each actual inspection, record its purpose, viewed times, scene version, engine, resolution, and key quality settings, as well as findings and repairs; record numerical and visual checks separately. Images that have not been viewed cannot count as inspected. Quick previews support conclusions only within their applicable scope, and the viewport cannot replace the final video. Do not compute or verify hashes. Preview engines and settings must not contaminate the officially saved project; restore Cycles and the specified output settings before official saving and rendering.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the true Blender version, actual device configuration, evidence of rendering and encoding runs, random seeds, and confirmable sources of self-created resources; do not guess unknown information. Before completion, reopen `scene.blend` and verify the official Cycles scene, dimensions, output scale, camera, and animation; verify that the source code can independently reconstruct the scene; fully decode `scene.mp4` and confirm 1280x720, constant 30 fps, 840 frames, 28 seconds, H.264, yuv420p, no audio track, and no unrelated overlays. Confirm from actual rendering records that the official video contains no preview frames from other engines. Truthfully record incomplete and unconfirmed items, and do not treat a saved device mode as evidence of actual GPU use.

## 3. Must preserve

### Floor and fixed background proxies

The competition area is a broad, flat, thin floor plate. Preserve its rough extent, perspective, and rear-edge position from the input image, without fabric texture. Retain a narrow boundary and a continuous outside border strip along the rear edge, distinguished by fixed matte value differences. All foot placements, single-foot supports, and landings are within the competition area, and equipment at the edge of the floor is beyond the border strip. In the first frame, the competition floor mainly occupies the lower portion of the image, the outside border strip is a narrow horizontal band, and the continuous background wall occupies the background.

Represent the competition backdrop wall with a continuous large thin plate or a few adjoining wall blocks, retaining the wall's extent, left and right endpoints, and cropping relationships as the camera changes. Remove wall gradients, diagonal color bands, orchid prints, competition text, sponsor logos, and all small secondary text. Do not reconstruct printed flowers as three-dimensional flowers or reconstruct letterforms using detailed geometry. Retain the existing horizontal sign as a wide rectangular matte panel fixed to the wall, maintaining its position, size hierarchy, and occlusion by the athlete or image edges, without text or original colors. Omit other purely decorative wall graphics outright, without inventing replacement symbols.

Retain the tall rectangular opening and its dark depth on the venue's left side, which appear during the subsequent left pan. Express it with a coarse frame and a dark inner surface, without inventing backstage rooms or interior facilities. Remove thin bright lines within the opening that have no event function. Use a few large dark blocks above and to the left of the wall panels to represent the venue space, retaining the extent revealed when the framing widens, without detailed architectural structure.

Retain a floor-standing horizontal display screen in the left background, tilted slightly backward, expressed with a coarse rectangular frame, screen panel, and minimal support. The screen has no dynamic content serving the narrative; use a simple dark matte surface without small text, names, country text, or flag graphics. Retain a tripod-mounted device near the rear of the screen, composed of a small body block and three support rods, maintaining its position, occupied space, and ground contact, without adding an operator.

Represent the low, long advertising board farther left with rectangular thin plates arranged along the outside edge of the floor, removing printed patterns, text, and logos. Retain **two empty chairs** behind it, each consisting of a seat, coarse back panel, and necessary supports; retain a light-colored backing panel farther behind, removing repeated sponsor patterns. Above, retain only necessary coarse horizontal bars, platform edges, and large wall outlines, without adding people. Express the few slender equipment-like objects near the border strip as short rods or narrow strips lying flat, retaining only rough lengths, positions, and occupied space, without guessing specific types or attachments.

All floor areas, walls, sign carriers, chairs, and equipment are fixed. Background changes come from camera panning and framing changes; do not make wall panels or equipment slide with the athlete.

### Sole athlete proxy

There is only the same athlete throughout. Preserve a slender build, narrow torso, long legs, relatively thin limbs, and natural head-to-body proportions, without muscles, joint skin contours, or detailed human surfaces.

Use a featureless spherical or ellipsoidal head, torso block, pelvis block, articulated upper arms and forearms, articulated thighs and lower legs, hand blocks, and foot blocks. Retain the minimum segmented torso mobility needed for backward bending. Preserve the occupied space of the high bun on top of the head with just one compact coarse block, without scalp-hugging hair layers, hair strands, or shiny decorations. Remove eyes, eyebrows, nose and lips, makeup, smiles, and other facial details; retain head orientation, body poses, and hold durations as required by the actions, without adding nods, head shaking, or other actions to substitute for expressions.

Do not make separate detailed clothing layers. Use only the coarse torso and pelvis volumes to carry the close-fitting body shape, with stable auxiliary colors permitted to distinguish body parts. Remove mesh fabric, shiny silver curves, bright dots, short pointed pieces, tassels, clothing folds, and secondary hem motion. Do not add belts, accessories, numbers, or text.

Express the feet as slender foot blocks showing forefoot and toe directions, without details of half-shoes. During toe support, the support point must clearly lie near the forefoot or toes; retain coordinated foot, ankle, knee, and hip motion and cushioning during jumps and landings. The supporting foot must not slide continuously, and the body must not float without reason.

Stable entity IDs, rough proportions, and a few fixed auxiliary colors provide consistent identity across turns, rather than facial features, costume details, or the original image's color scheme.

### Slender stick and continuous long ribbon proxies

There is only one slender stick and one continuous long ribbon throughout. Represent the stick as a thin straight cylinder, approximately forearm-length, retaining light, slender proportions. Endpoints may define the grip end and connection end. Do not make grip textures, attachments, or precision joints. Do not thicken it into a heavy rod.

One end of the ribbon remains connected to the stick tip at all times, even when the stick leaves the hand; it must not disconnect, be replaced, or become another ribbon. Represent the ribbon as continuous flat strip geometry with visible width and very small thickness. Do not turn it into a round tube, thick rope, glowing line, or fixed ring. Use a stable matte auxiliary color without reproducing the original gradient or original colors. Retain all visible segments belonging to the continuous ribbon in the input image; do not mistakenly remove them as auxiliary markings because of their original colors.

The ribbon must be long enough to form wide horizontal loops around the body, overhead spirals, and large vertical loops exceeding the athlete's height. Preserve stick swings guiding the near end, delayed propagation through subsequent ribbon segments, larger swings of the free tail, and loop tilting, flattening, and brief projected overlaps. Retain only macroscopic folds and twists affecting the rough trajectory and occlusion, without dense wrinkles, fine edge ripples, or thin-sheet lighting details. Do not substitute a rigid ring moving at constant speed for ribbon motion.

When the tail sweeps low, it approaches or briefly skims the floor, retaining necessary dragging without penetrating the floor, legs, or torso. Ribbon passages in front of and behind the athlete must have clear occlusion layering.

In the first frame, the near end of the ribbon crosses in front of the waist, the middle section extends into a loop below toward screen left, and the tail section extends downward in front of the supporting leg and curves toward the lower left, approaching the floor without wrapping around the supporting foot. The specific shape, positions, and correspondence with limbs are constrained by the input image; do not mirror the initial state.

### Initial state, contact, and photography

In the first frame, the athlete is slightly left of center, with her body and high raised toes fully visible. The overall pose occupies roughly three quarters of the image height, with room beneath her feet and above the raised toes. She supports herself on the toes of one straight leg, with the other leg raised nearly vertically along the screen-right side of her body to form a standing split. The raised hand block actually contacts and holds the raised foot block, the torso leans slightly sideways, and the other hand block holds the stick near the front of the waist. The head form turns toward the audience, without an expression. Use the input image to determine the specific hand and foot correspondence; do not mirror the entire pose.

Foot holds, stick grips, ribbon-tail holds, and stick catches must all establish real contact between hand blocks and objects. Ordinary gripping is expressed through hand-block orientation, close fitting, and stable following motion, without restoring detailed fingers. Remove contact constraints after release; catching again must proceed through approach, contact, and restored following motion, without hidden teleportation or directly generating a replacement object.

During single-foot rotations, the center of gravity must correspond to the supporting foot; during small jumps and split leaps, both feet must actually leave the ground, with support restored after landing. Retain necessary joint motion, center-of-gravity shifts, foot placement, starts and stops, and rotation rhythm, without substituting foot sliding or instantaneous repositioning.

The camera provides a telephoto-feel full-body tracking view from approximately chest height at the edge of the floor, facing the athlete with a slight downward angle. Establish the starting composition from the input image, then follow through orientation changes at the fixed camera position, slight tilt, and continuous zoom. Do not use lateral dolly translation, orbit the athlete, suddenly push in, or switch viewpoints. Do not substitute incorrect scaling or translation of the athlete or scene for camera movement.

Keep the full body in frame continuously, leaving as much display space as possible for large ribbon loops. The highest or farthest brief ribbon segments may extend beyond the frame, but do not frequently crop hands, feet, raised arms, or split-leap poses. Basic lighting serves only to clearly show blocks, front-to-back occlusion, and ground contact, without reproducing competition photography exposure, highlights, or motion blur.

## 4. Allowed reconstruction

You may choose the rig, constraints, simple deformation, procedural ribbon geometry, controlled animation, or reconstructable simulation to implement the rough proxy scene specified by this query. Reasonably plan the competition floor's off-screen extension, the fixed camera position's field of view, and movement clearance, without adding subjects, spectators, operators, or backstage facilities.

A small amount of basic geometry may be used to merge structures with no independent event function, but do not merge away explicit entities such as the two chairs, display screen, tripod, and long advertising board, or their support, occupied-space, and occlusion relationships. For invisible portions, make only necessary continuations consistent with known rough volumes, without inventing key hidden structures.

Character actions may be implemented through joint rotations, a rig, or simple deformation. Backward torso bending, single-foot rotations, leg raises, foot holds, split leaps, and ankle and knee cushioning must actually act on the corresponding parts, rather than merely moving or rotating an entire rigid humanoid. Hand blocks suffice for ordinary hand-object contact; do not restore complete hand models on the grounds of gripping.

The ribbon may use controlled animation or reconstructable simulation, prioritizing continuous connection, hand control, phase-specific loop shapes, inertia, front-to-back occlusion, and no obvious body penetration. Coarse-scale loop changes, folds back, and tail delay are allowed; detailed cloth simulation is not required. The object correspondence and contact sequence for holding the tail, releasing the stick, catching it again, and releasing the tail must not change.

Stable matte auxiliary colors and basic light-dark differences may be selected for form readability, but do not restore the original image's colors, ribbon gradient, costume decorative lines, printed flowers, text, trademarks, or fine patterns. Do not stack large numbers of tiny primitives to reconstruct details on the grounds of clay model close shots or background recognition.

All animation and necessary caches must be baked or explicitly reconstructable from the delivered source code, without relying on temporary state in the current process. Slight photographic corrections to maintain full-body framing are allowed, but must not change the fixed-position panning method, left and right travel directions, action order, or time intervals.

## 5. Shot plan and sound requirements

The following segments are action phases within the same continuous shot; segmentation does not indicate cuts. The floor, walls, and equipment remain fixed throughout; only the same athlete, the same slender stick, and the same continuous long ribbon appear throughout. All characters use the featureless articulated proxies described above, and all ribbon descriptions refer to the same continuous flat strip, without requiring original colors or gradients.

### [00:00.000–00:00.350] Release the held-leg split

Begin from the high leg-holding pose on toe support specified by the input image. The foot-holding hand block releases contact, and the raised leg remains straight as it first lowers to the side of the body. The supporting foot remains raised onto its toes, the torso gradually returns upright as the leg lowers, and the freed arm maintains a raised line. The stick-holding hand continues circling, and the existing ribbon loops in front of the waist and near the floor unfold continuously, without suddenly resetting their shape. The camera begins widening the framing very slightly, keeping the athlete and all hands and feet visible.

### [00:00.350–00:01.750] Lower the leg, swing the ribbon upward, and turn

The raised leg lowers through the side, and the athlete transitions into lively steps. The stick-holding hand leads a large diagonally upward arc; the near end of the ribbon rises first, with the later sections and tail following after a delay, forming a wide diagonal loop from the upper left of the body to its right side. Both arms open, cross, and open again, while the body turns to the side and continues into a back view.

Near the end of this segment, alternate small steps adjust support in preparation for rotations with a bent raised leg; the ribbon changes from a large diagonal arc into a wide horizontal loop near the waist. The camera completes a slight widening with no cut, revealing a little more of the background wall.

### [00:01.750–00:04.550] Establish single-foot rotations with a bent raised leg

Near the center, the athlete raises one leg with the knee opened outward and the toes near the supporting leg's knee, establishing a single-foot rotational pose with a bent raised leg. The supporting leg is relatively straight, the heel is raised, and the torso is upright, with front, side, and back views alternating continuously. The arms adjust in front of the chest, at the sides, and slightly behind during the rotations, and the shoulders and head form follow the overall rotation rather than only rotating the body's outer shell.

The stick-holding hand continuously circles, and the ribbon mainly forms wide horizontal loops around the waist and hips, occasionally tilting down toward the knees and ankles before opening upward again. The tail folds back softly. Between rotations, the athlete briefly lowers the heel or adjusts her steps, then immediately rises into support again; do not lock the entire segment into an unchanging pose. The camera makes only small pan corrections, maintaining centered full-body composition.

### [00:04.550–00:07.350] Continuous rotations and changes in ribbon height

Continue the same sequence of rapid single-foot rotations, keeping the bent leg raised with brief lowering, raising again, and support adjustments. Preserve continuous orientation changes between front, side, and back views. The head form has no facial features, and the torso and pelvis retain the same proxy volumes, without expressions or details on the back of the costume.

The horizontal ribbon loops tilt from waist level toward shoulder and neck height, then descend, forming a broad spiral with a higher near end and lower tail. Some loops pass in front of the athlete and others behind, with clear front-to-back occlusion and no penetration of the body. The camera adjusts smoothly to small position changes without significantly changing shooting height.

### [00:07.350–00:10.850] Complete the rotation sequence and open into a side kick

Continue rotations with the bent raised leg. The ribbon sweeps near the feet several times before rising again, with its loops continuously changing between low, flattened horizontal loops and tilted loops near the chest and shoulders. The supporting foot repeatedly rises onto its toes, and the body remains concentrated near the center with only small positional drift.

At the end of this segment, finish the rotation sequence and extend the raised leg straight out to the side, creating a clear side-kick line while the other leg bends slightly to bear weight. The stick-holding hand changes the circling plane, and the ribbon transitions from horizontal loops to a larger diagonally vertical loop at one side of the body. The camera begins preparing to follow leftward, without a sudden turn.

### [00:10.850–00:12.950] Travel left in hopping steps after the side kick

The side-kicking leg lowers, and the athlete moves toward screen left through lively hopping steps and crossing steps, with one arm extended and the stick-holding hand continuing to control the ribbon. The ribbon first sweeps across the front of the waist in a wide horizontal loop, then opens into a large loop at the body's side, with the tail extending toward the other side.

The athlete moves from the center toward the left, and the camera begins panning left and gradually widening the framing to keep her near the center again. The fixed wall and horizontal sign move rightward within the image, and the wall panel's left end gradually enters the view; do not restore the original text or floral patterns. The athlete remains on the same competition floor.

### [00:12.950–00:13.650] Crossing steps, hold the ribbon tail, and send the stick upward

Continuing the leftward crossing steps, the athlete lowers the stick-holding hand, while the other hand block clearly grips the free tail of the same ribbon. The ribbon forms a long curve at varying heights between the two hand-control points, with the area near the stick end briefly approaching the floor. Do not mistakenly represent the ribbon-tail hold as a second stick.

She then raises the backward-swinging leg, lifts her head, and extends her arm. The stick-releasing hand lets go and sends the stick upward while it remains connected to the ribbon. The hand holding the ribbon tail maintains contact, and the stick end and ribbon extend upward into a long vertical curve. The camera continues panning left and widening, and the wall panel's left end and dark opening begin to enter the image prominently.

### [00:13.650–00:15.050] Tilt the head upward and catch the stick again

After leaving the hand, the stick travels along an overhead arc. The ribbon remains connected to the stick tip, and the free tail remains controlled by the other hand. The athlete finishes the brief backward-leg-swing pose, adjusts her landing position through small steps and slight knee bending, tilts the head form upward toward the stick end's movement direction, and reaches the releasing hand upward to receive it, without eyes or gaze details.

The ribbon gradually falls from the high, long arc, and the catching hand block actually contacts the stick and resumes gripping it. Do not use hidden teleportation or directly generate a replacement stick in the hand. After the catch, that hand rises while the other hand temporarily continues holding the ribbon tail, forming an elongated vertical ribbon arc. The camera continues its left pan and widening; the dark opening, framed display screen, and tripod successively enter the left background, and dark venue blocks become visible above the background.

### [00:15.050–00:16.450] Resume large loops after the catch and release the ribbon tail

The athlete briefly opens her legs into a standing stance, and the catching hand continuously draws large circles overhead and in front of the body. The other hand controls the tail section near the front of the waist, then releases its grip on the tail, restoring the ribbon's free state. A large vertical loop drops from overhead to in front of the feet, then turns into a diagonal horizontal loop near the waist and hips. The body coordinates small jumps, turns, and knee bends, retaining articulated joints and center-of-gravity changes, without costume hem motion.

The camera continues following leftward. The display screen and tripod are fully visible, the wall panel's left end occupies more of the background, and the horizontal sign recedes toward the right edge of the image. Maintain clear continuity of apparatus connection and removal of ribbon-tail contact.

### [00:16.450–00:17.850] Leftward run-up and airborne split leap

The athlete resumes traveling left, first bending her knees to step and run up, while the stick-holding hand makes the ribbon sweep a wide horizontal arc at a low level. She then pushes off the floor into the air, opening both legs fully to opposite sides with straight knees and pointed toes, forming a clear split leap with visible space between both feet and the floor. The torso extends upward, the arms coordinate their extension, and the ribbon crosses in front of the body and trails a long tail toward the far side.

After the split leap, she lands in the direction of travel, cushioning the load through the ankles and knees, and transitions into a turn. The ribbon's low horizontal arc continuously rises into a large vertical loop at the side of the body. The camera speeds up its left pan to follow the run-up and jump, maintaining centered full-body composition; do not obtain the framing by shrinking the athlete model.

### [00:17.850–00:19.950] Landing turns, small jumps, and large vertical loops

After landing, the athlete continues turning and making small jumps, pushing off through the toes so both feet briefly leave the ground before returning to the competition floor. The stick-holding hand draws continuous large vertical loops in front of the body and overhead. The ribbon loops rise above the head, with the tail hanging down near the floor before curling upward again. The free arm alternates between extending to the side and drawing close to the body.

The left pan brings the low advertising board, two empty chairs, and left backing panel more prominently into the background; the dark venue space lies to the left of and above the wall panels. The athlete's travel speed gradually decreases, and near the end of this segment she turns her back to the camera to prepare for returning rightward. The camera smoothly slows its left pan without cutting.

### [00:19.950–00:22.750] Turn back toward the right, swing the ribbon overhead, and make raised-arm small jumps

The athlete turns from a back view through a side view to a front view, gradually changing to travel toward screen right. The ribbon first opens into diagonal loops at the waist and in front of the feet, then is led overhead by the stick-holding hand, with the tail pulling a long arc toward screen left. Coordinate small jumps with raised arms, with both feet actually leaving the ground, and continue ribbon swings and steps after landing.

The camera stops panning left and continuously changes to a right pan, gradually tightening the full-body framing. The framed display screen, tripod, and dark opening move toward screen left, while the empty chairs and low advertising board on the left gradually recede to the frame edge. Retain enough headroom for overhead ribbon loops and raised-arm poses, with stable auxiliary colors and basic light-dark differences.

### [00:22.750–00:24.850] Rightward hopping steps and transition from overhead spirals to side loops

Near the center, the athlete continues rightward hopping steps and crossing steps. The stick-holding hand creates an overhead tilted spiral, with the near end of the ribbon first circling above the head, followed in sequence by the middle and later sections and the tail. She then turns the circling plane toward the side of the body, forming a large vertical loop extending from overhead to in front of the legs. The other arm rises high several times, and the body maintains extended lines.

The camera pans right and slowly tightens the framing, increasing the athlete's share of the image. The display screen recedes toward the left edge, the dark opening remains in the left background, and the continuous wall panels lie behind the athlete. Keep hands and feet fully in frame; do not crop raised hands or ribbon-performance poses because of the tighter framing.

### [00:24.850–00:26.950] Crossing steps, turns, and horizontal ribbon circles

Continue rightward crossing steps and lively turns. The raised free arm gradually opens, and the stick-holding hand transitions from vertical side loops to horizontal circles near the waist and chest. The ribbon tail swings up from low down, sometimes crossing in front of the upper body before descending with the loop shape, retaining front-to-back ribbon layering and macroscopic soft folds back.

The camera continues panning right. The dark opening and display screen gradually leave at the left, the continuous background wall again occupies the main background, and the wide horizontal sign approaches the right side of the image again. The athlete remains in a relatively close full-body shot, with stepping speed gradually settling in preparation for the final balance.

### [00:26.950–00:28.000] Swing the rear leg backward, bend backward, and enter a foot-holding single-foot balance

The athlete steps right, raises the backward-swinging leg, straightens the supporting leg and rises onto its toes, gradually bends the torso backward, opens the chest, and tilts the head form upward. The rear leg first extends behind the body, then rises farther and bends at the knee. The free hand block reaches backward to establish foot-holding contact, entering a high backward-bending single-foot balance with the leg held. The process is continuous, without switching instantly from a step to a frozen pose or adding extra duration to the final hold.

The stick-holding hand continues controlling the ribbon, which extends upward from the side of the body into a broad diagonally vertical arc. The tail passes overhead, while the middle and near-end sections swing around the body with delay; maintain clearance from the rear leg, foot-holding hand, and supporting foot. The last valid output frame reaches the ending state with backward bending, the rear leg raised high, and foot-holding contact established.

The camera completes its tracking with a small right pan and tilt adjustment, ending on a relatively close, complete full-body composition. The background remains the same wall panels, outside border strip, and competition floor. The entire video is silent, without music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 28.0, "fps": 30.0, "audio": "silent", "width": 1280, "height": 720, "end_frame": 840, "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "orientation": "landscape", "shot_structure": "single"}
