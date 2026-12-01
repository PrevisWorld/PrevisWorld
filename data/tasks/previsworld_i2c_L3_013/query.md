# CASE_ID: amazon_sports_abc00066_i2v

## 1. Target result

Independently produce a product showcase video of a mobile ball storage rack with no people on screen: start with a wide garage view of the fully loaded rack, cut to unattended automatic assembly in a gray studio, then show the hooks, ball positions, top basket, bat rack, and casters, and finally show the fully loaded rack on a porch and in another garage. The target is **L3 detailed geometric clay model**. The video rendered in this production is the official deliverable; there is no subsequent video processing stage.

Complete the modeling, animation, cameras, inspection and repairs, and official video. Preserve the product proportions, slender rods, actual mesh basket, major ball-surface panels and seams, accessory silhouettes, caster details, component joints, support, and environmental occlusion. Do not reduce them to a small number of basic geometric proxies. Remove the original precise colors, leather grain, fuzz, wood grain, metallic appearance, vehicle reflections, and photorealistic effects. Do not restore these appearance requirements based on the input image.

Use **Blender 4.5.3 LTS**. **Cycles must be used to render and finally export the clay model video**. All three-dimensional imagery in the official final video and the delivered project must use Cycles. Use simple matte materials, stable auxiliary colors, and basic lighting to make the geometry readable: distinguish the main rod frame with medium-dark gray, and distinguish the identities, components, and layers of balls, accessories, and environments with light gray and a small amount of low-saturation auxiliary color. Auxiliary colors must be applied to the Base Color of the materials actually used for Cycles rendering, not merely to viewport display colors. Express the necessary bottle transparency and the synchronized view within the glass door in simplified form as specified below, without pursuing realistic refraction or reflection. Depth of field, defocus, motion blur, volumetric effects, and reproduction of the original video's light-dark patterns or shadows are not required.

The final video must be **1280x720, landscape, 100% output scale, constant 30 fps, frames 1 through 548**. The nominal video track duration is **18.27 seconds**; the actual encoded duration of 548 frames at 30 fps is approximately 18.2667 seconds, and the final frame begins at approximately 18.233 seconds. Frame 1 corresponds to 0 seconds; time t corresponds to frame round(t x 30)+1, clamped to frames 1 through 548 when outside the valid range. Do not change the overall playback speed, stretch the timeline, or merely change the encoding frame rate; the final state must be reached at frame 548.

There are no people, arms, or assembly tools at any time. Do not reproduce ordinary product text, bottle printing, brands, or logos in the scene; preserve their existing carriers and structures that affect the silhouette, and do not add blank labels to cover them. Ignore product titles, step labels, feature cards, hand-drawn emphasis circles, subtitles, watermarks, and other added graphics: do not model, texture, or composite them, and do not replace them with blank strips or color blocks. Ignore sound; do not supplement visual facts based on the audio track, and do not produce dialogue, music, or sound effects. The final video has no audio track.

Deliver the following in `/workspace/exports/`:

- `scene.mp4`: the complete video actually rendered from the delivered project using Cycles, H.264 encoded, with yuv420p pixel format and no audio track.
- `scene.blend`: reopenable, editable, and replayable, containing the final scene, animation, cameras, lights, materials, and necessary self-created resources and caches.
- `generated.py`: complete Blender Python source code that can execute independently and rebuild the delivered scene.
- `scene_manifest.json`: entity, shot, and event records consistent with the final project and video.

Place temporary frames, previews, logs, and inspection records in `/workspace/work/`. Do not deliver only code, still frames, or production instructions.

## 2. Reference roles

The executor receives only this query and the sole input image `/workspace/reference/input.png`, with no original video, other source frames, or contact sheet. Do not request to view, retain, or compare against those materials. The input image constrains the subject, entity counts, geometric proportions, relative positions, poses, occlusion, and starting composition at 0 seconds; subsequent actions, environments, camera work, and timing are specified by the text. The representation granularity and appearance must follow this query's L3 requirements. Do not restore colors, textures, materials, lighting, or shadows removed at this level based on the input image.

**The input image is for observation and modeling constraints only. All output frames, including the first frame, must be actually rendered from the three-dimensional scene. Do not use the input image as a texture, background, projection, or compositing input, and do not pack it into the project.** If the input image contains a red guide line, that line is not an entity, surface texture, or subject movement path and must not appear in any rendered frame; this case has no additional red trajectory requirement.

Do not read other cases, external ready-made assets, or supplementary visual references, and do not call external asset search, download, or generation services. Downloading textures from the internet is prohibited, including color, normal, roughness, displacement, HDRI, environment maps, and material packages containing these files; do not circumvent this through webpage screenshots, caches, or third-party downloads. Use only procedural geometry, simple material nodes, world environments, basic lights, and general-purpose tools. Scripts, projects, and inspection records created during production of this case may be used. Save self-created resources and necessary caches with the project and accurately state their sources. Do not substitute textures or detailed materials for key structures.

If the execution environment provides Blender MCP (service name blender), `get_scene_info` may be used to query the scene, `execute_blender_code` to create or modify the scene, animation, materials, and cameras, and `get_viewport_screenshot` to obtain auxiliary viewport screenshots; use the complete names, prefixes, and parameters defined at runtime. Blender CLI and FFmpeg may also be used. Connect only to this case's scene; do not inspect other concurrent cases.

Use the fastest effective inspection method for each purpose: verify specifications, component positions, and contact through numerical and animation evaluation checks; use the viewport, Workbench, or fast EEVEE checks for structure, composition, occlusion, both sides of cuts, and motion. Before official completion, use the necessary representative Cycles frames from the final project to verify the first frame, thin rods and mesh basket, major ball-surface seams, bottle boundaries and thickness, casters and pedals, synchronized view within the glass door, railing occlusion, and final state, and repair affected parts. Cycles samples must also verify the actual matte materials, auxiliary colors, basic lighting, and geometric readability before officially rendering the complete video.

Fast previews cannot replace the final Cycles video. Do not rerender the entire video after every adjustment. Save previews and official frames separately; temporary engine settings must not contaminate the final project. Restore Cycles and the specified settings before the official save and render. The video must not mix in preview frames from other engines.

Save `render.log`, `review_rounds.json`, `production_done.json`, and `production_environment.json` in `/workspace/work/`. Record the purpose, time, scene version, engine, resolution, key quality settings, findings, and repairs for each inspection; record numerical checks and actual visual inspections separately. There is no fixed number of inspection rounds. Do not repeat checks that yield no new information, and do not calculate or verify hashes. Verify the actual Blender version, the device actually used, the final Cycles engine, dimensions, output scale, frame rate, 548 frames, and duration. Save evidence of actual execution, rendering, and encoding, and the sources of self-created resources. GPU availability does not mean actual GPU use has been confirmed. Record unknowns or failures truthfully, and do not write complete if unfinished.

Before delivery, reopen `scene.blend` to verify animation and resources, confirm that the source code can independently rebuild the scene, fully decode `scene.mp4`, and verify H.264, yuv420p, no audio track, dimensions, constant frame rate, frame count, timestamps, and duration. Use actual rendering records to confirm that the entire official final video comes from Cycles.

`scene_manifest.json` contains five main fields:

- `SCENE_TITLE`: record the title of the target clay model video.
- `SCENE_SUMMARY`: record a summary of the actually implemented scenes and main actions.
- `SHOT_PLAN`: record the actual shot time intervals and cameras.
- `ENTITY_MANIFEST`: record the correspondence between entities and actual object names in the project.
- `KEY_EVENTS`: record key event times and contact and support relationships.

Maintain stable identities for the product and accessories; multiple components may correspond to one entity. Do not list newly exposed faces of the same product in different shots as new products. Action segments within a shot do not automatically count as cuts. Record the actual L3 representation; there is no requirement to record removed PBR, reflective appearance, or focus effects. Do not enter unverified passing conclusions.

## 3. Must preserve

### Product body and structure

The subject is always the same mobile storage rack, using a simple medium-dark gray matte material. Its front forms a slightly tall, wide rectangle, with enough width to hold four large balls side by side. Its overall depth is distinctly less than its width and height. The frame is slender and open, with no solid back panel, side panels, or shelves.

Each end has a narrow, tall inverted-U side frame: the front and rear uprights connect continuously at the top through a rounded arc, whose crest is higher than the top basket. The rods have actual thickness and continuous curvature; do not replace them with line textures. Spray-painted metal grain, narrow bright edges, or metallic reflections are not required.

Between the end uprights are three tiers of paired front and rear long horizontal rods, totaling six main ball-support rods. Large balls are jointly supported by the two rods on each tier, with the front rod occluding a small lower portion of each ball. The clear spacing between tiers is slightly larger than a ball's diameter. Preserve the front-to-rear rod spacing and the depth of each tier; balls must not be embedded in rods or float unsupported.

At each bottom end is a rectangular base foot extending along the rack's depth, with its front and rear ends extending beyond the uprights. There are four small casters beneath the base feet, one at each front and rear end of each foot. Each caster consists of a thick tire, fork, upper circular swivel joint, and mounting shaft. Use dark gray for the tire and lighter gray matte materials to distinguish the fork and joint. In close-up, the circular connection point on the side of the fork and the locking pedal close to the wheel surface must be recognizable. The pedal is a thin, slightly curved solid, not a painted symbol. The casters are much smaller than a basketball, and the tires provide actual support against the ground.

At the top is a shallow rectangular mesh basket spanning the rack's width, below the two end arches. Preserve the thin rim, shallow side walls flaring slightly outward, repeated fine horizontal wires, and longitudinal mesh bottom. The wires are geometry with thickness. Preserve actual openings and see-through relationships on the sides and bottom; do not replace them with an opaque tray. Reproduction of fine-grid shadows is not required.

Three side-by-side hooks are mounted outside the top of one end, with a mounting strip connected to the side frame. Preserve the thickness and segmentation of the covering on the lower hook bodies, with upward-curving J-shaped tips. Use a stable low-saturation auxiliary color for the covering, distinguishing it from the dark gray mounting strip, without reproducing the vivid red color or coating appearance. A cylindrical water bottle hangs vertically nearby.

At the upper part of the other end is a laterally projecting bat bracket with repeated open fork slots, supporting four vertically hanging bats. The bat handles point upward, with disc-shaped knobs at the top and slender grips. Preserve readable major ring-shaped contours. The middle section uses a lighter auxiliary color, gradually widening downward into a thick barrel in a darker auxiliary color, with a rounded bottom end. Do not simplify them into four straight cylinders of equal thickness. Fine grip texture or the original black-and-white materials are not required.

Preserve a few visible holes and fastening points at upright joints. Retain only local structures related to rod connections; do not add large numbers of decorative screws.

### Balls and accessories

The fully loaded display has a fixed total of twelve large balls:

- Four basketballs on the upper tier.
- One basketball and three soccer balls on the middle tier.
- One basketball and three volleyballs on the lower tier.

Basketballs are slightly larger than the other two ball types. Use a uniform simple matte auxiliary color and preserve the major recessed seams curving along the spherical surface. Do not preserve grain, leather appearance, or warm highlights.

Soccer balls retain their major polygonal panel layout, pentagonal regions, and panel seams, with a small number of light gray and medium gray regions aiding recognition. Do not pursue the original black-and-white colors or detailed surface appearance, and do not replace the panel layout with arbitrary spots.

Volleyballs retain the major panel boundaries formed by curved strips and their curved surface seams. Use simplified grayscale segmentation to clearly distinguish them from the polygonal layout of soccer balls; remove leather grain and precise reproduction of the black-and-white pattern.

The opening view looks from slightly in front of the hook end. The middle- and lower-tier basketballs are at the left end of the image, the soccer balls and volleyballs occupy the three positions to their right on their respective tiers, and the bats are at the right end of the image. The porch and final garage views look from the other long side, reversing the screen-left/right relationships: bats on the left, hooks and bottle on the right, and middle- and lower-tier basketballs on the right. Express this through appropriate camera orientation; do not swap accessory or ball positions within the same shot.

In the opening, the top basket contains six small balls, distributed from the left half toward the middle of the basket, with two small sports gloves at the right end. Use the input image to determine the first-frame small-ball sizes, placement, mutual occlusion, and visible glove silhouettes. Do not guess ball types that cannot be clearly seen; do not use the input image to restore original color distributions or surface details. Use light gray and a small amount of stable auxiliary color for the small balls, and different gray values to distinguish the gloves.

The later top-basket close-up, porch, and final garage display show six tennis balls, arranged approximately as three front-to-back adjacent pairs. Use a consistent light auxiliary color for the tennis balls and preserve their major curved seams, without creating fuzz. Place two gloves at the other end of the basket, distinguished by lighter and darker auxiliary colors respectively. Preserve flattened palms, finger silhouettes, and edge contours; do not make them featureless blocks. This is a display configuration after an editing cut; do not animate small balls changing color or type, or gloves moving on their own.

Preserve the visible forms and occlusion of the hat and bottle at the hook end in the opening according to the input image, without treating shadows in the original image as appearance reproduction requirements. In the hook-function close-up, the baseball cap retains a domed crown, major panel seams, a small top button, and an outward-projecting curved brim, and hangs below the hooks. Beside it is a slender water bottle; preserve its cylindrical cap, neck hanging loop, curved body, and lower-edge thickness. Express the bottle body with functionally simplified transparency and clear boundaries. Vertical highlights, realistic refraction, and bottle printing are not required. Do not add unknown liquid or objects inside.

On the porch and in the final garage, the hat uses a light matte material, the bottle body uses darker functionally simplified transparency, and the cap uses a light matte material. Keep auxiliary colors stable within each continuous shot. Do not restore the original video's precise colors, and do not use color-change animation to represent display configurations after cuts.

### Environments and spatial representation

All environments use simple matte materials and basic lighting, preserving site layouts, surface boundaries, solid thickness, occlusion, and contact. Ground markings are actual planar regions only, not floating thick slabs; express major architectural seams and structural contours through geometry. Remove textures, wear, original reflections, photorealistic sunlight patches, and specific shadow patterns.

**Opening garage:** The rack is near a wall corner, in a medium view toward the right. Large wall surfaces occupy the left and upper areas. Behind the rack on the right is a horizontally extending panel surface; preserve its outer frame and large internal rectangular subdivisions without creating wood grain. Keep the floor flat. Near the lower right are two parallel parking lines, expressed as simple low-saturation color regions. Basic lighting must make the rack, balls, and wall-floor relationships clear, without reproducing wall light-dark divisions, window-frame shadows, or ground reflections of the vehicle and product.

The foreground shows part of a car, with its curved roof spanning the bottom of the image, a large dark rounded-rectangular sunroof, sunroof frame, and body seams. The edge of a dark side window is also visible at the lower right. There is no need to build an unseen complete car model, but the visible roof and side must have continuous curvature and thickness and cannot be replaced with a flat occluder. Use a light gray matte material for the body and dark gray regions for the sunroof and side window. Paint reflections are not required.

**Assembly studio:** A seamless gray background and gray floor, with no clutter in wall corners. Place the product slightly right of center, leaving the left empty. Use basic soft lighting to make rod thickness, component gaps, and ground contact readable. Do not add the opening garage's window shadows.

**Hook and ball-position function display:** A light gray floor with a wide ground marking band and thin boundary lines in the distance, distinguished with stable auxiliary colors. No new wall cabinets or other equipment. Preserve changes in floor perspective caused by camera elevation changes. Use basic lighting to make the rod frame, hat, bottle, balls, and contact readable, without creating faint floor texture or ball-surface grain.

**Caster display court:** The floor has two large color regions, with a wide light-colored boundary line between them and part of a light-colored corner or rectangular marking visible on the right. Use low-saturation auxiliary colors instead of the original saturated orange and dark red, preserving the marking layout and relationships beneath and behind the wheels. Basic lighting must make tires, forks, joints, and pedals clear. Warm metallic reflections, long shadows, depth of field, and transition blur are not required.

**Porch:** The fully loaded rack stands in front of a wall and large glass door, with a railing in the foreground. The railing includes a wide, thick horizontal handrail, evenly spaced thin square vertical bars, thicker square posts, and a sloped handrail extending downward on the right. Preserve rod cross sections, thickness, and connections. The railing actually occludes the middle and lower parts of the rack; it is not a post-production mask. Do not create wood grain.

Preserve the major joints in the paved ground. On the left, the main block boundaries of irregular stone paving are visible. The porch edge post is square. The glass door on the right has a thin frame and vertical divisions; retain a closed door surface, not an opening. Replace the original views of the railing, ball rack, and floor within the glass door with a synchronized simplified geometric view constrained to the door's glass area, preserving corresponding orientation, position, actions, and occlusion. Realistic reflective appearance is not an acceptance-check target. The product view within the door is not another physical unit and does not form a passage. The content behind the glass is unclear; do not invent rooms or furniture. Basic lighting must make the door frame, railing, and product layers readable, without reproducing long sunlight shadows or mottled light and dark.

**Final garage:** On the left is a wooden door or panel surface, expressed with a matte auxiliary color, adjoining a light gray vertical frame. Behind and to the right is a light gray wall; preserve the sparse shallow circular indentations in the wall. At the bottom is a wide, low horizontal step or wall base. The ground consists of large dark gray rectangular paving tiles with clear joints; do not create finely rough tile-surface texture. The fully loaded rack stands on the tiles with clear four-wheel support. In the final segment, only a front corner of a light-colored car is visible at the lower left. Do not expand it into another subject or add logos, license plates, or people.

## 4. Allowed reconstruction

Based on the input image's geometric constraints and the text, freely choose modeling, basic lighting, simple material, and animation implementation methods for the detailed clay model, including curved rods with actual thickness, actual mesh wires, major ball-surface seams, cap-crown and glove surfaces, gradually changing bat contours, caster forks, and thin curved pedals. Do not restore L4 appearance through grain textures, fuzz, wood grain, metallic reflections, vehicle paint, or realistic refraction.

You may build sufficiently complete continuations of camera-visible geometry, but unseen backs in the input image must only be reasonable structural continuations. Do not invent hidden interfaces, extra rooms, or new subjects.

Independent movable components may be prepared for assembly, and separate scenes or product instances may be set up for different environments; product shape, component counts, and identity correspondence must remain consistent. Use a cut between empty-rack assembly and fully loaded display; no additional ball-loading process is needed. The assembly segment may show components moving smoothly into place without human operation, but do not add robotic arms, people, tools, sparks, or explanatory graphics.

During the display stage, the rack, balls, hat, bottle, bats, car, and environment remain stationary. Image displacement, enlargement, and exposure of new surfaces must result from actual camera movement. Do not imitate camera movement with whole-product translation, two-dimensional scaling, or background sliding. The camera must clearly show the caster locking pedal, but do not create a stepping or automatic locking demonstration without visual evidence.

Short dissolves between actual three-dimensional rendered images are allowed only at the specified editing transitions; defocus or blur is not required. Do not replace all animation with dissolves, and do not use the input image in any compositing. Even when the subject is stationary, maintain correct contact, occlusion, and camera-dependent relationships in the synchronized view within the door's glass area.

## 5. Shot plan and sound requirements

The following is the sole continuous timeline. Action segments do not automatically represent cuts; change shots or scenes only where explicitly marked as a cut. Ignore sound throughout and deliver a silent final video.

### [00:00.000–00:02.200] Move over the car roof and approach the fully loaded rack

Rebuild the subject, counts, proportions, placement, occlusion, and starting composition of the first frame based on the input image, with appearance expressed at L3 as specified here: an elevated oblique downward view, with the curved car roof and dark sunroof spanning the bottom foreground, and the fully loaded rack beside the wall on the right. Maintain the corresponding positions of walls and floor, the subdivided panel surface behind the rack, and the parallel ground markings. The twelve large balls, six small balls and two gloves at the top, accessories on both sides, and four wheels retain their initial placement.

The camera slowly moves forward and slides slightly right, passing over the car roof while continuously facing the rack. The product gradually grows larger and moves from right of center toward a more central position; the roof recedes toward the bottom and lower right of the image, leaving only a small amount of car body on the right near the end. Walls, panels, floor, and markings change perspective with the view. Do not add a sweeping light. There is no self-propelled product motion or ball rolling, and no title graphics appear.

### [00:02.200–00:02.733] Cut to the gray studio; join the side frames to the base feet

Cut directly to the seamless gray studio in an oblique downward side view. The two inverted-U end frames are separated from each other, with the base feet below them and no balls, top basket, hanging accessories, or casters yet. The camera is nearly stationary, with only very slight drift.

Both side frames descend smoothly in synchronization and connect to their respective rectangular base feet, forming the two vertical end supports. They remain stable after joining. Use component spacing and basic contact shadows to make the descent and joining readable. Do not show hands or tools.

### [00:02.733–00:03.333] Position the paired horizontal rods on three tiers

Continue directly from the preceding segment. The six main long ball-support rods move between the two side frames in three tiers, with one front/rear pair per tier. Their ends align with the upright connection points and then stop steadily. The rack's shallow depth and front-to-rear rod spacing must be readable during the process; do not overlap all horizontal rods in a single plane.

The camera retains its oblique side angle and empty space on the left, with slight drift. The full rack width and both end base feet remain in frame.

### [00:03.333–00:03.633] Fasten the joints and stabilize the basic frame

Complete fastening at the ends of the long rods and side frames, retaining a brief action of small connection points or screws moving into place. Fasteners move only around actual joints; do not add exaggerated large bolts, tools, or decorative mechanical structures.

The three tiers of ball-support rods, bottom connections, and two end base feet form a stable empty frame. Components do not wobble or penetrate one another.

### [00:03.633–00:04.300] Install the top basket, three hooks, and bat bracket

The shallow rectangular mesh basket descends from above into the space between the arches, with its actual mesh bottom and shallow side walls clearly visible. The mounting assembly for the three hooks approaches from outside the hook end, and the bat bracket approaches from outside the other end, each connecting to its upper mounting position. Distinguish the hook coverings and mounting strip with simplified auxiliary-color regions.

Each of the three component groups reaches its position and stops. The basket's size matches the rack width, and both arch crests remain higher than the basket rim. There are no balls, hat, bottle, or bats at this point, and no casters.

### [00:04.300–00:05.600] Install four wheels and lower the empty rack to the floor

The four casters approach their respective mounting positions from beneath the base feet and connect. Light gray forks and dark gray small wheels provide clear component differentiation. The rack may briefly remain above the floor during installation, then descends smoothly as a whole until all four tires contact the floor.

Clearly show the change from being above the floor to four-wheel support. Once all four wheels support it, the rack stops and does not continue sliding. Adjust the camera slightly so the complete empty rack, upper accessory brackets, and all four wheels are readable.

### [00:05.600–00:06.000] Brief hold on the completed empty rack

Continuously maintain the oblique side display of the complete empty rack, with all three tiers of paired rods, shallow mesh basket, three hooks, bat bracket, and four casters installed. The camera has only slight smooth drift, allowing a brief clear hold on the structure. Do not insert text or step markers.

### [00:06.000–00:07.533] Cut to the hat, three hooks, and bottle, then move down to the base foot

Cut to a close-up of the hook end over a light gray floor. The main rack is temporarily displayed with empty rods, with a baseball cap hanging near the three hooks and a slender water bottle with a cylindrical cap hanging beside it. The shot initially includes the arch frame, basket side, mounting strip, and curved hook tips.

The camera slowly moves down along the side frame. The cap crown and brim leave the image upward, and the bottle body enters the center of the image. Keep the neck hanging loop, bottle boundaries, and lower-edge thickness readable; changes in highlights or refraction are not required. Continued descent reveals the lower horizontal rods, bottom of the side frame, rectangular base foot, and two small casters. The ground marking band is in the more distant area. Basic lighting makes accessories, rods, and support readable. All accessories are fixed and do not swing.

### [00:07.533–00:08.700] Cut to the four lower-tier balls and begin the upward display

Cut to an oblique front close-up of the rack's lower tier. One basketball at the left end and three curved-panel volleyballs on the right are all supported by paired horizontal rods. Preserve major ball-surface seams, the size difference in basketball and volleyball silhouettes, and the front rod's occlusion of the lower ball surfaces, without creating grain. The front-side casters and base feet are visible in the lower image, while the upper area initially leaves empty space with bare rods and a light gray background.

The camera slowly rises. The wheels and base feet leave the image downward, and the lower-tier balls gradually approach the bottom edge. The paired long rods and bottle body hanging at one side remain visible. Do not add ball-loading, throwing, or rolling actions.

### [00:08.700–00:10.033] Rise through the tiers to show the soccer-ball tier and basketball tier

Continue the upward product-display rhythm, using compact tier-to-tier continuity in the same direction to show the middle tier with one basketball and three polygonal-panel soccer balls, followed by the upper tier with four basketballs. Each tier is a stationary display with balls already placed; do not show hands loading them.

The camera moves upward close to the rack in an oblique front view. Front horizontal rods pass through the image, and ball sizes and perspective remain continuously credible. The polygonal panel boundaries of the middle-tier soccer balls must be clearly different from the curved panels of the lower-tier volleyballs. Near the end of the segment, the four upper-tier basketballs occupy the main area, with the shallow mesh basket and both end arches entering the image above them. The hat and bottle at the hook end appear only partially at the edge.

### [00:10.033–00:11.567] Cut to an elevated close-up of the loaded top basket and orbit toward the bat end

Cut to a slightly elevated oblique side angle. The top basket now contains six tennis balls and two gloves, one light and one dark. The tennis balls retain major curved seams, and the gloves retain palm, finger, and edge silhouettes. The four upper-tier basketballs remain beneath the basket, with parts of the other ball tiers visible. Four bats hang vertically at the near-side end; their knobs, major ring-shaped grip contours, gradually widening barrels, and the bracket's open fork slots are distinguishable.

The camera rises smoothly and makes a small arc around the rack's bat end, gradually moving from a more frontal long-side view toward an oblique end view. The basket depth, mesh bottom, and connection between the bat bracket and side frame gradually become visible, and the bats become prominent nearby vertical structures on the right. The product and accessories do not rotate, and no emphasis circles or feature labels appear.

### [00:11.567–00:11.833] Brief dissolve from the top-basket close-up to the court base foot

Apply a short dissolve between the top-basket and bat-end close-up and the court caster close-up, using only the two actual three-dimensional rendered sequences. Before the transition, retain the loaded top basket and stationary bats; afterward, reveal the court base foot, casters, and ground markings. Defocus or blur is not required, and the product structure does not change.

### [00:11.833–00:14.200] Court caster close-up, pushing in with a small orbit

The court's two large color regions and wide light-colored boundary line enter the image. Initially, the rectangular base foot, part of a lower-tier basketball, and adjacent casters are visible. The camera stays close to the ground, smoothly approaches one front-side caster along the base foot, and makes a small arc.

The target caster gradually moves to the center of the image and becomes distinctly larger, while other wheels and balls are cropped out. The tire remains in contact with the ground, and the fork, upper circular swivel joint, circular side connection point, and curved locking pedal become increasingly clear. Use matte grayscale to make the parts readable; changing metallic reflections are not required. The ground boundary line passes diagonally beneath and behind the wheel, with its perspective changing with the camera.

End with a stable view of a single wheel and pedal: the pedal lies across the near side of the tire and must not be completely occluded by the fork or base foot. There is no rolling, rack displacement, or stepping action.

### [00:14.200–00:16.400] Cut to the porch and slide in an arc behind the railing

Cut directly to a wider oblique view of the porch. The fully loaded rack initially occupies the upper-left area of the image, standing in front of the wall and glass door. The foreground railing spans the image and occludes part of the middle and lower tiers; a sloped handrail and square post are visible at the lower right.

View the product from the other long side: bats at the left end of the image, the light-colored hat, three hooks, and darker simplified transparent bottle at the right end; three soccer balls on the left and a basketball on the right on the middle tier, and three volleyballs on the left and a basketball on the right on the lower tier. In the top basket, the gloves are on the left, and the six tennis balls extend to the right.

The camera slides smoothly along the outside of the railing with a small arc. The rack gradually moves from the left toward the middle-right, revealing more of the complete frame, wheels, and synchronized simplified view within the glass door. The nearby railing and distant rack produce clear parallax, with vertical bars successively occluding the balls. The rack, hat, and bats do not move, and the corresponding product view within the glass door is not another physical unit. Basic lighting keeps the porch structure and occlusion clear; long sunny-day shadows and realistic reflections are not required.

### [00:16.400–00:16.933] Dissolve from the porch to the final garage

The porch, railing, and synchronized view within the glass door gradually fade out, while the wall with shallow indentations, left-side door panel, and dark gray paving tiles fade in. The brief overlap of the two environments is a shot dissolve; do not depict the rack passing through a wall or moving indoors.

The product uses the same fully loaded configuration and opposite-side viewing relationship as on the porch, with the light-colored hat on the right and bats on the left. Only the final garage remains when the transition ends.

### [00:16.933–00:18.270] Slow garage push-in with a slight sideways move, ending on the complete loaded rack

In the final garage, the fully loaded rack starts left of center. The right-side background is a light gray wall with sparse shallow circular indentations; the left door panel and light gray vertical door edge are clear. The bottom wall base and dark tile joints form horizontal and diagonal relationships.

The camera slowly pushes in while making a slight sideways move and framing adjustment, bringing the rack gradually from left of center to near the center and making it slightly larger overall. The four upper-tier basketballs, three soccer balls and one basketball on the middle tier, three volleyballs and one basketball on the lower tier, six tennis balls and two gloves in the top basket, four bats on the left, and light-colored hat and bottle on the right all remain stationary and readable. All four wheels still support the rack on the paving tiles.

A front corner of a light-colored car enters from the lower-left edge due to camera movement, occupying only a very small area and not obscuring the main product. The final frame holds a medium-wide view of the complete fully loaded rack, with neither the top arches nor bottom wheels cropped. There are no subtitles, text cards, or fade to black.

Output specification:
{"duration_seconds": 18.27, "audio": "silent", "fps": 30.0, "codec": "H.264", "shot_structure": "multi", "orientation": "landscape", "deliverables": ["scene.mp4", "scene.blend", "scene_manifest.json", "generated.py"], "width": 1280, "height": 720, "end_frame": 548}
