# CASE_ID: i2c_36143f4f519307762a54

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model animation** of assembling a two-tier side table in a tool workshop, completing the scene, character joint animation, object animation, fixed camera, basic materials and lighting, inspection and repairs, final rendering, and deliverables. The video rendered in this task is the final video; there is no subsequent video processing stage to restore appearance.

There is only one adult male proxy throughout the video, standing behind a large rectangular workbench. He first straightens and tightens the last leg of an upside-down side table, briefly inspects it, returns to the same leg for additional tightening, then flips the connected table assembly forward into its upright position and sets it down securely. He then picks up a separate thin shelf panel from the left, pushes it from left to right into the lower position between the four legs, and finally straightens up, briefly gives a two-handed thumbs-up, and lowers both arms. The entire video is a fixed, high-angle, oblique downward-looking wide shot in one continuous take, with no cuts, dolly movement, panning, tilting, or focal-length changes.

Represent all entities using boxes, spheres or ellipsoids, cylinders, thin slabs, and a few simple combinations. The character uses a featureless head form, a torso block, a pelvis block, segmented limbs, and hand and foot blocks; furniture, the room, equipment, and tools use coarse volumes that serve layout, support, contact, and occlusion functions. Preserve the subject count, coarse proportions, relative positions, poses, spatial layering, action order, contact relationships, and composition in the input image. Instance-specific appearance and detailed category silhouettes are not required.

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms and identities; auxiliary colors must be written into the material Base Color actually used in Cycles rendering, not merely set as viewport display colors. Do not restore facial features, complete fingers, clothing folds, hair strands, printed text, textures, detailed tool structures, or decoration for close-up visibility, attractiveness, or greater resemblance to real objects.

The final video is 1280x720 landscape, at one hundred percent output scale, constant 30 fps, frames 1 through 568. Frame 1 corresponds to second 0; time t corresponds to frame round(t×30)+1, clamped to the first or last frame when outside the valid range. Frame 568 starts at 18.900 seconds, and the actual playback length of 568 frames is 568/30 seconds; 18.933 seconds in the output specification is its representation to three decimal places. Arrange actions according to the times in the text; do not change the rhythm by relabeling the frame rate, globally changing speed, stretching, or adding repeated frames. The completed state must be reached before the last frame.

Ignore platform watermarks, account names, added subtitles, scrolling comments, and stickers. Do not model, texture, or composite them, or replace them with blank strips or color blocks for concealment. Remove all ordinary text, trademarks, clothing prints, and decorative graphics. Ignore sound; do not transcribe it or use it to supplement visual facts. The final video has no audio track.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets. Do not request to view, retain, or compare against those materials, or request design observations, other cases, or additional visual explanations.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent actions, photography, and timing are specified in this document. The representation granularity and appearance must follow this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting effects, or detailed geometry removed at this level, including facial features, finger details, clothing folds, hair strands, and decoration. Instance-specific colors in the image are not reproduction targets; stable neutral grays and a few auxiliary colors may be used to distinguish persistent entities.

Every output frame, including the first frame, must be actually rendered from an editable three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, or package it into the project; do not substitute camera-facing flat color patches for entities that need to flip, support objects, and create occlusion.

Use only procedural geometry and general-purpose tools. Do not obtain models, textures, images, videos, or additional references from external asset searches, downloads, or generation services. Downloading color, normal, roughness, or displacement maps, HDRIs, environment maps, and material packs is prohibited, including acquisition through screenshots, caches, or third-party services. Scripts, projects, simple materials, necessary caches, render results, and inspection records created during production of this case may be used; do not create texture resources that restore the original instance appearance.

If the execution environment provides Blender MCP, the service name is blender. You may use get_scene_info to query this case's scene, execute_blender_code to create or modify the scene and animation, and get_viewport_screenshot to assist viewport inspection; full names, prefixes, and parameters are subject to runtime tool definitions. Blender CLI and FFmpeg may also be used. Do not inspect other concurrent cases.

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete clay model video actually rendered through Cycles from the final delivered project and encoded as H.264, yuv420p, with no audio track, meeting the specified dimensions, frame rate, and frame count.
- `scene.blend`: Reopenable, retaining the final scene, animation, materials, lighting, camera, and necessary self-created resources and caches, without dependence on temporary files that will be deleted.
- `generated.py`: Complete Blender Python source code that can be executed independently to rebuild the delivered scene. The animation must be replayable from the saved project or explicitly reconstructable from the source code, rather than working only in the current session.
- `scene_manifest.json`: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, recording respectively the title, final scene and action summary, actual shot time intervals and camera, correspondence between entities and real object names in the project, and key event times with contact, connection, and support relationships. Entity descriptions must use L2 coarse proxies and necessary components; deleted appearance fields are not required. The manifest must agree with the final project and video, must not contain unverified "passed" conclusions, and must not depend on separate appearance attachments.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. Choose the fastest effective method for each inspection purpose: use numerical and animation evaluation checks for specifications, corner positions, motion, contact, and support; use viewport, Workbench, or quick EEVEE previews to check coarse silhouettes, composition, occlusion, poses, and action continuity; finally, use necessary representative Cycles frames to confirm matte materials, auxiliary colors, basic lighting, and form readability. Not all previews need to use Cycles, and the entire video need not be rerendered after every adjustment, but preview frames must not be mixed into the final video, and viewport screenshots cannot substitute for the final video.

Checks must cover the first-frame layout and pose, twisting hand-block contact, the table assembly's near-vertical state, the upright flip and foot landing, the shelf insertion process, and the completed end state. Record each check's purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs, distinguishing numerical checks from actual visual inspection. Do not repeat checks that provide no new information, prescribe a fixed number of review rounds, or calculate or verify hashes.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record software versions, the actual rendering device, execution and render/encoding configurations, actual random seeds, sources of self-created resources, and confirmable execution evidence; do not guess unknown hardware or unverified results. Restore Cycles and the specified final settings before final saving and rendering. Before completion, reopen the final project and verify the version, engine, dimensions, output scale, frame rate, camera, and animation; fully decode `scene.mp4`, verify H.264, yuv420p, no audio track, 568 frames, constant 30 fps, timestamps, and duration, and use actual rendering records to confirm that no preview frames from other engines have been mixed in. The source code must be executable to rebuild the scene, and the manifest must be updated accordingly. Record failures, limitations, and unconfirmed items truthfully; do not mark incomplete work as complete.

## 3. Must preserve

**Room, layout, and workbench proxies**

The scene is a long, narrow indoor workshop. Represent the main walls and floor with large planes or thick slabs, preserving the room scale, perspective, wall-floor junctions, and circulation space in the input image. Do not create wall-panel seams, decorative baseboards, or granular carpet textures. A large rectangular workbench occupies the center through the foreground, with the character standing behind it, the upside-down side table slightly right of center on the workbench, and the separate shelf panel on the left.

The workbench top is a broad rectangular slab with real thickness, its front edge nearly horizontal and its left and right edges converging toward the back in perspective. Represent its load-bearing structure with coarse supports, crossbeams, and broad feet beneath the top, preserving the clearly visible front crossbeam and the floor-standing supports on both sides. The support relationships among the top, supports, and floor must hold, and the workbench remains stationary throughout.

Preserve a wide window proxy on the left part of the back wall and a closed tall, narrow door panel on the right. Preserve the large whiteboard, tripod equipment stand, hanging cables, and equipment box cropped at the lower-left corner of the frame on the left side; preserve a small trash bin at the foot of the back wall toward the left, below the window and behind the character to his left. Preserve the long, multi-tier shelves and their work shelf along the right wall, extending from the background toward the foreground. All background furnishings remain in their original positions throughout and must not be deleted or moved to make room for actions. Do not add unsupported decoration to the ceiling or off-screen space.

**The sole character proxy**

There is only one adult man, with a coarse build ranging from slim to medium. Represent him with a featureless head form, torso block, pelvis block, segmented upper arms and forearms, thighs and lower legs, and hand and foot blocks. Preserve the head's coarse size and orientation from the input image; do not create eyes, a mouth, eyebrows, a beard, detailed facial contours, glasses, or hair strands. Do not create collars, cuffs, clothing folds, chest lettering, sleeve markings, trouser details, or shoe-surface details. Stable auxiliary colors and coarse volumes are sufficient to maintain the character's identity.

The body concealed by the workbench must still have a complete, reasonable support structure, with feet contacting the room floor. The character must not float or accomplish sideways movement by sliding the entire body. Preserve necessary coordinated motion of shoulders, elbows, wrists, hips, knees, and ankles. Bending forward must be achieved through torso and joint changes, not merely by translating the entire body.

Initially, the character is near the center behind the table, leaning toward the front-left corner of the leg awaiting installation, with his head lowered toward the connection. His right arm is on the left side of the image, with the right hand block gripping a higher position on the leg awaiting installation; his left arm reaches across the front of his body toward the lower connection, with the left hand block supporting the lower part of the leg post and aligning it with the corner.

Express tightening through hand-block contact, wrist rotation around the leg's long axis, releasing and regripping, and coordinated forearm motion; complete fingers are unnecessary. During the table flip, both hand blocks grip opposite table edges, with elbows and torso responding to load changes; during panel pickup and insertion, both hand blocks actually support the panel edges. Only for the explicit two-handed thumbs-up at the end may each hand have one additional movable coarse thumb segment; the other fingers remain merged into the hand block, without expanding into a detailed hand model.

**Side table, four legs, and connection relationships**

The side table consists of a rectangular tabletop panel with real thickness and four slender square-post legs, with no drawers or backrest. The tabletop's long edge extends horizontally, with a length-to-width ratio of approximately one and a half; its thickness is noticeably greater than the separate shelf panel's. The leg length and tabletop short edge are of the same order of magnitude. Preserve the coarse proportions of slender straight legs; do not replace them with thick posts or decorative tapered legs. Remove wood grain, realistic wood sheen, fine edge bevels, small holes, screws, and foot-pad details. Represent leg ends with clear, flat, coarse end faces.

Initially, the tabletop lies flat with its underside facing upward, slightly right of center on the workbench. Three legs are already attached at the rear-left, rear-right, and front-right corners as seen in the image, extending upward. The fourth is at the front-left corner as seen in the image, with its connection end pressed against the tabletop corner and its shaft leaning toward the upper left of the image, held by both of the character's hand blocks. Preserve the state in which only this leg remains to be straightened and tightened; do not make all four legs upright in advance or add a fifth leg.

After being straightened, the fourth leg always twists about its own long axis at the same corner. Its connection end must not drift or leave the tabletop, and the entire table must not rotate with the tightening motion. Once connected, the tabletop and four legs flip forward as a rigid assembly; no leg may come apart or change identity. The upper surface revealed after the flip must still be the same tabletop panel with thickness, not a separately created table.

After the flip, all four feet ultimately land on the workbench top, not on the room floor; the side table remains slightly right of center on the workbench. Maintain the table assembly's original coarse dimensions; do not resolve collisions through scaling or nonphysical deformation.

**Separate shelf panel and lower-level support**

The separate shelf is a rectangular panel with a genuinely thin edge, initially lying flat on the left side of the workbench, with its long direction extending front to back and its end nearest the camera and its left side projecting slightly beyond the workbench edges. Its length is close to the side table's long edge, its width fits the internal clearance between the four legs, and its thickness is less than the tabletop's. Represent it with a stable matte auxiliary color corresponding to the side table, with no wood grain or surface details. The panel remains completely stationary during the table flip and is picked up only after the side table is set down securely.

Before insertion, turn the panel horizontal, adjust its long direction to left-right, and align its right end with the real gap between the two legs on the side table's left side. During insertion, the right end enters first and the exposed length on the left decreases continuously; the panel edges must not pass through leg posts, jump to the final position, or suddenly change scale.

In its final position, the shelf panel forms a lower horizontal surface between the four legs, at a height below half the leg height, still with clearance above the workbench top and a large open space above it. Use a few coarse support surfaces or support blocks that fulfill the contact function to express its support by the leg posts; do not invent complex hidden latches, internal mechanisms, or additional assembly steps. The support structure must not block the prescribed insertion path from the left.

**Back wall and left-side equipment proxies**

Represent the wide window's occupied area and occlusion with a coarse frame and inset panel; do not create dense blind slats, pull cords, or reflections. Represent the tall, narrow door with a closed thick door panel and necessary frame. It never opens, and no space beyond it is added; remove details with no event function, such as handles, hinges, fine ventilation grilles, and spot-like marks. Represent the large whiteboard with a thin panel and simple frame, without text, graphics, a tray, or small electrical components on its surface.

The tripod equipment stand retains coarse legs spread in three directions, the necessary central support, and a horizontal equipment box on top, maintaining its height, occupied space, and floor support; remove telescoping sections, detailed tripod heads, short handles, and indicator lights. Represent hanging cables with a few bent coarse line segments showing the connection from the equipment to the left-side floor, their hanging extent, and crossing relationships. Do not create dense fine wires or connector details, or thicken them into solid columns that obstruct the subject. A floor power strip may be represented as a small box.

Use a box for the equipment housing cropped at the lower-left corner, preserving its visible top surface, boundary, and extent within the frame. Do not invent a complete off-screen structure; remove ventilation stripes, small labels, and bright spots. Represent the back-wall trash bin with a small rectangular container and a dark inner block, maintaining its original position and volume, without creating bag-opening folds.

**Right-wall shelving and tool proxies**

Represent the long shelves on the right using thin slabs with thickness, coarse vertical supports, and necessary brackets. Preserve the visible shelf count, spacing, perspective convergence, support relationships, and upper and lower cropping limits according to the input image. Do not replace the entire shelving unit with a flat background. Most upper shelves are empty, while the lower work shelf retains the occupied areas of the original objects.

Toward the back, preserve a larger box block, a smaller box block, an angled handle-like tool proxy, and a small cylindrical container. In the middle, preserve a lying power-drill proxy, using a combination of a main-body block, grip block, base block, and short rod pointing toward the left of the image to represent its volume, direction, and shelf contact. Do not create drill-bit spirals, buttons, holes, seams, or branding.

Farther forward, preserve five separately placed hand tools as independent coarse proxies: a thin-piece combination corresponding to scissors, a handle-like tool, a long rod tool with a handle, another long-handled tool, and a slender strip-like tool. Maintain their relative lengths, orientations, spacing, and front-to-back relationships. Do not merge them into a single cluster; restoring ring-handle holes, cutting edges, or fine category-specific contours is not required.

Represent the multiple cable coils at the lower right with a few coarse ring segments or bent rods to preserve their occupied space, overlap, and rises and dips, removing plug, label, and connector details. Use only a coarse block to preserve the visible boundary of the object cropped at the extreme lower right, without inventing its complete identity. The character never picks up any tool. Distinguish tools only through simple matte auxiliary colors and coarse volumes, without reproducing the original instances' colors and materials.

**Fixed photography and basic presentation**

The camera is high in front of the workbench, looking obliquely downward. Establish the subject positions, room perspective, frame cropping, and relative screen coverage of the initial wide shot from the input image. The character is near the center toward the back, the workbench occupies the middle and lower portion, and the right-side shelving forms a large diagonal boundary. Always include the character's upper body, the workbench and its supports, the side table, the left-side equipment, and the right-side shelving.

Camera position, orientation, focal length, and framing remain unchanged throughout. Do not use camera tracking to conceal object-motion errors or substitute incorrect subject translation or scaling for the photographic relationships.

Use basic lighting sufficient to distinguish forms and contact relationships, keeping brightness stable. Simple shading and contact shadows may help convey the tabletop, leg posts, shelf panel, and space beneath the workbench; do not reproduce the original image's light color, exposure, reflections, or photographic qualities. Realistic metal, glass refraction, mirror reflections, depth-of-field blur, and motion blur are not required.

## 4. Allowed reconstruction

You may choose procedural modeling, simple rigging, joint controls, object constraints, and keyframing methods to plan continuous paths consistent with the character's range of motion, the table dimensions, and the clearance between legs. All methods serve L2 proxy actions; do not substitute higher polygon counts, smooth sculpting, or detailed materials for correct relationships.

For backs and occluded portions not shown in the image, create only the coarse geometric continuation needed to flip the table, pick up and insert the panel, and provide support. Do not invent new subjects, rooms, drawers, complex hardware, critical hidden interfaces, or additional assembly steps. Do not misinterpret partial occlusion as an additional person or leg post.

Small regrip positions, elbow-wrist transitions, foot placement, and center of gravity may be adjusted to make the prescribed actions continuous and credible. Do not change the person count, four-leg count, initial state with three legs already installed, corner of the leg awaiting installation, initial shelf position, assembly order, forward upright-flip direction, or left-to-right shelf-insertion direction. Do not let hand blocks pass through panel surfaces or the shelf pass through legs, or complete operations through unsupported floating, teleportation, or sudden snapping into place.

The table flip must be completed by continuous motion of the same set of connected objects. Parenting, constraints, or animation-control switching may be used to maintain hand-object contact, but switches must not cause jumps, duplicate the table assembly, or hide entities that should exist. Occlusion as the tabletop passes in front of the character must result from real three-dimensional positions.

Nonfunctional background details may be merged according to the coarse proxy approach in this document, but explicitly listed independent equipment, tool counts, shelf layouts, fixed positions, and visible occlusion relationships must be preserved. Do not restore glasses, facial features, hair strands, clothing folds, text, wood grain, metal fittings, or complete hand models for close-up visibility or recognition; the final gesture retains only the minimum coarse finger segments required to express a thumbs-up.

## 5. Shot plan and sound requirements

The entire video is one fixed, high-angle, oblique downward-looking wide shot. The following segments are continuous actions within the same shot, not cuts; each segment's end state feeds continuously into the next. The room, workbench, equipment, background tools, and camera remain stationary throughout.

### [00:00.000–00:00.338] Quickly straighten the last leg from its tilted state

The first frame is actually rendered from the three-dimensional proxy scene, with the character pose, entity counts, geometric proportions, furnishing layout, and starting composition established from the input image.

The man leans forward with his head lowered, his right hand block gripping a higher position on the front-left leg awaiting installation, and his left hand block supporting it near the tabletop corner. The connection end remains at the front-left corner as he quickly brings the leg's free end from the upper left of the image into a vertical position. The other three legs remain upright and connected to the inverted tabletop, and the left-side shelf panel remains completely stationary. Once the leg is straightened, both hand blocks come together on the same leg post and immediately transition into tightening.

### [00:00.338–00:06.857] Tighten with continuous two-handed regripping

The man's head remains directed toward the front-left corner connection, with his body maintaining a slight forward lean. Both hand blocks rapidly and repeatedly regrip around the vertical leg post, showing wrist rotation about the leg's long axis, release and regripping, and coordinated forearm movement; one hand stabilizes the leg while the other turns it, with the hands alternating as required.

The leg post gradually tightens at its original corner without large swinging motions or detaching from the tabletop. The shoulders and elbows rise and fall slightly with the action, and hand-block contact with the leg post is clear. Do not create finger details, cloth deformation, or chest text. The tabletop, the other three legs, and the separate shelf panel remain in position, and the camera remains unchanged.

### [00:06.857–00:07.600] Release and inspect the table assembly

The man releases the newly tightened leg, straightens slightly, and returns toward the center behind the table. Both hand blocks move to support the table's side edges near the rear edge, and his head looks downward to inspect the four legs and tabletop.

The table assembly still lies upside down with all four legs pointing upward; do not flip it early. After a brief pause, his body leans toward the front-left corner again, without adding a nod or other action to substitute for facial expression.

### [00:07.600–00:09.222] Return to the same leg for additional tightening

The man leans forward again, both hand blocks regrip the front-left leg, and he quickly performs another round of tightening and regripping, maintaining the same leg-post identity and corner as in the previous round.

After finishing, he releases it and moves both hands toward opposite table edges in preparation for lifting. The shelf remains separate on the left, and all other objects remain stationary.

### [00:09.222–00:10.481] Grip the table edges, lift, and flip to near vertical

The man firmly grips both sides of the table assembly with his hand blocks, raises the edge nearest himself, and flips the inverted table toward the camera. The tabletop and four legs move as a connected assembly and must not separate.

The tabletop rotates from horizontal to nearly vertical, with the large rectangular underside turning to face the camera. The leg posts gradually change from pointing upward to pointing forward, and their free ends turn with the assembly while retaining visible coarse end faces.

The flip takes place above the workbench. The nearer table edge or leg ends may briefly provide transitional contact, but must not penetrate the workbench top. The character's arms spread outward and rise, his body straightens in response to the load, and the hand blocks' grip on the table edges remains readable.

### [00:10.481–00:11.833] Continue past vertical, turning the four legs downward

After passing through the near-vertical pose, the table assembly continues flipping forward into its upright position. The man adjusts the support positions of both hand blocks and bends moderately, controlling the tabletop as it gradually turns from facing the camera to having its upper surface facing upward and all four legs pointing downward. All four legs remain rigidly connected to the same tabletop, with their ends turning with the assembly.

The rotating tabletop briefly obscures the man's abdomen and parts of his arms through actual three-dimensional occlusion, not by hiding the character. Near the end of this segment, the side table is essentially upright, with all four feet approaching the workbench, while the thin shelf panel on the left remains stationary in its original position.

### [00:11.833–00:12.060] Set all four feet securely on the workbench

With both hand blocks still supporting the table edges, the man gently places the upright side table slightly right of center on the workbench. All four feet establish stable contact, the tabletop returns to horizontal, and its upper surface with thickness and front edge are clearly readable.

The table assembly does not bounce, slide off, or land on the room floor. The man releases it only after it is set down securely.

### [00:12.060–00:13.185] Move left and pick up the separate shelf panel

The man quickly moves from the center behind the table toward the left of the image, turns his head toward the thin shelf panel, bends at the waist, and reaches to grip two points on its edges. The sideways movement is accompanied by reasonable foot placement and center-of-gravity changes, not sliding of the entire body.

He first lifts one side of the shelf panel off the workbench, then supports it with both hand blocks and lifts the entire panel, changing its surface from flat to distinctly tilted. The panel edges lose contact with the workbench in sequence; the entire panel must not float unsupported. The upright side table remains stable with unchanged four-foot contact, and the character does not touch the tools on the right.

### [00:13.185–00:13.951] Turn the panel horizontal and align its right end with the left-side leg gap

From a position behind and to the left of the table, the man quickly adjusts both hands, turns the tilted shelf panel horizontal, and changes its long direction to left-right. He moves the right end toward the gap between the two legs on the upright side table's left side, while a substantial length of the left end still projects outside the table.

The panel surface is below the upper tabletop, close to the final lower-shelf height. The hand blocks support the outer panel edge and a point closer to the right end respectively, maintaining the panel's thickness, horizontal pose, and real clearance between the legs, without sudden scaling to fit the opening.

### [00:13.951–00:16.789] Continuously push the lower shelf in from left to right

The man keeps pushing the shelf panel to the right. Its right end enters the interior enclosed by the four legs first, followed by most of the panel sliding beneath the upper tabletop. The exposed length on the left decreases continuously, clearly showing the transition from outside to inside the table rather than jumping directly to the final position.

He gradually leans forward, bringing his head close to the table's side and looking toward the lower level to inspect height and alignment. One hand block continues pushing the exposed left end while the other guides the panel edge. The panel must not pass through the left-side leg posts or enter the upper tabletop, and the table assembly must not drift as a whole with the push. Maintain continuous occlusion relationships among the exposed panel section, the internal panel section, and the table legs.

### [00:16.789–00:17.734] Lean forward to complete the final alignment

The shelf panel is now between the four legs. The man remains leaning forward behind and to the left of the table, with his head directed beneath the tabletop, and both hand blocks make brief, small corrective pushes and adjustments at the panel edge and table side.

The lower shelf reaches a stable horizontal position with reasonable support relationships to the four legs, a neatly aligned front edge, and clearance above the workbench. The upper tabletop, four legs, and workbench remain stationary. Once finished, both hands cease supporting the shelf. Do not add tapping, screw installation, or tool-pickup steps.

### [00:17.734–00:18.933] Straighten up, signal completion, and lower both arms to finish

The man quickly straightens up, remaining behind the side table and retaining a featureless head form. Do not create a satisfied expression or use additional head movement to substitute for one.

He briefly gives a two-handed thumbs-up in front of his chest to signal completion: use hand blocks and the minimum coarse thumb segments per hand, with all other fingers merged, without creating complete hand models. He then lowers both arms, returning them to his sides and drawing them slightly back, rather than holding the pose through the end. The lowered-arm state must already be reached before the last frame.

The completed two-tier side table remains slightly right of center on the workbench, with all four feet stable and the lower shelf fully in place. The area on the left where the shelf originally lay is now clear. End with the same fixed wide shot, stable basic lighting, and room furnishings, without moving closer, fading out, or adding subtitles or completion icons.

Sound requirements: The entire video is silent. Do not create music, dialogue, sound effects, or any audio track.

Output specification:
{"audio": "silent", "codec": "H.264", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "duration_seconds": 18.933, "end_frame": 568, "fps": 30.0, "height": 720, "orientation": "landscape", "shot_structure": "single", "width": 1280}
