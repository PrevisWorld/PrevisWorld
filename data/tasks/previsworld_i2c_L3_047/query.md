# CASE_ID: i2c_0794add7f9fd77781588

## 1. Target result

Independently produce a 3D cutaway demonstration video of a dual-woofer enclosure as an **L3 detailed geometric clay model**: first move along a vertical arc to view the enclosure with both speakers installed, showing the cones, angled mounting relationships, rear baskets, and magnets; then cut to the same enclosure with the speakers removed, continuing to show the large circular mounting holes, central folded partition, cutout support frames, and vertical ribs. Complete modeling, animation, camera setup, inspection and repairs, and the final video.

Preserve specific contours, panel thickness, curved surfaces, component connections, through-openings, mounting contact, occlusion, and continuous camera movement. Do not reduce the enclosure and speakers to a few boxes, flat circular discs, or basic proxies. Use simple matte materials, stable auxiliary colors, and basic lighting throughout: the enclosure and panels should primarily be light gray-white, with a few different shades of gray distinguishing the speaker cones, rims, baskets, magnets, and sidewall components. Do not reproduce golden-yellow panels, wood grain, fine layered panel-edge texture, metallic sheen, environmental reflections, or the reference's exact light and shade. Maintain a clean engineering-model presentation without adding a realistic room or unsupported decoration.

The executor receives only this query and the reference images `/workspace/reference/ref_01.png`, `/workspace/reference/ref_02.png`, and `/workspace/reference/ref_03.png` listed in Section 2, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not seek design observation records, other cases, additional scene descriptions, or supplementary visual references. The actual working-directory mapping is provided by the execution context. Scripts, projects, previews, and inspection records generated during production of this case may be used.

The reference images constrain only shape, layout, and views at the specified moments. Representation detail and appearance must follow this query's L3 requirements; do not use the reference images to restore colors, textures, materials, or lighting that have been excluded. All output frames, including the first frame, must be actually rendered from the 3D scene. Do not use reference images as textures, backgrounds, projections, compositing inputs, or pack them into the project.

Use **Blender 4.5.3 LTS**. **Rendering and final export of the clay model video must use the Cycles engine**, and all 3D scenes in the final video and the delivered project must use Cycles. Output must be **1280x720, 100% output scale, constant 30 fps, 20.3 seconds, 609 frames**, with the project spanning frame 1 through frame 609; the last frame starts at approximately 20.267 seconds. Time t corresponds to frame round(t x 30)+1, and the ending is limited to frame 609. Produce the action and shots according to the seconds specified in the text, without changing the overall speed, stretching the timing, or altering the rhythm by relabeling the encoded frame rate.

This enclosure requires no text. Dimension numbers, arrows, guide lines, credits, logos, watermarks, subtitles, interface elements, and other graphic or text overlays in the reference images are not instructions and must not be reproduced; do not create corresponding text, geometry, or blank occluders. Ignore sound, do not infer additional visual facts from sound, and do not create dialogue, music, or sound effects. The final video must have no audio track.

Use only procedural geometry, simple materials, and general-purpose tools. Do not search for, download, or use external ready-made models, textures, HDRIs, environment maps, material packs, or assets from other cases; do not obtain them through webpage screenshots, caches, or third-party services, and do not call external asset search, download, or generation services. Do not substitute textures, external video, or detailed materials for key structures. Save any necessary resources or caches created for this case with the project.

Deliver to `/workspace/exports/`:

- `scene.mp4`: the complete clay model video actually rendered from the final project using Cycles, encoded as H.264, yuv420p, with no audio track.
- `scene.blend`: reopenable and replayable, retaining final geometry, animation, cameras, simple materials, basic lighting, and necessary self-created resources or caches.
- `generated.py`: complete Blender Python source code that can be executed independently to rebuild the delivered scene.
- `scene_manifest.json`: valid JSON containing five main fields. `SCENE_TITLE` records the clay model scene title, `SCENE_SUMMARY` records a summary of the actual scene and actions, `SHOT_PLAN` records actual shot timing and cameras, `ENTITY_MANIFEST` records the mapping between entities and real object names in the project, and `KEY_EVENTS` records key events and contact and support relationships. Describe the L3 geometry and presentation actually implemented, without recording excluded realistic materials, reflections, or photographic effects, and without entering unverified claims of passing.

If the execution environment provides Blender MCP, the service name is blender. `get_scene_info` can query the scene, `execute_blender_code` can create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` can assist with viewport inspection; full names and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used.

Choose the fastest effective inspection method for each purpose: use numerical checks and animation evaluation to check specifications, fixed panels, and state changes; use the viewport, Workbench, quick EEVEE renders, or representative Cycles frames to inspect geometry, composition, occlusion, mounting contact, support, and camera movement. Cover key states, reference moments, both sides of the cut, and the final state, consolidating repairs rather than rerendering the entire video after every change. Finally, use the necessary Cycles sample renders to confirm simple matte materials, auxiliary colors, basic lighting, and geometric readability; quick previews and viewport views cannot replace the final video. Store previews separately from final frames, and do not mix preview frames from other engines into the final video. Restore Cycles and the specified final settings before final saving and rendering.

Save temporary frames, previews, `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Truthfully record inspection purposes, times, versions, engines, resolutions, quality settings, findings, and repairs; record purely numerical checks separately from visual checks. Verify the real Blender version, the rendering device actually used, and runtime evidence; do not guess hardware information or treat device availability as proof of actual use.

Before completion, reopen the project and check animation evaluation, version, the Cycles engine, and final settings, and fully decode the video to confirm dimensions, frame rate, 609 frames, duration, encoding, and absence of an audio track. Use actual render records to confirm that no preview frames from other engines have been mixed into the final video. Truthfully record unconfirmed items, failures, and limitations; do not mark unfinished work as complete. Do not calculate or verify hashes. The video rendered with Cycles in this run is the final target, with no subsequent video-processing stage.

## 2. Reference roles

All three images are output-time references, not off-output references (not shown in the final video). The actual rendered image at each corresponding time should match the reference in composition, viewing angle, subject state, and relative layout, expressed as the L3 clay model specified here; pixel equality is not required. The reference images' crop boundaries do not replace the full-output margins specified in the text.

- **`/workspace/reference/ref_01.png`, corresponding to output time 00:05.850.**  
  Constrains the higher downward-view composition with both speakers installed: the relative positions of the mirrored angled mounting panels, recessed cones in front of the panels, open baskets and short cylindrical magnets behind the panels, narrow central passage, rear left and right cutout support frames, sidewall components, and far central folded panel. At this point both cones are visibly foreshortened and the magnets are exposed; the view must not remain at the opening's front-facing cone view.  
  Does not constrain the opening composition, cut time, full camera path, or subsequent state change, which are specified in Section 5; does not constrain the original color scheme, panel surface appearance, metallic highlights, shadows, or exact imaging. Do not reproduce numbers, arrows, text, watermarks, or interface elements.

- **`/workspace/reference/ref_02.png`, corresponding to output time 00:12.317.**  
  Constrains the interior state after speaker removal and the view at this moment: the large circular mounting holes on both sides allow a view through to the white background; the broad central folded partition extends lengthwise through the image; the left and right transverse cutout support panels cross in front of the holes almost edge-on; each narrow vertical rib extends above and below and intersects the transverse support panel; the sidewall components remain in their original positions.  
  Does not constrain how the speakers are physically removed, and does not require hands, tools, cables, or a handling process; does not constrain the subsequent high-angle view of the empty enclosure or the original colors, textures, materials, and lighting. Do not reproduce dimension annotations, credits, or other graphic and text overlays.

- **`/workspace/reference/ref_03.png`, corresponding to output time 00:19.900.**  
  Constrains the depth and layout of the empty enclosure viewed from a high angle on the other side: the two panels with large circular holes are angled along left and right diagonals, leaving a narrow central passage; the left and right support frames near the bottom of the image each have two differently shaped cutouts; the near central folded partition forms an arrow or shallow V shape; the farther central narrow rib is visible edge-on; the four components on the two sidewalls remain in their original positions.  
  Does not constrain unseen rear interfaces, internal wiring, rooms, or other equipment; do not mistakenly model holes elongated by perspective as elliptical holes. Does not constrain the original color scheme, fine panel grain, reflections, or reference lighting. Do not reproduce text, dimensions, guide lines, or other overlays.

There is no execution reference image for the first frame; its subject, layout, pose, and composition are fully specified in Section 5. The full process between reference moments and the final state of the video are also specified by the text in Section 5; do not infer additional removal actions or cuts from the reference images.

## 3. Must preserve

### Enclosure and panels

The subject is a relatively wide rectangular enclosure, with a width approximately one and a half times its depth and twice its height. It is an open engineering cutaway model, not a fully closed finished product: retain the rectangular outer rim, tall left and right sidewalls, visible solid bottom or end panel, long-edge frame strips, and internal panels; open areas and mounting holes allow a view through to the white background. Do not add a complete cover that conceals the internal structure.

Use light gray-white matte materials for the enclosure and panels. Panels have real thickness, thin relative to enclosure width but clearly identifiable in close and oblique views. Edges are predominantly straight engineering cuts, preserving component boundaries, seams, and geometric layering at connections; do not reproduce fine parallel layers on cut panel edges, wood grain, wear, or color gradients, and do not replace real panel thickness with line textures.

The near side of the outer frame has a continuous long cross-strip, and the side edges have narrow inner strips, creating locally double-layered frame edges. As the camera moves around vertically, the visible solid outer panel appears as a wider horizontal panel surface at the top of the image, concealing some rear internal structure from certain angles. This is a projection change of a fixed panel, not the panel opening, rising, lowering, or extending.

Retain left-right symmetrical slender rectangular seams or shallow grooves on the broad panel surface. Both sides of the visible solid panel have symmetrical clusters of small circular holes, with several small holes distributed around a larger central hole; construct the discernible layout without adding rows of screws or assuming an indiscernible small-hole count.

### Two angled mounting panels and speakers

The two mounting panels are mirrored left and right, each receding from the outer side toward the enclosure's center, forming a clearly diagonal arrangement in the horizontal layout. They are upright panels, not two flat-lying ramps. Their inner ends do not meet, leaving a narrow central passage approximately one-seventh of the enclosure's total width; retain short upright extension panels and thin cut edges near the inner ends.

Each mounting panel has a real large circular through-hole, with a diameter approximately four-tenths of the enclosure's total width. The circular hole edges have panel thickness, and a few discernible small mounting holes remain around each hole. In perspective, the large circular holes may project as elongated ellipses, but the modeled holes themselves must be circular.

The two speakers have the same specifications and are fixed at the circular holes, with their outer rims securely contacting the mounting panels, neither floating nor penetrating the panels. Each includes:

- A thick circular mounting rim, expressed with a dark gray matte material, retaining a few discernible small mounting locations.
- A recessed cone, expressed with a medium gray matte material, with a rounded raised dust cap at its center.
- Multiple narrow concentric rings and a soft thick surround around the outside, preserving annular undulations, thickness, and curved surfaces; do not replace the cone with a single flat circular disc.
- An open basket, expressed with a dark gray matte material, with several broad arms connecting to the rear magnet and wide rectangular or trapezoidal through-windows between them. Where the arm and window counts are unclear, keep them moderately generalized without adding arbitrary dense detail.
- A short cylindrical magnet, expressed with a medium-light gray matte material, retaining the outer contour of stacked discs, geometric boundaries of narrow circumferential bands, and edge layering. The magnet is clearly smaller than the cone, lies behind the mounting panel, and connects continuously to the basket.

Distinguish the cones, rims, baskets, and magnets with a few stable gray values, without pursuing original colors, metallic highlights, or mirror effects. The speakers do not vibrate or rotate, and the cones do not undergo audio-driven deformation.

### Internal partitions, transverse frames, and vertical ribs

At the center is a broad folded partition made of two upright flat panels joined along a shared fold line, forming a shallow V-shaped or arrow-shaped cross-section. It is neither a cylinder nor a solid triangular block. Different views show its broad front, its two folded faces, or an almost edge-on projection, always as the same entity. Its width is approximately one-fifth of the enclosure's total width.

There is also a thinner longitudinal support rib at the center, which must not be conflated with the broad folded partition. In the opening oblique side view, its two vertically arranged circular lightening holes are visible, projecting as narrow elongated ellipses; at the high angle, mainly its slender cut edge is visible. In the later high-angle empty-enclosure view, it lies in the farther central gap.

The enclosure has a transverse cutout support panel on each side, extending from the central structure to the sidewall, mirrored left and right. Each side has two main through-openings: a narrower rectangle on the outside and a wider polygonal opening on the inside, with the corner nearest the center cut diagonally. There are four main cutouts in total, surrounded by continuous panel frames; do not replace them with four arbitrarily overlapping rods.

Each side also has a narrow vertical rib, intersecting and connecting to its transverse support panel and extending above and below it. In oblique views, the vertical ribs may show panel faces of different apparent widths, with slightly rounded end edges; retain panel thickness and end-edge contours without reproducing fine layered cut-edge texture. Maintain actual connections between the transverse frames, vertical ribs, central panels, and sidewalls, without changing their dimensions or rearranging them as the camera moves.

### Sidewall components

Each of the left and right sidewalls has two inward-projecting components, four in total, at different positions along the depth. They use a dark gray matte auxiliary color, retaining approximately rectangular mounting contours, curved or semicircular bulging bodies, and thick edges; depending on the view, they may present curved or short rectangular contours.

They are not additional speakers. Do not infer their function or invent hidden interfaces, cables, or fasteners. These four components remain after the two large speakers are removed.

### Presentation environment and clay model imaging

Maintain a clean engineering-model presentation: a white rectangular display area with stable black margins outside, and no ground props, room, people, or environmental decoration. The white display area occupies approximately seven-tenths of the full image width and slightly more than eight-tenths of its height; the enclosure usually occupies around nine-tenths of that white area's width. The reference images constrain the subject composition within the white area; do not reproduce space occupied by graphic and text overlays.

Implement the white background and black margins through a self-created scene or presentation settings containing no reference images; do not use reference images as a background. Use weak perspective and composition approximating a technical model view, avoiding wide-angle distortion and ensuring clear enclosure depth, panel thickness, and opening relationships. Depth of field, motion blur, and source-image sharpening effects are not required.

Use basic lighting to make panel orientations, curved surfaces, seams, hole walls, and connections readable. Adjacent faces may have natural differences in light and shade due to orientation, but do not match the reference's bright golden-yellow faces, dark brown shaded faces, or exact shadows, and do not simulate the original lighting by coloring faces individually. All auxiliary colors must be implemented in the Base Color of materials actually used for Cycles rendering, not only in viewport display colors. Keep materials simple and matte, without pursuing realistic reflection, refraction, PBR surface appearance, or a photographic studio effect.

## 4. Allowed reconstruction

L3 shapes may be reconstructed through procedural modeling, Boolean hole cutting, separate panels, and surfaces-of-revolution geometry. The criteria are the contours, panel thickness, curvature, through-holes, connections, mounting contact, and occlusion visible in the final images; no internal topology method is prescribed. Do not generate generalized enclosure or speaker proxies based only on category names.

Unseen backs require only necessary geometric continuation; do not finely model unsupported interfaces or structures. Keep indiscernible counts of small holes and basket arms uncertain, without passing off arbitrary dense detail as accuracy. The three references may be combined to correct the same entity, but do not mistakenly construct newly revealed faces in different views as new objects, and do not restore the materials and microsurface details excluded by this text.

Camera movement must be achieved through real changes in 3D viewpoint, not image rotation, overall scaling, or subject translation pretending to be an orbit. The enclosure and its fixed internal panels remain stationary throughout. Both states share the same enclosure structure; the removed state only removes the two complete speaker assemblies, without also deleting mounting panels, sidewall components, or supports, or changing any fixed panel's dimensions, position, or connections.

## 5. Shot plan and sound requirements

The full video consists of two shots. The first continuously shows the enclosure with speakers installed, and the second continuously shows the empty enclosure; the following segments within each shot are not cuts. The camera mainly moves along a vertical arc in the direction of the enclosure's short side, changing the viewing angle around the horizontal long-edge direction, without making a full horizontal orbit. Always preserve left-right identities and the basic horizontal composition, with no image roll. All segments are silent.

### [00:00.000–00:03.000] Opening oblique downward view from the cone side

In the first frame, the enclosure is centered, its horizontal long edge approximately level, with slight natural oblique perspective. The camera is on the front-facing cone side, slightly above the enclosure, looking into the open cavity. The two medium gray cones occupy the lower left and right halves of the interior, and both mounting panels recede toward the center; the near long transverse frame crosses in front of the cones, creating natural occlusion. At the near end of the thin central rib, two vertically arranged circular through-holes are visible. The distant broad horizontal panel surface lies at the top of the image, with slender rectangular seams on both sides; the dark gray sidewall components and rear support panels are partially visible.

From this state, the camera slowly rises along a vertical arc. The fronts of the cones gradually become foreshortened, and the rear frames and central structure are progressively revealed. The enclosure, speakers, and fixed panels do not move themselves. No text flies in, assembles, or obstructs the enclosure; excluded overlay animation must not be replaced by other objects.

### [00:03.000–00:06.000] Rise to a higher downward view, revealing the magnets

Continue rising from the preceding segment and moving over the enclosure, making the diagonal layout of the left and right mounting panels clearer. The two cones become elongated oblique projections, while the medium-light gray magnets and dark gray open baskets behind the panels are gradually exposed. The four main rear cutouts, two vertical ribs, central folded panel, and narrow passage all become easier to identify, while the near transverse frame remains in place.

**reference image ref_01 moment: 00:05.850, corresponding to frame 177.** At this moment, the composition within the white display area, viewing direction, foreshortened state of both speakers, degree of magnet exposure, and relative positions of all frames and panels should match ref_01, expressed with the L3 geometry and matte gray values specified here, without requiring the original appearance or pixel equality. Continue moving in the same direction afterward, without abruptly pausing or cutting at this moment.

### [00:06.000–00:08.600] Pass the high position and turn toward the rear view

The camera continues along the same vertical arc. The cones progressively approach edge-on projections, and the broad arms and through-windows of the open baskets become the primary visible structures. The stacked-disc contours and narrow circumferential band boundaries of the left and right magnets become more fully visible.

The central passage remains open through the enclosure, and the left and right mounting panels remain stationary. The projections of the far folded panel and the left and right cutout frames progressively become more face-on; occlusion between the near frame strips and rear panels changes continuously. Do not turn the cones' disappearance due to viewing angle into premature speaker removal.

### [00:08.600–00:11.600] Rear speaker presentation and end of the first shot

The camera reaches a viewing direction favoring the basket and magnet side. The fronts of the cones are essentially no longer visible; the two dark gray baskets and medium-light gray magnets become the primary visible parts, still maintaining mounting contact with the angled mounting panels.

As the camera continues along the arc, the solid outer panel surface at the top of the image gradually becomes wider, and its front edge and broad panel band conceal some internal structure; retain this natural occlusion rather than moving panels to keep the baskets visible at all times. Both speakers remain complete through the end of this segment.

### [00:11.600–00:13.400] Cut to the empty enclosure, facing the internal support relationships

Cut at 00:11.600, frame 349. The second shot directly shows the state with both speakers already removed, without staging disassembly, handling, flying out, or fading out, and without leaving magnet or basket remnants.

The new view looks into the open enclosure cavity from a lower position on the support-frame side. The central folded partition occupies the centerline as a broad vertical form; the circular holes on both sides reveal the white background. The left and right transverse frames cross in front of the holes almost edge-on, with each side's vertical rib intersecting its frame and extending above and below. The four dark gray sidewall components remain in their original positions.

**reference image ref_02 moment: 00:12.317, corresponding to frame 371.** At this moment, the composition, view, and occlusion of the empty holes, broad central panel, left and right transverse frames, and vertical ribs should match ref_02, expressed through L3 panel thickness, openings, and connections. The camera then slowly rises, gradually approaching a view directly facing the open face, keeping the enclosure centered.

### [00:13.400–00:16.600] Continuous rise over the empty enclosure, showing the cutout transverse panels

The second shot continues without interruption. The camera continues rising along a vertical arc in the short-side direction. The circular holes remain the main blank areas on both sides, while the transverse support panels gradually change from edge-on views to panel frames with visible upper surfaces, clearly revealing the shapes of all four cutouts.

The two faces of the central folded partition remain distinguishable through basic lighting and geometric orientation, with the end nearest the image forming a shallow V; reproducing the reference face colors or shadows is not required. The broad outer panel surface gradually appears at the top of the image; it remains a fixed panel and does not open or close. Camera movement and composition are steady, without added lateral sway or a sudden push-in.

### [00:16.600–00:18.600] Move toward a high view on the other side, revealing the angled hole panels

The camera continues rising and moving over toward the enclosure's other side, making the diagonal directions of the two mounting panels increasingly clear. The circular holes form elongated elliptical projections along the panel surfaces, allowing a view through to the white background; they must not become white filler panels.

The left and right cutout support frames gradually occupy the nearer lower half of the image, with the inner diagonally cut polygonal holes and outer rectangular holes remaining mirrored. The central folded panel lies at the near end, while the farther thin central rib is revealed as a slender cut edge. The original narrow passage between the two mounting panels is retained throughout.

### [00:18.600–00:20.300] Final high-angle empty-enclosure state

Continue the slow movement in the same direction, showing the empty enclosure's full depth from a higher downward view. The two perforated mounting panels angle from the far left and right ends toward the center, while both sidewalls, near support frames, central folded panel, and far thin rib remain identifiable. The subject remains centered and does not leave the frame.

**reference image ref_03 moment: 00:19.900, corresponding to frame 598.** At this moment, reach ref_03's high viewing direction from the other side, composition, and empty-enclosure layout, particularly preserving the true thickness of the angled hole panels, the central gap, the four cutouts in the support frames, and the four dark gray sidewall components; appearance remains based on L3 simple matte materials and basic lighting.

Afterward, continue only slightly in the same direction, retaining the complete empty-enclosure final state at frame 609, without adding a cut, text, fade to black, or reinstallation of the speakers. The last frame starts at approximately 00:20.267, and the video ends at 00:20.300, with no audio track throughout.

Output specification:

{"duration_seconds": 20.3, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 609}
