"""Named observation subdimensions and dimension-specific ordinal anchors.
Subdimensions organize evidence; none has an independent numeric score.
"""
POLICY={
'R1':{'name':'Spatial Layout Fidelity','subdimensions':[
 ('R1.a','Core entities and composition','whether necessary entities, counts, and components exist in corresponding states in both videos'),
 ('R1.b','Spatial topology and passages','whether connections, containment, passages, and reachability are preserved'),
 ('R1.c','Relative placement and scale','whether key initial positions, placements, proportions, and depth layers are preserved')],
 'anchors':{
 1:'The main scene and entity layout barely correspond; the spatial organization is unrelated to or opposite the requirement.',
 2:'Necessary entities, a core passage, or major spatial relations mostly fail; only local arrangement resembles the reference.',
 3:'The main scene is recognizable, but a significant entity composition, passage topology, or key spatial configuration is mismatched, impairing spatial understanding or a task relation.',
 4:'Necessary entities, the main passage, and major spatial relations hold. Confirmed local deviations in placement, scale, or secondary composition do not rewrite the core topology.',
 5:'Applicable necessary entities, core topology, and key placements and proportions have affirmative correspondence evidence, with no confirmed consequential independent layout deviation.'},
 'boundary':'Compare the same semantic state that actually occurs in both videos. Do not penalize authorized reconstruction of materials, decoration, or proxy shells. A missing action, route, or unrealized final state belongs to R4, R5, or L1; do not assume the reference final state was reached and then penalize layout. Count only independently visible layout changes in R1. Off-screen or occluded is not the same as absent.',
 'half_example':'The main passage is intact, with only a slight visible configuration shift that is less consequential than a typical score-4 deviation but still prevents a 5; 4.5 may fit.'},
'R2':{'name':'Camera Motion Fidelity','subdimensions':[
 ('R2.a','Camera-motion type and principal direction','whether static, translation, tracking, orbit, dolly, or vertical movement and its direction correspond'),
 ('R2.b','Viewing path and key perspectives','whether key sides, orbit order, and reveal relations are preserved'),
 ('R2.c','Framing stages and tracking relation',"whether the subject's placement in frame, progressive reveal from occlusion, and key observation stages occur")],
 'anchors':{
 1:'Primary camera behavior has no effective correspondence with the reference; the specified observation intent is essentially unrealized.',
 2:'The principal direction, motion type, or key viewing path is mostly wrong; only a few stages resemble the reference.',
 3:'The overall cinematographic intent is recognizable, but important orbit, side view, reveal, or tracking stages are missing or rewritten, impairing a key observation function.',
 4:'The main motion type, direction, and viewing path hold. Local framing, tracking distance, or secondary perspectives differ, but the key observation function remains.',
 5:'Applicable camera-motion types, the principal viewing path, and key framing stages have affirmative correspondence evidence, with no confirmed consequential deviation.'},
 'boundary':"Use fixed landmarks and parallax to rule out subject motion. Smoothness, technical jitter, and irregular pacing belong to Q2; shot count and order belong to R3. Compare framing stages under the contract's timing terms. One visually similar frame cannot conceal a confirmed early or late stage.",
 'half_example':'A key perspective is essentially reached but insufficiently shown, supporting 3.5 between 3 and 4. When the main function is complete and framing impact is only slight, 4.5 may fit.'},
'R3':{'name':'Shot Structure Fidelity','subdimensions':[
 ('R3.a','Shot count and order','whether actual shot structure and order correspond, without treating action subphases as cuts'),
 ('R3.b','Shot function and scale','whether the observation purpose, shot scale, and framing phase of each key shot are realized'),
 ('R3.c','Continuity and cut points','whether one-shot or transition structure and applicable numerical cut times match the temporal contract')],
 'anchors':{
 1:'Primary shot structure, order, and functions barely correspond.',
 2:'Key shots are mostly absent, out of order, or replaced; the main storyboard organization fails.',
 3:'The main narrative or display structure remains recognizable, but an important deletion, reordering, functional rewrite, unintended cut, or severe cut-time error damages a key stage.',
 4:'Key structure, order, and observation functions hold. A local secondary shot or scale differs, or a cut exceeds tolerance, without disrupting the main stages.',
 5:'Applicable shot structure, functions, and cut points have affirmative correspondence evidence. A shift within the specified tolerance is not an error.'},
 'boundary':"Judge structure and function before numerical error. For explicit timing, use the shared temporal_contract's explicit_tolerance_s, or frame_step_s if no explicit tolerance is supplied. For staged timing, use max(2 × frame_step_s, min(0.5 s, 0.1 × the shorter adjacent target-shot duration)). For semantic timing, use event structure; for one_shot, verify actual continuity. Locate cut points with intervals between adjacent native frames, not a sparse overview. A continuous pullback or tilt is not a cut. Small shifts without substantive harm do not add up to an important failure. Do not penalize authorized cuts again in Q2.",
 'half_example':'The main structure is intact and a cut only slightly exceeds tolerance without truncating a key action, supporting 4.5. A key function is partially retained, between complete and missing, supporting 3.5.'},
'R4':{'name':'Motion Trajectory Fidelity','subdimensions':[
 ('R4.a','Start, end, and traversed areas',"whether the subject or object's root path begins, ends, and passes through corresponding areas"),
 ('R4.b','Direction and turns','whether the broad travel direction, side of an obstacle, and turning topology are preserved'),
 ('R4.c','Route nodes and progress','whether key nodes, stops, and explicitly required progress stages occur')],
 'anchors':{
 1:'The root route barely corresponds; the core travel direction or destination is opposite the requirement.',
 2:'The main path and key nodes mostly fail, with only locally similar motion.',
 3:'The main motion intent is recognizable, but a significant detour, wrong destination, or missing key traversed area or turn node harms the route.',
 4:'The principal start and end, traversed areas, and direction hold. Local path, secondary-node, or explicit-progress deviations do not rewrite the main route.',
 5:'Applicable root path and key nodes have affirmative correspondence evidence, with no confirmed consequential route deviation.'},
 'boundary':'A root route is not hand or foot pose; contact and support belong to Q1. Exclude apparent motion caused by camera movement or cut projection, and authorized added choreography. Failing to show the destination is not proof of taking the wrong route; visibly reaching another destination is. Speed belongs to R4 only when the contract explicitly requires route progress. Technical pacing anomalies belong to Q2.',
 'half_example':'A key node is reached with a limited placement or progress error. Choose 3.5 or 4.5 according to whether an important route relation is harmed.'},
'R5':{'name':'Event Fidelity','subdimensions':[
 ('R5.a','Object-relation changes','whether the before-state, event, and after-state actually encoded in REF occur'),
 ('R5.b','Causal order and transitions','whether participants, action targets, dependencies, and event order are preserved'),
 ('R5.c','Functional outcome','whether the key functional end state is actually reached')],
 'anchors':{
 1:'Core events are essentially unrealized or reversed; no corresponding event chain can be established.',
 2:'Main events or key functional outcomes mostly fail; only scattered local events occur.',
 3:'The principal intent and some events are recognizable, but at least one important event, causal dependency, or key functional outcome is missing or rewritten.',
 4:'Core events, principal causal order, and functional outcomes hold, with secondary process or local transition deviations.',
 5:'Applicable key events, causal relations, and functional outcomes have affirmative evidence, with no confirmed consequential event deviation.'},
 'boundary':'Evaluate only relations actually encoded by REF and requirements that explicitly preserve them. Fingers, gait, or added choreography not encoded by the blockout belong to L1 or Q1. Not seeing a process does not prove it did not happen, and an end state does not justify inventing the full process. A visible jump directly past a required prior state is a defect. R5 evaluates transitions; R6 evaluates persistence after a state has been established.',
 'half_example':'A main event occurs and its key outcome is partly, but insufficiently, achieved, supporting 3.5. A brief secondary-process deviation may support 4.5.'},
'R6':{'name':'Subject and State Consistency','subdimensions':[
 ('R6.a','Instance identity and uniqueness','Whether the same reference instance can be mapped and tracked without substitution, duplication, or merging'),
 ('R6.b','Possession and retention','whether carrying, wearing, holding, containment, and ownership after a legitimate handoff persist'),
 ('R6.c','Persistence of established states','whether states such as open, closed, inserted, broken, or held remain established without unexplained reset')],
 'anchors':{
 1:'Core instances and states barely persist; people or objects are widely replaced, ownership flips, or states reset.',
 2:'Core identity, possession, or state repeatedly or broadly fails, making the main relations hard to maintain.',
 3:'The main narrative remains trackable, but at least one important identity substitution, incorrect possession, or unexplained reset of an established key state occurs.',
 4:'Core instances, possession, and states persist; only confirmed secondary relational deviations remain, without changing key task relations.',
 5:'Applicable key instance mappings, possession, and established states have concrete persistence evidence, without confirmed identity or state errors.'},
 'boundary':'An important identity/possession/state failure, even brief, cannot reach 4 or 5 merely because other entities are normal. Confirmed important core failure caps the score at 3.5; explain the limited impact placing 3.5 on the 3/4 boundary. Identify instances by distinguishing features and trajectories rather than category names. An additional independent person belongs to R1 counts or L1; duplication of the same identity causes independent R6 harm. Consistently depicting a child as an adult is first an instruction-following issue, not automatically a mid-video identity swap. Pure texture flicker belongs to Q2; persistent-part geometry contradictions to R7. First exclude legitimate handoffs, reflections, separate similar objects, occlusion/reappearance, and authorized changes. Unknowns do not lower the score.',
 'half_example':'A confirmed secondary possession-continuity deviation with very little impact may score 4.5. If an important object is substituted while the task remains partly fulfilled, 3/3.5 may fit; a short window does not restore 4.'},
'R7':{'name':'3D Consistency','subdimensions':[
 ('R7.a','Spatial relations across views',"whether an object's or scene's relative spatial relations across angles admit one persistent 3D explanation"),
 ('R7.b','Compatibility of persistent structure','Whether rigid parts, counts, connections, and inside/outside relations persist'),
 ('R7.c','Compatibility of reveal and return','whether the same structure remains identifiable after unocclusion, turning, and a later revisit')],
 'anchors':{
 1:'Major objects or the environment cannot be explained by a persistent 3D structure; reconstruction or topology collapse is widespread.',
 2:'Core structures are plainly incompatible in several places or main phases; primary spatial organization mostly fails.',
 3:'The scene and objects remain recognizable, but an important subject part, connection, or spatial topology has a confirmed persistent contradiction.',
 4:'Principal structures are compatible; confirmed contradictions affect local secondary parts or relations without disrupting core spatial organization.',
 5:'States with genuine additional view information support compatibility of key structures, without confirmed consequential geometric contradictions.'},
 'boundary':'Use at least two corresponding states with additional information; a full frame and its crop are not two views. First exclude perspective, flexible motion, occlusion, and authorized reconstruction. An unreached viewpoint or hidden contact affects coverage only; a penalty requires confirmed geometric contradiction. Inspect parts of principal interacting objects, not only the background. R dimensions require evidence from both the proxy and output in their respective roles; geometric persistence must be supported by actual output states.',
 'half_example':'A local small-part connection contradiction may score 4.5. Damage to an important structure with other core relations substantially preserved may score 3.5.'},
'Q2':{'name':'Visual and Temporal Quality','subdimensions':[
 ('Q2.a','Image integrity and effective clarity','whether abnormal blur, corruption, ghosting, or compression artifacts impede identification'),
 ('Q2.b','Texture and contour stability','whether a surface or edge drifts, melts, flickers, or jitters without cause'),
 ('Q2.c','Exposure and color stability','whether changes are unexplained by the scene, lights, or reasonable exposure adaptation'),
 ('Q2.d','Real temporal progression','whether unintended jumps, local stalls followed by catch-up, abnormal oscillation, or implausible speed changes occur')],
 'anchors':{
 1:'Large-scale image corruption or temporal disorder makes the video essentially unusable.',
 2:'Main periods are persistently and severely unstable or unclear, plainly impairing identification, action understanding, or continuous viewing.',
 3:'Repeated anomalies, clear stall-and-catch-up or jumps during important action, or conspicuous image damage occur, although the video remains viewable and understandable overall.',
 4:'Confirmed technical anomalies are local and slight. Overall viewing is continuous and main action phases are not substantially damaged.',
 5:'Major evaluable periods are clear, textures and exposure stable, and real action progression has concrete consecutive-frame evidence, with no confirmed substantive technical anomaly.'},
 'boundary':'The four checks produce one dimension score, with no separate weights or averaged component scores. Score OUTPUT only. Use the prompt only to interpret the target medium and authorized edits, effects, or slow motion. Holding a pose, anticipation, normal starts and stops, perspective-related speed changes, reasonable animation timing, depth of field, and motion blur do not automatically lower the score. Pixel changes do not prove smoothness, and several similar frames do not prove a freeze; if the background changes, do not claim the entire frame froze. Inspect actual presentation timestamps and chains before, during, and after a suspected anomaly. A sampling gap is not a video frame skip. Do not claim native-frame inspection when an opaque video API may have sampled internally. Distinguish source-video defects from scaling or compression introduced by evidence display. A cut timed incorrectly relative to REF belongs to R3 alone; any separate harm to temporal viewing must have its own evidence.',
 'half_example':'4.5 for an otherwise stable clip with a brief, slight local jitter; 3.5 when an important stage suffers a limited but definite disturbance between the 3 and 4 anchors.'}
}
POLICY.update({
 'L1':{'name':'Instruction Following','subdimensions':[
 ('L1.a','Subjects and attributes','Task-identifiable subjects and functions; local shape and patterns are supporting requirements'),
 ('L1.b','Actions and functional outcomes','Complete principal actions, necessary processes, and actual functional outcomes'),
 ('L1.c','Spatial and participant relations','Necessary participants, object possession, and functional interaction relations'),
 ('L1.d','Timing and presentation requirements','Task-meaningful counts, order, and readable presentation; decimal timestamps and composition without functional impact are supporting')],
 'anchors':{1:'The primary task is essentially not performed, is reversed, or has only superficial similarity.',
 2:'Only scattered subjects or actions are present; most primary task relations and outcomes fail.',
 3:'Task intent is recognizable, but a decisive principal action or functional outcome fails, or multiple principal task stages are seriously absent.',
 3.5:'The principal task broadly remains, but a core unit has substantive partial failure; shape, composition, or decimal-time mismatch alone is insufficient.',
 4:'The principal task is functionally complete, with conspicuous supporting deviations that do not change it.',
 4.5:'The principal task is complete, with only negligible, harmless supporting differences.',
 5:'The principal task and meaningful supporting requirements have sufficient affirmative evidence, without confirmed significant deviations.'},
 'boundary':'Assess L1 against the task intent and functional contract frozen from the source prompt. Below 4 requires consequence_test identifying actual core functional loss. Supporting-item count does not determine the anchor; unknowns are neither failures nor passes; R/Q findings do not automatically transfer to L1.',
 'half_example':'A complete core with different opening cropping may score 4. Failure to complete actual jumping, mechanical transmission, or other functions still lowers the score according to its actual consequence.'},
'Q1':{'name':'Physical Plausibility','subdimensions':[
 ('Q1.a','Action structure','whether coordination of joints, action phases, and body or object movement is plausible for actions that actually occur'),
 ('Q1.b','Contact and support','whether contact establishment, weight bearing, separation, and transfer are compatible, without sliding, penetration, or levitation'),
 ('Q1.c','Coordination, center of mass, and inertial response','whether weight shifts, exertion, acceleration and deceleration, reaction, and secondary motion are credible')],
 'anchors':{
 1:'Main motion is broadly implausible; body or object action structure, support, and response collapse across the clip.',
 2:'Main actions continuously and visibly violate observable support, motion structure, or force response; only isolated moments work.',
 3:'Main actions are recognizable, but a key phase has confirmed significant sliding, penetration, impossible support, obvious stiffness or weightlessness, or missing exertion response.',
 4:'Structure, support, and coordination of the main actions that actually occur are broadly credible. Localized stiffness, lightness, insufficient weight shift, or small contact deviations do not destroy the main action.',
 5:'Main action phases, contact and weight transfer, and inertial or secondary responses have affirmative continuous evidence and feel naturally convincing, with no confirmed consequential action-quality limit.'},
 'boundary':'Score only actions that actually occur in OUTPUT. Failure to perform an instructed action belongs to L1; do not penalize the absent action again in Q1 or award an automatic 5 because the output contains little action. Lack of penetration alone does not prove natural motion. Locate an actual action, then inspect the continuous chain of contact establishment, load or weight shift, and release. Reasonable exaggeration is allowed for the target medium, but visible exertion, support, and coordination must remain compatible. An unseen contact point limits coverage; do not guess invisible forces. Freezing or jumps in pixel progression belong to Q2. If an independent support or exertion defect also exists, describe that distinct Q1 harm rather than copying the same observation twice.',
 'half_example':'3.5 when a key action partly works but a significant phase has limited distortion; 4.5 when the main action is natural with a slight local coordination or response limit. Cite the actual action interval and impact. Do not lower Q1 for a difficult action that was never performed.'},
'Q3':__import__('q3_policy').Q3_POLICY
})
from r67_policy import revise
POLICY=revise(POLICY)
from temporal_policy import revise as revise_temporal
POLICY=revise_temporal(POLICY)
OTHER_SUBDIMENSIONS={}
HALF_RULE='All 11 primary dimensions use 1–5 scores in 0.5-point increments per assessment. Integers are substantive anchors; half points reflect confirmed impact between adjacent anchors, not unknowns, subitem counts, defect counts, or expected model rankings. First assess harm to core relations, then extent, duration, and recoverability. Subdimensions organize evidence, receive no independent numeric scores, and are not averaged by pass count.'

def rubric_block(dim):
 p=POLICY[dim]
 s=f'{dim} {p["name"]}\nSubdimensions: '+'；'.join(f'{i} {n}：{q}' for i,n,q in p['subdimensions'])+'。\n'
 s+='\n'.join(f'{n}: {p["anchors"][n]}' for n in p['anchors'])
 return s+'\nBoundary: '+p['boundary']+'\nHalf-point example: '+p['half_example']+'\n'

def markdown():
 text='# Complete Scoring Anchors\n\n'+HALF_RULE+'\n\nThe 35 subdimensions organize observations without independent scores. Unknowns do not automatically lower scores, and complex scenes are not mechanically penalized for having more checks.\n'
 for d,p in POLICY.items():
  text+=f'\n## {d} {p["name"]}\n\n| Subdimension | Observation question |\n|---|---|\n'
  text+=''.join(f'| {i} {n} | {q} |\n' for i,n,q in p['subdimensions'])
  text+='\n| Score | Criterion |\n|---|---|\n'+''.join(f'| {i} | {p["anchors"][i]} |\n' for i in p['anchors'])
  text+='\n'+p['boundary']+'\n\nHalf-point example: '+p['half_example']+'\n'
 text+='\n## Other Retained Subdimensions\n\n'+''.join('- '+d+'：'+'；'.join(n for _,n in v)+'。\n' for d,v in OTHER_SUBDIMENSIONS.items())
 return text
