"""Offline release checks. No evaluation API is contacted."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

from ivref.runner import audit
from ivref.media import prepare as prepare_reference_media
from runtime.common import digest_text, freeze, load_manifest, sha
from runtime.pipeline import prepare, probe_video, observer_request, scorer_request, evaluate_prepared
from runtime.publish import publish


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        env = mock.patch.dict(os.environ, {'EVAL_OBSERVER_MODEL': 'observer-test',
                                           'EVAL_SCORER_MODEL': 'scorer-test'})
        env.start()
        self.addCleanup(env.stop)

    def test_manifest_freezes_source_only_input(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = root/'manifest.json'
            manifest.write_text(json.dumps({'cases': [{
                'id': 'clip_a', 'prompt': 'A ball rolls.', 'video_path': 'video.mp4',
                'labels': {'level': 'L1', 'generator_model': 'Test'}
            }]}), encoding='utf-8')
            rows, _ = load_manifest(manifest, root/'run')
            self.assertEqual(rows[0]['prompt_sha256'], digest_text('A ball rolls.'))
            self.assertEqual(rows[0]['labels']['level'], 'L1')
            with self.assertRaises(ValueError):
                freeze(root/'run/INPUTS.json', {'changed': True})

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),
                         'FFmpeg/FFprobe unavailable')
    def test_local_data_directory_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=c=red:s=320x240:r=24:d=1', '-an', '-c:v',
                            'libx264', '-y', str(root/'video.mp4')], check=True)
            (root/'contract.json').write_text(json.dumps({
                'core_groups': [{'id': 'C01', 'source_quote': 'A red frame.',
                                 'importance': 'core'}],
                'support_policy': 'Other stated details remain valid',
                'outside_scope': []}), encoding='utf-8')
            (root/'manifest.json').write_text(json.dumps({'cases': [{
                'id': 'clip_a', 'prompt': 'A red frame.', 'video_path': 'video.mp4',
                'contract_path': 'contract.json'}]}), encoding='utf-8')
            script = Path(__file__).resolve().parents[1]/'scripts/evaluate_base.py'
            subprocess.run([sys.executable, str(script), '--data-dir', str(root),
                            '--run-dir', str(root/'run'), '--prepare-only'], check=True,
                           capture_output=True, text=True)
            self.assertTrue((root/'run/prepared/clip_a.json').is_file())

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),
                         'FFmpeg/FFprobe unavailable')
    def test_audio_track_is_excluded_from_scoring(self):
        with tempfile.TemporaryDirectory() as directory:
            video = Path(directory)/'with_audio.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=c=red:s=320x240:r=24:d=1', '-f', 'lavfi', '-i',
                            'sine=frequency=440:duration=1', '-c:v', 'libx264',
                            '-c:a', 'aac', '-shortest', '-y', str(video)], check=True)
            _, _, metadata = probe_video(video)
            self.assertEqual(metadata['audio_tracks'], 1)

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),
                         'FFmpeg/FFprobe unavailable')
    def test_variable_frame_timestamps_survive_reference_transport(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            video = root/'variable_rate.mp4'
            select = "select='eq(n,0)+eq(n,1)+eq(n,4)+eq(n,10)+eq(n,23)'"
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=c=red:s=320x240:r=24:d=1', '-vf', select,
                            '-vsync', '0', '-an', '-c:v', 'libx264', '-bf', '0',
                            '-y', str(video)], check=True)
            _, source_times, metadata = probe_video(video)
            self.assertEqual(metadata['frame_count'], 5)
            self.assertGreater(len({round(b-a, 4) for a, b in
                                    zip(source_times, source_times[1:])}), 1)
            prepared = prepare_reference_media(video, root/'run')
            self.assertAlmostEqual(prepared['transport_duration_delta_seconds'], 0,
                                   places=3)
            transport = root/'run'/prepared['transport']
            _, transport_times, _ = probe_video(transport)
            self.assertEqual(len(transport_times), len(source_times))
            for source, copied in zip(source_times, transport_times):
                self.assertAlmostEqual(copied, source-source_times[0], places=5)

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'),
                         'FFmpeg/FFprobe unavailable')
    def test_media_and_requests(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            video = root/'video.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=c=red:s=320x240:r=24:d=1', '-an', '-c:v',
                            'libx264', '-pix_fmt', 'yuv420p', '-y', str(video)], check=True)
            case = {'id': 'clip_a', 'prompt': 'A red frame.',
                    'prompt_sha256': digest_text('A red frame.'),
                    'video_path': str(video)}
            contract = {'core_groups': [{'id': 'C01', 'source_quote': 'A red frame.',
                                         'importance': 'core'}],
                        'support_policy': 'Other stated details remain valid',
                        'outside_scope': []}
            run = root/'run'
            prepared = prepare(case, contract, root, run)
            self.assertEqual(prepared['metadata']['audio_tracks'], 0)
            self.assertEqual(prepared['metadata']['frame_count'], 24)
            self.assertGreater(len(prepared['views']), 0)
            self.assertTrue(prepared['alias'].startswith('clip_'))
            reference_video = prepare_reference_media(video, root/'iv_run')
            self.assertEqual(reference_video['metadata']['frame_count'], 24)
            self.assertIn('transport_sha256', reference_video)
            observer_signature, observer_body = observer_request(prepared, run)
            self.assertEqual(observer_body['model'], 'observer-test')
            self.assertEqual(observer_body['max_tokens'], 16000)
            self.assertNotIn('labels', observer_signature['inputs'])
            self.assertIn('human_naturalness_review', observer_signature['instructions'])
            score_signature, score_body = scorer_request(prepared, {'case_id': 'clip_a'}, run)
            self.assertEqual(score_body['model'], 'scorer-test')
            self.assertEqual(score_body['reasoning']['effort'], 'xhigh')
            self.assertEqual(score_body['max_output_tokens'], 20000)
            self.assertIn('quality_evidence_audit', score_signature['instructions'])
            self.assertEqual(len([x for x in score_body['input'][0]['content']
                                  if x['type'] == 'input_image']), len(prepared['views']))

            # Replay a synthetic model response through the actual validators
            # and report exporter. This exercises the complete offline path.
            aspects = ['task_content', 'identity_continuity', 'temporal_visual_quality',
                       'physical_interaction', 'motion_quality', 'expressiveness', 'aesthetics']
            observer = {
                'case_id': prepared['alias'], 'overview': 'A static red frame.',
                'claims': [{'id': 'P01', 'aspect': 'task_content',
                            'observation': 'A red frame is visible.',
                            'type': 'direct_observation', 'confidence': 'high'}],
                'coverage': [{'aspect': aspect, 'overall_description': 'Visible',
                              'can_form_overall_impression': True, 'confidence': 'high',
                              'unobservable_parts': []} for aspect in aspects],
                'target_style': {'source_quotes': [], 'allowed_style': 'Unspecified',
                                 'observed_rendering': 'Flat red', 'fit_to_target': 'Uncertain'},
                'task_execution_observations': [],
                'human_naturalness_review': {'human_present': False, 'segments': [],
                                             'strengths': [], 'problems': []},
                'observation_calibration': {'primary_targets': [{'target': 'red frame',
                                                                  'role': 'primary'}],
                                            'action_context': 'static',
                                            'preserved_behavior': [], 'defects': []},
            }
            result = {
                'case_id': prepared['alias'], 'evaluation_mode': 'video_observer_and_scorer',
                'ratings': [{'dimension': f'V{i}', 'status': 'scored', 'score': 3,
                             'confidence': 'medium', 'plausible_scores': [2, 3, 4],
                             'reason': 'Synthetic replay reason', 'uncertainty': 'Synthetic',
                             'evidence': [{'source': 'video_observer_report', 'ids': ['P01']}],
                             'ne_reason': None} for i in range(1, 8)],
                'grading_basis': [{'dimension': f'V{i}',
                                   **{key: 'Synthetic boundary' for key in
                                      ('primary_target', 'preserved_quality', 'defect_intensity',
                                       'extent_and_key_stages', 'functional_impact',
                                       'why_not_lower', 'why_not_higher')}}
                                  for i in range(2, 7)],
                'quality_evidence_audit': [
                    {'dimension': f'V{i}', 'target_requirement': 'Synthetic target',
                     'admitted_positive': [{'evidence_ids': ['P01'],
                                             'why_quality': 'Synthetic reason'}],
                     'excluded_nonquality_credit': [], 'task_shortfall_routed_to_V1': []}
                    for i in (3, 4, 5)],
                'information_conflicts': [], 'limitations': [], 'human_validated': False,
            }

            class ReplayAPI:
                endpoint = 'https://example.invalid/endpoint'

                def call(self, folder, signature, body, kind):
                    freeze(Path(folder)/'request_signature.json',
                           {**signature, 'endpoint': self.endpoint})
                    return observer if kind == 'observer' else result

            (run/'INPUTS.json').write_text(json.dumps({'cases': [case]}), encoding='utf-8')
            scored = evaluate_prepared(prepared, run, ReplayAPI())
            self.assertEqual(len(scored['ratings']), 7)
            metrics = publish(run)
            self.assertEqual(metrics['completed_cases'], 1)
            self.assertEqual(metrics['case_means']['clip_a'], 3)
            self.assertIn('Synthetic replay reason', (run/'index.html').read_text())

    def test_reference_audit_resolves_local_media(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            image = root/'source.png'
            Image.new('RGB', (16, 16), 'red').save(image)
            case = {'source_case': 'example_i2c', 'modality': 'I2C',
                    'source_task_text': 'Animate a red square.',
                    'delivery_prompt': 'The red square moves right.',
                    'reference_path': str(image),
                    'reference_role': {'type': 'first_frame', 'in_output': True,
                                       't_output': 0.0},
                    'inheritance_policy': {'allowed_edits_basis': 'exact_delivery_prompt_before_output'}}
            slot = {'id': 'sample', 'source_case': 'example_i2c',
                    'code_agent': 'Agent A', 'level': 'L1', 'video_model': 'Model A',
                    'source_status': 'available'}
            (root/'manifest.json').write_text(json.dumps({
                'cases': [case], 'evaluations': [slot]}), encoding='utf-8')
            report = audit({'cases': [case], 'evaluations': [slot]}, root)
            self.assertEqual(report['iv_available'], 1)
            self.assertEqual(case['reference_sha256'], sha(image))
            script = Path(__file__).resolve().parents[1]/'scripts/evaluate_reference.py'
            subprocess.run([sys.executable, str(script), 'audit', '--data-dir', str(root),
                            '--run-dir', str(root/'audit_run')], check=True,
                           capture_output=True, text=True)
            self.assertTrue((root/'audit_run/AUDIT.json').is_file())
            reference_image = prepare_reference_media(image, root/'iv_run', image=True)
            self.assertEqual(reference_image['metadata']['frame_count'], 1)
            case['reference_path'] = str(root/'missing.png')
            with self.assertRaises(ValueError):
                audit({'cases': [case], 'evaluations': [slot]}, root)


if __name__ == '__main__':
    unittest.main()
