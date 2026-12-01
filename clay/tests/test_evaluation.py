"""Native-media, protocol, resume and actual RewardKit adapter checks; no paid APIs."""
from copy import deepcopy
import asyncio
import base64
import importlib.util
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from pathlib import Path
import tempfile
import threading
import subprocess
import shutil
import sys
import unittest
from unittest.mock import patch
from PIL import Image, PngImagePlugin

from clay_eval.cases import inspect_case
from clay_eval.cli import batch, doctor, load_manifest
from clay_eval.models import EvaluationSpec, JudgeConfig, write_json
from clay_eval.results import normalize, summarize
from clay_eval.runner import HERE, call, evaluate

demo_module = importlib.util.spec_from_file_location("make_demo", Path(__file__).resolve().parents[1] / "scripts/make_demo.py")
demo = importlib.util.module_from_spec(demo_module)
demo_module.loader.exec_module(demo)


class EvaluationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory(prefix="clay-eval-tests-")
        cls.root = Path(cls.temporary.name)
        demo.make_demo(cls.root / "demo")
        cls.specs = load_manifest(cls.root / "demo/manifest.jsonl")

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_runtime_and_source_hashes(self):
        self.assertTrue(doctor()["ok"])

    def test_all_three_native_previews(self):
        output = self.root / "previews"
        report = batch(self.specs, output, JudgeConfig(workers=1), dry_run=True)
        self.assertEqual(report["summary"]["prepared_tasks"], 3, report)
        self.assertEqual(report["summary"]["failed_tasks"], 0, report)
        for spec in self.specs:
            self.assertFalse((output / spec.task_id / "reward.json").exists())
            self.assertFalse((output / spec.task_id / "reward.txt").exists())
            self.assertTrue(list((output / spec.task_id / "preview").rglob("*.json")))
            self.assertTrue(list((output / spec.task_id / "preview").rglob("*.png")) or
                            list((output / spec.task_id / "preview").rglob("*.jpg")))
        # The V2C preview exercises the native unverifiable recheck request construction too.
        v2c = json.loads((output / "v2c_demo/preview/requests.json").read_text())
        self.assertGreaterEqual(len(v2c["requests"]), 2)
        self.assertEqual(v2c["recheck_requests_covering_checkpoints"], 1)

    def test_input_hash_rejects_reference_change(self):
        spec = self.specs[1]
        case = inspect_case(spec)
        self.assertEqual(len(case["references"]), 1)
        altered = deepcopy(case["metadata"])
        altered["ordered_references"][0]["sha256"] = "0" * 64
        with patch("clay_eval.cases.load_json", side_effect=lambda path: altered if Path(path).name == "case.json" else json.loads(Path(path).read_text())):
            with self.assertRaisesRegex(ValueError, "reference 1 SHA-256"):
                inspect_case(spec)

    def test_legacy_i2c_requires_explicit_duration(self):
        spec = self.specs[1]
        source = inspect_case(spec)
        folder = self.root / "legacy"
        folder.mkdir()
        (folder / "query.md").write_bytes((spec.case_dir / "query.md").read_bytes())
        write_json(folder / "checkpoints.json", {"checkpoints": source["checkpoints"]})
        write_json(folder / "rubric.json", {"rubrics": source["rubrics"]})
        write_json(folder / "references.json", {"references": source["references"]})
        legacy = EvaluationSpec("legacy", "i2c", folder, spec.video)
        with self.assertRaisesRegex(ValueError, "duration_s"):
            inspect_case(legacy)
        localized = EvaluationSpec("legacy", "i2c", folder, spec.video, duration_s=2)
        self.assertEqual(inspect_case(localized)["checkpoints"], source["checkpoints"])

    def test_v2c_fixed_filter_and_unresolved(self):
        case = inspect_case(self.specs[2])
        case["checkpoints"] += [{"id": "CP02", "scored": False}, {"id": "CP03", "all_pass_filtered": True}]
        raw = {"scoring_version": "V2C-H-A10", "judge": {"recheck": True},
               "scores": {"checkpoint": 1.0, "rubric": 1.0, "scored_checkpoints": 1},
               "checkpoints": {"CP01": {"outcome": "matched"}, "CP02": {"outcome": "violated"}, "CP03": {"outcome": "violated"}},
               "rubrics": {"RB01": {"status": "pass"}}}
        result = normalize(raw, "v2c", case)
        self.assertEqual(result["reward"], 1.0)
        self.assertEqual(result["eligible_checkpoints"], 1)
        raw["checkpoints"]["CP01"]["outcome"] = "unverifiable"
        raw["scores"] = {"checkpoint": None, "rubric": None, "scored_checkpoints": 0}
        result = normalize(raw, "v2c", case)
        self.assertIsNone(result["reward"])
        self.assertFalse(result["is_score_valid"])
        self.assertEqual(result["pending_checkpoints"], 1)

    def test_t2c_preserves_native_unresolved_denominator(self):
        case = inspect_case(self.specs[0])
        raw = {"status": "complete", "checkpoints": {"CP01": {"status": "unresolved"}},
               "rubrics": {"RB01": {"status": "unresolved"}},
               "accuracy": {"checkpoint": {"accuracy": 0.0, "pass": 0, "fail": 0, "unresolved": 1},
                            "rubric": {"accuracy": 0.0}}}
        result = normalize(raw, "t2c", case)
        self.assertEqual(result["checkpoint"], 0.0)
        self.assertEqual(result["status"], "partial")
        self.assertFalse(result["is_score_valid"])

    def test_resume_revalidates_native_result_and_video(self):
        spec = self.specs[2]
        out = self.root / "resume"
        raw = {"scoring_version": "V2C-H-A10", "judge": {"recheck": True},
               "scores": {"checkpoint": 1.0, "rubric": 1.0, "scored_checkpoints": 1},
               "checkpoints": {"CP01": {"outcome": "matched"}}, "rubrics": {"RB01": {"status": "pass"}}}
        def mocked_call(args, env, folder, timeout):
            write_json(out / "native/evaluation.json", raw)
        with patch.dict("os.environ", {"CLAY_JUDGE_API_KEY": "fake-test-key", "CLAY_JUDGE_BASE_URL": "http://localhost/v1"}):
            with patch("clay_eval.runner.call", side_effect=mocked_call) as invoke:
                first = evaluate(spec, out)
                saved = evaluate(spec, out, resume=True)
                self.assertEqual(first, saved)
                self.assertEqual(invoke.call_count, 1)
                raw["scores"]["checkpoint"] = 0.5
                write_json(out / "native/evaluation.json", raw)
                with self.assertRaisesRegex(ValueError, "saved reward"):
                    evaluate(spec, out, resume=True)
                raw["scores"]["checkpoint"] = 1.0
                write_json(out / "native/evaluation.json", raw)
                original = spec.video.read_bytes()
                try:
                    spec.video.write_bytes(original + b"changed")
                    with self.assertRaisesRegex(ValueError, "inputs or judge configuration changed"):
                        evaluate(spec, out, resume=True)
                finally:
                    spec.video.write_bytes(original)

    def test_failure_not_scored_zero_and_batch_denominators(self):
        results = [{"status": "complete", "is_score_valid": True, "modality": "v2c", "reward": 0.8, "checkpoint": 0.8, "rubric": 0.5},
                   {"status": "failed", "modality": "i2c"}, {"status": "unscored", "reward": None, "modality": "t2c"}]
        report = summarize(results)
        self.assertEqual(report["selected_tasks"], 3)
        self.assertEqual(report["scored_task_mean_denominator"], 1)
        self.assertEqual(report["scored_task_checkpoint_mean"], 0.8)

    def test_timeout_terminates_process_and_redacts_log(self):
        out = self.root / "timeout"
        out.mkdir()
        env = {**os.environ, "CLAY_JUDGE_API_KEY": "secret-timeout-test"}
        script = "import os,time; print(os.environ['CLAY_JUDGE_API_KEY'], flush=True); time.sleep(30)"
        with self.assertRaises(subprocess.TimeoutExpired):
            call([sys.executable, "-c", script], env, out, 0.5)
        text = (out / "native.log").read_text()
        self.assertNotIn("secret-timeout-test", text)
        self.assertIn("[REDACTED]", text)

    def test_t2c_inline_images_preserve_bytes_and_request_structure(self):
        native = HERE / "native/t2c"
        module_spec = importlib.util.spec_from_file_location("t2c_inline_client", native / "judge_client.py")
        module = importlib.util.module_from_spec(module_spec)
        with patch.object(sys, "path", [str(native), *sys.path]):
            module_spec.loader.exec_module(module)
        paths = [self.root / "inline.png", self.root / "inline.jpg"]
        metadata = PngImagePlugin.PngInfo()
        metadata.add_text("description", "Preserve original bytes")
        Image.new("RGB", (17, 13), "red").save(paths[0], pnginfo=metadata)
        Image.new("RGB", (17, 13), "blue").save(paths[1], quality=91)
        messages = [{"role": "user", "content": [{"type": "text", "text": "Inspect these frames"},
                    *[module.image_part(path) for path in paths]]}]
        original = deepcopy(messages)
        client = module.Judge.__new__(module.Judge)
        images = asyncio.run(client.prepare_images(messages))
        prepared = client.image_messages(messages, images)
        self.assertEqual(messages, original)
        self.assertEqual(prepared[0]["content"][0], original[0]["content"][0])
        for part, path, mime in zip(prepared[0]["content"][1:], paths, ["image/png", "image/jpeg"]):
            header, encoded = part["image_url"]["url"].split(",", 1)
            self.assertEqual(header, f"data:{mime};base64")
            self.assertEqual(base64.b64decode(encoded, validate=True), path.read_bytes())
            self.assertEqual(part["image_url"]["detail"], "high")
        response_body = module.to_responses({"model": "local", "messages": prepared, "max_completion_tokens": 100})
        self.assertEqual(response_body["input"][0]["content"][1]["image_url"], prepared[0]["content"][1]["image_url"]["url"])
        self.assertEqual(module.scrub(prepared[0]["content"][1]["image_url"]["url"]), "[IMAGE_DATA]")
        with self.assertRaises(FileNotFoundError):
            asyncio.run(client.prepare_images([{"role": "user", "content": [module.image_part(self.root / "missing.png")]}]))

    def test_all_three_native_live_paths_with_local_sse(self):
        """Real native subprocesses, inline image requests, and SSE parsing; simulated verdicts."""
        requests = []
        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                requests.append(body)
                content = next(item["content"] for item in body["input"] if isinstance(item.get("content"), list))
                head = json.loads(content[0]["text"].split("\n\n", 1)[0])
                if "checkpoints" in head:
                    response = {"execution_request_id": head["execution_request_id"],
                                "request_group_id": head["request_group_id"], "results": []}
                    for cp in head["checkpoints"]:
                        response["results"].append({"checkpoint_id": cp["checkpoint_id"], "status": "pass", "passed": True,
                            "reason": "Synthetic local test verdict", "required_visible_content": "One circular subject",
                            "exception_analysis": "No exception", "inspected_time_ranges": [[0, 1.5]],
                            "evidence": [{"image_index": 0, "observation": "Synthetic fixture frame"}],
                            "subconditions": [{"criterion": cp["criterion"], "status": "pass", "reason": "Local test"}]})
                else:
                    response = {"results": [{"id": cp["id"], "outcome": "matched", "observation": "Synthetic local test verdict",
                                              "time_ranges": [[0, 1.5]]} for cp in head["CHECKLIST"]]}
                text = json.dumps(response)
                events = [{"type": "response.output_text.delta", "delta": text},
                          {"type": "response.completed", "response": {"id": "local-test", "status": "completed", "usage": {},
                           "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}]}}]
                data = "".join("data: " + json.dumps(event) + "\n\n" for event in events).encode()
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        env = {key: "" for key in os.environ if key.startswith("MEDIA_OSS_")}
        env.update(CLAY_JUDGE_API_KEY="local-test-key", CLAY_JUDGE_BASE_URL=f"http://127.0.0.1:{server.server_port}/v1",
                   CLAY_JUDGE_MODEL="local-test-model", JUDGE_RETRY_BUCKETS="", JUDGE_BUCKETS="local-test-model:responses:xhigh:32000")
        try:
            with patch.dict(os.environ, env):
                for spec in self.specs:
                    out = self.root / "local-live" / spec.task_id
                    # Exercise the shipped Harbor entrypoint with real native
                    # subprocesses, and verify its files with Harbor's own parser.
                    from clay_eval.harbor import main as harbor_main
                    task = self.root / "harbor-live-tasks" / spec.task_id
                    shutil.copytree(spec.case_dir, task / "definition")
                    if spec.modality == "i2c":
                        metadata = json.loads((task / "definition/case.json").read_text())
                        localized = []
                        for ref in inspect_case(spec)["references"]:
                            name = Path(ref["path"]).name
                            shutil.copyfile(ref["path"], task / "definition" / name)
                            localized.append({**ref, "path": name})
                        metadata["ordered_references"] = localized
                        write_json(task / "definition/case.json", metadata)
                    write_json(task / "case_meta.json", {"instance_id": spec.task_id,
                               "modality": spec.modality, "language": spec.language})
                    argv = ["clay-harbor-verify", "--task", str(task), "--video", str(spec.video),
                            "--output", str(out)]
                    if spec.reference:
                        argv += ["--reference", str(spec.reference)]
                    with patch.object(sys, "argv", argv):
                        harbor_main()
                    result = json.loads((out / "evaluation_result.json").read_text())
                    self.assertEqual(result["status"], "complete", result)
                    self.assertEqual(result["reward"], 1.0)
                    self.assertEqual(result["rubric"], 1.0)
                    self.assertTrue((out / "reward.txt").exists())
                    self.assertFalse((out / "reward.json").exists())
                    self.assertTrue(Path(result["native_evaluation"]).is_file())
                    if importlib.util.find_spec("harbor"):
                        from harbor.verifier.verifier import Verifier
                        from types import SimpleNamespace
                        verifier = object.__new__(Verifier)
                        verifier.trial_paths = SimpleNamespace(reward_text_path=out / "reward.txt")
                        self.assertEqual(verifier._parse_reward_text(), {"reward": 1.0})
            self.assertEqual(len(requests), 3)
            for body in requests:
                image_parts = [part for message in body["input"] if isinstance(message.get("content"), list)
                               for part in message["content"] if part.get("type") == "input_image"]
                self.assertTrue(image_parts)
                for part in image_parts:
                    self.assertTrue(part["image_url"].startswith("data:image/"))
                    self.assertTrue(base64.b64decode(part["image_url"].split(",", 1)[1], validate=True))
            t2c_images = [base64.b64decode(part["image_url"].split(",", 1)[1])
                          for message in requests[0]["input"] if isinstance(message.get("content"), list)
                          for part in message["content"] if part.get("type") == "input_image"]
            local_sheets = {path.read_bytes() for path in (self.root / "local-live/t2c_demo").rglob("contact_sheet_native*.jpg")}
            self.assertTrue(local_sheets)
            self.assertTrue(all(image in local_sheets for image in t2c_images))
            self.assertFalse(list((self.root / "local-live").rglob("uploads.jsonl")))
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_harbor_partial_clears_stale_rewards(self):
        from clay_eval.harbor import main as harbor_main
        task = self.root / "harbor-partial"
        write_json(task / "case_meta.json", {"instance_id": "partial", "modality": "i2c"})
        out = self.root / "harbor-partial-output"
        write_json(out / "reward.json", {"reward": 1.0})
        (out / "reward.txt").write_text("1.0\n")
        partial = {"status": "partial", "reward": 0.5, "is_score_valid": False, "pending_checkpoints": 1}
        def evaluate_partial(spec, output, **kwargs):
            write_json(output / "reward.json", partial)
            return partial
        argv = ["clay-harbor-verify", "--task", str(task), "--video", str(self.specs[1].video), "--output", str(out)]
        with patch.object(sys, "argv", argv), patch("clay_eval.harbor.evaluate", side_effect=evaluate_partial):
            with self.assertRaisesRegex(RuntimeError, "evaluation_result.json"):
                harbor_main()
        self.assertFalse((out / "reward.json").exists())
        self.assertFalse((out / "reward.txt").exists())
        self.assertEqual(json.loads((out / "evaluation_result.json").read_text()), partial)

    @unittest.skipUnless(importlib.util.find_spec("reward_kit"), "optional RewardKit extra not installed")
    def test_actual_rewardkit_decorator_and_result_types(self):
        from reward_kit import EvaluateResult, RewardFunction
        from clay_eval.rewardkit import clay_reward
        spec = self.specs[1]
        result = {"is_score_valid": False, "status": "unscored", "scoring_version": "I2C-window-paired-v4",
                  "scored_checkpoints": 0, "eligible_checkpoints": 1, "pending_checkpoints": 1,
                  "native_evaluation": "/test/native.json", "coverage": 0.0,
                  "reward": None, "checkpoint": None, "rubric": None}
        with patch("clay_eval.rewardkit.evaluate", return_value=result):
            reward = RewardFunction(func=clay_reward, mode="local")
            output = reward(messages=[{"role": "assistant", "content": json.dumps({"video": str(spec.video)})}],
                            ground_truth=json.dumps(spec.to_dict()), output=str(self.root / "sdk"))
            self.assertIsInstance(output, EvaluateResult)
            self.assertEqual(output.score, 0.0)
            self.assertFalse(output.is_score_valid)
            self.assertFalse(output.metrics["checkpoint"].is_score_valid)
            result.update(is_score_valid=True, status="complete", reward=0.75, checkpoint=0.75, rubric=0.5)
            output = clay_reward(messages=[], spec=spec, video=str(spec.video), output=str(self.root / "sdk"))
            self.assertEqual(output.score, 0.75)
            self.assertEqual(output.metrics["rubric"].score, 0.5)
            self.assertTrue(output.is_score_valid)


if __name__ == "__main__":
    unittest.main()
