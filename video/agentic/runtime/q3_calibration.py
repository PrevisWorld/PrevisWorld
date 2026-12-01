"""Style/visibility/impact calibration. No score inference or model ranking."""

GUIDE = "### Q3 calibration protocol\n\nSeparate the target style, clearly visible subjects, and the impact of local boundaries.\n\n1. Anchor style in the original prompt and actual input reference images. Cite source wording and allowed abstraction. Do not infer the target medium from OUTPUT. A reference image illustrates expected medium or material expression; it is neither an automatic 5-point truth nor a Q3 target requiring pixelwise replication. Do not invent requirements for brushwork, grading, saturation, or pore count that were not specified. Without a reference image, use the prompt rather than another generator's output as a standard.\n2. Specify affirmative evidence for the 3, 4, and 5 anchors under the actual target:\n   - **Realistic people or animals:** At 3, form and category structure exist but ordinary viewing still shows clear generic sculpting or processing. At 4, a salient subject's skin or fur layers are natural and environmental integration is strong, with slight processing left. At 5, fine structure, nonmechanical variation, and whole-frame photographic impression are highly persuasive. Noise, sharpening, or many pores do not make a 5; neither do “fur exists,” “there are reflections,” or “no error was found.”\n   - **Real-world objects or interiors:** At 3, materials are distinguishable but surfaces and illumination are generic. At 4, surface organization, transmission and reflection, and contact relations are natural and specific. At 5, each major material is expressed credibly, precisely, and with restraint, integrated across main display stages. Normally smooth plastic and clean skin under soft light are not defects.\n   - **2D animation or hand drawing:** At 3, line and shape work but main design, coloring, and material expression remain mechanically templated. At 4, design, line work, color blocks or brushwork, and environment are mature and coherent, with slight stiffness. At 5, principal subjects have natural, fine, controlled form and material expression within the requested animation style, convincing in both whole image and detail. Flat colors, hard edges, and few gradients are allowed. More photorealism or texture is not automatically better, and clear line art plus permissible flat colors does not automatically earn 5.\n   - **Authorized 3D animation or simulated low-resolution footage:** Judge maturity within the intended medium. Computer graphics themselves, authorized grain, and intended low resolution are not low-score causes. Apply the same maturity scale across styles without requiring identical texture.\n3. Inspect the full image in main viewing stages before examining the salient subject responsible for the impression. Representative frames need not be exactly three. Do not substitute the best or worst frame for the whole clip. If a judgment such as “uniform,” “blurry,” or “rubbery” came from a moment of motion, defocus, overexposure, or occlusion, use available frames, window, region, or sequence views to inspect the same subject in adjacent legible states or another representative stage. Normal motion softness may limit observability only. If a normal explanation cannot be ruled out, mark the issue unresolved rather than a confirmed material failure. One sharper frame does not prove better material realism, and changing the subject within an ROI does not prove improvement.\n4. Record a local boundary's location or recurrence (extent) separately from perceptual strength (strength). A slight limit can recur yet have little impact; one key close-up can have substantial impact. The labels local_salient, recurrent_primary, and widespread do not automatically cap the score at 4. Explain whether the effect is visible during normal full-frame viewing, which subject or material it affects, its duration, and which style or motion explanations were excluded.\n5. Do not multiply impacts or weight by defect count, screenshot count, or image area. A 5 needs strong affirmative evidence rather than only “no error observed.” A 4.5 can contain a negligible boundary that does not affect the principal finished impression, even if it recurs on the same material. The 3.5-versus-4 boundary depends on whether processed appearance conspicuously affects the main impression, not whether any tiny local flaw was found. Liquid deformation or viscosity from Q1 and flicker from Q2 cannot replace independent Q3 evidence of surface or transmission/reflection failure.\n6. In style_anchor and representative_views, write concise observations and source references, not sub-scores. In boundaries, add strength, verification, and normal_effect_check as needed. Reuse existing evidence IDs rather than repeating the whole fact list. Submit all 11 dimensions in the single main assessment, without an additional adjudicator."

STRENGTHS = ['negligible', 'slight', 'noticeable', 'dominant']
READABILITY = ['resolved_at_style_scale', 'authorized_softness', 'motion_soft', 'defocus', 'occluded', 'limited']
VERIFICATION = ['confirmed_appearance', 'normal_effect', 'unresolved']

def calibration_errors(profile, table, payload):
    """Check evidence provenance and declared visibility, never infer pixels/grade."""
    errors = []
    anchor = profile.get('style_anchor', {})
    quote = anchor.get('prompt_quote', '').strip()
    if not quote or quote not in payload.get('user_prompt', ''):
        errors.append('Q3 style anchor: cite an exact original Prompt span; do not infer target from OUTPUT')
    for fid in anchor.get('input_image_ids', []):
        if fid not in table or table[fid]['role'] != 'IMAGE':
            errors.append('Q3 style anchor: only an actually supplied input IMAGE can anchor target style')
    for key in ['target_expression', 'allowed_abstractions', 'adjacent_band_distinction']:
        if not str(anchor.get(key, '')).strip(): errors.append('Q3 style anchor: missing ' + key)
    views = profile.get('representative_views', [])
    if not views: errors.append('Q3: record actual representative subject observations or their visibility limits')
    clear = set()
    for view in views:
        ids = view.get('evidence_ids', [])
        if not ids or any(fid not in table or table[fid]['role'] != 'OUTPUT' for fid in ids):
            errors.append('Q3 representative view: cite actual OUTPUT evidence')
        if view.get('readability') not in READABILITY:
            errors.append('Q3 representative view: unknown readability state')
        if not view.get('selection_reason', '').strip():
            errors.append('Q3 representative view: explain phase/subject representativeness, not a score')
        if view.get('readability') in ['resolved_at_style_scale', 'authorized_softness']:
            clear.update(fid for fid in ids if fid in table)
    for boundary in profile.get('boundaries', []):
        if boundary.get('strength') not in STRENGTHS or boundary.get('verification') not in VERIFICATION:
            errors.append('Q3 boundary: separate perceptual strength from spatial/temporal extent')
        if not boundary.get('normal_effect_check', '').strip():
            errors.append('Q3 boundary: address style, motion/defocus or other visible normal alternatives')
        if boundary.get('verification') == 'confirmed_appearance' and not clear.intersection(boundary['evidence_ids']):
            errors.append('Q3 boundary: declared confirmed appearance lacks a corresponding readable subject observation; inspect/restate scope, never auto-change score')
    return errors

def high_band_consistency_errors(score, profile):
    """Catch explicit semantic contradictions, not an extent-based ceiling."""
    errors = []
    boundaries = profile.get('boundaries', [])
    confirmed = [b for b in boundaries if b.get('verification') == 'confirmed_appearance']
    if score == 5 and any(b.get('strength') in ['noticeable', 'dominant'] for b in confirmed):
        errors.append('Q3: stated noticeable/dominant non-target appearance conflicts with a highest-band claim; reconcile evidence and impact, do not auto-edit score')
    if score is not None and score >= 4.5 and any(b.get('strength') == 'dominant' for b in confirmed):
        errors.append('Q3: a stated dominant appearance limitation conflicts with very strong target realization')
    return errors
