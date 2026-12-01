# CASE_ID: youtube_uWi2mvrBRtY_i2v

## 1. Target result

Independently produce a landscape hamburger assembly animation targeting **L3 detailed geometry clay model**: no people appear; the central hamburger closes on wrapping paper on a tabletop, with the suspended lettuce and sauce landing on the fried chicken first, followed by the sesame top bun descending and pressing the layers together. Breading crumbs slowly scatter around it, and four groups of food at the frame edges move outward and exit. Preserve the specific ingredient contours, thin sheets, curled edges, folds, interlayer gaps, contact, and continuous compression. Use simple matte materials, stable auxiliary colors, and basic lighting to make the geometry readable. Do not reproduce photorealistic food materials, original-color textures, or commercial photography effects, and do not simplify the ingredients into basic geometric proxies. This production render is the final video; there is no subsequent video-processing stage to supply missing content.

The implementer receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet, and must not request to view, retain, or compare against those materials. The input image constrains the subjects, entity count, geometric proportions, relative positions, poses, and starting composition at second 0; subsequent action, photography, and timing are specified here. Representation granularity and appearance must follow the L3 requirements in this document. Do not use the input image to restore colors, textures, materials, or lighting removed at this level. All output frames, including the first frame, must be actually rendered from a three-dimensional scene. Do not use the input image as a texture, background, projection, compositing input, or package it into the project.

Use **Blender 4.5.3 LTS** to create editable models, simple materials, basic lighting, camera, animation, and necessary repairs. **Rendering and final export of the clay model video must use the Cycles engine**; all three-dimensional scenes in the final video and the delivered project must use Cycles.

The final video must be **1280x720, at one hundred percent output scale, constant 30 frames per second, frames 1 through 94, totaling 94 frames**. The target video track duration is **3.13 seconds**, the encoded duration after sampling 94 frames is **3.133333 seconds**, and the last frame starts at **3.100 seconds**. Frame 1 corresponds to zero seconds, and time t corresponds to frame round(t x 30)+1, clamped to the valid frame range; the final state must be reached at frame 94. Do not change the overall speed, stretch the animation, or alter the action rhythm by relabeling the encoding frame rate.

Ignore the promotional headline floating in front of the food, corner logos, certification graphics, and other unrelated overlays in the input image. Do not model, texture, or composite them, or replace them with blank strips or color blocks. Preserve the wrapping paper itself and its folded structure, but remove its red and black printing, ordinary text, and decorative strokes without adding a separate covering layer. Do not reproduce other ordinary brand text, trademarks, or product labels. Ignore sound; do not infer additional visual facts from an audio track, and do not create dialogue, music, or sound effects. The final `scene.mp4` must have no audio track and no added subtitles.

Use only procedural geometry, simple materials, and general-purpose tools. Do not read other cases or additional visual references, or call external asset search, download, or generation services. Downloading or indirectly obtaining models, color maps, normal maps, roughness maps, displacement maps, HDRIs, environment maps, or textured material packs from the internet is prohibited. Scripts, projects, procedural resources, and inspection records created during production of this case may be used; save necessary self-made resources and caches with the project.

## 2. Reference roles

### Roles of the input image and text

Use the input image to establish the geometric proportions and contours of the starting image, especially the broad, irregular central fried chicken, the narrower bottom bun, the suspended lettuce and top bun, the four groups of side food cropped by the frame edges, the tabletop wrapping paper, and the curtain folds. Do not treat promotional overlays as entities or add new ingredients in hidden areas because of their occlusion.

This document determines subsequent action, contact order, and L3 geometric representation. Close and continue object backs only in a reasonable manner consistent with the visible contours; do not add hidden mechanisms, extra spaces, intermediate layers, or new subjects. If production is handed over, continue using only the same query, the sole input image, and the records generated for this case.

### Tools and checks

If the execution environment provides Blender MCP, with the service name blender, `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots. Full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Operate only on this case's scene; do not inspect other concurrent cases.

Choose the fastest effective method for each inspection purpose: first use numerical checks and animation evaluation to verify dimensions, frame count, the camera's fixed state, whether animation actually takes effect, and support contact relationships. Use the viewport, Workbench, or quick EEVEE previews to inspect contours, composition, occlusion, action, and exits. Finally, use necessary representative Cycles frames to confirm simple matte materials, auxiliary colors, basic lighting, and geometric readability. Quick previews cannot replace the official Cycles final video, nor can they support a claim that the final clay model appearance has been confirmed. After a focused repair pass, recheck the affected parts; the entire video need not be rerendered after every adjustment.

Checks must cover the initial separated state, lettuce settling, top bun contact and compression, the underside revealed as the fried chicken tilts, side food exits, and the final assembled product. Inspect breading flakes, leaf edges, sauce boundaries, and sesame seeds at a resolution sufficient to recognize them, confirming there are no intersections, unsupported floating parts, or abrupt deformations. Save previews and official renders separately; preview frames must not enter the official video. Restore Cycles and all official specifications in this document before final saving and rendering.

### Deliverables and truthful records

Deliver the following four items in `/workspace/exports/`:

- `generated.py`: complete Blender Python source code that can run independently and reconstruct the delivered scene, including geometry, animation, simple materials, basic lighting, camera, and the organization required for rendering and encoding.
- `scene.blend`: the final project, which can be reopened and replayed, preserving the final animation, all official materials, lights, camera, self-made resources, and necessary caches, without dependence on temporary files that will disappear.
- `scene.mp4`: the complete clay model animation actually rendered from the delivered project using Cycles, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the title; `SCENE_SUMMARY` records a summary of the actual clay model scene and main actions; `SHOT_PLAN` records the shot time intervals and actual camera; `ENTITY_MANIFEST` maps stable entity identities to actual object names in the project; `KEY_EVENTS` records key event times and contact and support relationships. Describe the actual implementation. There is no requirement to record removed photorealistic materials or photographic effects. Do not enter unverified "passed" conclusions or substitute a checklist for actual inspection.

Place temporary frames, previews, and inspection records in `/workspace/work/`. Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json`. Record the purpose, time, version, engine, resolution, key quality settings, findings, and repairs for each actual inspection. Record numerical checks separately from visual inspections, do not inflate the number of checks, and do not compute or verify hashes.

Before completion, reopen the official project and verify the actual Blender version, Cycles, dimensions, output scale, frame rate, camera, and animation evaluation. Fully decode `scene.mp4` and check its 94 frames, constant frame rate, timestamps, duration, encoding, pixel format, and absence of an audio track, and use actual rendering records to confirm that no preview frames from other engines have been included. Verify that the source code can reconstruct the scene and that the manifest corresponds to the final implementation. The environment record must state the actual software, devices, rendering and encoding execution evidence, actual random seeds, and sources of self-made resources. Do not claim that a particular GPU participated in rendering based solely on saved device settings. The completion record must truthfully state the usage boundaries of this query and the sole input image, actual limitations, and unconfirmed items. Do not describe unfinished work as complete.

## 3. Must preserve

### Scene, composition, and camera

There must be no people and no hands throughout the video, only food, paper, tabletop, curtain, and flying crumbs. Maintain a single continuous shot with a fixed camera: no cuts, push-ins, lateral moves, orbits, or zooms. The camera position is close to the height of the food on the table, slightly low, allowing the front side of the bottom bun and the underside of the suspended top bun to be seen. As the top bun descends, its dome and sesame seeds gradually enter the frame completely. Ingredient convergence and changes in visible size must result from actual three-dimensional movement, not image scaling.

The central product sits in the lower middle of the frame. The widest fried chicken spans slightly more than about half the frame width and is clearly wider than both bun halves; the bottom bun occupies about one third of the frame width. Initially, the bottom bun, cheese, and fried chicken already form the lower stack, the lettuce is suspended above the fried chicken, and the top bun is suspended higher with its upper portion cropped by the top edge of the frame. There are clear air gaps between the lettuce and fried chicken and between the top bun and lettuce. At the end, the complete hamburger remains centered, the bottom bun is supported by the wrapping paper and tabletop, and the fried chicken extends beyond the bread on both sides. It must not be compressed into a standard, uniformly sized circular hamburger.

The background is a vertically folded curtain filling the frame. Preserve continuous ridges and deep grooves of varying widths, using actual curved surfaces to create depth rather than a flat gradient. Use a uniform, low-saturation neutral matte auxiliary color for the curtain. Do not reconstruct the original dark reddish-brown and copper-orange palette or the central golden bright band, and do not add background furniture or other set dressing.

The tabletop occupies only a relatively narrow strip at the bottom of the frame and remains fixed, without moving with the camera or ingredients. Preserve the flat support surface and contact relationships between the paper, bread, fallen crumbs, and tabletop. Use a light neutral matte material without wood grain.

Use stable, basic area lighting to make curved surfaces, leaves, thin sheets, and interlayer gaps readable; simple contact shadows may assist in expressing support. Distinguish the central ingredients, frame-edge food, and curtain through actual spatial depth, cropping, and occlusion. Depth-of-field blur, oily highlights, translucency, warm commercial lighting, and reproduction of the source image's shadows are not required. Do not use motion blur to conceal geometry. Convey the slow-motion feel through animation speed, rotation, and flexible follow-through.

Auxiliary colors are only for distinguishing identities and layers: use a light neutral color for the bread, a darker neutral auxiliary color for the fried chicken, low-saturation green for the lettuce, distinguishable light auxiliary colors for the cheese and sauce, near-white for the wrapping paper, and a neutral color with a different lightness from the foreground for the curtain. All auxiliary colors must be set in the Base Color of materials actually used for Cycles rendering, not only as viewport display colors. Do not restore exact food coloration or fine surface color mottling.

### Central hamburger and fixed support

- **Bottom bun**: a low, horizontally oval soft bun with rounded but not mechanically regular edges. Preserve its main side curvature and slightly irregular outline. Remove fine pores, baking color variation, and microsurface unevenness. Its bottom remains against the wrapping paper throughout, with no lateral displacement.
- **Cheese slice**: a thin sheet between the bottom bun and fried chicken, extending horizontally beyond the edge of the bottom bun, forming a drooping pointed corner at the front, with a slightly raised and curled thin edge on the right. Preserve actual thinness, bending, and conformity under pressure; its thickness must be far less than the fried chicken's, and it must not become a thick pad. It essentially stays on the bottom bun and may conform subtly as the layers above compress, but must not detach and fly away. Use a simple matte material for its surface.
- **Fried chicken**: one whole, horizontally broad, thick chicken fillet with an asymmetric contour, extending beyond the bread on both sides, with a rounder, thicker bulge on the right and a more broken, shallower edge on the left. Construct the breading from irregular curled sheets, crisp flakes, raised clumps, and intervening crevices at multiple scales. Preserve raised flakes, folded corners, thickness variation, and local overlaps; do not replace it with a uniformly noisy sphere, a smooth patty, or a pile of regular pebbles. Dense microgranules that do not affect the contour may be simplified. Remove fine surface powder, tiny leaf-like specks, and oily sheen. On the underside, preserve the geometric boundary between the fillet interior and outer crust wherever visible, distinguishing it with a light auxiliary color if necessary, without adding a separate meat patty or other intermediate layers. During the action, the chicken slowly tilts with its right side rising to expose the lower edge, then settles back into contact. It remains above the central bottom bun throughout and does not exit laterally.
- **Lettuce and sauce**: a broad, loose cluster of leaves, slightly wider than the top bun. Preserve thin leaves, the relief of main veins, wavy folds, irregular curled edges, and drooping front leaf lobes. Do not make it a flat circular sheet or uniformly repeated frill, and do not create dense leaf-vein detail or realistic translucency. Represent the sauce as several broad patches and short strips of thin layers attached to the leaf surfaces, forming small rounded drooping drops in leaf grooves and along the front edge. Preserve thickness, conformity, and boundaries; wet reflections or tiny dark specks are not required. The sauce descends and deforms with the leaves; do not generate an independently pouring sauce stream.
- **Top bun**: a rounded, slightly flattened domed bun, close to the bottom bun in width and far narrower than the fried chicken's horizontal span. Preserve the dome, the geometric boundary of the shallow band around the side edge, and the cut underside. Express it with a simple matte material, without reconstructing baking marks, fine pores, or soft glossy reflections. Scatter many elongated, volumetric sesame seeds across the top, with irregular directions and density. Preserve recognizable shapes and attachment, rather than a uniform pattern of white dots. Its identity, volume, and thickness remain continuous during descent; it must not suddenly change from a thin sheet into thick bread.
- **Wrapping paper**: a thin sheet of food wrapping paper spread horizontally beneath the bottom bun, extending far to both sides, with upturned folded corners on the left and front edge and the right side spreading toward the frame edge. Preserve thin edges, major folds, and paper-surface undulations. Remove printed text and decorative color blocks without substituting a covering sheet. The paper and tabletop remain fixed throughout; the paper must not noticeably flap as crumbs scatter.

### Food on both sides and flying particles

There are upper and lower partial food groups on each side, totaling four groups, all cropped supporting elements at the frame edges. Do not add other complete products. Preserve their depth distances from the central hamburger and their original layering; do not substitute blur for modeling.

The upper-left and upper-right groups are larger partial stacks of fried chicken, lettuce, and sauce, with cropped bread portions at the top. Preserve the irregular coarse-flake contour of the chicken, curled leaves along the upper edge, attached sauce, and curved bread surfaces. The lower-left and lower-right groups are partial half-buns close to the tabletop, with thin sheet layers along their upper edges. Use auxiliary colors corresponding to the same categories in the center; do not replace them with single-color spheres. Keep the upper and lower groups on each side separate; do not merge them into one enormous object.

Many breading crumbs, small flakes, and a few leaf fragments of varying sizes surround the hamburger. They are already airborne at the start, and fallen crumbs are also present on the tabletop and paper. Use visible irregular geometric particles and flakes, preserving differences in thickness, flipping, rotation, and spatial distribution. The finest powder may be simplified; microscopic particle realism is not required. Use a stable auxiliary color similar to the chicken for breading crumbs and the lettuce auxiliary color for leaf fragments. Do not make them regular dots, glowing stars, or paper confetti. More pronounced outward scattering occurs during compression, with residual particles on the right particularly visible. No fireworks, smoke, or additional liquid splashes may appear.

## 4. Allowed reconstruction

Meshes, surfaces, subdivision, geometry instances, shape keys, rigs, or physics simulations may be used to organize the scene and continuous action. Curvature, curled breading sheets, leaf folds, thin cheese edges, sauce drops, sesame seeds, paper folds, and deep curtain grooves must all be expressed through actual geometry. Textures, external video, or elaborate materials must not replace key structures.

The lettuce must express contact, settling, and compression through local bending, leaf-lobe folding, and secondary motion, not merely rigid translation of the entire cluster. Restrained soft compression of the bread and local shedding of chicken breading are allowed. These changes must serve clear food contact, without exaggerating the ingredients into rubber. Contact formation, support transfer, and settling must be continuous, without penetration, jumps, or sudden changes in ingredient scale.

The specific irregular shapes of small, indistinct particles may be designed freely, but retain the overall scale, distribution, and initial spatial relationships constrained by the input image. There is no need to design micropores, wood grain, fabric weave, dense leaf veins, or nonfunctional decoration. Hidden surfaces should only be reasonably closed and continued; do not expand uncertain areas into key structures.

Do not add plates, cutlery, drinks, egg layers, people, signs, or other new subjects. Do not change the central composition, ingredient stacking order, the lettuce settling before the top bun compresses it, or the directions in which the side food exits the frame. Simple matte materials and auxiliary colors are the definitive expression of the final video. Do not restore realistic reflection or refraction, oily appearance, subsurface scattering, volumetric effects, depth of field, or motion blur.

## 5. Shot plan and sound requirements

All segments below belong to the same continuous shot from a fixed camera position; adjacent segments are not cuts. There is no audio track throughout. Auxiliary colors, simple matte materials, and basic lighting remain stable across all segments.

### [00:00.000–00:00.500] Separated ingredients begin slowly closing together

Establish the three-dimensional composition of the first frame according to the input image, without reconstructing promotional overlays, wrapping paper printing, or removed surface appearance. The bottom bun, cheese, and broad fried chicken sit in the lower center of the frame, with thin paper spread horizontally beneath them. Lettuce with sauce is suspended above the fried chicken, some leaf lobes drooping downward. The top bun is higher, mainly showing its underside, with its upper portion still cropped by the frame edge.

The lettuce slowly descends as a whole, with subtle flexible movement along the leaf edges. The lowest lobes gradually approach and begin touching the top of the fried chicken. The top bun descends at the same time but still maintains a clear gap above the lettuce. The fried chicken begins a very slight tilt, with the right side rising a little; the bottom bun and paper do not move.

All four edge food groups remain visible and begin drifting outward on their respective sides; the upper groups also move slightly downward. Breading crumbs are already slowly falling and rotating in the air and must not suddenly appear only in the second half. Express movement through changes in particle thickness, orientation, and position, not flashes or trails.

### [00:00.500–00:01.100] Lettuce conforms to the fried chicken, and the top bun fully enters the frame

The drooping lettuce lobes establish contact first, followed by the main leaves gradually spreading onto the fried chicken. The leaf edges fold and unfold slightly while retaining loose spatial layering. The sauce deforms with the leaf surfaces, and the rounded sauce drops at the front remain attached.

The top bun continues descending, with its dome and three-dimensional sesame seeds gradually entering the frame completely. Its underside remains clearly visible, and the gap above the lettuce narrows. The right end of the fried chicken slowly rises, giving the thick fillet a slight right-high, left-low tilt and revealing part of the interior along the lower edge. Its central horizontal position remains unchanged, and the cheese stays on the bottom bun.

The upper food groups on the left and right continue exiting outward and slightly downward, while the two lower bread portions approach the left and right frame edges. The camera, basic lighting, and curtain geometry remain unchanged. Do not add focus shifts, changes in bright bands, or other substitute actions.

### [00:01.100–00:01.700] Lettuce settles, and the top bun contacts raised leaves

The lettuce is now supported by the fried chicken and no longer continues descending as a fully suspended cluster, retaining only slight leaf-lobe rebound and local conformity. The top bun continues slowly approaching, first touching several higher curled leaves and then gradually pressing their tops down. The visible gap between them decreases from large to small; there must be no direct penetration or sudden jump to a closed state.

The chicken fillet maintains its right-end-high pose. The front breading, inner lower edge, and thin cheese form readable layers and small local gaps. Compression from above releases more small breading crumbs from around the leaves and chicken, scattering them to both sides.

The lower supporting bread portions exit the frame. Only narrower cropped portions of the upper-left and upper-right food groups remain at the edges, still retaining visible ingredient layers. Do not add or merge instances.

### [00:01.700–00:02.300] Top bun presses the layers together, and breading crumbs scatter outward

The top bun lands on the lettuce, completing the main closing action. Under pressure, the leaves spread toward the front and sides, with curled edges still extending from beneath the top bun and sauce locally visible between leaves. The top bun does not pass through the lettuce or chicken; there is only restrained soft contact and slow settling.

The chicken's right-high tilt begins to diminish as it slowly settles toward the cheese and bottom bun. Closing sends small breading crumbs and larger crisp crust fragments outward from around the center, rotating and falling, with particles particularly noticeable in the upper right and on the right side, mixed with a few leaf fragments. Flake flipping and edge contours should be clear; do not substitute glow or motion blur.

Only small cropped contours of the upper-left and upper-right supporting groups remain against the frame edges. They must not move back toward the center.

### [00:02.300–00:02.800] Finished product gradually settles, and supporting food completes its exit

The complete hamburger continues settling by a very small amount. The chicken gradually returns to a more level horizontal pose and establishes more continuous support with the cheese below. Its front edge and right side still extend beyond the bread; it must not shrink into a regular circular patty during compression. The lettuce edges show brief, slight follow-through, and the top bun does not bounce substantially.

The last fragments of supporting food on the left and right exit the frame, leaving a clear relationship between the central finished product, paper surface, and curtain. Flying crumbs continue spreading on both sides of the hamburger, with some landing on the paper and tabletop. A visible cluster of particles remains moving in the air on the right.

Maintain the fixed camera and the same composition. Do not enlarge the finished product through a push-in, zoom, or subject scaling.

### [00:02.800–00:03.130] Central finished product display and residual crumb motion

The hamburger finishes settling in the center: the sesame top bun, lettuce and attached sauce, broad, thick, irregular fried chicken, thin cheese, and bottom bun form clearly readable layers. The top bun is centered, the chicken projects on both sides, the bottom bun firmly contacts the wrapping paper, and the paper remains spread on the tabletop. All side supporting food has left the frame. Do not add other products or signs.

The main ingredients retain only extremely slight settling follow-through, while crumbs continue naturally rotating, falling, and moving outward. Preserve readable final flying crumbs on the right rather than making all particles disappear simultaneously.

Frame 94 shows the complete, stable finished product, preserving curtain folds, ingredient thicknesses, and contact and support relationships, with simple matte materials and basic lighting making the geometry readable. Do not restore a warm golden bright band, oily reflections, or source-image shadows. No fade-out, cut to black, or text overlays.

Output specification:
{"duration_seconds": 3.13, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "single", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 94}
