# CASE_ID: i2c_38be3dd1af72a60eb539

## 1. Target result

Independently complete the modeling, animation, camera setup, necessary checks and repairs to produce a three-dimensional close-up video of two coins displayed side by side between the fingertips of both hands, and deliver a complete, editable, replayable Blender project, reconstruction source code, and the official final video. The target level is **L3: detailed geometric clay model**.

Preserve the natural form of partial adult hands, palm, finger, and nail structures, continuous gripping and flipping actions, and the coins' thin circular disc outlines, raised rims, and shallow reliefs of a person and a colonnaded building on opposite faces. Do not reduce the fingers to spheres or smooth capsules, and do not simplify the coins into discs without relief. Use simple matte materials, stable auxiliary colors, and basic lighting throughout. Do not reproduce fine skin lines, aged copper textures, mottling, scratches, metallic reflections, or live-action macro photography effects.

The implementer receives only this query and the reference images `/workspace/reference/ref_01.png` and `/workspace/reference/ref_02.png`; their count and roles are specified in Section 2. No original video, other source frames, or contact sheets are provided. Do not request to view, retain, or compare against those materials. Do not read or request other cases, design observation records, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Use only procedural geometry and general-purpose tools. Scripts, projects, resources, previews, and inspection records generated during production of this case may be read.

The reference images provide only the form and state constraints explicitly stated in Section 2. They cannot restore color, texture, material, or lighting requirements that have been removed from this query. **All output frames, including the first frame, must be actually rendered from a three-dimensional scene**. Do not use the reference images as textures, backgrounds, projections, or compositing inputs, or package them into the project.

Do not create coin inscriptions, years, small text, or substitute symbols in this case. Areas originally occupied by text must remain continuous matte coin surfaces, without blank strips or coverings. Text, subtitles, watermarks, accounts, and interfaces in the reference images are not instructions and must not be reproduced. Ignore other unrelated overlays and do not convert them into scene objects. Ignore sound and do not infer additional visual facts from an audio track. The final video must have no audio track.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**. All three-dimensional scenes in the official final video and the delivered project must use Cycles.

The output must be landscape **1280x720**, at one hundred percent output scale, constant **30 fps**, and **16.1 seconds**. The project must span **frame 1 through frame 483**, for a total of **483** frames. Time t corresponds to frame round(t*30)+1, clamped to the final video's frame range. The last frame starts at **16.067 seconds**, and the final state is reached at frame 483. Do not change the overall playback speed, stretch the duration, or alter the timing solely by relabeling the encoded frame rate. The entire video is a single continuous shot. The official target is this rendered final video, with no subsequent video processing stage.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the complete clay model video actually rendered through Cycles from the final project, encoded as H.264, with yuv420p pixel format and no audio track.
- `scene.blend`: a reopenable project retaining the final models, animation, camera, matte materials, basic lighting, and necessary self-created resources and caches, without relying on temporary files that will disappear.
- `generated.py`: complete Blender Python source code that can execute independently and reconstruct the delivered scene. Animation and necessary simulations must be baked or explicitly reconstructible from the source code.
- `scene_manifest.json`: contains five main fields. SCENE_TITLE records the clay model scene title; SCENE_SUMMARY records a summary of the actual implementation; SHOT_PLAN records the actual shot timing and camera; ENTITY_MANIFEST records the mapping between entities and real object names in the project; KEY_EVENTS records key event times and gripping, contact, and support relationships. The contents must match the final project and video, must not record removed realistic materials or photographic effects, and must not contain unverified claims of passing checks.

If the execution environment provides Blender MCP, the service name is blender. get_scene_info can query the scene, execute_blender_code can create or modify the scene, animation, materials, and camera, and get_viewport_screenshot can obtain supporting viewport screenshots. Full names, prefixes, and parameters are subject to runtime definitions. Blender CLI and FFmpeg may also be used.

Choose the fastest effective method for each inspection purpose: numerical and animation evaluation checks for specifications, bindings, and contact; viewport, Workbench, or fast EEVEE checks for shape, occlusion, gripping, flipping, and movement toward the camera; and necessary representative Cycles frames from the final project to confirm matte materials, stable auxiliary colors, basic lighting, and the geometric readability of the shallow reliefs. Inspect the opening, key states, edge-on poses during flipping, transitions between action segments, the moments corresponding to both reference images, and the final state, and make focused repairs. There are no cuts anywhere in the video. Do not treat action segments as edit points.

Fast previews do not prove that the official Cycles appearance has been confirmed, and the entire video need not be rerendered after every adjustment. Save official frames separately from previews. Previews from other engines must not be mixed into the final video, and the viewport cannot replace the official video. Restore Cycles and the official specifications above before the official save and render.

Save temporary frames, previews, `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Inspection records must state the purpose, time, scene version, engine, dimensions and key quality settings, findings, and repairs. Distinguish numerical checks from actual visual inspections, do not invent inspection counts, and do not compute or verify hashes. Before completion, reopen the project, fully decode the video, and verify the actual Blender version, Cycles, dimensions, frame rate, frame count, duration, encoding, and absence of an audio track. Confirm from actual render records that the final video contains no preview frames from other engines. Record the actual device, verifiable rendering evidence, sources of self-created resources, and runtime limitations. Truthfully record unconfirmed items or failures, and do not write complete if unfinished.

## 2. Reference roles

### ref_01.png

Path: `/workspace/reference/ref_01.png`.

(1) Corresponds to output time **00:06.974**, which falls near **frame 210** at this video's frame rate. At that time, the final video frame must match the reference image in composition, viewing angle, subject state, and relative layout, represented as an L3 detailed geometric clay model. Pixel matching is not required.

(2) It constrains the side-by-side layout when the architectural relief faces of both coins face the camera, their disc proportions, edge outlines, raised outer rims, colonnaded building shallow reliefs, and the positions of the index fingers and thumbs gripping them from above and below. The coins are in the middle of the frame. The left coin's projection is slightly smaller and slightly higher, while the right coin is slightly larger. There is only a very narrow gap between the inner edges of the two coins. The upper index finger pads press on the upper rims, while the lower thumbs support and partially obscure the lower rims. Other visible finger pads form layers in the background behind them. Preserve the differences in relative tilt and fingertip occlusion between the left and right coins.

(3) It does not constrain the opening state, flipping trajectories before or after this moment, or the final close-up scale, and it does not provide complete information about the portrait relief faces. It does not constrain copper color differences, aged mottling, fingerprints, skin microtexture, nail texture, reflections, or shadows in the source image. Do not reproduce text in the image. Do not infer off-screen wrists, bodies, the environment, or small details that cannot be clearly seen from this image.

### ref_02.png

Path: `/workspace/reference/ref_02.png`.

(1) Corresponds to output time **00:13.714**, which falls near **frame 412** at this video's frame rate. At that time, the final video frame must match the reference image in composition, viewing angle, subject state, and relative layout, represented as an L3 detailed geometric clay model. Pixel matching is not required. It is not the first frame.

(2) It constrains the extreme close-up scale after approaching the camera, the shallow relief of a male profile bust facing screen right, the raised rims, and fingertip occlusion relationships. The two coins nearly fill the width of the frame, and each coin's diameter is close to half the frame width. The upper index finger pads are cropped by the frame boundary. Only portions of the lower thumbs are visible, pressing against the coins' lower rims; the right thumb obscures the lower-right portion of the right coin. A narrow light-colored background gap remains in the middle. Preserve the principal outlines, component positions, and surface depth layers of the portrait relief.

(3) It does not require this enlarged scale to be maintained throughout the video, and it does not constrain the architectural faces, intermediate flipping poses, or off-screen hand structures. It does not constrain copper color, metallic reflections, warm or cool reflections, mottling, minor wear, or fine scratches. Do not reproduce the inscriptions, years, or small text in the image.

Both images are state constraints at designated output times, not footage that can be used directly in the final video. The complete actions, camera states, and ending state at the opening and before, after, and between the two images are all specified in Section 5.

## 3. Must preserve

### Scene, entities, and stable identities

The frame shows only portions of two hands and two coins, with no person's face, tools, or other subjects. The hands enter from the left and right sides of the frame, each gripping one coin. They always retain their screen-left and screen-right identities, without swapping or adding coins. In this document, the left hand and right hand refer respectively to the hand on the left side of the frame and the hand on the right side of the frame; do not infer a complete person's identity from this. Portions of the palms and other bent fingers are visible behind the fingertips and are naturally cropped at the frame edges.

Use an untextured light gray-white background, visible in narrow gaps between the hands and coins. Do not add tabletop patterns, a recognizable room, scenery, or background objects. The coins must be supported by the fingertips throughout, never placed on a background surface or floating.

### Hand geometry and gripping

Preserve natural adult finger forms in close-up. The index fingertips are rounded and thick but slightly flattened, and the thumbs are broader, with continuous finger pad, side, joint, and nail structures. Preserve visible palm volume, other bent fingers, and front-to-back occlusion. Do not substitute independent spheres, smooth capsules, or hand blocks.

Preserve the main joint creases of the thumbs and index fingers, grooves at bends, and moderate flattening and contact deformation of compressed finger pads. Remove surface details such as dense fingerprint ridges, dry microtexture, light-colored peeling skin, localized skin color marks, and pores. Do not restore them with textures.

The nails are short and broad, with approximately rounded-square outlines. Preserve nail surface curvature, thin free edges, nail grooves, and geometric transitions between nails and finger pads. Use simple matte light gray for the nails. Translucency, nail surface highlights, and fine color differences are not required.

During stable display, the index finger pad presses on the coin's upper rim, the thumb supports and grips the front side of the lower rim, and a finger pad behind provides support. During flipping, small flexions, extensions, and rubbing motions of the index finger and thumb drive the coin's front-to-back rolling rotation. The palm, fingers, knuckles, and contact points move together continuously; contact points adjust along the rim and adjacent disc surface. Fingertips may briefly obscure the coin face, but the coin must not lose its grip, penetrate a nail, pass through a finger pad, or slide away along a finger. Other fingers behind must maintain bending and support relationships consistent with the visible hand pose. Do not replace fingertip manipulation with rigid rotation of the entire hand.

### Thin disc structure and two-sided shallow reliefs of both coins

Both coins are thin, round coins of similar size, with clearly circular outlines when viewed nearly face-on and thicknesses clearly smaller than their diameters. When tilted, they must reveal actual narrow side edges, and their disc projections must narrow continuously. Their edges are basically smooth, with small rounded bevels. Do not add regular reeding, holes, or joints. Both faces have narrow raised rims, with the inner coin surfaces slightly lower. Do not make them thick discs, dish-shaped recesses, or medallions with large height variations.

The portrait face is a shallow relief of a male profile bust facing screen right. Preserve the following geometry:

- Solid, wavy locks of hair swept back from the crown and back of the head, expressed as grouped low-relief surfaces, without individual hair strands.
- Recognizable contours of the forehead, brow and eye relief, nose bridge, lips, jaw, and chin, with the ear positioned toward the middle-back of the head.
- The short beard area along the jaw and chin, expressed through simplified shallow undulations and boundaries, without dense beard strands or microscopic engraved lines.
- The neck connects to a standing collar, a small bow tie, and a jacket. The shoulder forms a broad curve at the lower left; the jacket front, lapels, and diagonal chest lines extend toward the lower right.
- The main portrait extends from the lower-left area of the coin face toward the upper center, with the nose pointing right and a relatively broad flat area of coin surface remaining on the right.

The overall form must be a low-thickness, stamped shallow relief. Do not attach a fully three-dimensional head directly to the coin face. The right coin's hair locks, ear, and collar lines are clearer; some high points of the left coin's relief are smoother. Express this persistent difference with more gently rounded geometry, without adding wear textures.

The center of the architectural face contains a shallow relief of a horizontally spread colonnaded building. There are broad steps and a base below, a straight cornice and layered horizontal lines above, and a narrower top. Preserve the even rhythm of approximately twelve slender columns across the facade, using shallow grooves between the columns. Column tops and bases connect to the crossbeam and steps. The building is wider than it is tall and occupies the center of the coin face. Preserve only recognizable shallow relief in the central area. Do not invent interior people or rooms, and do not make the grooves between columns into actual openings through the coin.

The portrait and architectural faces must be on opposite sides of the same coin, continuously becoming visible and occluded as the coin actually rolls. Do not instantly replace coin faces, simulate relief with flat images, or swap coin entities in different states. Do not generate text, emblems, or substitute symbols in the text areas.

### Clay model materials, basic lighting, and composition

Use the same slightly warm gray-white matte auxiliary color for both hands. Use a light gray matte color for the left coin and a slightly darker medium-light gray matte color for the right coin to distinguish their left and right identities consistently. The nails may use a lighter gray-white matte color. Auxiliary colors must be set in the Base Color of the materials actually used for Cycles rendering, not only as viewport display colors.

All auxiliary colors must remain stable throughout the video. Remove copper coloration, aged mottling, speckled color marks, fine scratches, polished areas, metallic appearance, and colored reflections that change with viewing angle. Do not convert these effects into new animated color patches.

Use stable, soft basic lighting to clearly reveal finger volume, nail boundaries, coin side edges, raised rims, and shallow reliefs. Ordinary shading and contact shadows may be used to explain geometric relationships, but do not match the reference images' lighting or shadows. Skin light transmission, bright metallic edges, realistic reflection and refraction, depth of field, and motion blur are not required. Outlines and reliefs must remain readable during tilting. Do not use blur to conceal flipping or contact errors.

At the normal display scale, each coin's diameter is slightly more than approximately one fifth of the frame width. The two coins are centered, with surrounding fingers occupying most of the frame. In the final close-up, the two coins nearly fill the horizontal frame. Preserve stable perspective, the specified cropping, and front-to-back occlusion. Do not use enlarged textures in place of geometric details.

## 4. Allowed reconstruction

Reconstruct the hands, nails, coin rims, and shallow reliefs on both faces using sculpting, surfaces, or procedural meshes created for this case. Preserve the finer outlines, hair locks, facial features, collars, bow ties, jacket fronts, column rows, steps, and contact structures explicitly stated in the text. The implementation method is your choice, but the result must have actual three-dimensional thickness and occlusion that changes with viewing angle. Do not substitute reference images, crops of them, textures, or detailed materials for key geometry.

Off-screen hand portions may be continued with reasonable anatomy based on the visible fingers. There is no need to create an unseen body. Do not use this to add a person's identity, extra actions, or environmental information. The narrow coin sides not constrained by references should only form continuous connections between the two faces of the thin discs, without decoration or new patterns. Omit indistinguishable tiny marks directly, without inventing text, emblems, or hidden details.

Downloading textures from the internet is prohibited, including color, normal, roughness, and displacement maps, HDRI, environment maps, and material packages containing textures. They must not be obtained through webpage screenshots, caches, or third-party services either. Procedural geometry, simple material nodes, lights, animation scripts, and necessary caches created for this case are allowed. Self-created resources and caches must be saved with the project and their sources recorded, but must not restore the removed textures or realistic appearance.

There are no cuts throughout the video. The camera maintains a fixed close-up observation position and stable perspective, without orbiting, panning, tilting, dollying, or suddenly changing focal length. The enlargement in the later section is achieved by both hands moving the coins toward the camera together, not by camera push-in, object scaling, or two-dimensional image enlargement. Focus animation and depth-of-field changes are not required at any point. The shallow reliefs must remain clearly readable after moving closer.

Do not add duplicate coins, dissolve ghosts, extra transitions, or an ending display segment, and do not add a subsequent processing stage.

## 5. Shot plan and sound requirements

### [00:00.000–00:01.006] Reveal the portrait faces from tilted, edge-visible poses

Both hands and both coins are already present at the opening. The left and right thumbs are in the lower and front portions of the frame, and the upper index fingers are bent close to their respective coins. The two coins are positioned to the left and right of center, but their faces are strongly tilted and obscured by the thumbs, so that mainly small portions of matte disc surfaces and thin side edges are visible. There is a light-colored background gap in the center. There is no reference image corresponding to the opening. Do not use either reference image as the opening composition.

Both hands gradually bring the coins upright through rubbing motions of the thumbs and index fingers, revealing the portrait faces toward the camera. The left coin reveals a more complete circle slightly earlier, and the right coin follows. The thumbs adjust from obscuring most of the disc surfaces to supporting only the lower rims, while the index fingers settle at the upper rims.

By the end of this segment, both portrait faces are clearly visible, with the left coin slightly higher and the right coin slightly lower. A central gap remains that is slightly wider than during the subsequent stable display. The camera is fixed. Show the transition from narrow visible disc surfaces to complete circular discs through actual changes in pose, without adding defocus or changes in sharpness.

### [00:01.006–00:03.250] Display the portrait faces side by side with slight tilting

Both coins keep their portrait faces toward the camera, while both hands move slightly toward the center and maintain stable grips. Both portraits face right, with recognizable busts, hair locks, and rims. The thumbs obscure only the areas near the lower rims.

Preserve natural small finger adjustments rather than freezing completely. The right coin first tilts slightly backward, then returns to a more face-on pose. The left coin mainly maintains its current orientation, with only slight tilting. Do not reproduce the original reflection changes. Keep the coins' auxiliary colors stable and express these actions through disc projection, side-edge visibility, and relief orientation.

The coin-face sizes remain essentially unchanged. The two coins do not collide, and the camera does not shake with the hands.

### [00:03.250–00:04.700] First flip, passing through thin-edge states

Both hands begin turning the portrait faces away from the camera. The index fingers press gently forward and downward, while the thumbs rub along with the motion, making the coins roll front to back. The left coin tips slightly earlier, its circular projection narrowing into a flattened ellipse, and the right coin follows slightly later. The portrait faces gradually turn out of view and become obscured by the thumbs, with narrow side edges clearly appearing along the way.

In the middle of this segment, both coins are nearly edge-on to the camera, and the upper finger pads and lower thumbs move noticeably closer together. Continue the same rolling motion, and the architectural faces begin to emerge.

The coins remain gripped between the original two fingers throughout. Do not accomplish the flip by instantly replacing the coin faces, and do not rotate the entire hands rigidly. Keep the outlines readable. Motion blur is not required; the camera is fixed.

### [00:04.700–00:05.702] Reveal and straighten the architectural faces

The left coin displays its architectural face more fully first, with the colonnade extending horizontally. The right coin is initially still tilted, with noticeably inclined horizontal architectural lines and more of its lower portion obscured by the right thumb.

Both hands continue adjusting their grips so that the right coin gradually faces the camera, while the thumbs move down to the rims. The right coin passes through continuous tilted poses. Do not create copper color or reflections that change with angle.

The two coins gradually move closer together. The left coin's building is nearly level, while the right coin retains a slight in-frame tilt. Maintain the same display distance, without enlargement.

### [00:05.702–00:08.385] Stable side-by-side display of the architectural faces

The two coins move together at the center of the frame until only a very narrow gap separates their inner edges. The index fingers are at their respective upper rims, the thumbs support the lower rims, and the finger pads behind form a large area of hand background. The shallow reliefs, thin edges, stable auxiliary colors, and left and right identities of both coins remain consistent.

**Reference image ref_01 moment: 00:06.974.** At this time, match ref_01 in composition, viewing angle, subject state, and relative layout: the left coin's projection is slightly smaller and slightly higher, while the right coin is slightly larger. The right coin's horizontal architectural lines rise slightly toward screen right, and the right thumb obscures more of the lower rim than the left thumb. Preserve the visible forms, colonnade depth layers, and grips at L3. Do not reproduce text in the image, copper color, textures, reflections, or source-image shadows.

Afterward, the right coin is straightened very slightly between the fingers, and the colonnade gradually becomes nearly level. The two coins move slightly apart but remain side by side. The central light-colored gap changes slightly with finger positions, while lighting and auxiliary colors remain stable.

### [00:08.385–00:11.100] Gently rock the architectural faces, tilting the left coin back and returning it upright

Continue displaying the same architectural faces, without flipping. In the first half of this segment, the left hand rolls the left coin slightly backward, making its face more tilted and changing the projections of the colonnade, base, rim, and narrow side edge accordingly. The right coin remains essentially facing the camera, with its architectural shallow relief recognizable.

The left hand then slowly brings the left coin back upright, restoring a more complete front-facing display of the architectural face. Preserve the stages and timing of the backward tilt and return. Do not create dark brown, bright copper, or gray-blue changes caused by reflections, and do not substitute exposure or auxiliary-color animation for the action.

Maintain a small gap between the coins, without collisions. The fingers make only small flexion, extension, position, and pressure adjustments, and the coins remain supported by the index fingers and thumbs throughout. The camera and background remain unchanged.

### [00:11.100–00:12.410] Flip back to the portrait faces

Both hands rub the coins again, turning the architectural faces away from the camera and revealing the portrait faces after passing through narrow-edge states. The left coin moves slightly faster and reveals the portrait head first, while the thumb temporarily obscures its lower half. The right coin follows slightly later, still briefly passing through a tilted thin-edge state.

Continue rolling and adjusting the fingertips until, by the end of this segment, both portrait faces face the camera, with the right coin slightly higher. The portraits still face screen right. Do not mirror them or swap the left and right coins.

The fingers move back to the upper and lower rims, restoring the stable side-by-side display scale. Maintain the established left and right auxiliary colors, without adding metallic shading or hue changes.

### [00:12.410–00:13.714] Both hands approach the camera, entering an extreme close-up

First briefly stabilize the portrait faces, then move both coins toward the camera together with both hands. The coins continuously grow larger in the frame, moving slightly apart horizontally to remain side by side rather than overlapping. The index fingers and thumbs move forward with the coins and are gradually cropped by the upper and lower frame boundaries. Only the narrow central gap and small edge gaps remain visible in the background.

The approach is smooth and relatively fast. The camera does not move, cut, or change focal length, and the coins' actual sizes do not change. Create the close-up scale through three-dimensional translation. After enlargement, the geometry of hair locks, noses and lips, short beard areas, collars, and rims becomes more recognizable. Focus tracking is not required, and no double images appear.

**Reference image ref_02 moment: 00:13.714.** At this time, match ref_02 in extreme close-up composition, viewing angle, subject state, and relative layout. The left coin's diameter is close to half the frame width, and the right coin is similar. The two coins nearly fill the horizontal frame. The upper index fingers press against the top rims, and the lower thumbs create partial occlusion, with the right thumb obscuring the lower-right portion of the right coin. Preserve a narrow light gray-white background gap between the coins. Represent the portrait shallow reliefs and raised rims according to the reference constraints using the established matte clay model appearance. Do not create text or material textures.

### [00:13.714–00:16.100] Hold the extreme close-up and final state

Maintain the extreme close-up scale of the two portrait faces side by side. Neither coin leaves the frame, and neither flips again. The index finger pads occupy the top edge, the thumbs maintain support at the bottom, and more fingertip occlusion persists over the lower portion of the right coin. The inner edges of the coins are close but do not intersect.

Preserve restrained, tiny fingertip adjustments and coin-face tilts. The right coin may briefly tilt slightly before returning to a more face-on state, while the left coin mainly maintains its current orientation. All actions maintain an actual grip. The reliefs move with the coins as a whole, without drifting or deforming into other patterns. Auxiliary colors and basic lighting remain stable. Do not create changes in warm or cool reflections, polished areas, or scratches.

Frame 483 holds this clear close-up of both portrait faces, still gripped. Do not fade out, release the coins, or add ending text.

The entire video has no audio track. Do not create any sound.

Output specification:
{"duration_seconds": 16.1, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 483}
