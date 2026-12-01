"""Validate model output and normalize citations to known input fields."""
from .common import validate_observer, validate_score


def validate_observer_report(answer, case_id, prompt, duration_seconds):
    target = answer['target_style']
    if not all(isinstance(target[k], str) for k in
               ('allowed_style', 'observed_rendering', 'fit_to_target')):
        raise ValueError('Missing target style assessment')
    if not isinstance(target['source_quotes'], list):
        raise ValueError('source_quotes must be a list')
    strip = lambda value: ''.join(value.split())
    if not all(isinstance(q, str) and q.strip() and strip(q) in strip(prompt)
               for q in target['source_quotes']):
        raise ValueError('Invented source quote')
    if not isinstance(answer['task_execution_observations'], list):
        raise ValueError('Missing task execution observations')
    validate_observer(answer, case_id)
    review = answer['human_naturalness_review']
    if not isinstance(review['human_present'], bool):
        raise ValueError('human_present must be boolean')
    calibration = answer['observation_calibration']
    if not calibration['primary_targets'] or not isinstance(calibration['action_context'], str):
        raise ValueError('Missing observation calibration')
    claim_ids = {claim['id'] for claim in answer['claims']}
    for target in calibration['primary_targets']:
        if target['role'] not in ('primary', 'secondary', 'background') or not target['target']:
            raise ValueError('Invalid primary target')
    for group in ('preserved_behavior', 'defects'):
        if not isinstance(calibration[group], list):
            raise ValueError(f'{group} must be a list')
        for item in calibration[group]:
            if not item['claim_ids'] or not set(item['claim_ids']) <= claim_ids:
                raise ValueError(f'Invalid {group} citations')
    segments = review['segments']
    if not isinstance(segments, list) or (review['human_present'] and not segments):
        raise ValueError('Missing human temporal segments')
    end = 0
    for segment in segments:
        start, stop = segment['time_range_seconds']
        if not (0 <= start < stop <= duration_seconds + .25 and start <= end + .6):
            raise ValueError('Human temporal segment outside video or temporal gap')
        end = max(end, stop)
        if not segment['claim_ids'] or not set(segment['claim_ids']) <= claim_ids:
            raise ValueError('Invalid human temporal segment citations')
        for key in ('human_appearance', 'body_naturalness',
                    'motion_coordination', 'expressiveness'):
            if not isinstance(segment[key], str) or not segment[key]:
                raise ValueError(f'Missing {key}')
    if segments and end < duration_seconds - .5:
        raise ValueError('Video ending not covered by human temporal segments')
    return answer


def validate_base_score(answer, case_id, observer, views, metadata, contract):
    contract_ids = {group['id'] for group in contract['core_groups']}
    repairs = []
    for rating in answer['ratings']:
        for evidence in rating['evidence']:
            if evidence['source'] != 'metadata':
                continue
            corrected = []
            for citation in evidence['ids']:
                if citation in metadata:
                    corrected.append(citation)
                elif citation.startswith('metadata.') and citation[9:] in metadata:
                    field = citation[9:]
                    corrected.append(field)
                    repairs.append({'dimension': rating['dimension'], 'from': citation,
                                    'to': 'evidence.metadata.' + field})
                elif citation == 'metadata':
                    fields = sorted(metadata)
                    corrected.extend(fields)
                    repairs.append({'dimension': rating['dimension'], 'from': citation,
                                    'to': 'evidence.metadata', 'expanded_known_fields': fields})
                elif citation in contract_ids or (citation == 'source_contract.media_facts'
                                                  and 'media_facts' in contract):
                    rating.setdefault('contract_references', []).append(citation)
                    repairs.append({'dimension': rating['dimension'], 'from': 'evidence.metadata',
                                    'to': 'contract_references', 'ids': [citation]})
                elif citation == case_id:
                    rating.setdefault('input_references', []).append({'case_id': citation})
                    repairs.append({'dimension': rating['dimension'], 'from': 'evidence.metadata',
                                    'to': 'input_references.case_id', 'ids': [citation]})
                else:
                    corrected.append(citation)
            evidence['ids'] = list(dict.fromkeys(corrected))
        rating['evidence'] = [item for item in rating['evidence'] if item['ids']]
    if repairs:
        answer['format_normalization'] = {
            'policy': 'Known metadata fields canonicalized; contract and case references separately classified. Scores, reasons and claims unchanged.',
            'repairs': repairs,
        }
    validate_score(answer, case_id, observer, views, metadata)
    basis = answer['grading_basis']
    if not isinstance(basis, list) or len(basis) != 5 or \
            {item['dimension'] for item in basis} != {'V2', 'V3', 'V4', 'V5', 'V6'}:
        raise ValueError('V2–V6 grading basis is incomplete')
    for item in basis:
        for key in ('primary_target', 'preserved_quality', 'defect_intensity',
                    'extent_and_key_stages', 'functional_impact', 'why_not_lower',
                    'why_not_higher'):
            if not isinstance(item[key], str) or not item[key].strip():
                raise ValueError('Missing grading boundary: ' + key)
    audit = answer['quality_evidence_audit']
    if not isinstance(audit, list) or len(audit) != 3 or \
            {item['dimension'] for item in audit} != {'V3', 'V4', 'V5'}:
        raise ValueError('V3–V5 quality evidence audit is incomplete')
    known_ids = {item['id'] for item in observer['claims']} | {item['id'] for item in views}
    for item in audit:
        if not isinstance(item['target_requirement'], str) or not item['target_requirement'].strip():
            raise ValueError('Missing target_requirement')
        for key in ('admitted_positive', 'excluded_nonquality_credit',
                    'task_shortfall_routed_to_V1'):
            if not isinstance(item[key], list):
                raise ValueError(f'{key} must be a list')
        for evidence in item['admitted_positive']:
            if not evidence['evidence_ids'] or not set(evidence['evidence_ids']) <= known_ids:
                raise ValueError('Invalid admitted_positive citations')
            if not isinstance(evidence['why_quality'], str) or not evidence['why_quality'].strip():
                raise ValueError('Missing why_quality')
    return answer
