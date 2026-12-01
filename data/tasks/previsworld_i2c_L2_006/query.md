CASE_ID: youtube_howgG9H_e6g_i2v
Target level: L2

## 1. Target result

Independently complete an **L2 basic geometric proxy clay model video** of machining inside a lathe, including the scene, workpiece deformation during machining, toolpost advance, retraction and repositioning, end-face drilling, camera, inspection and repairs, and the complete final video. Use cylinders, boxes, thin plates, cones and a small number of simple combinations to represent the machine and tools, preserving entity counts, rough proportions, clamping relationships, cutting contact, the staged material-removal sequence and the initial composition, without creating the detailed appearance of a specific lathe.

No people appear at any time. A chuck on the left holds a round bar extending freely to the right. A turning tool at the lower right progressively forms sections of different diameters through multiple feeds, then extends a longer main machined section and completes the finish-turning state change from left to right. After a tool change, cut a narrow annular groove near the tip of the slender end. Finally, a horizontal drill enters the center of the slender end face from the right, continues drilling and produces coarse chip proxies that intermittently detach. Maintain the same essentially fixed side-view close-up throughout, without adding dolly moves, orbits or unjustified cuts because the machining is divided into stages.

This production render is the final video, with no subsequent video or appearance-processing stage. **Cycles must be used to render and export the final clay model video**; all 3D scenes in the final video and the delivered project must use Cycles. The execution environment is **Blender 4.5.3 LTS**, and the engine identifier is `CYCLES`.

The final video is landscape, **1280x720, one hundred percent output scale, constant 30 fps, 30 seconds, 900 frames**, with a project frame range of 1 through 900. Frame 1 corresponds to zero seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid frame range if out of bounds. The start time of the last frame is 29.967 seconds, and the final required state must be reached at frame 900. Schedule actions according to the seconds specified in the text. Do not change the overall speed, stretch the video or alter its pacing merely by changing the encoding frame rate.

Use only simple matte materials, stable auxiliary colors and basic lighting, ensuring that silhouettes, entity identities, machining regions and contact relationships are readable. Auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not just the viewport display color. The original bar region, rough-machined region and finish-turned region may use a small number of different matte color blocks to indicate their states; color-block changes must follow the advancing cutting boundary. These auxiliary colors do not serve to reproduce the colors of the original instance. Remove metallic reflections, wet gloss, fine turning marks, scuffs, stain textures, detailed insert structures and helical drill cutting edges. Depth of field, motion blur, realistic transparent droplets and detailed simulation are not required. Do not restore these details because the shot is close, for visual appeal or to make it "more realistic," and do not reconstruct a detailed model by piling up large numbers of tiny primitives.

Ignore added brand corner bugs, chart insets, subtitles, watermarks, account names, stickers and other overlays. Do not model, texture or composite them, or replace them with blank strips or color blocks that conceal them. Do not add machine labels, logos, engravings or decorative text. Ignore sound, do not infer additional visual facts from an audio track, and do not create dialogue, music or sound effects. The final video must have no audio track.

Deliver the following four files to `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered from the final project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A reopenable, replayable project retaining the final proxy geometry, animation, matte materials, basic lighting, camera, and necessary self-created resources and caches.
- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene, without relying on unsaved temporary state in the current session.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the L2 scene title; SCENE_SUMMARY records a summary of the proxy scene and actions; SHOT_PLAN records the actual shot time intervals and camera; ENTITY_MANIFEST records the correspondence between entities, their coarse proxy components and actual object names in the project; KEY_EVENTS records key event times and contact or support relationships such as clamping, cutting contact and drilling. Its content must match the project and video. Appearance fields for removed details are not required, and unverified pass conclusions must not be entered.

Place temporary frames, previews and inspection materials in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json` and `production_environment.json`, recording the actual software version, device and rendering evidence, inspection purposes and times, scene version, inspection engine, resolution and key quality settings, findings and repairs, sources of self-created resources, and unconfirmed items. Record inspection rounds as they actually occur, with no fixed upper limit. Do not repeat inspections that yield no new information, and do not calculate or verify hashes.

For each inspection purpose, choose the fastest method that can answer the question: numerical and animation evaluation checks for specifications, machining deformation, rotation and contact; viewport or Workbench checks for coarse geometry, composition, occlusion, toolpost advance and retraction, and the drilling passage; EEVEE may assist in checking auxiliary-color layout and basic lighting. Necessary Cycles sample renders from the final project are used to confirm the L2 matte presentation, shape readability, machining-state boundaries and chip occlusion, not to perform acceptance checks for realistic metal, fine marks or a wet appearance. Consolidate repairs; there is no need to rerender the entire video after every adjustment. Keep previews separate from production frames. Temporary engine switches must not contaminate the final project or introduce preview frames into the final video, and the viewport cannot replace the final video.

Restore Cycles and the production specifications required by this query before final saving and rendering. Before completion, reopen `scene.blend` and verify the actual Blender version, the Cycles engine for all final-video scenes, dimensions, output scale, frame rate, camera and animation evaluation. Verify that the source code is executable and can reconstruct the scene, and that self-created resources and necessary caches are saved with the project. Fully decode `scene.mp4` and confirm H.264, yuv420p, no audio track, 1280x720, constant 30 fps, 900 frames and a 30-second duration. Use actual rendering records to confirm that no preview frames from other engines were included. Record failures and limitations truthfully; do not mark incomplete work as complete.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames or contact sheet. Do not request to view, retain or compare against those materials, and do not request supplementary visual information.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses and initial composition at second 0. Subsequent actions, cinematography and timing are specified by this query's text. The representation granularity and appearance are governed by this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting or detailed geometry removed at this level, including fine insert grooves, fasteners, surface wear marks, drill margins and other decorative structures.

**All output frames, including the first frame, must actually be rendered from a 3D scene. The input image is only for observation and coarse modeling constraints; it must not be used as a texture, background, projection or compositing input, or packed into the project.** Unrelated graphics added to the image are not part of the machine, and must not be used as a basis for adding a physical display.

Use only procedural geometry and general-purpose tools. Do not search for or read other cases, supplementary visual references or additional scene descriptions. Do not download models, textures, HDRIs, environment maps, material packs or videos from the internet, or obtain ready-made resources through webpage screenshots, caches, third-party downloading, external assets or generation services. Scripts, projects, procedural resources, renders and inspection records created during production of this case may be used; when taking over, continue based on the same query and those records. Self-created resources and necessary caches must be saved with the project and their sources recorded. Do not resave the input image or other reference imagery and treat it as a self-created resource.

Actual working-directory mappings are provided by the execution context. If Blender MCP is available in the execution environment, the service name is blender. get_scene_info may be used to query the scene, execute_blender_code to create or modify the scene, animation, materials and camera, and get_viewport_screenshot to obtain supplementary viewport screenshots. Full names, prefixes and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used; choose according to the actual environment, and do not inspect other concurrent cases.

## 3. Must preserve

### Scene and fixed composition

The scene is a close-up inside a machine's machining enclosure, with no people, hands or other living creatures at any time. Represent the background inner walls with a small number of broad wall panels and large blocks, preserving the vertical panel layout, main boundaries and depth layering. Do not build a complete workshop or add doors, windows, tables, chairs, off-screen operators or other equipment. Use simple matte auxiliary colors for the background, without reproducing the original inner-wall colors, light-dark distribution or blur.

The camera is approximately level with the bar axis, with a slight view of the upper surface of the lower-right tool holder. The bar runs almost horizontally across the middle of the frame, with its left root held by the chuck and its right end freely overhanging. The initially visible bar length is approximately four and a half times its diameter. Its root is approximately one-sixth of the way across the frame from the left, its free end is approximately five-sixths of the way across, and its diameter is approximately one-quarter of the frame height. Leave background space both above and below the bar.

The left chuck occupies the left edge and is cropped by the top, bottom and left frame edges. The initial turning tool extends in from the lower right, with a small gap between its upper-left cutting tip and the lower edge of the bar's right end. A short drill-tip proxy hangs down from near the upper right. Preserve an almost side-on view with weak perspective, with the bar end face visible only as a very narrow edge. Do not switch to a view facing the end face. The tool tip, steps, annular groove and drilling contact must be clearly readable without relying on depth of field or reflections.

Keep the camera essentially locked throughout, maintaining the bar's center height, left clamping point and background projection. Foreground toolpost occlusion changes with the toolpost's own movement; do not replace this with camera translation, incorrect subject translation or overall scaling.

### Chuck and clamping relationship

Represent `lathe_chuck` with a cylindrical disc body of real thickness and the necessary coarse clamping blocks. The disc axis aligns with the bar axis. Use the input image for the rough proportions and the number and positions of visible clamping blocks. The side view creates a narrow projection, but the entity must not be made as a flat elliptical plate. Retain only the structures needed for clamping, support and occlusion, removing concentric decorative steps, fine bevels, friction marks and fastening details.

The chuck center and bar root remain fixed throughout. The chuck and bar rotate about their shared axis without translating or jumping left or right. The bar must extend from its actual clamping position with plausible occlusion, and cutting tools must not contact the clamping blocks. For off-screen parts, add only the necessary disc thickness and continuation of support, without inventing interfaces or a complete spindle mechanism.

### The same bar and its machining states

`bronze_bar` is the same continuously existing workpiece; this name is only for entity correspondence and does not require the original instance's color. Use a uniform-diameter cylinder followed by continuous stepped cylindrical sections, preserving their common axis, rough proportions, connections between sections and material continuity during machining. Initially it is a straight, uniform-diameter round bar with a flush right end and straight silhouette. Do not create steps, a slender end, an annular groove or holes in advance.

Distinguish the original bar region, rough-machined region and finish-turned region using a small number of stable matte auxiliary colors. Remove all scratches, dark specks, longitudinal scuffs and fine turning marks from the original surface. Do not create realistic shallow helical marks or dense fine circular lines. At this level, the temporary finely marked region described in the original text becomes a "rough-machined region not yet finish-turned," expressed through coarse silhouette and state color blocks. The finish-turned region must expand progressively as the tool tip passes, rather than changing the entire section's color simultaneously or restoring material already removed.

The final workpiece retains the following continuous structures from left to right:

- A uniform-diameter original bar section near the chuck, occupying a little over one-third of the total visible length.
- A longer main machined section, similar in length to the left original bar section, with a diameter slightly smaller than the original bar, approximately ninety percent of its diameter.
- A very short medium-diameter shoulder, with a diameter a little over half that of the original bar and a clearly defined shoulder face.
- A thinner right-end cylinder, with a diameter a little over one-third that of the original bar and a length clearly greater than the short shoulder.
- A narrow annular groove and a small thin end ring near the tip of the slender end. Represent the groove as an actual annular recess. The end ring remains integral with the workpiece, is not an added washer, and must not be exaggerated in size.

Represent steps with clear radial transitions. Machined chamfers or fine fillets are not required, and do not make a rounded toy-like silhouette. Keep the slender end cylindrical with a flush end face, not a pointed cone. The overall free-end position remains essentially unchanged; do not substitute shortening, translation or overall scaling of the workpiece for radial material removal.

End-face drilling must form an actual coarse hole entrance and receiving space at the center of the slender-end axis, corresponding to the drill-tip position and with a hole diameter matching the drill. Holes must not appear early. Do not substitute a black dot pasted onto the surface for the hole opening, or let the drill shaft pass through solid material that has not been removed.

### Initial turning tool and foreground toolpost

Construct `turning_tool` from a thick box-shaped holder and a simple triangular thin-plate cutting piece at its left end, with its upper-left-pointing corner performing the cutting. Preserve the insert's position relative to its holder, rough size and cutting direction. Keep the insert and holder distinguishable by their coarse silhouettes. Remove chipbreaker grooves, bright edges, shallow concave surfaces, the central insert fastener and wet details.

The clamping portion above the insert may be merged into a short slanted box on the holder, preserving its occupied space and necessary occlusion. Do not create an independent fastening mechanism, round screw or detailed clamping structure.

`dark_block` is the thick box-shaped toolpost body that moves in sync with the turning tool; it must not drift independently. As the tool advances farther in, more of it is exposed in the lower-right foreground, partially occluding the area below the workpiece. Its prominent raised portion may be merged into a coarse cylindrical block or box to preserve foreground mass and occlusion. Remove fastener details, circular holes that serve no event purpose, oil-stain textures and surface speckles. When the turning tool retracts, the holder and toolpost move together.

Coarse machining chips may fall onto the insert or holder. Their accumulation locations must correspond to earlier cutting sources; do not cover the tool with dense noise specks or tiny liquid beads.

### Tool-change components, drills and chip proxies

During the tool-change stage, a tool component appears above the workpiece's right end and another below it. Represent the upper tool with a box-shaped tool block, a simple triangular thin plate and a necessary clamping placeholder block. Represent the lower tool with a relatively flat box and a narrow thin-plate cutting end on its left. The narrow cutting end is used for the terminal annular groove, and its width, radial entry direction and contact relationship with the end must be preserved. The upper and lower tools share toolpost support and a common repositioning logic, rather than floating freely. Do not add a third independent cutting tool. The upper tool remains visible but does not cut simultaneously.

`gold_drill` is the drill-tip proxy initially visible as only a short segment near the upper right. Represent it with a short cylinder and coarse conical tip, using a stable auxiliary color to distinguish it from the later drill, without reproducing its original color, helical flutes or margins. Its exposed position changes with toolpost repositioning, and it remains separate from the workpiece when not drilling. Later, portions of the same tool and dark clamping components may reappear along the upper edge. Build only their visible occupied space and necessary support, without inventing a complete hidden mechanism or adding a drilling action for this tool.

`silver_drill` is the horizontal drill entering from the right in the later stage, represented by a cylindrical shaft and coarse conical tip. Its diameter is clearly smaller than that of the slender end, approximately half the slender-end diameter. It must align precisely with the center of the slender end face, with its shaft extending from off-screen right. Do not place the entire tool and chuck inside the frame. Remove the two fine helical chip flutes, continuously twisting margins and realistic metallic appearance. Express drilling through centered feed, hole-opening formation, plausible relative rotation and chip generation; do not omit these events because the drill has been simplified.

Part of another, thicker drill may be visible at the lower-right edge, likewise represented by a coarse shaft and necessary tip. It remains away from the workpiece and is not a second simultaneously drilling tool. Do not expand the partial tools at the upper and lower-right edges into unsupported complete tool assemblies.

Represent turning chips with sparse small flakes or blocks, short bent rods and a small number of coarse particles, preserving their emission from actual cutting contact points and their movement upward, rightward or downward, out of frame or onto the tool block. Represent drilling chips with short bent rods and a small number of small-block clusters near the hole opening and drill tip. They must intermittently form, gather, detach and replenish, rather than remaining the same motionless clump throughout. Do not restore the appearance of metal chips through fine curled strands, dense particles or reflections.

If a small number of falling wet droplets or fine strands are used to express downward movement during machining, simplify them into sparse opaque small blocks or short rods, preserving their locations, directions and times of occurrence. Do not simulate realistic transparency, oil films or wet highlights. Do not add large streams of coolant, sparks or smoke, and do not let chip or droplet proxies obscure the main contact relationships.

## 4. Allowed reconstruction

The machine's inner walls, chuck, workpiece, toolpost, cutting plates, coarse drills and chip proxies may be reconstructed using procedural primitives based on the initial geometric relationships in the input image and the text. Editable meshes, geometry nodes, shape changes, reconstructible Booleans or staged local geometry may be used to express the material-removal boundary advancing with the tool tip, progressive diameter reduction, annular-groove formation and end-face drilling.

The implementation method is unrestricted, but changes must preserve the continuous identity of the same workpiece, its clamping point, axis and overall free-end position. Do not instantaneously replace the entire workpiece with an unrelated finished object, or impersonate machining through overall scaling, camera movement or simultaneous whole-surface color changes. Rough-machining and finish-turning state regions must expand locally along the actual tool path. Express the original text's process of turning fine marks smooth as a progressive transition at the same location from a rough-machined state to a finish-turned state, without adding fine-mark geometry.

Repeatable procedural animation may be used for chip emission, falling, accumulation, detachment and a small amount of droplet-proxy movement. Precise physical simulation is not required. Animation and necessary caches must be saved or explicitly reconstructible from the delivered source code. Rotation, toolpost feed, local workpiece deformation, the annular groove and the hole opening must be verified by actual evaluation at multiple key times; do not assume that movement works merely because animation curves exist.

Plausible thicknesses, contact surfaces and necessary off-screen supports may be added to visible parts. Do not add unsupported screw arrays, engravings, decorations, complete hidden mechanisms, rooms or new subjects. For tools visible only at the edges and for the background, build only enough coarse structure to maintain occupied space, support and occlusion.

Do not change the zero-person count, fixed chuck clamping, continuous workpiece identity, positional relationship between the initial triangular cutting plate and upper drill tip, staged material-removal sequence, turning tool's primary leftward cutting and rightward retraction, continuous rightward finish-turning return along the surface, slender-end annular groove, or the horizontal drill's entry from the right into the end-face center. The toolpost and drills must have plausible space for advance and retraction. Check tool-tip contact, foreground occlusion, gaps between the upper and lower tools, and chuck clearance. Do not let thick tool holders, tools not participating in cutting or drill shafts incorrectly penetrate solid portions of the workpiece.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Its segments are machining and tool-change stages, not automatic cuts. Keep the camera essentially locked throughout, maintaining the bar's center height, left clamping point and background projection. Tool movement, local material removal and machining-state changes are the main sources of visual change. All stages use L2 basic geometric proxies and simple matte materials, and the entire video is silent.

### [00:00.000–00:01.500] Original bar awaiting machining; establish the initial close-up

The first frame is actually rendered from the 3D scene, preserving the initial counts, rough proportions and composition from the input image: a large chuck cropped at the left edge holds a horizontal uniform-diameter round bar with its right end overhanging; the lower-right triangular cutting plate is in its waiting position; a short drill-tip proxy is visible near the upper right.

A small gap remains between the tool tip and the lower edge of the free end. Preserve the original bar silhouette and clamping relationship. Do not form steps, a slender end, an annular groove or holes early, and do not create surface scratches or dark specks. Near the end of this segment, begin establishing spindle rotation, with the chuck and bar rotating together about their shared axis without lateral displacement.

### [00:01.500–00:02.500] Spindle rotation stabilizes; turning tool approaches the free end

The chuck and bar enter sustained rotation, keeping the original-bar state region unchanged. Even if the rotation of the smooth cylinder is not visually obvious, it must have actual evaluated animation, with the coarse chuck clamping blocks moving with the spindle. Do not add textures to emphasize rotation, and do not prematurely mark the entire bar as finished.

The lower-right tool approaches the lower edge of the free end and rises slightly, establishing cutting contact at the tool tip. The holder remains below and to the right of the workpiece, and the cutting plate and holder retain their identities. A small number of coarse chips begin forming near the contact point.

### [00:02.500–00:04.300] Work the right-end edge; chip production becomes more evident

The triangular cutting plate performs continuous short-stroke cutting near the free end, adjusting its tip upward from the lower end edge while the bar remains essentially uniform in diameter overall. The end silhouette gradually becomes neat, and a local machining-state boundary appears with contact.

Chip proxies scatter intermittently, with some falling onto the insert and holder. A small number of opaque droplet proxies may appear; do not create wet, shiny beads. Do not let a long machined section cover half the bar during this segment, and do not have the camera follow the tool tip.

### [00:04.300–00:05.900] The first rough-machined cylindrical section forms from right to left

The turning tool feeds leftward from the free end along the lower edge of the bar. The newly machined region expands leftward from the right end, gradually reaching approximately one-fifth of the visible bar length. Its diameter is slightly smaller than the original bar, forming a clear shoulder face between the original bar and machined section.

Express the newly cut surface through a continuous cylindrical silhouette and a rough-machining-state auxiliary color. Do not create dense shallow turning marks, fine helical grooves or fine silver-and-black lines. The tool tip remains near the material-removal boundary, and chips are emitted from the contact. At the end of this segment, the tool retracts slightly to the right to leave room for the next cut, while the formed machined section remains.

### [00:05.900–00:08.900] Multiple feeds establish a medium-diameter step at the right end

The turning tool repeatedly feeds and briefly withdraws within the right-side machined section, advancing leftward after each renewed contact. While the shoulder position at the left original-bar section remains broadly stable, progressively reduce the diameter of the right portion of the machined section.

The right end gradually changes from a single machined cylinder into a combination of a thicker machined section and a thinner end section. The step position shifts leftward, and the end-section diameter decreases to a little over half that of the original bar. All sections remain not yet finish-turned, rather than jumping to the final silhouette at once.

As the tool extends inward, more of the thick lower-right toolpost body is exposed, and its prominent raised coarse block enters the foreground. Preserve its existing occlusion extent without creating fastener details. Chip production increases during cutting and decreases during withdrawal. The workpiece root and overall free-end position must not jump.

### [00:08.900–00:11.900] Continue diameter reduction and complete the preliminary slender end

The turning tool continues cutting back and forth on the right portion, alternating leftward feed with rightward reset. A shorter medium-diameter shoulder and a longer, thinner end gradually become clear. The thinnest end diameter decreases to a little over one-third that of the original bar. Keep the end a flush cylinder, not a pointed cone.

Maintain clear shoulder faces between diameter sections. Surfaces remain not yet finish-turned; do not add fine turning marks. Local short bent-rod chips form and detach, while chips already deposited on the holder remain. Near the end of this segment, the turning tool retracts rightward out of contact, briefly exposing the complete original bar and preliminary stepped end.

### [00:11.900–00:13.900] Turning tool moves substantially leftward to establish a longer main machined section

The turning tool reestablishes contact at the boundary between the original bar and right-side machined region, then advances rapidly and continuously leftward along the bar, with the material-removal boundary following the tip. The larger-diameter rough-machined cylinder extends from the existing machined region toward the chuck, reducing the original-bar section to near its final retained length.

By the end of this segment, the long main machined section is approximately equal in length to the remaining original-bar section and slightly smaller in diameter than the original bar. The short shoulder and slender end remain connected on its right. The turning tool stops near the left starting point of the long machined section, maintaining clearance from the chuck and avoiding the clamping blocks.

The thick toolpost occupies more of the lower-right foreground, partially occluding the area below the workpiece. The upper drill-tip proxy changes its exposed position leftward with the toolpost repositioning, never touching the bar. Do not interpret this positional change as camera translation.

### [00:13.900–00:17.800] Finish-turn rightward along the long main section, progressively expanding the completed state

The turning tool travels continuously rightward along the underside of the long machined section from its left end. The not-yet-finish-turned region to the right of the tool tip retains its rough-machined state, while the region to the left that the tip has passed progressively transitions to the finish-turned state. The state boundary advances rightward with the tool until it covers the long main section.

Use locally advancing matte state-color blocks to express the original text's process of progressively turning fine marks smooth, preserving the continuous machining sequence. Do not create fine marks, mirror-bright surfaces or long strip reflections, and do not change the entire section's color simultaneously. The main section retains its clear cylindrical silhouette and existing diameter, without overall scaling as part of the state change.

The thick foreground toolpost moves rightward in sync with the turning tool, gradually reducing its occlusion. Chip production is lower than during the earlier rough machining, while existing chips on the insert and holder remain visible.

### [00:17.800–00:20.800] Finish the short shoulder and slender end in sequence

The long main section has reached the finish-turned state. The turning tool continues rightward, working first on the short medium-diameter shoulder and then on the thinner end cylinder. The completed state of these regions expands continuously from left to right.

Complete the shoulder first, followed by the slender end. A narrow not-yet-finish-turned state region may remain briefly near the tool tip; do not create dense fine-mark bands. Finally, form a stable combination of the original-bar section, long main machined section, short medium-diameter shoulder and slender end. Step edges remain clear without exaggeration, and the bar center and end positions remain essentially unchanged.

### [00:20.800–00:21.600] Turning tool retracts rightward, revealing the completed stepped silhouette

The triangular cutting plate disengages from contact, and the tool and thick toolpost retract rightward out of frame without passing through the slender end. Scattered chips gradually diminish, while the workpiece continues rotating in the chuck.

Briefly provide a clear view of the complete stepped structure in its finish-turned state, with a stable boundary between the original-bar and machined regions. Do not move the camera closer or add transition effects.

### [00:21.600–00:22.300] Toolpost repositions; upper and lower tools enter near the end

The new toolpost position enters from the right: an upper tool block with a triangular cutting plate and clamping placeholder block appears, together with a lower rectangular narrow-grooving tool block carrying a larger accumulation of coarse chips on its top surface. They sit above and below the slender end, without adding a third independent cutting tool.

The lower tool's narrow cutting end approaches the lower edge near the slender tip, while the upper tool block remains above it and the workpiece end remains clearly readable. The change is achieved through machine toolpost repositioning; the chuck center, workpiece position and camera do not move.

### [00:22.300–00:24.100] Cut a narrow annular groove near the slender tip

The lower narrow tool establishes radial cutting contact near the tip of the slender end, gradually forming an actual narrow annular recess and leaving a small thin end ring on the right. The groove occupies only a small part of the slender-end length. Do not sever the workpiece or let the end ring fly away.

Short bent rods and small chip clusters gather, fall and scatter near the cutting point, while the top surface of the lower tool block continues to catch chips. The upper tool block remains visible but does not cut simultaneously. After the groove forms, the tool withdraws slightly, leaving the workpiece silhouette stable.

### [00:24.100–00:25.500] Grooving tool retracts, clearing the end-face drilling passage

The upper and lower tool blocks move away to the right with the toolpost, exposing the readable stepped workpiece and narrow terminal annular groove. Maintain fixed clamping and rotation without regenerating removed material.

Clear the space in front of the end-face center to leave a straight entry passage for the horizontal drill. Do not add an upper drill-tip hole-entry process. Subsequently, that tool appears only partially along the upper edge and still belongs to the same machine toolpost.

### [00:25.500–00:26.300] Horizontal drill aligns from the right and enters the end face

The cylindrical shaft and coarse conical tip of `silver_drill` enter horizontally leftward from the right side of the frame. The tip aligns precisely with the center of the slender end face, first approaching, then establishing drilling contact and feeding slowly. Express the drill through its axis, shaft diameter, tip position and contact relationship, without creating fine helical flutes, twisting margins or reflective stripes.

Parts of `gold_drill` and its clamping block may appear near the upper-right edge. Part of another, thicker drill appears at the lower-right edge without contacting the workpiece. The end-face hole entrance forms with drill-tip contact and feed, centered and sized to match the drill. Do not show an off-center or oversized hole in advance.

### [00:26.300–00:30.000] Continue drilling with intermittent chip generation and a silent ending

The horizontal drill remains centered and gradually enters the slender end through slow feed. The workpiece continues rotating, with plausible relative cutting motion between drill and workpiece, not locked to the same rotational speed. The region entered by the drill tip must have corresponding material-removal space; do not merely pass the drill shaft into an intact solid workpiece.

A small number of short bent rods and small chip clusters continue to form around the hole opening and drill tip. Some gather near the entrance, then detach or are flung away and are replaced by new chips. A small number of downward-moving opaque droplet-like blocks or short rods appear intermittently, in moderate quantities that do not obscure contact between the slender end and drill. Near the ending, the chip clump may briefly grow before decreasing; do not retain the same static chip clump through the last frame.

End with the fixed close-up: the left chuck and original-bar root section remain present; the central long main machined section, short shoulder, slender end and narrow annular groove remain intact; the horizontal drill on the right is still drilling into the end face; and the partial tools along the upper and lower edges and the foreground relationships remain stable. The final frame does not require complete drill retraction. Do not cut to a finished-product display shot. The entire video is silent, with no dialogue, music, sound effects or subtitles.

Output specification:
{"duration_seconds": 30.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 900}
