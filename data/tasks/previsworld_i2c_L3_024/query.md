CASE_ID: grp_camera_ref_vdb_0170e052c40a319a428d_i2v

## 1. Target result

Independently produce a first-person skiing video on an alpine snow slope, completing an editable three-dimensional scene, detailed geometric models, simple materials, basic lighting, character animation, camera animation, and a complete final video. The target level is **L3: detailed geometry clay model**. The video actually rendered in this production is the official final video, with no subsequent appearance reconstruction or video processing stage.

Preserve the continuous undulations of the snow slope, the branch layers and gaps in the forest groups, mountain contours, the character's body and equipment components, gripping and ground contact, and continuous camera movement. Do not make all trees smooth cones, the character a capsule without limbs, or the equipment indistinguishable proxy blocks, and do not replace the real three-dimensional environment with a static background. Do not reproduce original-color textures, sparkling snow grains, realistic foliage materials, clothing weave, microsurfaces, atmospheric perspective, or photographic effects.

The final video is a single continuous shot. The camera starts on the nearby open snow surface and, while continuously descending, makes smooth turns to the left, right, left, right, and left in sequence, finally descending toward the open snow slope below and to the left of the central dense forest, remaining outside the forest at all times. Use a skier's first-person standing skiing height, not a drone view, an aerial overhead view, or a tracking shot around the visible skier. The target camera movement in Section 6 takes priority; its two-dimensional red line must not become the character's trajectory or a visible line in the scene.

The official production environment is **Blender 4.5.3 LTS**. **The Cycles engine must be used to render and finally export the clay model video**, and all official three-dimensional scenes, official output frames, and the delivered project must use Cycles. Use simple matte materials, stable auxiliary colors, and basic lighting to make the geometry legible, without pursuing high-fidelity reproduction of the example's appearance. Auxiliary colors must be set in the Base Color of materials actually used for Cycles rendering, not only in viewport display colors.

Output width 1280, height 720, landscape 16:9, one hundred percent output scale, constant 30 fps, duration 16 seconds, totaling 480 frames, with the project using frames 1 through 480. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to the valid output frames. The last frame starts at 15.967 seconds, and the end state is reached at frame 480. Do not fill out the duration by relabeling the encoded frame rate, changing the overall playback speed, stretching the image, or repeating static frames.

No readable wording has been confirmed in this case. Do not guess the content of distant signs or reproduce brands, trademarks, or decorative text; preserve the actual marker carriers and necessary geometric contours. Ignore platform watermarks, account text, added subtitles, scrolling comments, stickers, and other unrelated overlays; do not model, texture, or composite them, or replace them with blank strips or color blocks. Ignore sound; do not transcribe it or supplement visual events based on the audio track, and do not produce dialogue, music, or sound effects. The final video has no audio track.

Deliver the following four items in `/workspace/exports/`:

- `scene.mp4`: The complete clay model video actually rendered through Cycles from the delivered project, with H.264 encoding, yuv420p pixel format, and no audio track.
- `scene.blend`: Reopenable and replayable, retaining the final models, animation, camera, matte materials, basic lighting, and necessary self-created resources and caches.
- `generated.py`: Complete Blender Python source code that can execute independently and rebuild the delivered scene, without relying on undelivered templates, temporary callbacks in the current process, or manual follow-up steps.
- `scene_manifest.json`: A valid JSON manifest consistent with the final scene and video.

Keep previews, temporary frames, logs, and inspection records together in `/workspace/work/`. Do not deliver only code, still frames, or production instructions.

## 2. Reference roles

The executing party receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheets, and must not be asked to view, preserve, or compare against those materials. Do not read, search for, or request design observation records, other cases, external ready-made assets, or supplementary visual references. When taking over production, continue using only this query, this sole input image, and the scripts, scenes, resources, and inspection records generated during production of this case.

The input image constrains the subjects, entity counts, geometric proportions, relative positions, poses, and starting composition at 0 seconds; subsequent action, cinematography, and timing are specified in this document. The representation granularity and appearance must follow this query's L3 requirements. Do not restore colors, textures, materials, or lighting and shading removed at this level based on the input image.

**All output frames, including the first frame, must be actually rendered from the three-dimensional scene; do not use the input image as a texture, background, projection, or compositing input, or package it into the project.** The red trajectory constrains camera movement only in conjunction with Section 6. It is not an entity, snow-surface texture, ski track, fence, or subject movement route, and this annotation line must not appear in any rendered frame.

Use only procedural geometry and general-purpose production tools. Do not call external asset search, download, or generation services, obtain models, textures, HDRIs, environment maps, or textured material packs, or acquire supplementary materials through webpage screenshots, caches, or third-party downloads. Use terrain, trees, characters, facilities, cloud geometry, simple materials, and basic lighting created specifically for this case; save necessary self-created resources and caches with the project and record their generation origin in this case. Do not replace key structures with textures, external videos, or detailed materials. The input image is not a resource that may be packaged.

If the execution environment provides Blender MCP, the service name is blender. You may use `get_scene_info` to query this case's scene, `execute_blender_code` to create or modify the scene, animation, materials, and camera, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; use the runtime definitions for full names, prefixes, and parameters. Blender CLI and FFmpeg may also be used for production, rendering, encoding, and inspection. Do not inspect other concurrent cases.

Use five main fields in the manifest:

- `SCENE_TITLE`: Record the title.
- `SCENE_SUMMARY`: Record a summary of the final clay model scene and its main actions.
- `SHOT_PLAN`: Record the actual shot time intervals and camera.
- `ENTITY_MANIFEST`: Record the correspondence between stable entities and actual object names in the project.
- `KEY_EVENTS`: Record key event times and contact and support relationships.

An entity may consist of multiple geometric objects, but must retain the same identity throughout the video; action subdivisions within the same shot do not count as cuts. The manifest must describe the detailed geometry, matte materials, auxiliary colors, basic lighting, and animation actually implemented, not the removed realistic materials, reflections, atmospheric perspective, or blur effects. Update it in sync with scene modifications. Do not enter unverified "checks passed" conclusions or use the manifest as a substitute for inspecting the project and imagery.

Choose the fastest effective method for each inspection purpose: use numerical and animation-evaluation checks for specifications, whether actions actually take effect, ground contact, and camera clearance; use the viewport or Workbench to inspect contours, layout, poses, occlusion, support, and continuous camera movement; EEVEE may be used to quickly inspect auxiliary colors, material coverage, and basic lighting. Use necessary representative Cycles frames from the final project to confirm matte materials, auxiliary colors, basic lighting, and geometric legibility. Quick previews or the viewport cannot replace the official final video. Check the first frame, each turning phase, contact states, and the end state; first consolidate fixes, then recheck affected times. There is no need to rerender the entire video after every adjustment or repeat checks that provide no new information.

Save previews separately from official frames. Record each inspection round's purpose, viewed times, scene version, engine, resolution, key quality settings, findings, and fixes, distinguishing numerical checks from actual visual inspection. Inspection copies or temporary preview settings must not contaminate the final project; before official saving and rendering, restore Cycles, full dimensions, the correct timeline, and the official matte materials and basic lighting. The official video must not include preview frames from other engines.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the actual Blender version, actual rendering device, final engine, dimensions, output scale, frame rate, frame count, duration, actual number of inspections, execution and encoding evidence, self-created resource origins, and limitations; do not guess unknown items. Use actual rendering records to confirm that the entire official video comes from Cycles. Before completion, reopen the project and verify the animation and official settings of all final-video scenes; verify that the source code is executable and can rebuild the scene, fully decode `scene.mp4`, and check H.264, yuv420p, no audio track, 1280 x 720, constant 30 fps, 480 frames, continuous timestamps, and a 16-second running time. Do not calculate or verify hashes, or describe incomplete or unconfirmed items as completed.

## 3. Must preserve

### Starting composition and spatial relationships

The starting image is a broad alpine snow slope. Nearby snow occupies most of the lower image and forms a continuous surface with the higher slope on the right; the terrain on the left descends toward a lower forest belt and valley. A dense conifer forest occupies the center through the upper right, with its edge extending diagonally along the slope and uneven-height protruding crowns at its front edge. Preserve a broad, continuous, skiable open snow surface below and to the left of the central dense forest; do not fill it with forest or turn it into a cliff.

A skier is in the middle distance, right of center, in a snowy gap to the right of the central forest group. The character is small in the first frame, with a height of approximately one-sixteenth of the image height, identified by the jacket's stable orange auxiliary color. Preserve the position, standing skiing pose, and scale relationship with nearby trees in the input image; do not enlarge the character or move them to the center of the image to emphasize them.

The upper background extends from the left toward the center, consisting of a valley, layered mountains, and distant mountains with partial snow cover, with large areas of cloud above the peaks and around the mountainsides. Use a simple sky base color and layered cloud volumes to distinguish sky, clouds, and mountains; reproducing the original image's blue-sky saturation or cloud light-dark appearance is not required.

The starting image has a clear sense of cant, with the overall directions of the distant mountains and slope rising toward the upper right; produce this through the camera's starting orientation together with real terrain, rather than making all tree trunks uniformly tilted as a substitute for the camera cant. Subsequent image positions, projections, proportions, and occlusions change naturally with the target camera movement; do not freeze the first-frame composition throughout the video.

### Continuous snow slope: snow_slope

The snow slope is real, continuous three-dimensional terrain supporting the character and camera route, higher on the right and lower on the left, extending downhill in the direction of travel. The nearby snow surface has low rounded rises, shallow depressions, softened slope breaks, and local snow mounds; it is neither a flat plane nor uniform waves. Snow accumulates slightly near the forest edge, and tree roots enter the snow; do not leave tree bases floating or create a row of level bases.

Use a light gray-white matte material for the snow surface, relying on actual geometry and basic lighting to make its undulations legible. Preserve more noticeable shallow grooves, elongated skiing grooves, overlapping curved old ski tracks, and local clumps and snow mounds that affect the near-ground contour. Build these structures directly as shallow depressions, low ridges, or rounded blocks, with uneven scales and distribution; do not cover the surface with equally spaced grooves or identically sized particles.

Some areas have more undulations, while others are locally smoother; preserve this geometric variation, but remove fine compacted-snow grains, tiny scratches, sparkles, dense noise, and procedural microsurface reproduction. As the camera skis past, nearby grooves and snow mounds produce real parallax and a sense of sweeping past, while distant structures become smaller with distance. Do not rely on scrolling textures, changing reflections, or motion blur to convey speed.

### Central dense forest, scattered right-side trees, and left-side forest belt

`central_forest` is the fixed conifer forest group from the center through the upper right. Use a neutral matte auxiliary color darker than the snow to distinguish the forest, preserving trunks, main branches, branch layers, and interlayer gaps on nearby edge trees rather than making a row of smooth cones. Crowns are generally slender, narrow at the top and wider below, with pointed tops at varied heights; branches extend outward from the trunk in layers, with tips forming irregular, slightly drooping contours. Use forked branches and clustered foliage geometry to express meaningful fine-scale boundaries, without making individual needles, dense bark detail, or leaf-surface textures.

`right_trees` are on the higher snow-covered slope on the right, including taller standalone conifers and shorter, thinner saplings, with clear snowy gaps between trees. Do not merge the scattered trees and dense forest into an opaque wall. Small amounts of snow on branches may be expressed with simple light-colored geometric blocks fitted to the branch layers; do not make most crowns uniformly thick, entirely white snow-covered trees.

`left_forest` lies in the lower areas on the left and in the distant valley, with snow slopes and clearings between forest belts. Somewhat closer left-side trees should have legible pointed tops, layered branch forms, and individual slender, sparsely branched trunks; summarize distant areas as tree-group geometry with undulating edges and density variations, not flat mountain-forest images. Forest density, size, and height need stable variation; do not repeat the same tree contour in an obvious array.

Trees are fixed and rooted in the same terrain, with identities and positions stable throughout. Camera turns change only parallax and occlusion; do not move the forest, rearrange trees, or replace backgrounds to create camera movement. Contact and front-to-back layering between trunks, crowns, and snow must be clear; reproducing the original image's detailed branch-shaped tree shadows, tones, or lengths is not required.

### Distant mountains, valley, and cloudy sky

`mountain_backdrop` includes the distant valley, gentler rounded forested mountains in the middle and far distance, and farther jagged snow-covered ridges. Preserve distance layers, occlusion, sharp summits, bending ridgelines, and prominent snow-filled gullies between mountains. Preserve the main forest and snow divisions on middle- and far-distance slopes, varying in size and following the terrain; they may be expressed with a few stable matte auxiliary colors, without reproducing dense textures. Boundaries between snow areas and mountain surfaces on farther peaks follow ridges and gullies rather than simple horizontal layers.

The sense of receding layers is established by real three-dimensional mountains, scale, and occlusion; realistic atmospheric perspective, warm-cool gradients, or distance fog are not required.

`sky_clouds` preserves the spatial layout of the sky and large cloud layers. Use a simple, stable base color for the sky; express the overall volume, irregular edges, and thickness variations of clouds with light-colored matte rounded cloud blocks, curved surfaces, and layered blocks. Some clouds obscure distant summits; thin clouds around mountainsides or in front of the valley use thinner, more dispersed layered geometry to preserve local occlusion and visible mountain regions. Clouds must not be attached to mountain surfaces, and neither mountain-scene images nor the input image may serve as the background.

Realistic semitransparent wispy cloud edges, volumetric scattering, or realistic light and shade are not required. The overall cloud layout remains stable throughout the video and may change extremely slightly, but do not add rapid weather shifts, advancing dense fog, or blizzards.

### Sole visible skier: skier_orange

Only this one visible skiing character appears; do not add crowds, fellow skiers, or other moving subjects, or specify gender, age, identity, or indistinguishable facial details. The entity name `skier_orange` remains unchanged throughout.

The character has normal human proportions. Preserve component contours for the rounded helmet, its edges, and the goggle area on the head, using light and darker matte auxiliary colors respectively; do not invent indistinguishable facial features. The upper body has a ski jacket with actual thickness, identified by a stable orange auxiliary color, with darker simple divisions on the sides, underarms, or inner sleeves expressing the existing layering, without requiring exact color matching. Preserve the slightly raised collar, shoulder and sleeve structure, hem, and main folds at the waist and sleeve elbows; do not merely paint a layer of color onto the body.

For the lower body, preserve both trouser legs of the ski pants and slight folds near the knees and boot openings. Both hands wear gloves and the feet wear ski boots, all using darker simple matte materials; do not create clothing weave, equipment wear, or decorative patterns.

Equipment includes two slender skis and two thin ski poles. Preserve the skis' narrow, elongated bodies, thickness, and slightly upturned tips, with boots connected to the skis through recognizable bindings; a few light-dark auxiliary divisions may distinguish skis, boots, and bindings, without guessing brands or text. Preserve the poles' thin shafts and grips, maintaining correspondence with both hands, usually angled toward the sides and rear of the body while skiing. The outer glove contours must express the contact relationships of the palm, opposing thumb grip, and remaining fingers curling around the grip; do not leave poles hanging beside the hands.

At closer distances, head equipment, arms, legs, both skis, boots, bindings, and poles must be recognizable; do not continue using a single orange capsule or a limbless proxy.

The character continuously performs simple downhill skiing on the open snow slope, with knees slightly bent, upper body leaning slightly forward, and arms naturally separated for balance. During slight direction changes, the hips, knees, ankles, and torso adjust in coordination, with small secondary motions in the jacket and arms. Skis remain close to the local snow surface and tilt with the slope; they must not penetrate the ground or float, and whole-character translation must not replace all joint motion. Do not add jumps, falls, stopping to talk, waving performances, or entering the forest. Exaggerated snow spray is not required; if very light disturbance and shallow tracks near ski edges are retained, express them only with a small amount of low geometry or shallow grooves, without realistic powder-snow particle effects.

The character's route is independent of the red line. The camera does not lock onto the character or deviate from the target route to keep the character fully visible. The character may move to the image edge or leave the frame through real viewpoint changes, but the entity continues skiing along the established snow surface; do not accomplish the exit through visibility animation or sudden repositioning.

### Secondary mountain components

In distant forest belts and slope gaps, preserve a small number of recognizable thin vertical posts, transverse supports, and thin cable contours, along with a few very small suspended block-shaped components. Use neutral matte materials and a few stable auxiliary colors to distinguish rods from suspended blocks. These are very small-scale mountain facilities in the background; do not add passengers, vehicle activity, or mechanical-operation story events, or guess equipment models.

On local snow surfaces at the forest edge, preserve short sections of double curved boundary lines or rail-like components, and a few small markers on thin rods. Preserve the double-line relationship, curved contours, rod thickness, positions along the slope, and contact with snow. Distinguish markers with a few warm matte auxiliary colors, without reproducing exact red, pink, or orange color values. Keep unclear functions unclear and do not expand these into complex facilities; characters cannot be confirmed, so do not add text.

These actual small markers are different from the thick red camera-movement annotation in the first frame. Do not confuse them or bring the camera-movement red line into the scene under the pretext of preserving real markers.

### Basic lighting and image legibility

Use stable basic lighting to make snow-slope undulations, crown branch layers, mountain volumes, character clothing folds, and equipment connections legible. Snow, forest, mountains, clouds, and the skier form clear layers through simple matte materials and auxiliary colors. Reproducing the original image's lighting color temperature, bright snow patches, tiny sparkles, tree-shadow shapes, or the character's long narrow shadow is not required, and do not relight for every turn.

Preserve a relatively wide field of view so that the snow ahead, forest edge, and distant mountains are collectively legible. Depth of field, motion blur, realistic reflection and refraction, volumetric effects, or source-video shadow matching are not required; do not add lens dirt, grain effects, or artificial halos.

The first-person viewpoint does not require showing the camera operator's body, arms, skis, or poles. During the slight downward look in the middle section, if partial shadows of a head, shoulders, and torso moving with the camera are retained, they need only be produced by simplified three-dimensional light-blocking geometry moving with the viewpoint and basic lighting, changing naturally with the slope and turns. This is not an additional character skiing within the image, does not require the original video's shadow shape, and must not be implemented with two-dimensional textures or screen overlays.

## 4. Allowed reconstruction

You may independently solve terrain scale, camera field of view, forest-group depth, camera clearance, and character motion based on the sole input image and this document, using the specified relative relationships to establish a coherent three-dimensional scene. Recovering unique absolute dimensions or a unique three-dimensional route is not required. The red line is a two-dimensional schematic; translate its polyline's turning intent into continuous, smooth skiing on the snow slope, rather than mechanically traveling straight lines followed by sudden angular turns.

Editable procedural terrain, tree generation and instancing, a character rig or other replayable joint-animation methods, and self-created cloud geometry, simple matte materials, and basic lighting are allowed. Technical implementation may be efficient, but it must preserve the detailed contours, proportions, components, openings, layers, contact, main folds, and motion explicitly specified here. Nearby trees need real branch layers and irregular edges, the character needs limb joints and equipment connections, and the snow surface needs undulations at different scales and legible grooves; increased polygon counts, uniform smoothing, dense decoration, or detailed materials must not masquerade as these geometric relationships.

For backsides, forest interiors, off-screen terrain, and occluded parts not shown in the input image, create only the geometric continuation needed for continuous movement, reasonable occlusion, and support. Do not invent new rooms, key hidden interfaces, complex equipment interiors, new characters, or new story events. Indistinguishable distant facilities should be built only to their actually legible contours; do not interpret blurry shapes as precision machinery.

The camera route must remain aligned with the open snow surface. Check local snow-surface height, view, clipping, and forest-edge clearance at every turn and slope break. The camera may have only small body bobbing and continuous cant; it must not pass through tree trunks, enter dense forest, or stray into solid terrain, and scene movement, terrain scaling, or background switching must not replace real movement. Also check the character's support on both skis, boot-to-ski connections, finger-to-grip contact, and pole-to-hand correspondence. Animation and necessary simulations must be replayable from the delivered project or explicitly reconstructible from the source code.

## 5. Shot plan and sound requirements

The entire video has only one continuous shot. The following segments are movement phases within the same shot, not cuts; direction changes transition continuously near segment boundaries without pauses or jumps. The skier identified by the orange auxiliary color always performs simple downhill skiing along their own open-snow route. Their exact turns are not assigned additional events, nor is any particular screen position or exit time mandated. The snow slope, forests, distant mountains, and facilities continuously maintain the same spatial layout.

### [00:00.000–00:03.200] First skiing segment sweeping left from the first frame

Frame 1 reconstructs the subjects, counts, geometric proportions, positions, poses, and composition of the input image with the red line removed, using a three-dimensional scene: the large nearby snow surface, dense forest from the center to the right, higher right-side slope, lower left-side forest belt, upper distant mountains and clouds, and the small-scale skier right of center in the middle distance. Appearance uses the L3 matte materials and auxiliary colors specified here, without restoring the input image's realistic surfaces.

The camera immediately descends at a fluid, moderately fast pace while traversing left across the open snow slope. Its orientation primarily looks ahead in the direction of travel, preserving the snow ahead and forest edge. The starting cant smoothly joins the left turn, without first rising into the air or panning in place. Nearby geometric grooves and rounded undulations sweep past quickly, distant mountains change relatively little, and the lower forest belt on the left opens up more readily through parallax. The character maintains a standing skiing pose with slightly bent knees, both skis in ground contact, both hands gripping the poles, and slight balance adjustments along their own route.

### [00:03.200–00:06.400] Continuous transition into a right turn

Smoothly transition from the preceding segment's end state into a rightward traverse, continuously descending throughout. Camera cant changes gradually with the turn; do not turn left-right transitions into rotation in place or backward travel along the previous route. The visible proportion of the higher right-side snow slope and scattered trees may increase with orientation, and the central forest group's edge trees gradually produce more noticeable parallax.

The skier continues skiing; if the camera's natural route reduces the relative distance, reveal the jacket's simple light-dark divisions, collar and main folds, helmet and goggle area, bent-knee pose, both skis, boot-to-ski connections, and rearward-angled poles. Hands maintain the opposing grip and wrap around the handles. Do not pull the character in front of the camera, make the camera chase them, or arrange a collision to create a close view. Parallax and occlusion between the character and trees change with the real camera position, while basic lighting remains stable.

### [00:06.400–00:09.600] Left turn with a slight downward look at the snow ahead

The camera continuously transitions into the next left turn, maintaining standing skiing height and descending with the local slope. It may look slightly downward to make the geometry of overlapping shallow grooves, small snow mounds, shallow depressions, and slope breaks ahead clearer, while still retaining the forest edge ahead and part of the distant view; it must not become an overhead view looking only directly beneath the camera. Do not replace these undulations with snow-grain textures, reflections, or changing shadow tones.

The character continues to exist in the same three-dimensional scene. Whether they remain in frame is determined by the two actual routes; if they move out through an edge, they must leave continuously rather than suddenly disappear. The camera does not turn to search for the character. If a partial shadow of the viewpoint holder is implemented, it must be produced by three-dimensional light-blocking geometry and basic lighting, changing with turns and the slope; it must not be fixed on the screen or counted as a second visible skier.

### [00:09.600–00:12.800] Right turn continuing the downhill traverse

The camera smoothly transitions from the left turn into a right turn, maintaining a moderately fast pace with uninterrupted forward movement. The downward look gradually returns to primarily looking ahead, while the geometric layers of nearby forest-edge crowns, scattered-tree branches, and snow-slope breaks open up through parallax. Visible short sections of double curved components, thin-rod markers, and distant facilities enter or leave the frame only according to real spatial relationships, not as new action subjects.

Forest groups remain fixed on the slope, with sufficient clearance along the open route. The character continuously performs simple skiing on their own route, without added falls, jumps, pauses, or chases whether in frame or not. Do not arrange entry into the trees, clipping through branches or foliage, or sudden large shaking during this segment.

### [00:12.800–00:16.000] Final left turn descending toward the open slope below and to the left of the dense forest

Continuously enter the final left turn while continuing downhill, descending toward the open snow surface below and to the left of the central dense forest. Orientation follows the direction of travel, keeping the forest edge and skiable area ahead legible. Nearby trees and the forest edge appear larger as the camera approaches, but the endpoint remains outside the forest, without passing into the central tree group or entering the left-side forest belt.

Maintain continuous skiing speed and small body bobbing, reaching the target end state at the last valid output frame. The image retains the open downhill snow surface ahead and stable relationships between the mountain forests, distant mountains, and clouds; do not end by slowing to a stop, fading out, going to black, cutting, or turning back to retrace the route. The skier still moves along their own continuous route and is not forced to reappear at the endpoint.

Sound requirements: The entire video is silent. Do not add music, dialogue, skiing sounds, wind sounds, or subtitles; the delivered video contains no audio track.

6. Camera movement requirements
Generate the target camera movement based on the provided first frame, the red curve on the first frame, and the written requirements in this section.
Shooting perspective: A skier's first-person near-ground viewpoint, not an aerial overhead view.
Curve direction: Start on the nearby snow at the lower edge of the image, first sweep left, then turn right, left, right, and left in sequence, ending on the snow below and to the left of the central dense forest.
Position movement: The red line schematically represents the camera's continuous skiing route on the open snow slope; traversing and descending occur simultaneously, without traveling backward along the original line or entering the trees.
Camera height: Maintain standing skiing height relative to the local snow surface, descending with the slope, with only small body bobbing.
Camera orientation: Primarily look ahead along each segment's direction of travel, retaining the snow ahead and forest edge; cant smoothly while turning, with a possible slight downward look in the middle section, without locking onto the character.
Movement rhythm: Fluid, moderately fast skiing throughout, with continuous smooth turns, no pauses, no jumps, and no back-and-forth retracing.
Endpoint requirements: The final left turn descends toward the open downhill snow surface below and to the left of the central dense forest, remaining outside the forest.
The first-frame red line and this section jointly specify the target camera movement; the red line is a two-dimensional schematic, does not require recovery of unique three-dimensional coordinates, is not part of the scene, and must not appear in the final video.

Output specification:
{"duration_seconds": 16.0, "fps": 30.0, "aspect_ratio": [1280, 720], "audio": "silent", "codec": "H.264", "shot_structure": "single", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "orientation": "landscape", "end_frame": 480}
