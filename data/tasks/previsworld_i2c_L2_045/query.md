CASE_ID: youtube_14DKlpMwC2U_i2v
Target level: L2

## 1. Target result

Independently complete an **L2 basic geometric proxy clay model video** of a close-up flower-opening time-lapse, including editable three-dimensional proxy models, continuous blooming deformation animation, simple matte materials, basic lighting, a fixed camera, necessary checks and repairs, a fully rendered video, and a replayable project. This render is the final video, with no subsequent video processing or appearance replacement stage.

There are no people in the scene. The branches and leaves of a plant surround two main flower bodies: the elongated bud above and slightly left of center gradually opens into a new flower; the already open flower on the right remains present. At the end, the two flowers are arranged diagonally side by side, with the new flower higher and farther left, overlapping the upper-left portion of the right flower. The entire video is a continuous single shot from a fixed camera position.

Represent the subject with a combination of boxes, ellipsoids, cylinders, cones, thin plates, and a small number of deformable coarse surfaces. Preserve entity counts, coarse proportions, supporting connections, front-to-back occlusion, blooming stages, and relationships to the camera, without pursuing hibiscus-specific detailed contours or the appearance of the particular specimen. Do not restore fine veins, serrations, shallow folds, finely curled edges, fine surface markings, anther stalks, tiny stigma shapes, or decoration for the sake of the close-up, recognizability, attractiveness, or making it "look more like the real thing."

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, preserve, or compare against those materials. The input image constrains the subject, entity counts, geometric proportions, relative positions, poses, and initial composition at 0 seconds; subsequent action, photography, and timing are specified by this query. Representation granularity and appearance must follow the L2 requirements of this query; do not use the input image to restore removed colors, textures, materials, lighting, or fine geometry. The first frame and all subsequent frames must be actually rendered from the three-dimensional scene. The input image must not be used as a texture, background, projection, or compositing input, or packaged into the project.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional frames in the final video and the delivered project must use Cycles, with no Workbench or EEVEE preview frames mixed in. Use only simple matte materials, stable auxiliary colors, and basic lighting to distinguish forms and persistent identities. Auxiliary colors must be assigned to the Base Color of materials that actually participate in Cycles rendering, not merely set as viewport display colors. There is no need to reproduce the original flower colors, leaf colors, radial color regions, translucent light response, waxy reflections, realistic exposure, depth of field, or motion blur.

The final output is **1280x720, one hundred percent output scale, constant 30 fps, 18 seconds, 540 frames**, with the project using frames 1 through 540. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid output frame range. The start time of the final frame is 17.967 seconds, and the required ending state must be reached at frame 540. Do not change the overall playback speed, stretch the duration, or merely modify the encoded frame rate.

There is no text to add in this case. Ignore unrelated overlays such as platform watermarks, account names, added subtitles, scrolling comments, and stickers; do not model, texture, or composite them, or replace them with blank strips or color blocks. The black outer margins of the input image are part of the initial composition and must be preserved; do not treat them as entities on the plant or background. Ignore sound, do not infer additional visual facts from sound, and do not create dialogue, music, or sound effects. The final video must have no audio track.

Use only procedural geometry, simple materials, basic lighting, and general-purpose tools. Do not search for, download, or obtain through generation services any external models, textures, materials, HDRIs, environment maps, videos, or supplementary visual references, nor obtain them indirectly through webpage screenshots or caches. Scripts, projects, caches, previews, and check records generated during production of this case are allowed; save any necessary self-created resources with the project and record their sources.

## 2. Reference roles

The input image governs only the entities, coarse geometry, and projection relationships in the first frame; the text governs persistent scene facts, the complete blooming process, and production requirements. Reconstruct these relationships with actual three-dimensional coarse proxies, not with an image of the entire plant in front of the camera, a whole-flower image card, or overall scaling. Petals and leaves may use coarse thin surfaces with a little thickness, but they must occupy the correct three-dimensional positions and provide actual occlusion. Unseen backsides require only necessary coarse geometric continuation; do not invent a room, flowerpot, new groups of branches, or key hidden structures.

If the execution environment provides Blender MCP (service name blender), you may use get_scene_info to query the scene, execute_blender_code to create or modify the scene, animation, materials, and camera, and get_viewport_screenshot to obtain auxiliary viewport screenshots. Full names, prefixes, and parameters are subject to their runtime definitions. You may also use Blender CLI and FFmpeg for modeling, rendering, encoding, and checking; connect only to this case's project and do not inspect other cases.

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete clay model video actually rendered through Cycles from the final delivered project, H.264 encoded, with yuv420p pixel format and no audio track, meeting this case's dimensions, frame rate, and frame count.
- `scene.blend`: A reopenable project preserving the final proxy models, blooming animation, simple materials, basic lighting, camera, and necessary self-created resources and caches, avoiding dependence on temporary files that may disappear.
- `generated.py`: Complete Blender Python source code that can run independently and reconstruct the delivered scene, including the animation and necessary caches, and supports full rendering and encoding.
- `scene_manifest.json`: Valid JSON containing five main fields. SCENE_TITLE records the L2 scene title, SCENE_SUMMARY records a summary of the actual proxy scene and action, SHOT_PLAN records the shot time intervals and camera, ENTITY_MANIFEST records the correspondence between entities and actual object names in the project, and KEY_EVENTS records key event times and contact and support relationships. Entity descriptions should use coarse proxies and event-essential parts, without requiring removed appearance fields. The five fields must match the final project and video; do not enter unverified conclusions that "checks passed," or add separate appearance attachments.

The background, stems and leaves, closed small buds, new flower, and old flower on the right must have stable identities. An entity may consist of multiple actual geometric parts. The five petals, style, and simplified flower-center end parts of each flower must always belong to that same flower; do not replace identities or generate another flower out of nowhere during unfolding. Merge the anther region and stigma region into separate small coarse blocks, without restoring dense tiny anthers, short stalks, or five detailed stigmas.

Place temporary frames, previews, logs, and check records in `/workspace/work/`. Choose the fastest effective method for each check's purpose:

- Use numerical checks and animation evaluation to confirm final specifications, animation bindings, stage states, and the connections of petal bases and flower stalks.
- Use the viewport, Workbench, or fast EEVEE previews to check coarse geometry, composition, margins, support, occlusion, and motion continuity.
- Use necessary Cycles sample renders from the final project to confirm simple matte materials, auxiliary colors, basic lighting, and form readability. Fast previews cannot replace confirmation of the final Cycles appearance, and the viewport cannot substitute for the final video; there is no need to rerender the entire video after every modification.

Record each check's purpose, inspected times, scene version, engine, resolution, key settings actually used, findings, and repairs; record numerical and visual checks separately. Retain the actual number of checks without setting a fixed upper limit, do not repeat checks that provide no new information, and do not calculate or verify hashes. Preview settings must be restorable, and preview frames must not be mixed into the final video. Blooming deformations and secondary motion must be saved, baked, or explicitly reconstructible from source code, not dependent solely on temporary callbacks in the current process; read evaluated results at multiple times to confirm that the animation actually takes effect.

Save `/workspace/work/render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Truthfully record the actual Blender version, final Cycles engine, dimensions, output scale, frame rate, frame count, duration, actual device and execution evidence, sources of self-created resources, random seeds, and actual limitations; items that are incomplete or unconfirmed must not be recorded as complete.

Restore Cycles and the correct final video settings before final saving and rendering. After completion, reopen `scene.blend` and verify the camera, animation, resources, and final settings of all final-video scenes, and fully decode `scene.mp4` to confirm 540 frames, constant frame rate, relative timestamps, 18 seconds of duration, correct codec and pixel format, and no audio track, unrelated overlays, or preview frames from other engines. Confirm through actual render records that the final video came from Cycles. Verify that the source code can reconstruct the scene independently and that the manifest corresponds to the actual objects, shot, and events. In the final report, provide only deliverable paths, actual technical results, check history, and limitations; do not request additional reference materials.

## 3. Must preserve

### Overall space and initial composition

Preserve the centered landscape active image and pure black margins on all sides from the input image: the active image occupies approximately three quarters of the output width and slightly more than three quarters of its height, with approximately one eighth of the width left on each side and nearly equal top and bottom margins. Do not crop away the black margins and enlarge the plant to fill the screen, or add text or decorative borders. The image within the active area must come from rendering the three-dimensional scene; the black margins are only a fixed compositional region, not new entities.

The active image is a frontal close-up at approximately flower height. The already open flower on the right is initially the largest flower body, with its entire flower face visible, positioned slightly right of center in the active image; its diameter occupies slightly more than one third of the active image width, and its face height occupies approximately two thirds of the active area height. The elongated bud to open is above and to its left, with its bottom close to the upper-left edge of the right flower; the bud's height is approximately two fifths of the right flower's diameter, and its width is approximately one third of the right flower's diameter. They are supported by different flower stalks, not two parts of the same corolla.

Branches and leaves mainly surround the lower half, both sides, and upper edge of the image. A relatively large area of negative space remains on the left, with scattered background gaps between petals and foliage. Represent the background with a simple matte plane or equivalent background without patterns or environmental detail, using basic light and shade to keep the subject readable, without reproducing the live-action background colors or lighting. Do not reconstruct a recognizable room. No people, animals, insects, containers, flowerpots, tabletops, or additional flowers may appear.

### Proxy for the new flower to open

The initial state is a slender, upright bud leaning slightly to the right. It is formed by five deformable coarse petal surfaces gathered and wrapped together lengthwise, narrowing toward the bottom, with the base connected to a simple support base and flower stalk. The tip is not a completely sealed solid cone: preserve a small opening and a few overlapping coarse petal tips, with the internal blocks initially mostly occluded.

Represent each petal with a small number of coarse surfaces connecting a narrow base to a broader outer section, preserving the persistent identities, coarse scales, and differing unfolding directions of all five petals. Once open, the upper petal is more upright, while the side and lower petals gradually turn outward to form an incompletely symmetrical flower face. Continuously express the transition through lengthwise wrapping, a deep cup, an open funnel, and a more spread-out flower face; do not rotate five rigid flat plates open simultaneously or substitute overall scaling of the entire flower.

Keep only macroscopic bending, inward curling, and outward turning that create cup depth, occlusion, and the unfolding action. Remove fine radial veins, fine folds, tiny wavy edges, translucency, and color divisions, and do not pile up large amounts of tiny geometry to restore a detailed surface.

Express the flower throat as a coarse recess formed by the petal bases; use a simple cylindrical rod for the style, a small coarse block for the anther region, and another coarse end block for the stigma region. These two types of end blocks serve only to become gradually exposed and move with the style; do not create individual tiny anthers, thin stalks, decorative strings of beads, or detailed stigmas. Initially, these parts are mostly hidden inside the gathered petal surfaces and gradually become exposed during opening; do not substitute temporary generation or abrupt visibility switching for the actual removal of occlusion. At the end, the style extends diagonally toward the upper right from the central recess at lower left, while also projecting toward the viewer.

### Proxy for the already open flower on the right

From the start, this is an open flower body formed by five broad coarse petal surfaces. Preserve the coarse relationships of a taller, broader upper petal, an unfolded right outer section, a longer lower petal, and overlapping left petals, as well as necessary gaps between petals. The petal bases narrow toward the center into a shallow funnel, while the outer sections spread out; retain only overall bending, without dense fine markings, shallow folds, or detailed edges.

Preserve a coarse central recess, a style rod, and two simplified end blocks, following the same simplification rules as the new flower. The old flower's style initially projects diagonally toward the upper left and forward from the center, unlike the new flower's upper-right-pointing style at the end. The two flowers' styles must not be merged into one or swap ownership.

The old flower remains open throughout, without closing, shedding petals, or significantly wilting. In the later part, allow only very slight macroscopic spreading and drooping of the lower edge; its flower stalk and supporting branch must not move as a whole. Remove the original text's requirement for lighter coloring, which concerns appearance only. As the new flower unfolds, the old flower's upper-left portion is gradually occluded, but its right and lower petals and center remain readable.

### Proxies for closed small buds and branches

In addition to the elongated bud to open and the flower on the right, preserve four distinct small buds and one partially visible shoot tip:

- A larger elongated oval bud at the upper left.
- A smaller bud around the middle of the left side.
- A more prominent pointed oval bud near the right edge.
- Another smaller bud below and to its left.
- A partially exposed shoot tip among the upper-right leaves; preserve only the visible small block silhouette, without expanding it into a conspicuous additional complete bud.

These small buds remain closed throughout, represented by differently sized ellipsoids or combinations of ellipsoids and short cones. Remove longitudinal ridges, seams, finely pointed sepals, and bracts; any necessary support base may be merged into a single connecting block.

Use a small number of cylindrical rods of appropriate thickness for the branches, preserving directions, branching positions, support, and occlusion:

- The main branch on the left runs diagonally from below toward the upper left to support two small buds, while another branch runs diagonally toward the upper right to support the new flower.
- A short branch extends toward the upper left in the lower portion, ending in a simple cross-section without surface details.
- A nearly vertical stem stands farther back, partially hidden by leaves.
- A thin branch on the right enters diagonally from the lower right toward the upper left behind the flowers and leaves, supporting the right-side buds and leaves.

All flowers, buds, and leaves must connect to branches through simple support bases, flower stalks, or leaf stalks, without floating, penetrating through, or detaching from their connections. Remove uneven branch surface textures, detailed node shapes, and material differences.

### Leaf proxies and front-to-back layering

Represent the main leaves with oval thin plates or a small number of coarsely curved surfaces. Preserve the following placements and occlusions: the large leaf behind the bud at middle left, the broad lower-left leaf cropped by the image edge, the leaves below the two flowers and behind the new flower's stalk, the broad leaf below the right flower, and partial leaves on the right and along the upper edge. The lower-center leaves remain spread diagonally toward the upper right, and some leaves on the right continue beyond the active image.

Preserve the coarse sizes, orientations, cropping, and front-to-back relationships of the main leaves from the input image. Distant leaves that are not individually important may be merged into a small number of background foliage blocks, but do not merge all leaves into one mass or alter the placements, background gaps, or occlusion extents described above. Each main thin plate may have different coarse proportions and overall curvature, without restoring detailed individual leaf shapes.

Remove serrated leaf edges, fine waviness, midribs, secondary veins, undulations along veins, leaf-color gradients, and waxy reflections. Use stable auxiliary grayscale values or simple auxiliary colors and basic light and shade to distinguish front-to-back layers, without erasing the main leaves through depth-of-field blur.

## 4. Allowed reconstruction

You may choose simple meshes, coarse surfaces, shape keys, bones, or other editable deformation methods to implement the continuous L2 petal transition from gathered to unfolded. Thin surfaces need only simple thickness sufficient to read their orientation and occlusion; plant tissue thickness, realistically soft materials, and detailed simulation are not required.

The core of the blooming action is the continued connection of the five petal bases, gradual unrolling of the upper portions, outward turning of the outer sections, and spreading of the flower face, with slight differences in timing among the petals. A small number of control points may be used to express macroscopic curvature changes, but dense local deformations must not be used to restore fine folds, finely curled edges, or natural textures.

The style gradually becomes exposed and extends outward as the flower opens; the coarse blocks representing the anther and stigma regions remain connected and move with it, without drifting away from the style. Very slight flower-stalk bending and secondary petal loosening are allowed, but do not sway, translate, or rotate the entire plant, or add a performance of wind-blown branches and leaves.

Once unfolded, the new flower's diameter is slightly smaller than the old flower's, approximately four fifths to ninety percent of it, and its position remains higher and farther left. Its right petals are in front of the old flower's upper-left petals, creating actual front-to-back occlusion. The two flowers must not interpenetrate into a shared flower face, and the old flower must not be moved aside to avoid occlusion.

The camera remains fixed throughout, approximately level with the flowers, in a frontal close-up, preserving the input image's perspective, shooting distance, active-image margins, and subject positions. There is no dolly in, dolly out, tracking, panning, tilting, orbiting, zooming, cutting, transition, or digital reframing. Any increase in the projected size of the flower face must come from petal spreading, not camera movement or overall scaling.

Use basic lighting to keep coarse volumes, the central recess, and front-to-back occlusion readable. Lighting and materials remain stable throughout, with no flicker, moving light sources, lens flares, or motion trails. Realistic reflection, refraction, subsurface scattering, complex textures, volumetric effects, and detailed fluid or cloth simulation are not needed.

## 5. Shot plan and sound requirements

The following segments are continuous actions within the same fixed shot, not cuts. Preserve the same background, branches and leaves, small buds, and old flower on the right throughout; no new subjects enter and no existing subjects leave. All stages must respect the L2 coarse-proxy boundaries, without using tiny surface details to express change.

### [00:00.000–00:01.667] The elongated bud remains tightly wrapped as its tip slowly begins to loosen

The first frame must be actually rendered from the three-dimensional scene, preserving the entities, proportions, positions, poses, and initial composition of the elongated upper-left bud and fully open flower on the right in the input image, without reproducing the original image's colors, textures, or optical appearance.

The new flower's base remains tightly wrapped, while the tip already has a small opening and overlapping coarse petal tips. Change is very slow: first let the coarsely curved portions at the tip turn slightly outward and the opening widen a little, while the lower bud silhouette remains almost unchanged. The right flower remains fully open, its style projecting toward the upper left. Branches, leaves, and closed small buds remain stable, with no changes to the camera or basic lighting.

### [00:01.667–00:04.500] Petal surfaces separate at the tip, gradually revealing the style's end

Continue seamlessly from the preceding segment. Several gathered petal surfaces in the new flower's upper portion gradually pull apart, making the narrow, elongated silhouette slightly wider, while the small slit at the top develops into an irregular coarse opening. The inner sides of the petal surfaces gradually become visible, and the coarse end block representing the stigma region first appears within the opening; the main body remains a tight cup, narrow at the bottom and open at the top, and must not prematurely spread into a flat corolla.

The support base continues to support the flower base, and the flower stalk remains essentially still. The new flower's right petal surfaces approach the old flower's upper-left edge, beginning to create slight front-to-back occlusion. The old flower has only very slight macroscopic loosening of its petal surfaces, with no noticeable change in position.

### [00:04.500–00:08.000] Petals turn outward to form a half-open, cup-shaped corolla

The new flower's upper and side petals continue separating, with greater outward turning of their coarse outer sections, while the front-lower portion retains obvious macroscopic inward curling. The corolla changes from a slender bud into a wider, deeper cup structure, with the five petals' different directions becoming gradually distinguishable; the five petals must not spread simultaneously at a uniform rate into a regular star shape.

The style's end becomes clearer, and the coarse block below it representing the anther region gradually appears. Part of the center remains hidden by gathered petal surfaces, while the coarse recess gradually becomes visible. The upper petal spreads upward, the right petal turns outward to the right, and the lower petal surfaces loosen forward and downward, forming continuous local deformation. The widening of the new flower's projection comes from unfolding, with no jumping at the flower-stalk support. The area of the old flower's upper-left edge occluded by the new flower slowly increases.

### [00:08.000–00:12.000] The flower face expands, the style extends, and the central recess appears

The new flower continues expanding from a deep cup toward an open funnel. The upper petal lengthens further and lifts open, the side petals become broader, and the lower petal gradually turns outward from its inward curl, preserving asymmetric macroscopic bending without restoring finely curled edges or folds in the petal surfaces. The central recess and the convergence of the petal bases gradually become clear, without radial color regions or fine markings.

The style gradually extends forward and toward the upper right, with both types of coarse end blocks remaining connected and moving continuously with it. The new flower's unfolded right petals clearly overlap in front of the old flower's upper-left portion, but must not hide the old flower's entire center. The old flower's right and lower portions remain fully readable, with only slight spreading of its petal surfaces. The camera, basic lighting, and materials do not change.

### [00:12.000–00:15.000] The new flower approaches full bloom as remaining macroscopic inward curls continue to loosen

The new flower does not suddenly finish at the segment boundary, but continues to unfold slowly. Remaining coarse inward curls on the left and below spread outward, and the upper petal becomes broader, forming a more complete but still asymmetric five-petal flower face. The flower face gradually turns more toward the viewer from its previously more upright cup opening, with the central recess and upper-right-pointing style clearly visible.

The flowers form a diagonal pairing, with the new flower at upper left and the old flower at lower right. The new flower's foreground right petal overlaps the old flower's upper-left petal, with continuous occlusion relationships. The old flower's lower edge droops slightly, without appearing clearly wilted, and this stage must not be expressed through color changes. Leaves and small buds retain their original positions and closed states.

### [00:15.000–00:18.000] The new flower completes its spread, ending with the two flowers diagonally side by side

Continue the final small part of the new flower's opening, with the outer petal sections relaxing slowly and local macroscopic inward curls diminishing, while retaining differing unfolding directions and adding no fine wavy edges or shallow folds. At the end, the new flower faces the viewer, and its central recess, style rod, and the two coarse end regions connected to it are readable; its upper petal is taller, while the side and lower petals form an open flower face slightly smaller than the old flower's.

The old flower remains at the lower right, its upper-left portion overlapped by the new flower, while its right and lower petals remain clear, independent silhouettes, and each flower's center and style retain distinguishable identities. The final changes slow down, reaching the final state at frame 540, and the fixed composition ends without a fade-out or change of image. Remain silent throughout, with no music, dialogue, sound effects, or subtitles.

Output specification:
{"duration_seconds": 18.0, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 540}
