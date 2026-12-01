# CASE_ID: grp_camera_ref_vdb_eaa5f9210019e3458935_i2v

## 1. Target result

Independently produce an **L2 basic geometric proxy clay model animation** of an aerial chase of a fixed-wing model aircraft over a rural river, completing an editable three-dimensional scene, proxy models, animation, camera, simple matte materials, basic lighting, and the complete final video, and save a replayable project. This render is the official final video; there is no subsequent appearance enhancement or video processing stage.

Use **Blender 4.5.3 LTS**. **Cycles must be used to render and finally export the clay model video**, and all three-dimensional scenes in the official final video and the delivered project must use Cycles. Use boxes, spheres or ellipsoids, cylinders, cones, thin plates, and simple combinations to represent the subject and environment, preserving entity counts, coarse proportions, relative positions, occlusion, spatial topology, actions, and camera relationships, without reproducing the appearance of the specific examples.

Use only simple matte materials, stable auxiliary colors, and basic lighting. The model aircraft may use a stable yellow auxiliary color to maintain its identity during the chase, corresponding to the subject designation in Section 6; this does not constitute a requirement to restore its original paint scheme. Colors must be written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Use a few neutral auxiliary colors to distinguish the river surface, road, fields, vegetation, and buildings, without pursuing the specific colors of the input image. Realistic water reflections, refraction, metallic highlights, textures, haze, depth of field, motion blur, and complex simulations are not required.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not request to view, retain, or compare against those materials. The input image constrains the subject, confirmable entity counts, geometric proportions, relative positions, pose, and starting composition at 0 seconds; subsequent actions, cinematography, and timing are specified by the text. Representation granularity and appearance are governed by the L2 requirements in this query; the input image must not be used to restore removed colors, textures, materials, lighting and shading, or fine geometry.

All output frames, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, compositing input, or package it into the project. The red curve on the input image constrains camera movement only in conjunction with Section 6. It is not an entity, surface texture, or model aircraft flight path, and must not appear in any rendered frame.

Use only one continuous shot, with the camera path strictly following Section 6. The official specification is **1280x720, landscape 16:9, one hundred percent output scale, constant 30 fps, 13 seconds, 390 frames**, with the project outputting frames 1 through 390. Time t corresponds to frame round(t x 30)+1, with event placement restricted to valid output frames; frame 1 is 0 seconds, and frame 390 starts at 12.967 seconds, by which frame the final state must be reached. Do not meet the specification by relabeling the encoded frame rate, changing the overall speed, stretching the image, or repeating still frames.

## 2. Reference roles

The input image is used only to establish the coarse masses of the subject and environment at the opening, relative scale, foreground-to-background layering, the projected tilt of the landscape, and the starting composition. The text specifies the subsequent spatial progression, model aircraft actions, changes in scale during the approach, and continuous camera movement. Together they constrain the three-dimensional reconstruction, without requiring recovery of a unique absolute scale or unique three-dimensional flight path, but all objects must occupy a unified, continuous three-dimensional space with reasonable clearance.

Use only procedural geometry and general-purpose tools. Do not read or seek the original video, other source frames, contact sheets, observation history, other cases, or supplementary visual references, and do not request additional visual materials. Do not obtain ready-made models, textures, images, or videos from external asset searches, downloads, or generation services, and do not use external HDRIs, environment maps, or material packs. Scripts, proxy geometry, projects, renders, and inspection records created during production of this case may be used.

Remove ordinary text, trademarks, and decorative patterns. This scene has no readable text that needs to be added. Ignore watermarks, accounts, platform identifiers, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, and do not cover their positions with blank strips or color blocks. Ignore sound, do not infer additional visual facts from an audio track, and deliver the official video without an audio track.

If the execution environment provides Blender MCP, the service name is blender. You may use get_scene_info to query this case's scene, execute_blender_code to create or modify the scene and animation, and get_viewport_screenshot to assist with viewport inspection; full names, prefixes, and parameters are governed by runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's workspace and scene.

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered from the delivered project using Cycles, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: A reopenable project retaining the final proxy models, animation, camera, simple materials, basic lighting, and necessary self-created resources, without depending on temporary files that will disappear.
- `generated.py`: Complete Blender Python source code that can run independently and reconstruct the delivered scene, without depending on separately supplied templates or scene descriptions.
- `scene_manifest.json`: Valid JSON containing the five main fields SCENE_TITLE, SCENE_SUMMARY, SHOT_PLAN, ENTITY_MANIFEST, and KEY_EVENTS, recording, respectively, the title, a summary of the actual proxy scene and actions, shot time intervals and camera, mappings between entities and actual object names in the project, and key event times and contact, support, or spatial separation relationships. Entity descriptions must use coarse proxies and necessary components, without requiring removed appearance fields or entering unverified conclusions that checks have passed.

Place previews, temporary frames, logs, and inspection records in `/workspace/work/`. Choose the method according to the inspection purpose: use numerical and animation evaluation to check specifications, paths, and clearance; use the viewport or Workbench to check masses, layout, occlusion, banking, and turns; EEVEE may be used to inspect auxiliary colors and lighting trends. Finally, use the necessary representative Cycles frames to confirm L2 matte materials, basic lighting, and shape readability, then officially render the complete video with Cycles. Do not re-render the entire video after every adjustment; consolidate fixes and recheck the affected portions.

Save previews separately from official frames. Preview frames must not be mixed into the official video, and the viewport cannot substitute for the final video. Record each inspection's purpose, time, scene version, engine, resolution, key quality settings, findings, and fixes, distinguishing numerical checks from actual visual inspections; do not repeat checks that add no new information, and do not compute or verify hashes. The animation must actually be evaluated at multiple times; the existence of animation curves is not evidence that it takes effect.

Save `/workspace/work/render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`, truthfully recording software versions, the actual rendering device and verifiable runtime evidence, rendering and encoding methods, sources of self-created resources, inspection history, and unconfirmed items. Restore Cycles and the full prescribed output specification before the official save and render. Before completion, reopen the project and verify the version, Cycles, dimensions, output scale, frame rate, camera, and animation; fully decode `scene.mp4`, check H.264, yuv420p, 390 frames, 13 seconds, constant frame rate, and absence of an audio track, and use actual render records to confirm that no preview frames from other engines have been mixed in. Verify that the source code can reconstruct the scene and that the manifest matches the final implementation. Truthfully record incomplete or unconfirmed items.

## 3. Must preserve

### Landscape layout and opening composition

The environment is an open, relatively flat rural river and farmland. The opening looks obliquely downward from above the near-bank fields toward the river and opposite bank, with the viewpoint clearly above the tree canopy. From bottom to top, the image contains broad fields, a near-bank belt of trees and shrubs, the riverside road and guardrail, the river surface, opposite-bank vegetation, distant fields and low buildings, and the sky area. Represent these layers with ground blocks, strip surfaces, canopy blocks, and building blocks, without reproducing crop, leaf, or sky textures.

The model aircraft is near the center of the image, above the river surface, with an initial wingspan of approximately six percent of the image width, mainly showing the upper wing surfaces, the top of the fuselage, and the rear of the tail. The landscape and distant horizon in the input image rise to the right; preserve this through actual camera banking, rather than constructing the entire terrain as a tilted flat slab.

The road extends continuously along the near bank, and both the bank and road follow broad, gentle curves rather than harsh right angles. Fields lie on the landward side of the road, with a tree belt and greenery separating the road from the fields; on the waterward side, preserve the coarse masses of grassy slopes, low shrub belts, and local bank slope surfaces. The river lies between vegetation on both banks, with small irregular variations and local protrusions in the shorelines. The site layout remains fixed throughout the shot and must not be rearranged to suit the camera.

### Model aircraft proxy

The only main moving subject is a fixed-wing model aircraft. Build a stable proxy from a slender fuselage block, a coarse cone or narrowing block at the front, broad swept-back main-wing plates on both sides, a pair of smaller forewing plates, and a coarse vertical tail plate. Preserve the coarse proportions of a narrow front and wider rear, relatively large main wings, forewings clearly smaller than the main wings, and vertical mass at the tail. Do not make it a flat triangular plate with no fuselage mass, and no precise aircraft-type silhouette is required.

Do not create a canopy, segment boundaries, slender wingtip attachments, twin tail outlets or their interiors, fine wing edges, panel seams, nozzle structures, or hidden machinery. Do not create any curves on the wing surfaces, flame or feather patterns, ring markings, fine lettering, or decoration. These details must not be restored even during the close-range stage. Do not add a propeller, landing gear, pilot, or another aircraft.

The aircraft's coarse components must always belong to the same rigid body, with continuously stable scale and structure. Express flight through continuous translation, heading, moderate pitch, and coordinated banking, without flapping wings, fuselage deformation, component deployment, or structural replacement. Maintain identity with a stable auxiliary color, not complex paintwork.

### River and vegetation proxies

Use a continuous, flat matte strip surface or simple curved surface for the river, preserving its width, curvature, boundaries on both banks, and perspective relationships. Water reflections are removed appearance features: there is no need to create reflections of trees, tall poles, or the cross-river structure, and no underwater duplicate entities should be created.

Do not add conspicuous waves, splashes, boats, or wakes. Simplification must not turn the river into an arbitrary rectangle that changes the shoreline or cuts off the channel.

Build trees with a small number of trunk poles and spherical or ellipsoidal canopy blocks; merge shrubs, reeds, and grass clumps into low blocks or coarse strip-like masses. Preserve canopy spread, height, density variation, gaps between trees, bank protrusions, and occlusion of roads and buildings, without modeling individual leaves, branches, or bundles. Represent locally dense tree belts, taller slender tree forms, and rows of upright trees on the opposite bank with corresponding coarse masses, rather than replacing the entire bank with a row of identically sized, equally spaced spheres.

### Farmland, road, and secondary ground content

Represent farmland with large surface blocks or thin plates, preserving field boundaries, main field ridges, farm paths, ditch edges, and differences in direction. Remove fine crop stripes, paired tracks, harvesting textures, and small working lines; do not restore crops with dense tiny geometry.

Represent the road as a continuous curved narrow strip surface, preserving its actual width, edges, elevation difference from the bank slope, and landward access relationships. Represent the guardrail's occupied space and occlusion with a few coarse posts and a continuous simplified horizontal rail, without restoring dense fine components, connectors, or decorative road markings. Preserve the rectangular hard-surfaced platform connected to the road on the near bank as a clear surface block.

In the landward area revealed later, preserve the elongated open ground, the narrow paved strip within it, nearby boundaries, plots, small low buildings, and shrub masses arranged along the buildings. Remove short transverse end markings, fine white lines, and other surface patterns on the paved strip that do not participate in the action, and do not add aircraft takeoff or landing events. Retain only the few coarse poles needed to express the boundary.

Confirmable scattered distant cyclists and bicycles on the road serve as low-salience secondary content moving slowly along it. Represent riders with featureless head forms, torso blocks, necessary segmented limbs, and hand and foot blocks, and bicycles with two wheel cylinders and the minimum coarse rods; preserve single-rider cycling, hand-block contact with the handlebars, seated support, and the coordinated limb motion needed for slow travel. Do not create facial features, fingers, clothing folds, spokes, or fine bicycle frames. Do not guess the identities or exact counts of indistinct small dots that cannot be reliably identified, and do not expand them into crowds, motor vehicle convoys, or new main moving subjects; the confirmable opening entity counts in the input image must remain consistent.

### Tall poles on both banks, cross-river structure, and buildings

Preserve the two opposing tall poles on the two banks and their cross-river connection; do not treat the left pole as an isolated decoration. Build the poles from lower support blocks, bases, and relatively long vertical shafts, preserving coarse height, upper-to-lower proportions, and slight tapering, without requiring the original examples' colors or surface segmentation.

Represent the narrow transverse structure between the banks with coarse rods or narrow strips, and the diagonal members connecting to the tall poles with the minimum coarse rods. Preserve its position, connections, and occupied space as a flight obstacle, without restoring precise cables, interfaces, or hidden mechanisms. Local colors on the cross-river structure are not action events and need not be restored. The thick red camera movement curve in the input image must not be built as a bridge, cable, or any other entity.

The near-bank tall pole stands on a relatively open riverside platform, with the road passing continuously on its landward side; the opposite-bank pole has fixed relationships to the trees and fields. Neither the model aircraft nor the camera may pass through the pole bodies, diagonal connections, or transverse structure.

Represent buildings with wall boxes, low-pitched roof blocks, and necessary grouped masses, preserving scattered distant low houses, the longer building group along the bank, the main roof divisions, and surrounding passageways. Do not create door or window details, interior rooms, signs, decorations, or unsupported new building groups, and do not add a high-rise urban area.

### Basic lighting and field of view

Use basic lighting and a simple background to make the model aircraft, shorelines, road, tree canopies, and building masses readable. Preserve the broad aerial field of view, perspective, and foreground-to-background layering; do not use strong depth-of-field blur to conceal proxy relationships. Reproduction of the input image's clouds, haze, exposure, shadow softness, or color tone is not required; do not add lens flares, intense glare, exaggerated shaking, or exposure flicker.

## 4. Allowed reconstruction

You may use procedural basic geometry based on the input image and text to build a continuous environment, extending the river, road, fields, and vegetation to cover the entire camera path. Similar distant background elements that do not carry independent events may be merged into large blocks, but confirmed counts, major occlusions, site connectivity, road access, and corresponding relationships between the banks must not change.

Unseen aircraft undersides, building backs, and rear canopy surfaces should receive only simple geometric closure and reasonable continuation, without inventing key interfaces, interior spaces, fine construction, or new subjects. Do not restore canopies, nozzles, wingtip attachments, facial features, fingers, clothing folds, hair strands, leaves, crop textures, or decorations for close-ups, aesthetics, category recognition, or to make objects "more realistic."

The camera path and model aircraft path must be established separately. The red line constrains only the camera's overall movement and must not be used directly as the aircraft's route. The model aircraft flies naturally forward, first over the river, then banks in a coordinated manner in the later section and turns toward the near-bank road and fields; the camera performs two smooth left turns, approaches during the middle section, and increases its downward viewing angle in the final section. Small continuous pitch and roll corrections are allowed; do not add takeoff, landing, circling back, aerobatic rolls, collisions, exhaust flames, or structural deployment.

Image tilt and changes in the aircraft's projected size and position must result from actual camera and aircraft movement, not from moving the entire landscape, scaling the aircraft, applying two-dimensional deformation, or replacing the background. Static objects must maintain fixed support and connection relationships; the aircraft must always maintain reasonable clearance from the water surface, tree canopies, road, tall poles, and cross-river structure.

## 5. Shot plan and sound requirements

The entire video has only one continuous aerial chase shot. The following sections are action and cinematography stages within the same shot, not cuts. Preserve all time intervals with their original endpoints. Sound remains silent throughout, with no music, dialogue, sound effects, or subtitles.

### [00:00.000–00:01.300] Approach the river from above the fields

Actually render the first frame using the three-dimensional proxy scene, preserving the coarse proportions, positions, pose, and composition from the input image, while removing irrelevant overlays and red annotations. The model aircraft is already flying, near the center of the image, heading forward away from the camera, seen at a small scale from above and behind; show only the coarse fuselage, wing surfaces, and tail masses, without tail outlet details.

The camera flies continuously forward at a relatively fast pace from the foreground field side, passing over the near-bank tree belt and riverside road and beginning to enter the airspace above the river, always clearly above the tree canopy. Foreground fields, the tree belt, and the road sweep toward the bottom of the image as the river surface gradually expands. The opening camera bank transitions continuously, without suddenly leveling or jumping. The model aircraft keeps moving forward without stopping or contacting the road or vegetation.

### [00:01.300–00:03.600] First broad, gentle left turn after entering the river

After entering the airspace above the river, the camera turns smoothly left and naturally banks left, gradually turning the laterally spread river into a channel extending forward. The near-bank road converges into the distance along one side of the image, while the opposite-bank tree belt and fields spread out on the other side. Turning and banking are continuous, with no instantaneous rotation or angular path.

The model aircraft continues forward above the river with moderate coordinated banking, mainly showing the upper surfaces of its main wings. It may deviate slightly from the center, and its projected size does not yet change sharply. The coarse masses of the left tall pole and cross-river structure gradually become visible; both aircraft and camera maintain clearance without passing through the structure. No water reflections are needed.

### [00:03.600–00:05.500] Advance along the river and begin a clear approach

The camera completes the first turn, flies continuously forward along the river, and gradually levels its bank. Both banks establish clear depth, while the near-bank road, bank slope, and shrub belt remain continuous, and the distant tall poles and narrow cross-river structure slowly grow larger.

The camera gradually closes the distance to the model aircraft, increasing its wingspan from the small opening size to approximately one tenth of the image width and moving it toward the lower central area. Only the coarse fuselage, broad main wings, smaller forewings, and vertical tail plate need to become clearer. All proxy components remain continuously present; do not express the approach through suddenly appearing details or paintwork.

### [00:05.500–00:08.200] Close-range chase from above and behind

Maintain continuous forward flight, with the middle-section approach reaching the stage of the subject's largest projected size. The aircraft's wingspan occupies approximately fifteen to twenty percent of the image width, and it is positioned at the center or lower center, with slight left-right deviations allowed as it corrects its flight. Distance changes must be smooth; do not scale the model to create the approach.

Even at close range, show only the narrowing nose block, fuselage block, forewing plates, swept-back main-wing plates, and coarse tail plate, without adding a canopy, wingtip attachments, twin tail outlets, or surface patterns. The aircraft makes small continuous attitude corrections without wing or fuselage deformation; the camera gradually levels, without forcing the subject to remain locked to the image center.

The river surface lies below the subject. Fields, elongated open ground, a narrow paved strip, and low buildings on the landward side of the near-bank road gradually become visible as the camera advances. Preserve their layout with large surface blocks and coarse masses, without restoring markings or ground textures.

### [00:08.200–00:09.700] Transition from the along-river stage toward the near bank

The aircraft continues flying and begins to adjust its heading and bank more noticeably in preparation for turning toward the near-bank road and fields. Its orientation and the projections of both wings change continuously, and it may briefly move toward one side of the image, without suddenly disappearing, being replaced, or being duplicated.

The camera ends its relatively straight advance along the river, smoothly enters the second left turn, and banks left again. The near-bank road and landward fields occupy more of the image, while the tall poles, base platforms, diagonal connecting rods, and narrow cross-river structure maintain fixed spatial relationships. Do not double back or teleport sideways to keep the subject centered.

### [00:09.700–00:11.500] Second left turn toward the near bank

With coordinated banking, the aircraft turns from above the river toward the near-bank vegetation and road area, maintaining a safe flight altitude. The camera continues the second smooth left turn and markedly increases its downward viewing angle, following the aircraft while allowing it to sit below center or toward a lower side. The chase distance may increase gently, gradually reducing the subject's projected size from its larger middle-section scale.

The merged masses of near-bank shrubs and reeds, bank slope, passageways, and road guardrail unfold in sequence. The tall pole and base move toward the side of the image, and the cross-river structure changes with the viewing angle without drifting. The elongated open ground, paved strip, and farmland on the landward side of the road gradually become the main content of the forward view. The camera does not skim the water or crawl along the bank slope.

### [00:11.500–00:13.000] Arrive above the road near the tall pole and end facing the fields

The camera completes the second left turn and reaches the airspace above the near-bank road around the left tall pole, maintaining an aerial viewpoint above the tree canopy and looking obliquely downward and forward toward the near-bank fields. The road lies in the lower part of the view and may run diagonally across the lower image with the retained left bank; landward fields, farm paths, elongated open ground, and the narrow paved strip occupy the forward view, while the river recedes toward the lower or side edge.

The aircraft continues from above the riverside vegetation toward the road and fields, at a smaller scale, maintaining its stable auxiliary color, coarse silhouette, and continuous attitude. It does not land, hit trees, touch the guardrail, or suddenly stop before the end. If distant cycling proxies enter the view, they only move slowly along the road with low salience and do not interact with the aircraft.

Reach the specified endpoint composition and direction in the last valid output frame, still showing an instant of ongoing flight. There are no cuts, pauses, reversals, fade-outs, or added ending shots anywhere in the video.

6. Camera movement requirements
Generate the target camera movement based on the supplied first frame, the red curve on the first frame, and the text requirements in this section.
Shooting viewpoint: An aerial chase viewpoint above the tree canopy, looking obliquely downward and forward; not ground-level travel along the road.
Curve direction: Start from the foreground field end, travel via the central river surface toward the left tall pole, and finally follow the curved end to turn toward the near-bank fields.
Position movement: First fly forward over the near bank into the airspace above the river, make a broad, gentle left turn along the river, then turn left again toward the near-bank road and fields; the red line is a schematic aerial flight path.
Camera altitude: Maintain a flight altitude clearly above the tree canopy, allowing slight variations; do not skim the water or follow ground slopes.
Camera orientation: Look forward and slightly downward to follow the yellow model aircraft; bank into a left turn when entering the river, gradually level along the river, then bank left again and increase the downward viewing angle in the final section, allowing the aircraft to deviate from the center.
Movement rhythm: Continuous, relatively fast flight, gradually closing on the aircraft in the middle section; connect the two turns smoothly, without stopping or reversing.
Endpoint requirement: Reach the airspace above the near-bank road around the left tall pole, facing the near-bank fields, with the road in the lower part of the view.
The first-frame red line and this section jointly specify the target camera movement; the red line is a two-dimensional schematic and does not require recovery of unique three-dimensional coordinates. It is not part of the scene and must not appear in the final video.

Output specification:
{"duration_seconds": 13.0, "fps": 30.0, "aspect_ratio": [1280, 720], "audio": "silent", "codec": "H.264", "shot_structure": "single", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "orientation": "landscape", "end_frame": 390}
