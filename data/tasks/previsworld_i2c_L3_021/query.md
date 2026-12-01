# CASE_ID: i2c_344968872f6ff3a1a869

## 1. Target result

Independently produce an **L3 detailed-geometry clay model 3D animation** of an indoor rhythmic gymnastics ribbon routine, completing modeling, animation, camera work, inspection and repairs, and the final video. Deliver an editable, replayable Blender scene and a complete, actually rendered final video. This rendered video is the final target; there is no subsequent video post-processing stage.

Preserve the athlete's body proportions, facial features and expression, tight high bun, leotard silhouette and layers, palm and finger grips, foot support, continuous joint movements, and the recognizable geometry of the thin stick, flexible flat ribbon, and venue facilities. Use simple matte materials, stable auxiliary colors, and basic lighting. Do not reproduce the input image's exact colors, shiny silver decorations, skin microdetails, fabric textures, printed patterns, or photographic lighting and shading, and do not reduce the person and apparatus to primitive geometric proxies.

The final video is 1280x720, landscape, at one hundred percent output scale, a constant 30 fps, totaling 28 seconds and 840 frames, with project output from frame 1 through frame 840. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frames when outside the output range. The last frame starts at 27.967 seconds, and the ending pose must be reached at frame 840. Maintain the action durations and shot rhythm specified in the text, without globally changing speed, stretching time, or changing playback speed by relabeling the encoded frame rate. The entire video is a continuous single shot with no cuts.

The scene contains only one female athlete with a high bun and a fitted leotard, using the same thin stick and the same continuous long ribbon. She starts in a toe-supported standing split while holding her raised leg, lowers the leg into continuous bent-knee raised-leg single-foot turns, travels toward screen left, holds the ribbon tail, releases the stick and catches it again, continues into a run-up and an airborne split leap, then turns back and returns toward the right, and finally bends backward, raises her rear leg, and enters a foot-holding single-leg balance. From a fixed position beside the competition floor, the camera pans left and then right to follow her, continuously widening and tightening the framing.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all 3D frames of the final video and the delivered project must use Cycles. Intermediate checks may use the viewport, Workbench, EEVEE, or Cycles as appropriate to the issue. Previews from other engines must not be mixed into the final video or replace confirmation of the final Cycles clay model appearance.

All auxiliary colors must be applied to the Base Color of materials actually used for Cycles rendering, not merely set as viewport display colors. Use basic lighting to make form, contact, and occlusion readable. Realistic reflection and refraction, emission illuminating the environment, volumetric effects, depth of field, motion blur, and reproduction of the source image's shadows are not required.

Convert ordinary event text, brands, and decorative prints in the scene into L3 representations as specified below. Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, and do not replace them with blank strips or color blocks used as coverups. Ignore sound, do not infer additional visual facts from an audio track, and do not create music, dialogue, or sound effects; `scene.mp4` has no audio track.

Use only procedural geometry and general-purpose tools to create this case. Downloading textures, HDRIs, models, or material packs from the internet is prohibited, as is obtaining models, images, or supplementary visual references through webpage screenshots, caches, third-party download services, external searches, or generation services. Do not substitute textures, external video, or elaborate materials for key structures.

## 2. Reference roles

### Sole input and usage boundaries

The implementer receives only this query and the sole input image `/workspace/reference/input.png`. There is no source video, other source frames, or contact sheet, and the implementer must not request to view, retain, or compare against those materials. The input image constrains the subject, entity count, geometric proportions, relative positions, pose, and starting composition at 0 seconds; subsequent action, photography, and timing are specified by this text.

The level of representation and appearance must follow this query's L3 requirements. Do not use the input image to restore removed colors, textures, materials, or lighting and shading. The input image is for observation and modeling constraints only; **all output frames, including the first frame, must be actually rendered from the 3D scene**. Do not use the input image as a texture, background, projection, compositing input, or package it into the project.

Do not read or search for the source video, other source frames, contact sheets, other cases, external ready-made assets, or additional scene descriptions, and do not request supplementary visual materials. Scripts, scenes, caches, renders, and inspection records generated during production of this case may be read; when taking over production, continue using the same query and these records.

### Production, deliverables, and manifest

Complete natively editable character, clothing, apparatus, venue, animation, camera, simple matte materials, and basic lighting. The character must express actual joint movement at the shoulders, elbows, wrists, hips, knees, ankles, spine, neck, and gripping fingers. Do not replace ribbon routine poses with whole-body translation or a few rigid limb proxies.

Deliver the following in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, including the necessary animation, resource generation, and rendering and encoding orchestration.
- `scene.blend`: Reopenable, retaining the final 3D scene, animation, camera, materials, lighting, self-made resources, and necessary caches, without depending on temporary files that will disappear.
- `scene.mp4`: The complete 840-frame clay model video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene_manifest.json`: Valid JSON containing five main fields. `SCENE_TITLE` records the title; `SCENE_SUMMARY` records a summary of the actual clay model scene and main actions; `SHOT_PLAN` records shot time intervals and camera information; `ENTITY_MANIFEST` records the correspondence between entities and actual object names in the project; `KEY_EVENTS` records key event times and gripping, contact, and support relationships. The content must match the final project and video. There is no requirement to record removed shiny decorations, reflections, textures, or photographic effects. Do not enter unverified "passed" conclusions or add a separate appearance attachment.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`, separate from final frames. Maintain stable identities for the athlete, thin stick, long ribbon, carpet, perimeter strip, background wall, and each facility beside the floor; the same entity may consist of multiple project objects.

### Tools and inspection

If the execution environment provides Blender MCP, the service name is blender. You may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene; do not inspect other concurrent cases.

First use numerical evaluation to check specifications, whether animation actually takes effect, the camera, and key contacts. Use the viewport, Workbench, or quick previews to inspect silhouettes, poses, composition, occlusion, foot placement, airborne movement, and apparatus trajectories. Simple material regions and basic lighting may first be viewed in EEVEE. Before completion, use necessary Cycles sample renders from the final project to confirm character geometry, clothing layers, the ribbon-like thin strip, venue facilities, auxiliary colors, and contact readability. Consolidate repairs and recheck affected states before officially rendering the entire video; do not rerender the complete video after every adjustment.

For each actual inspection, record its purpose, viewed times, scene version, engine, resolution, key quality settings, and findings and repairs. Record numerical checks separately from visual checks. Images that have not been viewed cannot count as inspected. Quick previews support conclusions only within their applicable scope. Do not calculate or verify hashes. Preview frames must not be mixed into the final video, and the viewport cannot replace the final video. Restore Cycles and the official specifications in this text before final saving and rendering.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the true Blender version, actual device configuration, evidence of rendering and encoding execution, random seeds, and verifiable sources of self-made resources; do not guess unknown information. Before completion, reopen `scene.blend` and check the final Cycles scene, dimensions, output scale, camera, and animation; verify that the source code can rebuild independently; fully decode `scene.mp4` and confirm 1280x720, constant 30 fps, 840 frames, 28 seconds, H.264, yuv420p, no audio track, and no unrelated overlays. Use actual rendering records to confirm that no preview frames from other engines have been mixed into the final video. Truthfully record incomplete and unconfirmed items; do not treat a saved device mode as evidence of actual GPU use.

## 3. Must preserve

### Floor and fixed background

The competition area is a broad, flat, pale gray-white carpet, represented with a simple matte surface without weave texture. Preserve the thin boundary at the rear edge and a perimeter strip in a stable blue-gray auxiliary color. All foot placements, single-foot support, and landings occur on the light-colored carpet, and equipment beside the floor is beyond the perimeter strip. In the first frame, the carpet mainly occupies the lower part of the image, the perimeter strip is a narrow horizontal band, and the continuous background wall fills the background.

The background is a large continuous event wall panel. Preserve its extent, flatness, fixed position, and layered relationship with the carpet and perimeter strip. Use a pale gray-purple matte base color for the panel; a few low-contrast large color regions may express its original broad divisions. Do not reproduce gradients, orchid print patterns, fine-line textures, brands, or event text. Do not build the floral decorations at the left and right ends as real flowers or convert them into three-dimensional decorations projecting from the wall.

Preserve the outline, scale, position, and occlusion by the person and frame boundaries of the original wide horizontal rectangular sign at the bottom of the wall panel. Represent it with a pale ochre auxiliary color distinct from the wall, without transcribing its text. Do not reproduce the other titles, English text, sponsor logos, or secondary text printed directly on the wall word for word, and do not add nonexistent blank signboards or covering blocks. As the camera widens and pans left and right, the wall panel and original sign must enter, leave, or be cropped by the frame according to their actual spatial relationships.

A dark opening on the left side of the venue is revealed during the later leftward pan. The opening is approximately a tall vertical rectangle with a dark interior. Preserve the visible multiple thin horizontal strips and the local diagonal perspective arrangement at the top, expressed as pale gray matte strips. Emissive effects are not required, and do not invent backstage rooms or interior facilities based on this. Darker venue space exists above and to the left of the wall panel, forming dark background areas when the framing widens, clearly distinguished from the competition area.

There is a floor-standing horizontal display in the left background: preserve its thick light-colored frame, dark screen surface, slight backward tilt, and floor support, positioned on the perimeter strip. Do not transcribe country abbreviations, names, or small text on the screen. Express the original layout divisions only through simple light-colored information areas and a few stable color blocks. Do not use external images; realistic screen emission is not required. Near the back of the screen is a dark tripod-mounted device, with slender legs supporting a small body. Do not add an operator.

Farther left is a low, long advertising board. Preserve its thickness, elongated outline, and position along the outside edge of the competition area. Use a simple light-colored matte surface without reproducing orchids or sponsor prints. Two empty pale gray chairs with curved backrests and a light-colored backboard are visible behind the advertising board. Preserve the curvature of the chair backrests, seats, and support structures; do not simplify them into boxes. Do not reproduce repeating sponsor logos on the backboard. Above this, preserve only the horizontal railing, platform edge, and wall contours visible in the dark; do not add people.

Preserve a small number of slender equipment-like objects lying flat near the perimeter strip, distinguishing their outlines with simple matte auxiliary colors. Do not guess unrecognizable apparatus types or accessories, or add objects whose count is unclear.

All floor elements, wall panels, signs, and equipment are fixed. Background changes come from camera panning and framing changes; do not make the wall panel slide along with the athlete.

### Sole athlete

The athlete is a young woman with an elongated build, slender limbs, and athletic muscle contours. Preserve her narrow waist, long legs, and natural head-to-body proportions; do not turn her into a stocky person, a childlike cartoon, or a faceless mannequin. Use a uniform pale warm-gray matte auxiliary color for the skin, with actual curved surfaces expressing the shoulders, elbows, wrists, knees, ankles, and muscle contours. Do not create pores, skin textures, or realistic skin materials.

The hair is swept upward tightly against the scalp into a tight high bun on top of the head. Use solid dark gray matte hair blocks to express the scalp-hugging direction and bun silhouette. Do not create individual strands or tiny shiny decorations, or change it into a ponytail, loose hair, or voluminous hair.

Preserve recognizable eyebrows, eyes, nose, lips, jaw contour, and smile. Do not create detailed makeup or eyelash-level detail. Most front-facing moments show a bright performance expression, with the gaze changing with turns, direction of travel, and the released apparatus. When looking up to catch the stick, the eyes look upward. Do not add speech or extra mouth movements.

Preserve the leotard's fitted one-piece silhouette, high-cut leg openings, bare legs and arms, and asymmetric edges around the shoulders and neck. Use a stable gray-rose matte auxiliary color for the main body. Replace the original thin mesh around the shoulders and neck and the upper-back mesh regions with simple matte surface panels slightly distinct from the main body, preserving their boundaries, fit, and front-to-back layers. Mesh holes, realistic transparency, and skin-color matching are not required.

Remove dense shiny silver decorations, tiny sparkling points, decorative curves, and glittering highlights; do not restore them with random particles or fine relief. At the sides of the waist and hem, preserve the solid outlines, thickness, and bending of short, irregular pointed tabs or fringe-like extensions. Do not replace the garment with an ordinary tank top, long sleeves, a wide skirt, or a smooth swimsuit without these layers.

On the back, maintain the continuous relationship of the same garment's upper-back divisions, lower back, and main body over the hips, without reproducing shiny silver crossed decorative lines. The clothing follows the body, with moderate deformation at the shoulders, waist, hips, and hem during movement. Preserve major creases affecting the silhouette and slight secondary motion of the short hem. Do not add unsupported belts, accessories, numbers, or clothing text.

The feet wear thin half-shoes, represented by simple matte geometry close to the skin auxiliary color. Preserve their coverage, thin edges, and the usually exposed heels. The soles and toes have slender contours. In releve, support must clearly come from the balls of the feet or toes, with extended insteps; landings include ankle and knee cushioning. The person, clothing, and bun maintain stable identity and regions through all turns.

### Thin stick and continuous long ribbon

There is only one thin stick and one continuous long ribbon throughout. Use a pale gray-white matte material for the stick, preserving its thin, straight, lightweight short-rod silhouette, with a length roughly comparable to the forearm. The handle and stick tip must be distinguishable; do not thicken it into a club. One end of the ribbon remains connected to the stick tip, even when the stick is released; it must not detach or become another ribbon.

The ribbon is a flexible flat strip with actual width and very little thickness. Preserve its front and back surfaces, folds, local twists, and undulating edges. Do not replace it with a round tube, glowing line, thick rope, or fixed circular ring. Use a simple matte material with stable auxiliary-color regions along its length: gray-purple at the proximal section, gray-rose in the middle section, and pale ochre at the tail section, to identify the sections and tail. Do not reproduce the original exact multicolor gradient. Auxiliary colors remain fixed to the ribbon's own length rather than changing with spatial position. Do not use transparency to conceal intersections, and changes in ribbon-surface highlights are not required.

The ribbon is long enough to form broad horizontal loops around the body, overhead spirals, and large vertical loops taller than the athlete. Stick movement leads the proximal section, subsequent sections follow with transmission delay and inertia, and the tail moves more freely. Loops may tilt, flatten, and briefly overlap; they are not rigid circles rotating at constant speed. During low sweeps, the tail approaches or briefly skims the carpet, creating continuous dragging motion, but does not penetrate the floor, legs, or torso.

In the first frame, the proximal and middle sections cross in front of the waist, subsequent sections spread into a loop below toward screen left, and the tail section extends down in front of the supporting leg and curves toward the lower left, close to the floor without wrapping around the supporting foot. Red portions belonging to the ribbon in the input image must remain as geometry of the same long ribbon, rendered using the L3 auxiliary colors specified above. Do not remove ribbon sections because the original colors are being removed.

### Initial state, contact, and photography

In the first frame, the athlete is slightly left of center, with her body and high raised toes fully visible. The overall pose occupies approximately three quarters of the image height, with room below her feet and above the raised toes. She supports herself on the toes of one straight leg while the other leg is raised nearly vertically along the screen-right side of her body, forming a standing split. The raised hand actually grasps the raised foot, the torso tilts slightly sideways, and the other hand holds the stick near the front of the waist while moving the ribbon. Her head turns toward the audience with a smile. Use the input image to determine the specific limb correspondence and hand-foot contact; do not mirror the entire initial state.

Holding the foot, gripping the stick, holding the ribbon tail, and catching the stick must all involve actual palm and finger contact. Preserve the relative positions of the palm, thumb, and other fingers, wrapping or pinching, and bent finger joints. Contact establishment and release must be continuously visible; do not substitute a hand block placed nearby for a grip. During single-foot turns, the center of mass must correspond to the supporting foot. Both feet actually leave the floor during small jumps and split leaps, and support resumes after landing. Do not replace actions with foot sliding, floating, or instantaneous repositioning.

The camera's baseline is a full-body follow shot from beside the floor at approximately chest height, facing front with a slight downward angle and relatively strong perspective compression. Establish the starting composition from the input image, then follow through rotation from a fixed camera position, slight tilt, and continuous zoom. Do not use lateral dolly translation, orbit the athlete, abruptly push in, or switch viewpoints. Do not imitate camera movement through character scaling, whole-body translation, or background sliding. Keep the athlete's entire body in frame throughout, with as much room as possible to show the ribbon's large loops. The highest or farthest brief ribbon sections may leave the frame, but hands, feet, and split-leap poses must not be frequently cropped.

Use stable, basic broad-area lighting to make the character, thin ribbon, and venue facilities readable, with readable contact shadows under the feet. Do not match the original image's lighting and shadows. Retain tonal separation in the dark venue areas. Highlights, shiny silver sparkle, shallow depth of field, motion blur, dense fog, glare, or exposure changes are not required.

## 4. Allowed reconstruction

Based on the input image and this text, you may choose suitable rigs, constraints, deformation, ribbon geometry, and animation or simulation methods, and reasonably plan the offscreen extent of the full competition carpet, camera field of view, and movement clearance. Unseen backsides need only the necessary geometric continuation consistent with known silhouettes; do not invent key hidden connections, backstage rooms, or new subjects.

The character must preserve the specific build, joints, facial features, fingers, half-shoes, and high bun. The clothing must preserve fitted curved surfaces, asymmetric edges, upper-back divisions, and a short pointed-tab hem. Venue facilities must preserve recognizable structures including the display's thick frame, slender tripod legs, curved chair backrests, advertising board, and opening. Do not replace this geometry with low-detail proxies.

Simple matte materials and a few stable auxiliary colors may be generated procedurally, but do not reconstruct wall-panel flowers, brand text, shiny clothing decorations, detailed skin, or fabric textures. Existing wall panels, signs, screens, and backboards retain their respective physical carriers and layouts. Do not create extra covering objects to remove prints, or invent characters, screws, or decorations as a substitute for detail.

The ribbon may use reproducible simulation or controlled animation, prioritizing continuous connection, hand control, stage-specific loop shapes, inertia, and no obvious body penetration. Reasonable small bends, tail flutter, and slight photographic adjustments needed to maintain complete framing are allowed. Do not change the number of people, action order, leftward and rightward travel directions, gripping relationships, release-and-catch event, or fixed-position camera panning method.

All animation, necessary simulations, and self-made resources must be baked or explicitly rebuildable from the delivered source code, without depending on temporary state in the current process.

## 5. Shot plan and sound requirements

The following segments are action stages within the same continuous shot; segmentation does not indicate cuts. The wall panel, carpet, and equipment remain fixed throughout. Only the same athlete, the same thin stick, and the same continuous long ribbon appear throughout. Ribbon-section names refer to the proximal, middle, and tail sections fixed along the same ribbon, not additional apparatus.

### [00:00.000–00:00.350] Release the foot from the held-leg split

Start from the high toe-supported held-leg pose specified by the input image. The hand holding the foot releases contact, while the raised leg remains straight and begins lowering to the side of the body. The supporting foot remains raised onto the toes, the torso gradually returns upright as the leg lowers, and the freed hand maintains an upward performance line. The stick-holding hand continues circling, and the ribbon loops previously in front of the waist and near the floor unfold continuously without suddenly resetting shape. The camera begins widening the framing very slightly, keeping the entire person, hands, and feet visible.

### [00:00.350–00:01.750] Lower the leg, sweep the ribbon upward, and turn

The raised leg lowers through the side, and the athlete transitions into light, quick steps. The stick-holding hand leads a large diagonally upward arc. The proximal section rises first, followed with delay by the middle and tail sections, forming a broad diagonal loop from above the left side of the body to the right side. Both arms open, cross, and reopen as the body turns sideways and continues to face away.

Near the end of this segment, she adjusts support with alternating small steps, preparing for bent-knee raised-leg turns. The ribbon changes from a large diagonal arc into a broad horizontal loop near the waist. The camera completes a slight widening without a cut, revealing slightly more of the background wall panel.

### [00:01.750–00:04.550] Establish bent-knee raised-leg single-foot turns

Near the center, the athlete raises one leg with the knee opened outward and the toes near the supporting leg's knee, establishing a bent-knee raised-leg single-foot turning pose. The supporting leg is relatively straight with the heel raised, and the torso stays upright, continuously alternating front, side, and back views. The arms adjust in front of the chest, beside the body, and slightly behind as she turns. The shoulders and head follow the overall rotation, rather than only the outer body shell rotating.

The stick-holding hand keeps circling. The ribbon mainly forms broad horizontal loops around the waist and hips, occasionally tilting down toward the knees and ankles before opening upward again. The tail has soft small folds back on itself. Between turns, she briefly lowers the heel or adjusts her steps and immediately rises back onto support; do not lock the entire segment into an unchanging pose. The camera makes only small corrective pans, maintaining a centered full-body composition.

### [00:04.550–00:07.350] Continuous turns with high and low ribbon variations

Continue the same sequence of rapid single-foot turns, keeping the bent-knee leg raised, with brief lowering, reraising, and support adjustments. Preserve the smile in front views; back views reveal the same garment's upper-back divisions and short pointed-tab hem, without adding shiny silver decorative effects.

The ribbon's horizontal loops tilt upward from the waist toward shoulder and neck height, then descend, forming broad spirals with the proximal section higher and the tail lower. Some loops pass in front of the athlete and others behind, with clear front-to-back occlusion and no solid intersections. The camera adjusts smoothly to small position changes without significantly changing camera height.

### [00:07.350–00:10.850] Complete the turning sequence and open into a side kick

Continue the bent-knee raised-leg turns. The ribbon sweeps near the feet several times before rising again, with loop shapes changing continuously between low, flattened horizontal loops and tilted loops near the chest and shoulders. The supporting foot repeatedly rises onto the toes, while the body remains near the center with only limited positional drift.

At the end of this segment, finish the turning sequence and straighten the raised leg out to the side into a clear side-kick line, with the other leg slightly bent to bear weight. The stick-holding hand changes the circling plane, transitioning the ribbon from horizontal loops to a larger diagonal vertical loop beside the body. The camera begins preparing to follow leftward, without abruptly changing direction.

### [00:10.850–00:12.950] Travel left with skipping steps after the side kick

The side-kicking leg lowers, and the athlete moves toward screen left through light skipping and crossing steps, extending one arm to the side while the stick-holding hand continues controlling the ribbon. The ribbon first sweeps across the front of the waist in a broad horizontal loop, then opens into a large loop beside the body, with the tail extending toward the other side.

She moves from the center toward the left, and the camera begins panning left while gradually widening the framing, keeping her near the image center again. The wide horizontal wall sign and wall-panel divisions move toward screen right with the pan, while the left end of the wall panel gradually appears. Do not restore the removed text or floral prints. The athlete remains on the same competition carpet.

### [00:12.950–00:13.650] Crossing steps, hold the ribbon tail, and send the stick upward

Continuing crossing steps to the left, the athlete lowers the stick-holding hand while the other hand clearly pinches the ribbon tail. Between the two hand-controlled points, the ribbon forms long bends at varying heights, with the stick end briefly approaching the floor. Do not misrepresent holding the ribbon tail as holding two sticks.

She then raises the rear-swinging leg, lifts her head, and extends her arm. The releasing hand lets go of the stick and sends it upward while it remains connected to the ribbon. The tail-holding hand maintains contact, and the stick end and ribbon extend upward into a long vertical arc. The camera continues panning left and widening, with the left end of the wall panel and the dark opening beginning to enter the frame prominently.

### [00:13.650–00:15.050] Look up to meet and catch the stick

After release, the stick travels along an overhead arc, while the ribbon remains connected to its tip and the tail remains controlled by the other hand. The athlete ends the brief rear-leg swing pose, adjusts the catch position through small steps and slight knee bends, looks up to track the stick end, and reaches upward with the releasing hand.

The ribbon gradually falls from its high, long arc. The catching hand actually contacts the stick and resumes gripping it; do not use hidden teleportation or directly generate a replacement stick in the hand. After the catch, that hand rises while the other hand temporarily continues holding the ribbon tail, forming an elongated vertical ribbon arc. The camera continues panning left and widening. The dark opening, display with a thick light-colored frame, and tripod enter the left background in sequence, and dark venue space becomes visible above the background.

### [00:15.050–00:16.450] Resume large loops after the catch and release the ribbon tail

The athlete briefly stands with her legs apart, and the catching hand continuously draws large circles overhead and in front of the body. The other hand controls the tail section near the front of the waist, then releases its pinch on the tail, returning the ribbon to a free state. A large vertical loop drops from overhead to in front of the feet, then turns into a diagonal horizontal loop near the waist and hips. The body coordinates with small jumps, turns, and knee bends, and the short pointed-tab hem sways slightly.

The camera continues following leftward. The display and tripod are fully visible, the left end of the wall panel occupies more of the image, and the wide horizontal sign recedes toward the right edge. Keep the apparatus connection and tail-release contact clearly continuous.

### [00:16.450–00:17.850] Leftward run-up and airborne split leap

The athlete resumes traveling left, first bending her knees into steps and a run-up, while the stick-holding hand sweeps the ribbon into a broad low horizontal arc. She then pushes off into the air, fully opening both legs to opposite sides with straight knees and pointed toes to form a clear split leap, with visible space between both feet and the floor. The torso extends upward and the arms stretch in coordination, while the ribbon crosses in front of the body and trails a long tail toward the far side.

After the leap, she lands in the direction of travel, absorbs weight through the ankles and knees, and transitions into a turn. The ribbon's low horizontal arc rises continuously into a large vertical loop beside the body. The camera accelerates its leftward pan to follow the run-up and leap, maintaining a centered full-body composition; do not achieve the framing by shrinking the character model.

### [00:17.850–00:19.950] Turn after landing, small jumps, and large vertical loops

After landing, the athlete continues turning and making small jumps, pushing off through the toes so both feet briefly leave the floor before returning to the carpet. The stick-holding hand draws continuous large vertical loops in front of the body and overhead. The ribbon loops rise above the head, while the tail hangs down near the floor and then curls upward again. The free hand alternately extends sideways and draws closer to the body.

The leftward pan brings the low advertising board, two empty chairs, and left-side light-colored backboard more prominently into the background. Dark venue space lies to the left of and above the wall panel. The athlete gradually slows her travel and, near the end of this segment, turns her back to the camera in preparation for returning rightward. The camera smoothly slows its leftward pan without a cut.

### [00:19.950–00:22.750] Turn back toward the right, sweep the ribbon overhead, and make small jumps with raised arms

The athlete turns from a back view through a side view to a front view, gradually changing to travel toward screen right. The ribbon first opens into diagonal loops near the waist and in front of the feet, then the stick-holding hand leads it overhead, with the tail drawing a long arc toward screen left. She coordinates small jumps with raised arms, with both feet actually leaving the floor, and continues ribbon swings and steps after landing.

The camera stops panning left and continuously reverses into a rightward pan, gradually tightening the full-body composition. The display with its thick light-colored frame, tripod, and dark opening move toward screen left, while the empty chairs and low advertising board on the left gradually recede toward the frame edge. Preserve enough headroom for the overhead ribbon loops and raised-arm poses, with stable basic lighting and auxiliary-color regions.

### [00:22.750–00:24.850] Rightward skipping steps and transition from overhead spirals to side loops

Near the center, the athlete continues rightward skipping and crossing steps. The stick-holding hand leads a tilted overhead spiral, with the proximal section circling above the head first, followed in sequence by the middle and tail sections. She then turns the circling plane to the side of the body, forming a large vertical loop extending from overhead to in front of the legs. The other arm repeatedly rises high, and the body maintains extended performance lines.

The camera pans right and slowly tightens the framing, increasing the athlete's share of the image. The display recedes toward the left edge, the dark opening remains in the left background, and the continuous wall panel becomes the main background behind the athlete. Keep hands and feet fully in frame; do not crop raised hands or ribbon routine poses as the framing tightens.

### [00:24.850–00:26.950] Crossing steps, turns, and horizontal ribbon circles

Continue rightward crossing steps and light, quick turns. The raised free arm gradually opens, while the stick-holding hand changes from vertical side loops to horizontal circles near the waist and chest. The ribbon tail swings up from below, sometimes passing horizontally in front of the upper body before descending with the loop shape. Preserve the ribbon's front-to-back layering and soft folds back on itself.

The camera continues panning right. The dark opening and display gradually leave to the left, the continuous event wall panel again occupies the main background, and the original wide horizontal rectangular sign approaches the right side of the image again. Maintain a relatively close full-body shot, while the pace of the steps gradually settles in preparation for the final balance.

### [00:26.950–00:28.000] Swing the leg backward, bend back, and enter a foot-holding single-leg balance

The athlete steps right, raises the rear-swinging leg, straightens the supporting leg and rises onto the toes, gradually bends the torso backward, opens the chest, and tilts her head upward. The rear leg first extends behind the body, then rises farther and bends at the knee. The free hand reaches backward to establish contact with the foot, using an actual wrapping grip of the palm, thumb, and other fingers to enter a high back-bending held-leg single-leg balance. The process is continuous, not an instantaneous switch from stepping to a frozen pose, and the final hold must not be additionally extended.

The stick-holding hand continues controlling the ribbon, which opens upward from beside the body into a broad diagonal vertical arc. The tail passes overhead while the middle and proximal sections swing around the body with delay, maintaining clearance from the rear leg, foot-holding hand, and supporting foot. The last valid output frame reaches the ending state with the back bend, raised rear leg, and established foot grip.

The camera completes the follow with a small rightward pan and tilt adjustment, ending on a relatively close composition showing the entire body, with the same wall panel, perimeter strip, and light-colored carpet in the background. The entire video is silent; do not add music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 28.0, "fps": 30.0, "audio": "silent", "width": 1280, "height": 720, "end_frame": 840, "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "orientation": "landscape", "shot_structure": "single"}
