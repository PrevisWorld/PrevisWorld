# CASE_ID: amazon_sports_abc00066_i2v

## 1. Target result

Independently produce an **L2 basic-geometry proxy clay model video** of a ball storage rack with no people on screen: start with a wide view of the fully loaded rack in a garage, cut to unattended automatic assembly in a simple studio, then show the hooks, ball positions, top basket, bat holder, and casters, and finally show the fully loaded state on a porch and in another garage. This delivery is the final video itself; there is no subsequent video processing stage.

The subject and environments must actually be rebuilt as coarse proxies composed of a small number of primitives, preserving entity counts, coarse proportions, spatial layout, assembly order, support and hanging relationships, occlusion, camera movement, and all time points. This is not merely a reduction in the polygon count of the original models, nor an attempt to reproduce the appearance of the specific product or fine category-specific contours. Do not restore dense mesh wires, ball seams and patterns, leather grain, fuzz, hat stitching, glove fingers, bat grip rings, small connectors, text, or other fine decoration because of close-ups, visual appeal, or a desire to make them "look more real."

Use **Blender 4.5.3 LTS**. **The clay model video must be rendered and finally exported using the Cycles engine**, and all three-dimensional scenes in the final video and the delivered project must use Cycles. Materials must use only simple matte finishes, stable auxiliary colors, and basic lighting to distinguish forms and identities; auxiliary colors must be written into the material Base Color actually used for Cycles rendering, not set only as viewport display colors. Do not reproduce the original metal, leather, wood, automotive paint, glass, transparent bottles, textures, complex reflections or refractions, or advertising lighting. Depth of field, motion blur, and detailed simulation are not required, except for the brief defocus effect in the specified transition.

The final video must be **1280×720, landscape, 100% output scale, constant 30 fps, frames 1 through 548**. The nominal video track duration is **18.27 seconds**; the actual encoded duration of 548 frames at 30 fps is approximately **18.2667 seconds**, and the start time of the last frame is approximately **18.233 seconds**. Frame 1 corresponds to second 0, and time t corresponds to frame round(t×30)+1, clamped to frames 1 through 548 when outside the valid range. Do not change the speed globally, stretch the timeline, or merely modify the encoded frame rate; the final state must be reached at frame 548.

There must be no people, arms, or assembly tools at any point. Remove ordinary text, logos, and decorative patterns. Ignore product titles, step labels, feature cards, hand-drawn emphasis circles, subtitles, watermarks, and other added graphics: do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound, do not infer visual facts from the audio track, and do not produce dialogue, music, or sound effects. The final video must have no audio track.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: The complete video actually rendered using Cycles from the delivered project, encoded as H.264 with yuv420p pixel format and no audio track.
- `scene.blend`: A project that can be reopened, edited, and replayed, saving the final scene, animation, cameras, lights, matte materials, and necessary self-created resources and caches.
- `generated.py`: Complete Blender Python source code that can execute independently and reconstruct the delivered scene.
- `scene_manifest.json`: Entity, shot, and event records consistent with the final project and video.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`. Do not deliver only code, still frames, or production instructions.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials, and do not read other cases or supplementary visual references.

The input image constrains the subject, entity counts, geometric proportions, relative positions, poses, occlusion, and starting composition at second 0; subsequent actions, environments, photography, and timing are specified by the text of this query. Representation granularity and appearance must follow this query's L2 requirements. Do not use the input image to restore colors, textures, materials, lighting, or fine geometry removed at this level, including dense grids, ball surface patterns, hat details, glove fingers, bat rings, and decoration.

**The input image is only for observation and establishing three-dimensional proxy constraints. All output frames, including the first frame, must actually be rendered from a three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, and do not pack it into the project.** If the input image contains a red schematic line, that line is not an entity, a surface texture, or the subject's movement path, and must not appear in any rendered frame; this case adds no additional trajectory constraint.

Use only procedural basic geometry and general-purpose tools. Do not obtain ready-made models, textures, images, videos, or supplementary references from external asset searches, downloads, or generation services; do not download color, normal, roughness, displacement, HDRI, environment maps, or material packs, and do not bypass these restrictions through webpage screenshots, caches, or third-party downloads. Scripts, projects, simple procedural resources, and inspection records created during production for this case may be used. Save necessary resources and caches with the project, and accurately record their sources.

If the execution environment provides Blender MCP (service name blender), `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify scenes, animation, materials, and cameras, and `get_viewport_screenshot` to obtain supplementary viewport screenshots; full names, prefixes, and parameters are subject to the runtime definitions. Blender CLI and FFmpeg may also be used. Connect only to this case's scene, and do not view other concurrent cases.

Use the fastest effective inspection method for each purpose:

- Use numerical checks and animation evaluation to verify specifications, assembly states, support, contact, stationary states, and camera paths.
- Use the viewport, Workbench, or quick EEVEE previews to check structure, composition, occlusion, shot continuity, and motion.
- Before final completion, use necessary representative Cycles frames from the final project to confirm the first frame, open rod frame and top basket, auxiliary color distinctions among ball types, bottle proxy, casters and foot tabs, synchronized product view on the porch, and final state. Check simple matte materials, basic lighting, and form readability, and repair affected parts.
- Not all previews are required to use Cycles, and do not rerender the entire video after every adjustment. Quick previews cannot replace checks of the final Cycles appearance; save preview frames separately from final frames, and do not mix preview frames from other engines into the final video.
- Restore Cycles and all final specifications required by this query before final saving and rendering.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record each inspection's purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs; record numerical checks and actual visual inspections separately. There is no fixed number of inspection rounds. Do not repeat checks that provide no new information, and do not compute or verify hashes. Verify the real Blender version, device actually used, final Cycles engine, dimensions, output scale, frame rate, 548 frames, and video duration. Save evidence of actual execution, rendering, and encoding, and the sources of self-created resources. Record unknown items or failures truthfully, and do not write complete if unfinished.

Before delivery, reopen `scene.blend` to check animation and resources, confirm that the source code can independently reconstruct the scene, fully decode `scene.mp4`, and verify H.264, yuv420p, no audio track, dimensions, constant frame rate, frame count, timestamps, and duration. Use actual rendering records to confirm that no preview frames from other engines are mixed into the final video.

`scene_manifest.json` contains five main fields:

- `SCENE_TITLE`: Record the title of the L2 coarse proxy scene.
- `SCENE_SUMMARY`: Record a summary of the final scene and main actions.
- `SHOT_PLAN`: Record actual shot time intervals, cameras, and transitions.
- `ENTITY_MANIFEST`: Record the correspondence between entities and real object names in the project, describing the basic geometry and necessary components used; appearance fields that have been removed are not required.
- `KEY_EVENTS`: Record key event times and joining, hanging, carrying, support, and occlusion relationships.

Maintain stable identities for the product and accessories; multiple components may correspond to the same entity. Do not list newly exposed surfaces of the same product in different shots as new products. Action subdivisions within a shot do not automatically count as cuts, and do not enter unverified pass conclusions.

## 3. Must preserve

### Product subject and necessary structure

The subject must always be a coarse proxy of the same mobile ball storage rack. Its front is a wide rectangle that is slightly taller than it is wide, with enough width to hold four large balls side by side, and an overall depth clearly smaller than its width and height. Preserve the coarse scale and openness of the slender rod frame relative to the balls; do not replace it with a solid bounding box, back panel, side panels, or shelves.

- **Side frames at both ends:** Two narrow, tall inverted-U proxies, each composed of front and rear uprights and a coarse upper curved rod. The tops extend above the top basket. Use cylinders or coarse curves with thickness for the rods, not precise tube cross-sections.
- **Three levels of ball-support rods:** Six main long rods connecting the side frames at both ends in three levels, with a front and rear pair on each level. Preserve the spacing between front and rear rods and the rack's narrow depth. Each level's clearance is slightly greater than the diameter of its corresponding large balls. Each large ball is jointly supported by two rods, with the front rod occluding a small lower portion of the ball. Balls must not intersect rods, float, or be completely embedded in rods.
- **Base feet:** Two rectangular blocks extending along the rack's depth direction, with front and rear ends projecting beyond the uprights. Preserve their connection and support relationships with the side frames and casters.
- **Four casters:** One at the front and rear of each base foot, four in total. Represent each with a short cylindrical wheel, a simple fork-shaped plate bracket, and a short cylindrical swivel connector above it. Preserve the near-side locking foot tab, represented by a coarse thin plate or simple bent plate, for the specified close-up; do not make precise bearings, connector details, or metallic reflections. Distinguish the wheels, forks, and foot tabs using different matte values. The wheels are much smaller than the large balls, and the wheel bodies actually contact the ground.
- **Top basket:** A shallow rectangular open basket spanning the rack's width, located below the arches at both ends. Represent it with a coarse rim, a small number of spaced rods, and an open bottom grid. Preserve the shallow side walls, basket depth, internal support space, and openness. Grid spacing must support the small balls inside the basket; do not turn it into an opaque solid tray or restore dense fine mesh wires.
- **Three hooks:** A simple mounting strip and three coarse J-shaped hooks side by side on the upper outside of one end. Preserve the upward return bends and the contact areas from which accessories can hang; the original colors and covering materials are not required.
- **Bat holder:** A coarse support bar projecting horizontally from the upper part of the other end. Preserve the four open fork slots or notches needed to support four bats; do not replace it with a solid plate without openings.
- **Assembly joints:** Retain small cylindrical connector blocks or coarse pin blocks needed for fastening actions only at actual joints. Apart from the specified fastening action, do not restore threads, small holes, screw heads, or decorative fasteners.

### Ball and accessory proxies

Fully loaded displays must contain exactly twelve large balls, represented as spheres. Use stable auxiliary colors or values to distinguish categories, without making the original ball surface patterns, panels, recessed seams, granules, or fuzz:

- Four basketball proxies on the upper level.
- One basketball proxy and three soccer ball proxies on the middle level.
- One basketball proxy and three volleyball proxies on the lower level.

Basketball proxies are slightly larger than the other two ball types. Even though both soccer balls and volleyballs are spheres, they must be distinguished by different stable auxiliary colors or values, not by restoring pentagonal or curved strip patterns.

The opening view is from slightly in front of the hook end. The middle- and lower-level basketballs are at the left end of the image, with the other three balls occupying the three positions to their right, and the four bats are at the right end of the image. On the porch and in the final garage, the rack is viewed from the other long side, reversing screen-left and screen-right: the bats are on the left; the hooks, hat, and bottle are on the right; and the middle- and lower-level basketballs are on the right. This relationship must be achieved through camera orientation, not by swapping the positions of balls or accessories within continuous shots.

Preserve the top basket contents and side accessories as the following coarse proxies:

- **Small balls in the top basket:** There are six small balls in the opening, concentrated from the left half to the center of the basket. Preserve their relative sizes, positions, and mutual occlusion according to the input image. Do not infer ball types that cannot be seen clearly, and do not copy the original colors or seams. In the later top-basket close-up, porch, and final garage, there are six tennis ball proxies, arranged approximately as three front-and-back adjacent pairs. Configuration differences after an edit are established at editing boundaries; do not animate balls changing color, moving, or switching positions on their own.
- **Two gloves:** Located at the other end of the top basket in the opening; retain two in the later portion as well. Use a flattened ellipsoid or a small number of flattened blocks for each to represent coarse occupied space and overlap. Different stable auxiliary colors may be used to distinguish them. Do not restore fingers, palm patterns, fine edge ripples, or leather details.
- **Hat:** Retain a hat proxy at the hook end, composed of a coarse hemispherical crown and a thin plate brim projecting outward. Maintain its hanging position, overall orientation, and occlusion extent. Do not make panels, stitching, a top button, or fabric folds; the original color schemes in each shot are not required.
- **Water bottle:** A slender bottle proxy hangs vertically beside the hat, composed of a cylindrical body, simple cap, and necessary coarse hanging loop. Preserve its length-to-width ratio, cap position, and hanging contact. The body is opaque and matte; transparency, refraction, reflections, bottle-base thickness, and printed text are not required.
- **Four bats:** Hang vertically at the other end with handles upward. Each consists of a thin handle, thicker barrel, and necessary simplified knob. Cylinders and truncated cones may be joined to express the coarse transition from thin to thick, with simple rounded bottom ends. Preserve relative lengths, spacing among the four bats, and holder support. Do not make grip rings, original color-block patterns, or fine curved surfaces.

Establish each display configuration at editing boundaries as specified in the text. Do not change auxiliary colors, counts, positions, or accessory forms without reason within continuous shots.

### Environment and composition proxies

All environments must retain only the major site blocks, necessary divisions, passage, and occlusion relationships, without restoring surface materials or photographic appearance. Use simple basic lighting to keep rods, balls, accessories, and contact relationships readable. Do not individually reproduce hard sunlight shadows, window-frame projections, bright metal edges, or mirror reflections.

**Opening garage:**

- The rack is near a wall corner, in the middle ground toward the right.
- Large wall proxies occupy the left side and upper area; retain a large horizontal rectangular panel behind the rack on the right. A small number of large frame strips may express the main subdivisions, without wood grain.
- Retain two parallel parking lines on the ground as simple contrasting surface blocks flush with the ground; the original colors or gloss are not required.
- Make only the visible portion of the car in the foreground: use coarse curved blocks or combinations of cropped ellipsoids to represent the roof spanning the bottom and its connected side. Use a dark rounded-corner plate for the large sunroof and simple plates for necessary side-window occupied areas. Preserve continuous coarse curvature, thickness, occlusion extent, and parallax caused by camera movement. Do not replace the entire roof with a planar occluder, and do not expand it into an unseen complete car model.

**Assembly studio:**

- Use simple ground and a seamless backdrop proxy, with no clutter in wall corners.
- Place the product toward the right of center, leaving empty space on the left.
- Use basic lighting and contact shadows to help read component heights and joining; do not carry over the opening's complex lighting.

**Hook and ball-position display setting:**

- Simple ground, with a broad marking band and an adjacent thin line retained in the distance, represented by coarse contrasting surface blocks flush with the ground.
- Do not add wall cabinets or other equipment, or make fine ground textures.
- Preserve ground perspective, front-to-back depth, and the relationship of the product's projected position as the camera rises and lowers; the original hard-shadow shapes are not required.

**Caster display court:**

- Retain two large ground regions, a broad boundary line, and an angled or rectangular marking segment on the right, distinguished by a small number of stable contrasting colors or values.
- Boundary lines must lie flush with the ground, not float as thick plates.
- Do not reproduce the original saturated color scheme, warm metallic reflections, or long shadows; the caster close-up must emphasize structure, ground contact, and an unobstructed foot tab.

**Porch:**

- The fully loaded rack is in front of a wall and a large door panel.
- Preserve the foreground railing's thick horizontal handrail, evenly spaced vertical bars, thicker square posts, and sloping handrail extending downward on the right, all represented by cuboids or coarse rods. Preserve count distribution, spacing, occlusion extent, and the relationship of vertical bars passing successively across the balls as the camera slides sideways. Do not make wood grain.
- Represent the ground, adjacent paved area on the left, square porch posts, and door frame using large surface blocks and necessary boundaries, without fine joints or irregular stone patterns.
- Retain thin framing and vertical divisions in the door panel, maintaining a closed boundary. Do not invent rooms or furniture behind it.
- If the product's image in the original door surface becomes visible during camera movement, preserve its position, orientation, count, and compositional relationship using a synchronized coarse proxy view of the same rack and accessories. This view is not a second real rack, and must not introduce a new in-scene entity identity. Real glass or mirror materials are not required; do not use external images or the input image as textures.

**Final garage:**

- A large rectangular door or panel is on the left, adjacent to a vertical frame strip; walls are behind and to the right, with a wide, low wall-base block at the bottom.
- Remove details without event functions, such as shallow indentations in the walls.
- Retain large rectangular paved ground regions and the main boundary directions, without dense rough textures.
- The fully loaded rack must be clearly supported by four wheels.
- Make only a coarse block for one corner of the car's front at the lower left, preserving its extent of entry into the image and occlusion relationship. Do not expand it into a complete car body or add emblems, license plates, or people.

## 4. Allowed reconstruction

Based on the starting geometric relationships specified by the input image and this query, freely choose combinations of basic geometry, simple matte materials, basic lighting, and animation implementation methods. Prefer boxes, spheres or ellipsoids, cylinders, cones, thin plates, and a small number of coarse curved surfaces for the subject. Geometry outside the camera's view should provide only necessary structural continuation; do not invent hidden interfaces, extra rooms, or new subjects.

Independent movable components may be prepared for assembly, and independent scenes or corresponding instances of the same product may be created for different environments, but coarse product proportions, component counts, accessory ownership, and continuing identity must remain consistent. Use the specified shot change between empty-rack assembly and fully loaded display; no ball-loading process needs to be added.

The assembly segment must preserve smooth, unattended movement into position, alignment, joining, fastening, and lowering to the ground. Do not add robotic arms, people, tools, sparks, or explanatory graphics. Express fastening actions with the minimum coarse connector blocks at actual joints, without restoring precision mechanical structure.

Except for movements explicitly specified in the assembly segment, the rack, balls, hat, bottle, gloves, bats, cars, and environments must remain stationary during displays. Image displacement, enlargement, exposure of new surfaces, and front-to-back parallax must result from actual camera movement; do not imitate camera movement through whole-product translation, two-dimensional scaling, or background sliding. Caster foot tabs must be clearly shown by the camera, but do not add stepping, automatic locking, wheel rolling, or self-propelled rack movement.

Brief dissolves between two actually rendered three-dimensional sequences are allowed only at specified editing transitions; the specified transition from the top basket to the caster may include brief defocus, but do not extend the blur into the stable display segment. Do not replace assembly animation with dissolves, and do not let the input image participate in any compositing. Even while the subject is stationary, contact, occlusion, synchronized views, and perspective must maintain correct relationships as the camera changes.

Faster preview methods may be used for inspection and consolidated repairs, but the final video must consist entirely of final Cycles-rendered frames. Acceptance checks are based on timing, cameras, counts, coarse proportions, events, support and contact, occlusion, and L2 form readability, not polygon count, word count, or restoration of the original appearance details.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Action paragraphs do not automatically represent cuts; change shots or scenes only where a change is explicitly marked. Keep all time interval endpoints unchanged, using the frame mapping in Section 1. Ignore sound throughout and deliver a silent final video.

### [00:00.000–00:02.200] Move over the car roof and approach the fully loaded rack

Establish the first frame as an L2 three-dimensional proxy based on the input image: a high oblique downward view, with the coarse curved car roof and dark sunroof plate spanning the bottom foreground, and the fully loaded rack beside the wall on the right. Preserve the main walls, rectangular panel behind the rack, two ground marking lines, and the initial geometric relationships of twelve large balls, six small balls at the top, two gloves, accessories at both ends, and four wheels. Do not reproduce the original materials, lighting, or ball surface details.

The camera moves slowly forward and slides slightly to the right, moving over the car roof while continuously facing the rack. The product gradually enlarges and moves from the right toward a position closer to the center; the roof recedes relatively toward the bottom and lower right of the image, leaving only a small amount of car body on the right near the end. Environment perspective changes with the camera, not through movement of the background or product. There is no self-propelled product movement, ball rolling, or title graphics.

### [00:02.200–00:02.733] Cut into the studio; join side frames to base feet

Cut directly to a simple seamless studio with an oblique downward side view. The two inverted-U side frames are separated from each other, with corresponding base feet below them, and there are not yet any balls, top basket, hanging accessories, or casters. The camera is almost stationary, with only very slight drift.

Both side frames descend smoothly in sync and join their corresponding rectangular base feet, forming the vertical supports at both ends. They remain stable after joining. Use relative component heights and simple contact shadows to make the descent and joining readable, with no hands or tools.

### [00:02.733–00:03.333] Position three levels of paired crossbars

Continue directly from the previous segment. The six main long ball-support rods move between the side frames at both ends in three levels, with a front and rear pair on each level. Their ends align with the connection positions on the uprights and then come to rest. Preserve the rack's narrow depth and front-to-rear rod spacing; do not overlap all crossbars in a single plane.

The camera retains the oblique side angle and empty space on the left, with slight drift. The entire rack width and base feet at both ends remain in frame.

### [00:03.333–00:03.633] Fasten joints and stabilize the basic frame

Complete fastening between the long rods and the ends of the side frames. Use only small cylindrical connector blocks or coarse pin blocks at actual joints for brief movements into place, preserving the stage in which joints close and become fixed. Do not make threads, precise screw heads, exaggerated large bolts, tools, or decorative mechanical structures.

The three levels of ball-support rods, bottom connections, and base feet at both ends form a stable empty rack, with no wobbling or component interpenetration.

### [00:03.633–00:04.300] Install the top basket, three hooks, and bat holder

The shallow rectangular open top basket descends from above into place between the arch frames, with its coarse grid bottom, shallow side walls, and internal space readable. The three hooks and their mounting strip approach from outside the hook end, while the bat holder approaches from outside the other end, each joining its upper connection position.

Each of the three component groups reaches its position and stops. The top basket's scale matches the rack width, and both arch tops still extend above the basket rim. There are no balls, hat, water bottle, bats, or casters at this point.

### [00:04.300–00:05.600] Install four wheels and lower the empty rack to the ground

The four casters approach their respective mounting positions from below the base feet and join them. Distinguish the wheel bodies, forks, and upper connector blocks through simple matte values, preserving the four separate wheels and their mounting positions.

During installation, the rack may remain briefly above the ground, then descend smoothly as a whole until all four wheel bodies contact the ground. Once grounded, it is supported by four wheels and stops, without continuing to slide. Adjust the camera slightly so that the complete empty rack, upper accessory holders, and all four wheels are readable.

### [00:05.600–00:06.000] Brief hold on the completed empty rack

Continuously hold the oblique side display of the complete empty rack, with all three levels of paired rods, shallow open top basket, three hooks, bat holder, and four casters fully installed.

The camera has only small, smooth drift, giving the structure a brief clear hold. Do not insert text or step markers.

### [00:06.000–00:07.533] Cut to the hat, three hooks, and water bottle, then move down to the base foot

Cut to a close-up of the hook end on simple ground, with the rack body temporarily displayed as empty rods. The hat proxy hangs near the three hooks, and the long bottle proxy, with a simple cap, hangs beside the hat. The start of the shot includes the arch frame, side of the top basket, mounting strip, and hook return bends.

The camera slowly moves downward along the side frame. The crown and brim leave the image at the top, and the bottle body enters the center of the image; do not make transparency, refraction, or vertical reflective effects. Further descent reveals the lower crossbars, bottom of the side frame, rectangular base foot, and two small casters. Retain the broad ground marking band and thin line in the distance, with perspective changing as the camera descends. All accessories are fixed and do not sway.

### [00:07.533–00:08.700] Cut to four balls on the lower level and begin the upward display

Cut to an oblique front close-up of the rack's lower level. One basketball proxy is at the left end and three volleyball proxies are on the right, all supported by paired crossbars. Preserve coarse ball scale, spacing among the four balls, and partial occlusion by the front rod. Do not make ball surface granules, seams, or strip patterns.

The front-side casters and base feet are visible at the bottom of the image, while empty rods and a simple background temporarily leave open space above. The camera slowly rises; the wheels and base feet leave the image downward, the lower-level balls gradually approach the bottom edge, and paired long rods and the bottle body on one side remain visible. Do not add ball-loading, throwing, or rolling actions.

### [00:08.700–00:10.033] Rise level by level to present the soccer ball and basketball levels

Continue the upward display rhythm, using compact same-direction continuity between levels to show one basketball proxy and three soccer ball proxies on the middle level, followed by four basketball proxies on the upper level. Each level is a stationary display with balls already placed. Do not show loading, and do not add a cut because of this segment's heading.

The camera maintains an oblique front view close to the rack as it moves upward. Front crossbars pass through the image, and ball sizes and perspective remain credible. Distinguish soccer balls and volleyballs using different stable auxiliary colors or values, without restoring the original panel patterns.

Near the end of the segment, the four upper-level basketball proxies occupy the main area, with the shallow top basket and arch frames at both ends entering the image above. The hat and bottle at the hook end appear only partially at the edges.

### [00:10.033–00:11.567] Cut to a high close-up of the loaded top basket and orbit toward the bat end

Cut to a slightly elevated oblique side angle. The top basket already contains six small ball proxies, arranged approximately as three front-and-back adjacent pairs, with two flattened glove proxies at the other end. The four upper-level basketballs remain below the basket, and other ball levels are partially visible. Four bats hang vertically at the near end. Preserve the support relationships among thin handles, thick barrels, simplified knobs, and the holder's open fork slots; do not make grip rings or fine category-specific contours.

The camera rises gently and makes a small arc around the rack's bat end, gradually turning from a more frontal long-side view toward an oblique end view. The top basket's depth, open grid, and bat holder's connection to the side frame gradually become exposed, and the four bats become prominent vertical structures nearby on the right.

The product and accessories do not rotate, and no emphasis circles or feature labels appear.

### [00:11.567–00:11.833] Brief defocused dissolve to the base foot on the court

The close-up of the top basket and bat end briefly goes out of focus and dissolves into the court caster close-up. Apply only a brief transition between two actually rendered three-dimensional results. Do not use the input image, extend the blur throughout the caster segment, or change the product structure.

### [00:11.833–00:14.200] Court caster close-up with a push-in and small orbit

The court's two large ground regions and broad boundary line enter the image. At the start, the rectangular base foot, part of a lower-level basketball proxy, and an adjacent caster are visible. The camera stays close to the ground, approaches one front-side caster smoothly along the base foot, and follows a small arc.

The target caster gradually moves to the center of the image and becomes clearly larger, while other wheels and balls are cropped out. The wheel body remains in contact with the ground throughout, and the simple fork, upper swivel connector, and coarse near-side foot tab gradually become clear. The ground boundary line passes diagonally beneath and behind the wheel, with perspective changing according to the viewing angle; metallic reflections, warm gloss, and the original long shadows are not required.

End with a stable view of a single wheel and its foot tab. The tab lies across the near side of the wheel body and must not be fully occluded by the fork or base foot. There is no rolling, rack displacement, or stepping action.

### [00:14.200–00:16.400] Cut to the porch and slide sideways in an arc behind the railing

Cut directly to a wider oblique view of the porch. The fully loaded rack initially occupies the upper-left area of the image, standing in front of a wall and a large door panel. The foreground railing spans the image and actually occludes part of the middle and lower levels. A sloping handrail and square post are visible at the lower right; do not replace the railing with a post-production mask.

View the product from the other long side: bats are at the left end of the image, while the hat, three hooks, and bottle are at the right end; on the middle level, three soccer ball proxies are on the left and a basketball proxy is on the right; on the lower level, three volleyball proxies are on the left and a basketball proxy is on the right; in the top basket, two glove proxies are on the left and six small balls extend toward the right.

The camera slides smoothly along the outside of the railing with a small arc. The rack gradually moves from the left toward the middle-right position, and more of the complete frame, wheels, and synchronized coarse proxy product view in the door surface become visible. Clear parallax occurs between the nearby railing and distant rack, with vertical bars successively occluding the balls.

The rack, hat, and bats do not move. The synchronized view in the door surface corresponds to the same product, not another physical entity; real glass reflection materials or the original sunlight shadows are not required.

### [00:16.400–00:16.933] Dissolve from the porch to the final garage

The porch, railing, and synchronized view in the door surface gradually fade out, while the final garage's walls, left-side door panel, and large rectangular paved ground regions fade in. The brief overlap of the two environments is a shot dissolve, not the rack passing through a wall or moving indoors.

Use the same fully loaded configuration and opposite-side viewing relationship as on the porch, with the hat and bottle on the right and bats on the left. At the end of the transition, only the final garage remains. Do not restore decorative wall indentations or dense paving textures.

### [00:16.933–00:18.270] Slow garage push-in with a slight sideways move, ending on the complete loaded rack

In the final garage, the fully loaded rack starts slightly left of center. A large wall occupies the right background, while the left door panel and vertical door edge are clear. The wall base at the bottom and the main paved ground boundaries form horizontal and diagonal relationships.

The camera slowly pushes in while moving slightly sideways and adjusting the framing, bringing the rack gradually from the left toward the center and enlarging it slightly overall. Four basketball proxies on the upper level, three soccer ball proxies and one basketball proxy on the middle level, three volleyball proxies and one basketball proxy on the lower level, six small balls and two glove proxies in the top basket, four bats on the left, and the hat and bottle on the right all remain stationary and readable. All four wheels continue to support the rack on the ground.

A corner of the car's front enters from the lower-left edge because of camera movement, occupying only a very small area without occluding the main product. The last frame holds a medium-long view of the complete fully loaded rack, without cropping the top arch frames or bottom wheels, and with no subtitles, text cards, or fade to black.

Output specification:
{"duration_seconds": 18.27, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 548}
