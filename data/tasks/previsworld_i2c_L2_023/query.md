# CASE_ID: i2c_af518dbebce0158cf219

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model video**: a man continuously juggles a knife, a racket, and an apple in front of a wall and a barred window; during the juggling, he alternates hands to bring the apple to the front of his head block for biting contact, with the missing portions of the apple progressively increasing; finally, he stops cycling the three objects, holds the knife in his right hand and the racket in his left, tosses the damaged apple high and lets it fall, swings the knife to split the fruit, then raises the knife into a finishing pose.

Preserve the subject count, rough proportions, spatial positions, hand-object assignments, continuous flight, catches and grips, biting contact, apple loss, fruit splitting, finishing pose, and direct cuts between multiple camera positions. Use a small number of primitives or simple combinations for the character, props, and background. Do not reproduce the specific instance's appearance or create a detailed character, detailed props, or a realistic exterior. The actual rendered final video is the final target of this task, with no subsequent video processing stage.

**Cycles must be used to render and finally export the clay model video.** Use Blender 4.5.3 LTS, with Cycles used for the production 3D scene, delivered project, and complete final video. Use only simple matte materials, stable auxiliary colors, and basic lighting. Colors must be written into the material Base Color actually used in Cycles rendering, not merely set as viewport display colors. Reproduction of the input image's original colors, textures, metallic reflections, skin quality, or natural lighting, depth of field, and motion blur are not required.

Output in 1280x720 landscape format, at one hundred percent output scale, constant 30 fps, with a duration of 26.6 seconds and 798 frames in total. The project range is frame 1 through frame 798. Frame 1 corresponds to 0 seconds, and time t corresponds to frame round(t x 30)+1, clamped to the valid output range; the last frame starts at 26.567 seconds, and the final state must be reached on the last valid output frame. Do not change the overall playback speed, stretch the image, or change the action rhythm by changing only the encoding frame rate.

Ignore scene-unrelated overlays such as platform watermarks, account text, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Remove ordinary text, trademarks, clothing graphics, and prop decorations. Ignore sound, do not infer additional visual facts from an audio track, and do not produce dialogue, music, or sound effects; `scene.mp4` must contain no audio track.

## 2. Reference roles

### Input boundaries

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not require the executor to view, preserve, or compare against such materials.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified in the text. Representation granularity and appearance must follow this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting and shading, or detailed geometry removed at this level, including facial features, fingers, clothing folds, hair strands, and decorations. Maintain character identity through persistent numbering, rough volumes, and stable auxiliary colors, not through detailed face shapes or reproduction of the specific instance's clothing.

Every output frame, including the first frame, must be actually rendered from the 3D scene. Do not use the input image as a texture, background, projection, or compositing input, or pack it into the project.

### Image and text responsibilities

- The input image determines the rough proportions, left-right relationships, depth layering, initial hand-object contacts, and perspective composition of the starting character, wall, and window.
- This document specifies the entire action, each object's persistent identity, loss states, subsequent compositions, direct cuts, and ending state.
- Hidden surfaces require only simple geometric continuation needed for rough volume, support, and motion. Do not invent an interior space, important hidden components, or new subjects.
- Use only procedural basic geometry and general-purpose tools. Do not obtain models, textures, images, videos, or additional visual references from external asset libraries, download sites, webpage screenshots, or generation services, and do not read other cases.
- Scripts, projects, caches, previews, and inspection records generated during production of this case may be used; when taking over production, continue using only the same query, sole input image, and production records for this case.

## 3. Must preserve

### Entity counts and persistent identity

There must be exactly one man, one knife, one racket, and one progressively depleted apple throughout. The fruit pieces after splitting are continuations of the same apple, not newly generated whole apples. The hat block belongs to the man; the window opening, frame, bars, and sill belong to the same fixed window assembly. No bystanders, doubles, extra knives or rackets, or whole apples restored out of nowhere may appear.

Preserve the following stable entity identifiers; color words in the identifiers only identify the original entities and do not require color reproduction.

### Scene and background proxies

- **Wall `white_stucco_wall`**: Represent it with a large matte wall panel filling the background, with no sky, street scene, indoor activity, or other people. Remove stucco grains, plastering marks, cracks, small dark spots, and color-variation textures.
- **Vertical wall ridge `wall_vertical_corner`**: Located between the window and the man, represented by a vertical folded surface or wall block with actual width and depth. Maintain a shallow angle between the wall surfaces on either side; do not merely draw a line. Preserve its perspective and occlusion effects from every camera position.
- **Barred window `barred_green_window`**: Located on the left side of the image, narrow and tall overall. Represent it with a window opening of real depth, a thick frame, necessary vertical divisions, and a small number of spaced bars. The outer grille sits in front of the window plane; preserve the depth gap and overall window footprint. Use thick bars sufficient to express the rectangular grid and occlusion, without reconstructing each piece of dense ironwork. Represent the inside of the window with a darker matte surface; do not build an interior. Remove curled ornaments, pointed leaves, ring decorations, fastener details, and realistic metallic surfaces.
- **Windowsill**: Represent it with a thin box that has thickness and projects outward, preserving its top surface, front edge, and supporting relationship with the window opening.
- The upper wall visible in wider camera positions is still the same wall. Continue the horizontal ledge visible at the upper edge of the image with a simple thick slab; do not invent upper-story windows or the building interior. Very small wall damage, protrusions, and dark spots serve no event function and may be merged into the wall rather than detailed separately.
- The ground and shoes do not form discernible image content. Offscreen support surfaces, leg segments, and foot blocks may be created to ensure stable standing, without adding visible floor tiles, steps, or other fixtures.

The window assembly, sill, and wall ridge must always correspond to the same locations across different shot sizes. Do not rearrange them to accommodate cuts.

### Sole man proxy `man_red_hat`

Use a featureless ellipsoid head block, a short neck cylinder, torso block, pelvis block, segmented upper arms and forearms, segmented thighs and lower legs, hand blocks, and foot blocks. Maintain a moderately solid build, relatively broad shoulders, normal rough human proportions, and the input image's head-to-body scale.

For the hat, retain only a rough crown block and a thin disc for the short brim that follow the head, maintaining the volume above the head and the relative prop positions. Merge clothing into the rough volumes of the torso, upper arms, and pelvis. Do not create hatbands, fabric, necklines, cuffs, clothing folds, trouser seams, belts, or accessories.

The man faces the camera approximately front-on, stands firmly with his legs apart, and does not walk away from his position. Preserve the original action's small weight shifts, shoulder turns, torso rotations, knee bends, and coordinated shoulder, elbow, and wrist motion. The hand blocks adjust orientation to the prop handles, reach toward incoming objects, sink to cushion catches, then transition into the next throw. Do not animate only upper-arm swings or attach props to hand blocks that remain motionless.

For ordinary grips, use hand-block contact with the knife handle and racket handle; for holding the apple, use the hand block to support the fruit. Do not create five fingers, finger joints, or fingernails. Remove eyes, eyebrows, nose and mouth, ear details, teeth, cheek deformation, hair, facial hair, wrinkles, and muscle details. Use the head directions and tilts already specified in the text to express tracking of airborne props. Do not add nodding, head shaking, or other actions as substitutes for microexpressions.

Express biting through the apple reaching the mouth-corresponding position on the front of the head block, brief contact, withdrawal, and subsequent geometric loss. Do not add a mouth block, mouth slit, oral cavity, or biting facial model. During the original chewing, cheek-puffing, lip-pursing, or eye-opening intervals, preserve the head-block direction, body pose, action transitions, and duration; do not substitute new actions for expressions.

### Three props and apple states

- **Knife `curved_blade`**: Combine a slender handle cylinder with a broad, flat, thin plate that has thickness. Preserve the plate's rough outline, narrower at the base, wider at the tip, and generally curving upward, without pursuing a specific cutting-edge line, fine points, or sharpened-edge structure. The blade is longer than the handle, and the total length is close to but slightly shorter than the racket. A slightly wider rough block may represent the volume and orientation of the handle end. Distinguish blade and handle with stable matte auxiliary colors. Do not create metallic reflections, highlights, rivets, engraving, or a guard.
- **Racket `blue_white_racket`**: Combine a thick oval ring, connecting shaft, and handle cylinder. Its total length is approximately one of the man's arms, and the racket face is clearly larger than the front of the head block. Preserve an actual opening in the racket face and a small number of intersecting thick bars to express the frontal grid footprint, visibility of the character and wall through it, sideways narrowing, and flipping relationships. Do not seal the racket face with an opaque solid plate or restore dense strings, logos, hooked graphics, or text. The throat and shaft may be merged into a simple connecting structure. Do not create wrapping textures or detailed end caps.
- **Apple `red_apple`**: Represent it with a roughly spherical coarse body that can be supported in one hand, approximately palm-width and significantly smaller than the head block. Do not create skin texture, a fine top indentation, a stem, leaves, or realistic reflections.
- The apple is whole before the first bite. After each effective contact with the head, create real geometric notches through a small number of coarse curved-surface cutouts; the notches progressively enlarge. Two stable matte colors may distinguish the exterior and interior cut surfaces. Do not merely apply a light-colored patch, and do not restore the apple to a whole state after it leaves a hand, turns, or passes through a cut.
- Later in the action, the apple retains an incomplete volume formed by multiple coarse notches; individual tooth marks need not be sculpted. Finally, it splits into a small number of differently sized rough pieces, continuing the existing losses and interior/exterior relationships, without generating a second whole apple.

### Continuous action, contact, and cinematography

- The opening composition is a low-angle medium shot: the man is slightly right of center, framed from the head to around below the knees, with his feet out of frame; the left window occupies a prominent area, with its top near or beyond the upper edge, and its sill clearly visible; the wall ridge lies between the window and the character, with a large expanse of wall remaining on the right side of the image.
- Initially, the right hand is low on the left side of the image, gripping the knife handle, with the blade nearly horizontal and pointing toward image left; the left hand is in front of the chest on image right, receiving the apple; the racket is already airborne above and to the right of the hat, nearly vertical and showing a narrow side-on silhouette, with its upper portion out of frame. The man looks upward toward the airborne props; do not begin with a static display pose of the three objects.
- The knife and racket each have continuous flight and flips; the apple follows a tighter rising, apex, and falling arc. Both hands alternate catching and throwing. The knife and racket must be caught by their handles, not by the blade or racket face.
- The three objects cycle in front of the character, around the chest and abdomen, and above the head. High throws may pass beyond the upper edge, but trajectories and persistent identity must remain continuous. Do not pass through the wall, hit the window bars, or pass through the head block or torso. Props may briefly obscure the head block; do not alter the juggling composition merely to keep them outside the character's projected silhouette at all times.
- For biting, a hand block must hold the apple, bring it to the front of the head block, make contact, withdraw it, enlarge the notch, and then throw it back into the cycle. The other hand continues catching and throwing the knife or racket; other props must not hover unsupported.
- The action order is continuous juggling and biting, gradually stopping the knife and racket throws, tossing the apple alone high, blade contact with the falling apple, splitting, and raising the knife into a finishing pose. The fruit must split after readable contact, not burst apart early or disappear directly.
- Preserve the direct cuts specified in Section 5. Camera positions are essentially fixed. Do not replace shot-size changes with continuous dolly movement, orbiting, or tracking, or substitute incorrect subject translation or scaling for the camera relationships.

## 4. Allowed reconstruction

### L2 implementation boundaries

You may choose procedural modeling, rigs, constraints, keyframes, trajectory planning, and baking methods to complete an editable, replayable proxy scene, animation, and cameras. Parabolic trajectories, flip axes, and catch-to-grip transitions may be reasonably planned according to arm reach and clearance, and checked through actual camera projections, but must not alter the starting hand-object relationships, exchange directions, action order, cut structure, or final state.

Simple Boolean cuts, staged coarse geometry, or prebuilt fragments may be used for apple loss and splitting, but states must remain continuous and must not reset during hand changes or cuts. A small number of rough particles may represent small fruit crumbs at the end, preserving their dispersal, falling, and exit from frame. Do not create dense particle clouds, liquid jets, or explosions.

Use only basic matte materials, stable auxiliary colors, and basic lighting to distinguish the character, props, interior and exterior cut surfaces, and background. Remove original-color reproduction, metallic reflections, complex transparency, dense grids, volumetric effects, depth of field, motion blur, and detailed cloth simulation. Do not restore facial features, fingers, clothing folds, hair strands, decorations, or category-specific fine contours because of close-ups, attractiveness, ease of recognition, or making things "look more like real objects."

### Tools and deliverables

If the execution environment provides Blender MCP (service name blender), you may use `get_scene_info` to query the scene, `execute_blender_code` to create or modify the scene, and `get_viewport_screenshot` to assist inspection. Full names, prefixes, and parameters follow the runtime definitions. Blender CLI and FFmpeg may also be used, operating only on this case's workspace and scene.

Deliver in `/workspace/exports/`:

- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene, including proxy geometry, animation, materials, lighting, cameras, and rendering and encoding organization, without relying on additional shared code templates.
- `scene.blend`: Reopenable, editable, and replayable, retaining the final animation, all production cameras, Cycles materials and lighting, and necessary self-created resources and caches; it must not depend on deleted temporary files or animation callbacks effective only in the current process, and must not pack the input image.
- `scene.mp4`: The complete 798-frame video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track. Delivering only a script, still frames, or a preview is not acceptable.
- `scene_manifest.json`: Valid JSON with only five top-level fields. `SCENE_TITLE` records the L2 scene title; `SCENE_SUMMARY` records a summary of the proxy implementation; `SHOT_PLAN` records actual shot time intervals and cameras; `ENTITY_MANIFEST` records the correspondence between stable entities and actual object names in the project, and may include multiple necessary component objects; `KEY_EVENTS` records key event times and relationships for handle grips, apple support, head contact, blade-fruit contact, splitting, and standing support. Entity descriptions use coarse proxies and necessary components, without requiring removed appearance fields. The manifest must agree with the project and video. Do not enter unverified pass conclusions or create a separate appearance attachment.

### Inspection and records

Place previews, temporary frames, and inspection records in `/workspace/work/`. First use numerical and animation-evaluation checks for specifications, cameras, continuous trajectories, and key contacts; select viewport, Workbench, fast EEVEE, or Cycles representative frames according to the inspection purpose to check composition, occlusion, catches and grips, loss states, both sides of cuts, and the final state, then consolidate fixes. It is not necessary to rerender the full video after each adjustment, and not all previews are required to use Cycles.

Finally, use necessary Cycles sample renders to confirm L2 matte materials, auxiliary colors, basic lighting, and form readability, then render the complete final video through Cycles. Save preview frames separately from production frames, and do not mix them into the final video; the viewport cannot substitute for the final video. Before the production save and render, restore Cycles and all production specifications required by this query.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Truthfully record inspection purposes, times, versions, engines, resolution and quality settings, findings, and fixes, distinguishing numerical checks from actual visual inspection. Do not repeat checks that yield no new information, do not impose a fixed number of rounds, and do not compute or verify hashes.

Before completion, reopen the project and verify Blender 4.5.3 LTS, Cycles, output scale, dimensions, frame rate, frame range, cameras, and evaluated animation, confirming that the source code can independently rebuild the scene and that resources and caches are available. Fully decode the video and verify encoding, pixel format, absence of audio tracks, 798 frames, constant frame rate, timestamps, and duration, and use actual render records to confirm that the final video contains no preview frames from other engines. Record the actual CPU/GPU, device backend, and render and encoding execution evidence. Do not infer actual device participation from saved settings; truthfully record unknown and failed items, and do not mark incomplete work as complete.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Adjacent action segments do not automatically constitute cuts; switch camera positions only where a "cut" is explicitly specified. Sample heading times according to this video's 30 fps rule, preserving the original rhythm in seconds and quantizing boundaries to the nearest valid frame without changing the overall playback speed. The character always uses a featureless head block and hand blocks, and all contact and loss must be expressed through actual proxy geometry.

### [00:00.000–00:00.333] Continue from the airborne racket

Use actual 3D rendering to realize the low-angle medium shot constrained by the input image. The camera is slightly below the character's eye level, angled slightly upward, and remains fixed, with the window and wall ridge on the left and the character standing front-on.

The right hand holds the knife low, while the left hand throws the apple upward from in front of the chest; the racket falls from above and to the right of the head toward the left-hand side, and the left hand block reaches to receive it and grips the racket handle. The apple rises above and to the left of the hat block, the man looks upward toward the apple, and the right hand begins moving the knife to the next throwing position. The first frame is already within continuous juggling; do not add a preparatory display segment.

### [00:00.333–00:04.987] Continuous three-object exchanges in the low-angle medium shot

Continue cycling in the same fixed medium shot, alternately throwing the knife, racket, and apple from one hand to the other. The knife changes from horizontal to diagonal, vertical, and handle-up orientations; the racket flips end over end, alternating between front and side views of its face; the apple crosses compactly between the left and right receiving zones around the hat block.

Both hands alternate high and low catches and throws. An empty hand block first reaches toward the falling object, sinks to cushion the catch after gripping the handle or supporting the fruit, and then drives upward. High racket and knife throws may pass beyond the upper edge of the frame, maintaining the same object identity and continuous rotation upon return.

The man remains firmly in place, makes small shoulder turns, and looks upward, with the head block switching direction between high props and objects near the hands. Remove mouth and eye expressions without adding substitute actions. The apple remains whole during this segment, with no obvious loss.

### [00:04.987–00:06.318] Direct cut to a waist-up close shot

Cut directly to a closer frontal camera position, framing the character from the hat block to the waist. The window leaves the image, and the background remains the same matte wall, with only a narrow wall-fold relationship retained at the left edge. The camera remains essentially fixed; do not transition with a dolly-in.

The man continues the same juggling cycle, with the knife and racket sweeping prominently in front of the head and along both sides, and parts of the racket face or knife tip leaving the frame. The close shot still shows only the rough hat block, featureless head block, hand blocks gripping handles, open racket frame, and blade plate, without added detail.

The apple is exchanged between the hands and is being prepared for movement to the front of the head block. Trajectories, rotation directions, and catch and grip states remain continuous across the cut; do not restart the action because of the cut.

### [00:06.318–00:08.978] First visible biting contacts and continued juggling

The man uses his right hand to raise the caught apple to the mouth-corresponding position on the front of the head block, briefly holds it in contact, then moves it away and throws it back into the air. The left hand simultaneously reaches for the racket handle, while the knife flips past on the other side, keeping the three-object rhythm uninterrupted.

After withdrawal from contact, the apple develops a small geometric notch. On a subsequent apple catch, the right hand again brings it into contact with the same position on the front of the head block; after withdrawal, the notch enlarges further.

Retain the original chewing-performance time as the post-contact pose and transition into catching and throwing. The head block continues facing the airborne objects; do not create mouth or cheek deformation. The knife and racket maintain handle catches, cushioning, and throws, without hovering unsupported during biting.

### [00:08.978–00:12.303] Notches become clearly visible during rotation

The same waist-up close shot remains fixed. The man continues exchanging the three objects; the apple rises from in front of the head block and falls back to a hand block, with rotation revealing coarse geometric notches in its exterior and interior cut surfaces. Existing notches persist.

The racket changes between facing the camera, passing diagonally in front of the head, and narrowing sideways, with the head block or wall still visible through the opening and sparse bars of the racket frame. The knife has a flipping phase with its handle upward and blade plate downward; do not express orientation through reflections or material color changes.

Maintain the original upward tracking and coordinated shoulder, elbow, and wrist motion. The other hand raises the apple from the chest toward the front of the head block to transition into the next biting contact, without adding substitute actions for expressions.

### [00:12.303–00:14.297] Enlarge the loss after another contact

The man brings the hand-held apple against the front of the head block, briefly contacts it, withdraws it, and returns it to the cycle. After contact, the apple has a larger coarse missing surface, briefly facing the camera in front of the chest and on the hand block; its exterior edge consists of multiple coarse curved notches, rather than being simplified to a fixed flat-cut hemisphere.

The knife flips above and in front of the hat block, while the racket continues along both sides of the body and in front of the head, with the other hand maintaining handle grips. Preserve the original post-contact pause and action rhythm. Do not create pursed lips, puffed cheeks, or small glowing dots, or add new head actions.

### [00:14.297–00:15.628] Direct cut to a tighter head-and-chest close shot

Cut directly to a tighter composition emphasizing the hat block, head block, chest, and apple-raising hand block, with more of the waist and lower juggling zone cropped out. The camera remains fixed, the window is still outside the image, and the background maintains the same wall location and rough scale.

The man raises the damaged apple, then alternates his left and right hands to bring it to the front of the head block for contact. The racket face and handle end frequently sweep in from the upper edge, while the knife flips in front of the head and to one side; occlusion is brief and results from actual depth relationships.

The close shot clearly shows the apple's missing surfaces, hand-block support, and contact as the fruit reaches the front of the head block. Do not suspend the apple unsupported in front of the head or restore facial features or fingers because of the close shot.

### [00:15.628–00:18.288] Continuous alternating biting contacts in the tight close shot

Maintain this tight close shot. The man more frequently alternates his left and right hands to catch the apple, bring it close to the front of the head block, make brief contact, withdraw it, and throw it again. Preserve the original actions of the head moving slightly toward the apple and turning toward high props again after contact.

The other hand continues catching and flipping the knife and racket, with the front of the racket frame, its thin side view, and the handle passing in turn above the hat block and in front of the head. There must be no teleportation between catching the apple, touching the head, withdrawing, and throwing.

Apple loss continues to increase, with clearly more interior cut surfaces, while the remaining volume can still be supported in one hand. Preserve the same loss state between contacts; do not use replacement models that restore the whole apple during hand changes. Do not shorten the original chewing-expression intervals or add facial geometry or substitute actions.

### [00:18.288–00:21.613] Direct cut back to a medium shot with part of the window

Cut directly back to a looser waist-up medium shot, with part of the window frame, outer grille, and sill reappearing on the left, while the left side or top of the window remains cropped. The character is in the center of the image, with the wall ridge between the window and the character. The camera position remains essentially fixed; do not restore the opening shot's below-knee composition.

The man continuously juggles. The damaged apple rises above the hat block and falls back to a hand block, and is brought close to the front of the head block again for biting contact during this interval. Its existing large notches and interior cut surfaces face the camera as it rotates, and loss continues accumulating after contact.

The knife and racket alternate past both sides, with the arms more fully visible. Preserve upward tracking, catches and throws, and body weight shifts. Do not create eyes, puffed cheeks, or mouth expressions.

### [00:21.613–00:22.943] Direct cut to a wider composition with more headroom

Cut directly to a wider fixed camera position with significantly more empty space above. The left window assembly, the overall footprint of the top of the outer grille, and the sill are all visible, without restoring decorative ironwork. The man is in the lower-middle of the image, with mainly his head and torso visible and the lower body still out of frame. The upper wall and horizontal ledge at the upper edge enter the composition.

Continue the final three-object exchange cycle, with the man looking upward toward the damaged apple. After the racket lands in the left hand, keep it gripped; after the knife lands in the right hand, keep it gripped, gradually stopping further knife and racket throws. Toss the apple alone high. Do not suddenly assign props automatically to the two hands at the cut.

### [00:22.943–00:24.273] Hold the knife and racket while tracking the high-tossed apple

The wider camera position remains unchanged. The man grips the knife in his right hand, initially extending it toward image left; the left hand grips the racket and gradually lowers it to the right side of the body in the image. The damaged apple rises above the hat block, passes its apex in the empty upper-wall area, and begins to fall.

The man tilts his head back toward the apple, preparing his shoulders and torso for the knife swing; the right hand may first lower the knife to prepare, while the left-hand racket is no longer thrown. The apple's damaged silhouette, rotation, and interior cut surfaces remain visible; there is no further biting or restoration to a whole apple.

### [00:24.273–00:24.938] Blade contact with the falling apple and splitting

The apple falls into the knife-swing area below the character's head, near the front of the chest. The man rapidly swings the knife upward with coordinated right-shoulder, elbow, and wrist motion. The cutting-edge side of the blade plate establishes clear, readable contact with the falling damaged apple, after which the fruit splits into a small number of differently sized rough pieces.

The fruit pieces preserve the same apple's exterior, interior cut surfaces, and existing losses, dispersing to both sides and falling under gravity. A small number of rough particles may represent small fruit crumbs; there must be no large-scale explosion or injury to the character.

The right hand grips the handle throughout and rises with the knife swing, while the left hand still grips the racket at the side. Keep the wider camera fixed, ensuring that contact, splitting, and the raised right arm all remain readable.

### [00:24.938–00:26.600] Raise the knife into the finishing pose and end

Continue from the end of the knife swing, with the right hand raising the knife near the upper-left side of the hat block, the blade plate pointing upward, and the rough volumes of the grip and handle end clearly visible. Larger fruit pieces continue outward and downward out of frame, and small fruit crumbs quickly leave the visible area; do not leave fragments suspended in the air.

The man's left hand lowers the racket to the right side of the body in the image, with the lower part of the racket face allowed to be cropped by the frame edge. He briefly lowers his head toward the falling fragments, then looks forward. Preserve this head-direction change and finishing hold. Do not create details of the mouth relaxing from puffed cheeks or add other actions as substitutes.

The knife-raising arm may lower slightly and stabilize, but juggling must not restart. Maintain the same wider composition with the complete overall left window and empty space above. The last frame reaches the ending state of holding the knife and racket, with the apple already split and fallen.

The entire video is silent. Do not add music, dialogue, sound effects, subtitles, or other overlays.

Output specification:
{"duration_seconds": 26.6, "fps": 30.0, "audio": "silent", "width": 1280, "height": 720, "end_frame": 798, "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "orientation": "landscape", "shot_structure": "multi"}
