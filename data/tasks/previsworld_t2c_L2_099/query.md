# case_0004: Dual robotic hand proxies drape a scarf around a mannequin's neck (L2 basic-geometry clay model)

## Boundaries of This Level

This level keeps the L2 primitive geometry proxy: a small number of boxes, cylinders, thin plates, and coarse curved surfaces, retaining the openings, moving parts, and macroscopic deformations required by the events. Increasing motion and contact precision does not raise modeling precision; no detailed car models, wheel hubs, faces, finger knuckles, fabric textures, or complex materials are added. Collision geometry must correspond to these actual coarse volumes.

## Continuous Motion, Solid Boundaries, and Production Verification

First establish a world-space layout that satisfies both composition and motion, then create the animation. The scene uses consistent length and time units, and specifies ground height, solid dimensions, local forward directions, rotation pivots, real openings, and fixed obstacles; where values are missing, choose compatible implementation values yourself and record them, without claiming they are measurements from the source media. Record screen left/right separately from world coordinates. Do not change solid dimensions, move the entire environment, or re-pose the camera frame by frame for the sake of a single frame's composition.

The same entity persists throughout occlusion, leaving the frame, and reappearing. Segment boundaries are only action phases; position, pose, and velocity (when not subject to impact) are continuous, and each segment must not mechanically stop and restart. Contact impulses may change velocity but must not make position or pose jump. Check intermediate states of the actual interpolation curves to prevent automatic Bezier overshoot; collisions must not be bypassed by teleporting, swapping models, shrinking the subject, adding cuts, or hiding objects early.

The outer surfaces of solids may touch, but they may not occupy each other's interior volume. Support must occur on real surfaces: the ground, a tabletop, a shelf, or an existing contacting object supports the corresponding solid; when rotation is involved, verify using the transformed lowest point, and do not merely set the object origin at ground height. Container interiors and doorways are usable cavities and must not be sealed with solid collision boxes that fill the cavity. Permitted assembly connections, cutting passages, and soft-object contacts must be explained pair by pair; an entire object category must not be excluded from checking. Effect proxies such as dust and rain/mist are listed separately as non-solid, and they must not be used to hide unrepaired solid penetrations.

Before contact, both parties first approach along continuous trajectories; only after contact is established do the results of being pushed, rotated, placed, or released occur. While contact is maintained, solve the positions and poses of the two solids jointly, avoiding mutual penetration caused by interpolating each independently; after contact is released, keep the departure direction and velocity continuous. Existing damage or flexible changes apply only to components permitted at this level; do not scale an entire vehicle, an entire person, or an entire object to fake compression.

Save motion_plan.json, collision_audit.json, and collision_samples.csv in the production working directory. The audit is based on the actual evaluated results after the final project is reopened and covers every output frame; add subframe checks near fast motion, contact, flipping, and thin obstacles. The adaptive step size constrains both translation distance and the edge distance swept by rotation, keeping it smaller than the minimum relevant thickness or clearance; record the actual step sizes and covered intervals, and do not treat a few representative frames as proof of continuous collision checking. First screen with bounding volumes, then apply oriented bounding box, convex hull, or mesh distance/intersection checks to candidate pairs, distinguishing projected overlap, open space, and true penetration. Hidden collision proxies must conservatively cover the visible solids; detection boxes must not be shrunk in order to obtain a passing conclusion.

Report, pair by pair, the minimum clearance, maximum penetration depth, the frame/subframe of occurrence, pre- and post-contact states, support error, and excluded assembly pairs with reasons. Numerical tolerances are stated explicitly based on scene units and geometric precision, while also reporting raw maximum values; tolerances must not be enlarged to mask visible interpenetration. Any untested components, soft-body self-intersection, or dynamics mechanisms are listed separately as limitations and are not written up as a whole-scene pass. After corrections, recompute affected paths and contacts; verify visible results using the final Cycles render and close-ups at contact points, and additionally keep overhead/side diagnostic images without dust occlusion. Diagnostic cameras are used only for checking and must not alter the official shot. Animation, constraints, and necessary caches must be saved or baked so that they can still be replayed after the project is reopened, without relying on callbacks that only take effect within the generating process.

The above requirements verify geometric feasibility, motion continuity, and event causality; they do not require claiming an artistic accident reconstruction to be a precise accident dynamics simulation. When real mass, friction, impulse, or hidden mechanical causes are unknown, record this truthfully. Correct technical packaging and absence of penetration are separate check conclusions.

## Key Motion Corrections for This Example

From start to finish, the two mechanical hands each remain associated with their own original scarf end, and the mannequin, neck post, and brown fixed arm do not move. During 10.500–14.400 seconds, as the left hand crosses over and wraps back around, the hand, forearm, and scarf pass along the outside of the neck post, with the front section in front of the neck and the rear section wrapped around to the back of the neck; crossing the neck post on screen does not mean passing straight through the neck in three dimensions. When the two hands approach each other, they still maintain a physical clearance and do not swap end identities.

The scarf first forms a U arc from the two grasp points and gravity, then establishes contact behind the neck/on the shoulder tops, and finally closes into a loose loop through continuous wrapping on the outside. The whole band has thickness and continuous length, and is not instantly replaced from a straight band with a finished ring; the clearance inside the loop exceeds the neck column's occupancy, and the front and back cloth layers do not interpenetrate. After the hands let go, the end constraints are released first, the ends drop and are supported by the neck and shoulders, and short swings gradually settle.


Independently produce an editable, replayable L2 basic-geometry proxy scene, completing the robotic arm and necessary coarse open/close part animation, coarse scarf band deformation, fixed camera, simple matte materials, basic lighting, inspection and fixes, and full video rendering. Use a small number of boxes, cylinders, spheres, thin plates, and simple combinations to represent the subjects, retaining only coarse proportions, spatial relations, joint motion, grasping, support, occlusion, and action timing.

This file is the sole content input. Do not read the source video, source frames, design observations, other cases, batch lists, results of other levels, or additional scene descriptions, and do not ask the designer for supplementary visual information. General tools and scripts, projects, resources, renders, and inspection records generated by yourself during this case's production stage are allowed; a takeover of production still relies on this file and this case's production records.

Do not restore detailed mechanical structures, complete fine hand models, cloth texture prints, small wrinkles, woven mesh holes, surface markings, or decorations because of close-ups, attractiveness, or being "more like the real thing." L2 is neither a detailed model with merely a reduced face count nor one with only textures removed; the title, entities, animation, and acceptance are all based on the coarse proxies specified in this file.

## Production, Rendering, and Precise Specifications

Use Blender 4.5.3 LTS. Rendering and final export of the clay-model video must use the Cycles engine. All three-dimensional scenes of the official final film and the delivered project use Cycles; in Blender 4.5.3 LTS, the actual identifier of this engine is `CYCLES`.

**Final render sampling and denoising**

All three-dimensional scenes and all final frames in the finished video must use Cycles. Set Render Samples to exactly 64 (`scene.cycles.samples = 64`) and set the View Layer Samples override to 0 for every contributing view layer, so it inherits the scene's 64 samples. Disable Adaptive Sampling (`scene.cycles.use_adaptive_sampling = False`) and set Time Limit to 0, meaning no time limit (`scene.cycles.time_limit = 0`), so view layer overrides, adaptive convergence, and time limits cannot change the final sample count. The final sample count must not change because of CPU/GPU selection or resource differences.

Enable Render Denoising for final rendering (`scene.cycles.use_denoising = True`) and use OpenImageDenoise throughout (`scene.cycles.denoiser = 'OPENIMAGEDENOISE'`); enable the corresponding final render denoising settings in every scene and view layer contributing to the finished video. Enabling viewport preview denoising alone does not satisfy this requirement.

Main rendering may use the CPU or a GPU backend supported by the actual environment and verified to work. Enable OpenImageDenoise GPU acceleration only when runtime checks confirm actual support and availability; otherwise use OpenImageDenoise CPU denoising without disabling denoising. Main rendering and denoising may use different devices; GPU rendering with CPU denoising also satisfies the requirements. Verify and record the actual render device, backend, and denoising device separately; device hints or a GPU mode saved in the project do not establish actual use.

Cycles sample frames used to confirm the final appearance must use the final sampling and denoising configuration above; quick previews may use fewer samples or different preview denoising settings according to their inspection purpose. Before final saving and rendering, restore and verify these settings for every scene and every contributing view layer, and preserve matching configurations in the delivered scene.blend and independently rebuildable generated.py. In scene_technical.json, record the final sample count, view layer sample override, adaptive sampling state, time limit, final render denoising state, denoiser, and actual render/denoising devices for each scene and view layer; retain actual final-render execution evidence in render.log. Choose and record other unspecified rendering parameters according to image needs and the actual environment. Resolve image problems through the relevant geometry, material, lighting, or animation repairs without changing the final sampling and denoising requirements above.


Output specifications and timing rules are as follows:

- Width 1280, height 720, output scale 100%.
- Constant 24 fps, project frames 1 through 477, 477 frames in total.
- The video track and film duration are 19.875 seconds, with the last frame starting at 19.833333 seconds.
- The visual action duration is 19.866667 seconds, and whole-frame quantization adds about 0.008333 seconds; keep the action seconds and pacing below, allowing only this quantization difference.
- Zero seconds corresponds to the first frame, timed events take the nearest twenty-four-frames-per-second sample, and the final state is reached at frame 477.
- Do not pad the duration by relabeling the encoded frame rate, global speed change, or repeated still frames; do not recompute the frame count from the title time, and do not round the end of the film.
- The final video uses H.264 encoding, yuv420p pixel format, and no audio track.

Materials use only simple matte and stable auxiliary colors; colors are written into the Base Color of the materials actually used for Cycles rendering, not merely set as viewport display colors. Use basic lighting and shadows to distinguish forms, front-back layering, and contact; real metal, thin-sheet gloss, cloth materials, specular reflections, complex textures, depth of field, or motion blur are not required. The scarf needs only continuous bending, twisting, folding, sagging, and settling of a coarse band; fine cloth simulation is not required.

Remove ordinary text, markings, and decorative patterns, including the small lettering on the backs of the robotic hands that cannot be read reliably, the small mark on top of the neck, the fine tailoring guide lines on the torso, the column label, and the scarf's repeated prints; do not invent brands or characters. Wide auxiliary color bands at both ends of the scarf used for tracking end positions may be kept; do not create print textures.

Ignore platform watermarks, accounts, added subtitles, bullet comments, stickers, and post-production occlusion layers; do not model, texture, or composite them, and do not replace them with blank bars or color blocks. Ignore sound; do not read or transcribe the audio track, do not supplement visual facts from sound, and do not create dialogue, music, or sound effects.

Use only procedural geometry, nodes, and general tools. Do not download any textures from the internet, including color, normal, roughness, displacement, HDRI, environment maps, and texture-bearing material packs, nor obtain them via web screenshots, caches, or proxy downloads. Do not read source frames as backgrounds, materials, or projections, and do not obtain ready-made models, images, textures, videos, or supplementary visual references from external asset search, download, or generation services. If production support genuinely requires images drawn or generated by yourself for this case, they must not be used to restore removed appearance details; self-made resources and necessary caches are reliably saved with the project and their sources truthfully recorded.

## Working Directory, Deliverables, and Tool Conditions

The logical working directory is `/workspace/`; the actual directory mapping is provided by the execution context and must be verified against reality. The final four-piece deliverable set is written to `/workspace/exports/`:

1. `generated.py`: Complete Blender Python source code that can be executed independently and can rebuild the delivered scene.
2. `scene.blend`: Can be reopened; saves the proxy scene used for the final film, the robotic arms and the necessary coarse opening/closing parts and their drivers, the scarf deformation, animation, camera, lighting, matte materials, self-made assets, and necessary caches.
3. `clay.mp4`: The complete animation actually rendered with Cycles from this project, H.264, yuv420p, with no audio track.
4. `scene_manifest.json`: Valid JSON containing the following fields, whose content must be consistent with the actual project and video:
   - `SCENE_TITLE`: L2 proxy scene title.
   - `SCENE_SUMMARY`: A summary of the actually implemented proxy scene and actions.
   - `SHOT_PLAN`: The actual shot timing, and the relationship between the camera and the fixed single shot.
   - `ENTITY_MANIFEST`: The mapping of persistent entities and necessary coarse parts to the real object names in the project.
   - `KEY_EVENTS`: Key event times and the grasp, release, contact, and support relations.

The Manifest does not require the deleted instance appearance fields; do not fill in unverified pass conclusions.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`. Necessary caches must be rebuildable or reliably saved with the project, avoiding dependence on temporary files that may disappear.

If the execution environment provides Blender MCP (service name `blender`), you may use `get_scene_info` to query this case's scene, use `execute_blender_code` to create or modify the scene, animation, materials, and camera, and use `get_viewport_screenshot` to obtain auxiliary viewport screenshots; full names, prefixes, and parameters are subject to the runtime tool definitions. Blender CLI and FFmpeg may also be used. Verify the actual tools, versions, devices, and directory mappings; do not guess the hardware, do not inspect other cases, and do not switch the global directory symlinks of concurrent cases.

## Persistently Valid Scene and Entity Proxies

### Fixed Set and Camera

The scene is located above an indoor lab bench. The entire film has only one fixed shot, looking slightly down at the front of the mannequin. The mannequin is centered, with the neck in the upper-middle part of the frame; the shoulders are fairly wide, and the chest and waist narrow downward. The lower edge of the torso and the lower ends of the mannequin's own two forearms are cropped by the bottom of the frame.

The tabletop is represented by a light-colored flat slab spanning the lower part of the frame, preserving its support height and front-to-back extent. Behind the table is a set of folding screens enclosing toward the left and right, represented by light-colored thick boards and the necessary coarse vertical frames, maintaining the original angled placement of the panels, the gaps between panels, the enclosing layout, and the perspective compression. Delete the fine woven strips, dense small holes, surface wood grain, and decoration; do not replace the screens with a single solid-color wall. The back edge of the tabletop is continuously occluded by the robotic arms, the mannequin, and the scarf. Do not add people, furniture, or decoration in the background.

The frame is wide enough to show both robotic hands spread out to the two sides and most of the robotic arm segments. A hand or cloth end raised extremely high may briefly cross the top edge; do not widen the frame to fully contain them. Throughout, the camera does not cut, dolly/zoom, or orbit; position, height, viewing angle, composition, and background perspective remain stable. Timeline segments only indicate action phases, not cuts.

### The Mannequin and Its Own Fixed Arms

The mannequin is not a complete person; it has no head or face. Do not add a head, facial features, legs, or extra limbs.

- The torso is represented by a dark coarse block, wide at the top and narrow at the bottom, with slightly sloped shoulder tops and sides tapering inward toward the waist.
- The neck at the upper end is represented by a short, thick upright cylinder in a stable yellow matte auxiliary color; a dark flattened round cap is kept at the top.
- The wide rectangular wrapping over the neck base, shoulders, and upper chest is represented by a coarse thin plate or a wide sheet fitted to the coarse volume, belonging to the same yellow auxiliary color region as the neck. Keep only its occupancy and occlusion extent; do not model thin-sheet creases, uneven edges, small horizontal edges, or highlights.
- The mannequin's own two rigid arms and the two collaborative robotic arms are different entities. The two fixed arms use a brown matte auxiliary color, each consisting of a thicker upper-arm cylinder, a round elbow joint block, a thinner forearm cylinder, and the necessary hand block. They extend diagonally downward from below the left and right shoulders along the outer sides of the torso, bend at the elbow, and the forearms then angle inward and downward, maintaining a fixed pose with both hands near the waist. They must not be replaced by straight rods without an elbow bend.
- Delete joint ring seams, small connectors, surface tailoring seams, and material details.

The mannequin and its own two arms remain static throughout; they do not move with the robotic hands, nor rotate due to being pulled by the scarf.

### The Two Collaborative Robotic Arms and Two Robotic Hands

The two robotic arms are mounted on central equipment behind the mannequin, extending toward screen left and screen right respectively. They are persistently identified as the left robotic arm and the right robotic arm according to the screen side on which they initially sit; when the left robotic hand crosses to the screen-right side, the identities do not swap.

Each robotic arm is composed of a few light-colored cylindrical arm segments with spherical or coarse bending joints, preserving the necessary linked motion of shoulder, elbow, and wrist and the original range of motion. The black end discs may be merged into the coarse joint blocks; delete narrow ring lines, metal wrist rings, fine seams, highlights, small wrist panels, and small brackets with no event function. Do not replace segment-by-segment bending and rotation with rigid translation of the whole arm.

The robotic hands are represented by palm blocks and coarse opening/closing parts. To preserve the source action's four long front fingers, side thumb, and the states of closing around a cloth bundle and opening to face downward, each hand uses four coarse front finger rods and one side thumb block, with only the minimum pivots or bends needed to complete the coarse opening and closing. They are grasp-state proxies; do not model a complete, detailed palm-and-finger structure, segment-by-segment mechanical parts, thin rods, fingertip details, or metallic reflections. The whole hand must not be fixed as a closed fist block, nor should the original opening/closing relationship be changed into a two-finger gripper.

When grasping, the coarse opening/closing parts close toward the palm block, with the cloth end located within their enclosing and contact range; when releasing, the opening/closing parts open and face downward. The cloth end must not hang beside an open hand, nor leave contact before release.

The thicker black hoses and thinner purple-black wires behind the two arms are represented by coarse curved tubes, preserving the connection from the equipment to the robotic arms, their arcs, and the occupancy of their loops, and changing curvature as the joints flex and extend. They remain independent of the scarf at all times and must not be mistaken for extra cloth strips or merged with the scarf. Delete cable-bundle surface texture and small connectors; do not guess invisible internal connections.

### Central Equipment

Behind the mannequin's neck, keep a continuous vertical column proxy extending from behind the neck to beyond the top of the frame. Use a gray rectangular column or coarse cylinder; at the upper part, keep the rough occupancy of the horizontal equipment block and black attachments, and represent the outward-curving wires with coarse lines. The visible mounting plate behind the neck is represented by a gray thin plate.

Delete the column's parallel fine grooves, the mounting plate's round holes, bolt dots, labels, and precision equipment structure. Do not guess internal connections occluded by the mannequin, robotic arms, or scarf, but do not interrupt the column that should be continuous, and do not create post-production blur masks. The column, the other robotic arm, and their occlusion must be able to hide the left hand or local cloth segments during the wrap-around phase.

### The Single Scarf

The scarf is represented by a very long, narrow, continuous coarse thin band, its length clearly several times the mannequin's shoulder width. It is not a rope, nor a visual substitute assembled from several independent cloth pieces. Use a few wide thin segments or a coarse curved surface to maintain continuity, and use coarse control points to express sagging arcs, local twisting, gathered ends, and macro folds.

Initially the two ends are bunched on the left and right sides of the tabletop respectively, and the middle crosses the tabletop from behind the mannequin, with a section hidden by the torso. At grasp points the same band may be folded and gathered into a thicker end bundle, while unfolded parts keep the coarse proportions of a narrow thin band; the wide edges of the ends develop the necessary coarse folds or rolls with grasping, without fine soft wrinkles or detailed thin edges.

The main body of the scarf uses a light-colored matte. Both ends retain a light-pink auxiliary wide band, a dark auxiliary wide band, and a light-colored region at the very end, to track end identity, flipping, and the final long/short relationship; necessary flipping to the reverse side can be distinguished with a light-pink auxiliary face. Delete repeated flat prints such as black ring buckles and scissor-like crossed lines, and do not make small metal parts or other decorations. The auxiliary color regions always stay attached to the corresponding positions on the same band, moving with its bending.

After the scarf is lifted, its middle still sags; do not fix the whole cloth into a stiff U loop. When wrapping around the neck, the relative positions of the segments must actually change, and contact and support must be established in sequence on the tabletop, behind the neck, on the shoulder tops, and in front of the neck. Throughout, keep the same single scarf and the same pair of ends; do not add cloth strips, do not pass through the solid neck column, and do not form knots without an action basis.

## Sole continuous timeline

### [00:00.000–00:02.200] The robotic hand proxies descend to the two ends of the scarf on the tabletop

The two arms begin to bend outward, with both hands hovering above the tabletop on either side, the coarse opening/closing parts facing downward. The left and right arms descend through segment-by-segment bending and rotation of shoulder, elbow, and wrist; the left hand first approaches the bunched cloth end on screen left, and the right hand approaches the corresponding cloth end on the other side.

At about two seconds, the hands' coarse opening/closing parts have entered the vicinity of the cloth bundles. The tabletop continues to support the scarf, and the middle remains hidden behind the mannequin. The mannequin and its fixed arms do not move; the robotic arms' descent paths must not pass through the mannequin's own brown arm proxies.

### [00:02.200–00:03.100] Close the coarse opening/closing parts to grasp both ends and remove tabletop support

Both hands close their coarse opening/closing parts, each enclosing an end cloth bundle carrying the light-pink and dark auxiliary wide bands. First establish hand-to-cloth contact at the tabletop, then lift outward and upward.

The two ends leave the tabletop while the middle briefly stays close to the tabletop along the table's back edge, then gradually slides up. Hand closing is synchronized with the gathering of the cloth ends; the cloth ends must not rise on their own without grasp contact, nor hang beside an open hand.

### [00:03.100–00:06.400] Arms spread and raise high; the continuous coarse band forms a long hanging arc

Both hands continuously spread upward toward the two sides, then rise above the neck; the left hand is at upper left and the right hand at upper right. The robotic arm segments successively straighten and bend, and the hoses and wires behind them form larger arcs accordingly.

The two ends of the scarf rise with the hands while the middle sags, first crossing behind the mannequin's waist, then rising to behind the shoulders. At about five to six seconds, both hands approach the top edge of the frame, while the middle stays below the grasp points, forming a clear U shape. The coarse band twists locally, with the light-colored main face and the light-pink auxiliary color region alternately visible; the prints are not restored. Both hands maintain their grasp on their respective original ends throughout.

### [00:06.400–00:08.800] Endpoints move forward and down; the middle section settles behind the neck root

Both arms adjust within the raised pose. The left hand descends slightly toward the left front; the right hand remains higher and then moves forward closer. The middle of the hanging arc gradually passes behind the shoulders and comes to rest behind the yellow neck column and on the shoulder tops.

The two wings of the scarf extend to either side; at the front, the yellow neck column and the wide yellow panel on the chest remain visible. At about seven to eight seconds, the middle section becomes flatter and forms actual support behind the neck root. The placement must be accomplished through coarse-band deformation and changes in contact; do not translate the entire scarf at once as a single fixed U loop. The black cables continuously follow the robotic arms and remain independent of the light-colored scarf.

### [00:08.800–00:10.500] Both ends descend, forming the initial drape

The left hand brings the left end down to the outer front of the left shoulder, and the right hand likewise brings the right end down toward the front of the right shoulder. The middle of the scarf rests against the back of the mannequin's neck; the two side sections hang down along the front of the shoulders, bending into soft wings, expressed with coarse-band curves and a small number of macro folds.

The light pink and dark auxiliary wide bands on the cloth bunch gripped at the right end become more visible. At about ten seconds, the two hands are above the neck column on the left and right; the left cloth section is lower, forming a curved pocket, and the right end is gathered outside the right shoulder. The middle section is supported by the back of the neck and the shoulder tops; the area directly in front of the neck is not yet covered by a snug, complete loop.

### [00:10.500–00:11.500] The left hand carries the original left end across the front of the neck to the upper right side

The robotic hand initially on the left side of the frame lifts the left cloth end it has been holding all along and crosses over the front and top of the neck column to the right side of the frame. The right hand still keeps the original right end at the outer front of the right shoulder.

The left end and the connected cloth section pass diagonally in front of the yellow neck column, and the scarf forms a loose, large arc above the chest. The left hand approaches the right hand, but their identities and the ends they grip are not exchanged. The motion turns out the light pink end band, the dark band, and the light-colored reverse side, expressed as auxiliary color regions attached to the coarse band, without adding print detail.

The left hand crosses over via coordinated robotic-arm joint motion, not through a new hand suddenly appearing, scaling of the subject, or a cut.

### [00:11.500–00:14.400] The left hand wraps over and behind the neck; the loose arc gradually tightens into a loop

Still holding the original left end, the left hand lifts from the upper right and wraps back around over and behind the neck column. The hand and local cloth sections will be occluded by the central column or the other robotic arm; maintain physical continuity and do not swap hands or cloth ends because of occlusion.

The large cloth arc in front of the chest gradually rises from a low, loose state to the front of the neck root, wrapping snugly around the yellow neck column into a soft loop. The right hand keeps the original right end in front of the right shoulder with very small movements; neither end is released.

At about fourteen seconds, a clear light-colored scarf loop appears around the lower front of the neck column. Express its soft volume with a small number of macro folds and changes in layer thickness, without restoring fine wrinkles or prints. The upper half of the yellow neck column and the dark top cap remain visible. This process is not tying a knot, and the cloth band must not pass through the neck body.

### [00:14.400–00:18.800] The left hand returns to the left side and pulls down; the loop hugs the neck and both ends are adjusted

The left hand returns from behind the neck to the left side of the frame, holding the same end, pulls it outward to the left and slightly downward, then lowers it to the front of the left shoulder. The right hand continues to support the original right end.

With the pulling, the loop in front of the neck tightens slightly, moves up, and settles, and the scarf establishes stable support on the shoulders. The left end band gradually spreads horizontally and then hangs down, while the cloth end on the other side remains gathered under the right palm block; the auxiliary color bands stay attached as the coarse band deforms, without drifting or swapping ends.

Both arms begin to lower, with the two hands arriving to the left and right in front of the shoulders. Where the light-colored coarse band contacts the yellow neck-and-shoulder proxy, there must be correct occlusion and basic contact shadows; do not substitute material detail for the conforming contact relationship. The mannequin does not rotate.

### [00:18.800–00:19.875] Release; both ends of the scarf drop and the action ends

The two robotic hands open their coarse gripper parts one after the other, releasing their respective ends; do not additionally specify which hand goes first, as this is not given. Both hands stop above the front of the shoulders, with the opened front finger rods pointing downward.

The ends fall from beside the hands to the front of the mannequin, swing briefly, and then settle:

- The end on the left side of the frame is shorter, hanging diagonally over the upper left chest, with the light pink and dark auxiliary wide bands near its tip.
- The end on the right side of the frame is longer, extending down along the outer right chest to the bottom of the frame; the long section is mainly the light-colored main band, without restoring the original decorative print.

A soft loop remains at the neck root, with the yellow neck column visible above it. The left and right ends are not tied and are not lifted by the hands again. Finally, the camera keeps the original composition, both hands are open, the mannequin is still, and the scarf has settled; the final state is reached at frame 477 according to the established quantization rules.

## Checking, Fixing, and Completion Criteria

Check only against this document and the output generated for this case; do not re-view the source media, and do not introduce other cases or results of other levels as a basis.

Independently choose the fastest effective method for each check's purpose; you may use numerical and animation evaluation, the viewport, Workbench, EEVEE, or Cycles representative frames; Cycles is not required for all previews:

- Use numerical and animation evaluation to verify the version, specifications, time mapping, robotic-arm joint animation, and scarf animation. Check the persistent identities of both hands, the ownership of their respective ends, and the moments when grasps are established and released.
- The viewport, Workbench, or fast EEVEE may assist in checking coarse geometry, fixed composition, background perspective, occlusion, robotic-arm clearance, mannequin stillness, scarf continuity, and support relationships.
- Use the above methods to check the main states of the final project, covering the initial tabletop support, the two-end grasp, the hanging U arc, the first support behind the neck, the initial drape, the left hand crossing in front of the neck, the occluded wrap behind the neck, the loop tightening, before and after release, and the final short and long end states. Finally, use the necessary Cycles sample frames to confirm the L2 matte materials, auxiliary colors, basic lighting, and form readability, without restoring L4 materials or photographic-reproduction requirements. The whole film has no cuts; action-interval boundaries must not be made into shot transitions.
- At original size or sufficient resolution, confirm whether the coarse gripper parts truly enclose the cloth bunches and open on time, whether the scarf is continuous and whether it penetrates the neck column, and the occlusion and support between the light-colored coarse band and the mannequin. Do not list cloth texture, metal detail, or decorative clarity as acceptance requirements.
- The viewport and fast previews cannot replace the formal Cycles final render, nor can they prove that the final Cycles clay rendering has been confirmed. Make fixes in a concentrated batch first, then re-check the affected parts; do not re-render the whole film after every adjustment, do not set a fixed cap on the number of check rounds, and do not repeat checks that provide no new information.
- For every check and preview, record the purpose, the moments viewed, the scene version, engine, resolution, quality settings, findings, and fixes. Keep previews separate from formal frames; preview frames must not be mixed into the formal video, and temporary engine or preview settings must not contaminate the final project.

Before formal saving and rendering, restore and verify Cycles (`CYCLES`), 100%, 1280×720, 24 fps, and frames 1 through 477, then actually render the complete animation with Cycles.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`, and record the actual software, device, directory mapping, run and render encoding evidence, random seeds, sources of self-made resources, number of checks, and limitations. Device configuration cannot be taken as evidence of actual use; do not fill in unconfirmed check conclusions.

Before delivery, reopen the formal `scene.blend` and verify Blender 4.5.3 LTS, the actual Cycles engine identifier `CYCLES`, the animation, the camera, and resource availability. Fully decode `clay.mp4` and verify H.264, yuv420p, no audio track, 1280×720, 24 fps, 477 frames, relative PTS, a duration of 19.875 seconds, and that the last frame starts at 19.833333 seconds; also re-check the visual action duration and the allowed quantization difference. Use the actual render records to confirm that all three-dimensional frames of the formal video were rendered with Cycles, with no preview frames from other engines or any preview frames mixed in.

Unconfirmed items, failures, and environmental limitations must be truthfully preserved; if incomplete, do not write `complete`. Delivering only code, still frames, or descriptions does not count as delivery.
