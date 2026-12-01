"""Offline regression tests for timing, crop geometry, input identity, and Harbor packaging."""
from contextlib import redirect_stdout, redirect_stderr
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image, ImageDraw, PngImagePlugin

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "clay"))
import prepare_inputs as media
import prepare_harbor


class InputPreparationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory(prefix="previsworld-input-tests-")
        cls.root = Path(cls.temporary.name)
        cls.source = cls.root / "source.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
            "color=blue:s=160x120:r=30:d=6", "-vf", "drawbox=color=red:t=fill:enable='gte(t,2)'",
            "-c:v", "libx264", "-pix_fmt", "yuv420p", str(cls.source)], check=True)

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_real_release_inventory(self):
        rows = media.selected(media.ROOT / "data")
        self.assertEqual(len(rows), 615)
        self.assertEqual(len({r["base_id"] for r in rows}), 205)
        self.assertEqual(len(media.selected(media.ROOT / "data", modality="t2c", level="L1")), 105)
        self.assertEqual(media.verify(media.ROOT / "data")["verified_tasks"], 615)

    def test_clipping_preserves_event_time_under_double_speed(self):
        target = self.root / "double-speed.mp4"
        result = media.clip_video(self.source, target, 1.5, 4.5, speed=2, fps="30", width=160, height=120)
        self.assertAlmostEqual(result["duration_s"], 1.5, places=2)
        before, after = self.root / "before.png", self.root / "after.png"
        media.extract_frame(target, before, .1)
        media.extract_frame(target, after, .6)
        with Image.open(before) as image:
            r,g,b = image.getpixel((80,60))
            self.assertGreater(b, 240)
            self.assertLess(r, 10)
        with Image.open(after) as image:
            r,g,b = image.getpixel((80,60))
            self.assertGreater(r, 240)
            self.assertLess(b, 10)

    def test_invalid_interval_does_not_create_output(self):
        target = self.root / "invalid.mp4"
        for start,end,speed in [(-1,2,1),(1,1,1),(0,7,1),(0,2,0)]:
            with self.assertRaises(ValueError):
                media.clip_video(self.source,target,start,end,speed)
        self.assertFalse(target.exists())

    def test_output_seek_keeps_source_interval_and_double_speed_event_time(self):
        target = self.root / "output-seek.mp4"
        result = media.clip_video(self.source, target, 1.5, 4.5, speed=2, fps="30", width=160,
                                  height=120, seek_mode="output", timestamp_mode="requested_start")
        # Output seeking rounds the 0.75 s boundary to the 30 fps output grid.
        self.assertLessEqual(abs(result["duration_s"] - 1.5), 1 / 30 + 1e-6)
        before, after = self.root / "output-seek-before.png", self.root / "output-seek-after.png"
        media.extract_frame(target, before, .1)
        media.extract_frame(target, after, .6)
        with Image.open(before) as image:
            self.assertGreater(image.getpixel((80,60))[2], 240)
        with Image.open(after) as image:
            self.assertGreater(image.getpixel((80,60))[0], 240)

    def test_native_video_timing_detects_subframe_presentation_shift(self):
        original, shifted = self.root / "native-timing.mp4", self.root / "shifted-timing.mp4"
        base = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(self.source)]
        encoding = ["-vsync", "0", "-c:v", "libx264", "-crf", "0", "-threads", "1",
                    "-enc_time_base", "1/90000", "-video_track_timescale", "90000"]
        subprocess.run([*base, *encoding, str(original)], check=True)
        subprocess.run([*base, "-vf", "setpts=PTS+if(eq(N\\,10)\\,0.005/TB\\,0)",
                        *encoding, str(shifted)], check=True)
        self.assertEqual(media.video_pixel_sha256(original)["frame_count"],
                         media.video_pixel_sha256(shifted)["frame_count"])
        self.assertNotEqual(media.video_timing_sha256(original), media.video_timing_sha256(shifted))

    def test_crop_pixels_and_normalized_coordinates_agree(self):
        source = self.root / "grid.png"
        image = Image.new("RGB", (80,60))
        image.putdata([(x,y,(x+y)%256) for y in range(60) for x in range(80)])
        image.save(source)
        a,b = self.root / "crop-a.png", self.root / "crop-b.png"
        media.crop_image(source,a,crop=[20,12,40,30])
        media.crop_image(source,b,normalized=[.25,.2,.5,.5])
        with Image.open(a) as actual:
            self.assertEqual(actual.size,(40,30))
            self.assertEqual(actual.tobytes(),image.crop((20,12,60,42)).tobytes())
        self.assertEqual(media.pixel_sha256(a),media.pixel_sha256(b))
        with self.assertRaises(ValueError):
            media.crop_image(source,self.root/"bad-crop.png",crop=[70,0,20,10])

    def test_reference_canvas_scales_crop_without_changing_field_of_view(self):
        self.assertEqual(media.crop_box((1280,720),crop=[384,0,1152,886],reference_size=[1920,1080]),
                         (256,0,1024,591))
        with self.assertRaises(ValueError):
            media.crop_box((640,480),crop=[384,0,1152,886],reference_size=[1920,1080])

    def test_csv_corner_crop_removes_black_borders_at_scaled_resolution(self):
        source = self.root / "bordered.png"
        image = Image.new("RGB", (80,60), "black")
        ImageDraw.Draw(image).rectangle((10,6,69,53), fill=(90,120,150))
        image.save(source)
        target = self.root / "border-removed.png"
        with redirect_stdout(io.StringIO()):
            status = media.main(["crop", "--input", str(source), "--output", str(target),
                "--crop-ltrb", "20", "12", "140", "108", "--crop-reference-size", "160", "120"])
        self.assertEqual(status, 0)
        with Image.open(target) as actual:
            self.assertEqual(actual.size, (60,48))
            self.assertEqual(actual.getextrema(), ((90,90),(120,120),(150,150)))

    def fixture(self, name):
        dataset=self.root/name
        task_id="previsworld_i2c_L1_001"
        folder=dataset/"tasks"/task_id
        folder.mkdir(parents=True)
        reference=self.root/(name+"-reference.png")
        subprocess.run(["ffmpeg","-nostdin","-loglevel","error","-y","-ss","0.5","-i",str(self.source),
                        "-frames:v","1",str(reference)],check=True)
        # Different PNG container metadata must not change decoded-image identity.
        with Image.open(reference) as image:
            info=PngImagePlugin.PngInfo();info.add_text("description","Frozen benchmark reference")
            image.save(reference,pnginfo=info)
        digest=media.sha256(reference)
        refs=[{"index":1,"in_output":False,"t_output":-1.5,"name":"reference.png",
               "path":"references/reference.png","sha256":digest}]
        (folder/"query.md").write_text("Create a two-second proxy. Use the reference only for shape.\n")
        media.save(folder/"case.json",{"case_id":task_id,"modality":"i2c","language":"en","duration_s":2,
                    "ordered_references":refs,"query_sha256":media.sha256(folder/"query.md")})
        media.save(folder/"references.json",{"references":refs})
        media.save(folder/"checkpoints.json",[{"id":"CP01","criterion":"Keep the stated subject.","rubric_id":"RB01"}])
        media.save(folder/"rubrics.json",[{"id":"RB01","checkpoint_ids":["CP01"]}])
        row={"task_id":task_id,"base_id":"previsworld_i2c_001","media_id":"previsworld_i2c_001",
             "modality":"i2c","level":"L1","language":"en","category":"product",
             "checkpoint_count":1,"rubric_count":1,"path":"tasks/"+task_id,
             "definition_sha256":{p.name:media.sha256(p) for p in folder.iterdir()}}
        (dataset/"manifest.jsonl").write_text(json.dumps(row)+"\n")
        media.save(dataset/"manifest.json",{"task_versions":1})
        media.save(dataset/"sources.json",{"sources":{"previsworld_i2c_001":{
            "modality":"i2c","clip":{"start_s":2,"end_s":4,"playback_speed":1,"duration_s":2,
                "width":160,"height":120,"fps":"30/1"},
            "reference_images":[{"index":1,"name":"reference.png","in_output":False,"t_output":-1.5,
                "source_time_s":.5,"width":160,"height":120,"sha256":digest,
                "pixel_sha256":media.pixel_sha256(reference),"crop_required":False}]}}})
        mapping=dataset/"local-sources.json"
        media.save(mapping,{"previsworld_i2c_001":{"path":str(self.source)}})
        return dataset,mapping,reference

    def annotated_fixture(self, name):
        dataset,mapping,reference = self.fixture(name)
        base_hash = media.pixel_sha256(reference)
        with Image.open(reference) as image:
            image = image.convert("RGB")
            base_color = image.getpixel((20,10))
            color = (255,35,50)
            ImageDraw.Draw(image).line([(20,10),(30,10)], fill=color)
            image.save(reference)
        annotation_path = dataset / "annotations/guide.json"
        media.save(annotation_path, {"format":"previsworld-camera-path-delta-v1",
            "width":160,"height":120,"base_pixel_sha256":base_hash,
            "output_pixel_sha256":media.pixel_sha256(reference),"changed_pixels":11,
            "runs":[[10,20,11,*[c-b for c,b in zip(color,base_color)]]]})
        source = media.load(dataset / "sources.json")
        ref = source["sources"]["previsworld_i2c_001"]["reference_images"][0]
        ref.update(sha256=media.sha256(reference),pixel_sha256=media.pixel_sha256(reference),
            annotation_required=True,annotation={"path":"annotations/guide.json","sha256":media.sha256(annotation_path)})
        media.save(dataset / "sources.json", source)
        folder = dataset / "tasks/previsworld_i2c_L1_001"
        for filename,key in [("case.json","ordered_references"),("references.json","references")]:
            value = media.load(folder / filename)
            value[key][0]["sha256"] = media.sha256(reference)
            media.save(folder / filename,value)
        row = json.loads((dataset / "manifest.jsonl").read_text())
        row["definition_sha256"] = {p.name:media.sha256(p) for p in folder.iterdir()}
        (dataset / "manifest.jsonl").write_text(json.dumps(row)+"\n")
        return dataset,mapping,reference

    def test_ready_input_kind_copies_video_without_a_source_interval_or_encoding(self):
        dataset, mapping, _ = self.fixture("ready-video-kind")
        folder = dataset / "tasks/previsworld_i2c_L1_001"
        metadata = media.load(folder / "case.json")
        metadata.pop("ordered_references")
        metadata.update(modality="v2c", reference_video="references/reference.mp4")
        media.save(folder / "case.json", metadata)
        row = json.loads((dataset / "manifest.jsonl").read_text())
        row["modality"] = "v2c"
        row["definition_sha256"] = {p.name:media.sha256(p) for p in folder.iterdir()}
        (dataset / "manifest.jsonl").write_text(json.dumps(row)+'\n')
        clip = self.root / "ready-kind.mp4"
        media.clip_video(self.source,clip,2,4,fps="30",width=160,height=120,duration=2,threads=1)
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        record.update(modality="v2c", reference_images=[], input_kind="processed_clip")
        record["clip"] = {key:record["clip"][key] for key in ("width","height","fps","duration_s")}
        media.save(dataset / "sources.json",document)
        media.save(mapping,{"previsworld_i2c_001":{"path":str(clip)}})
        output = self.root / "ready-kind-prepared"
        with patch.object(media,"clip_video",side_effect=AssertionError("Ready video must not be edited")), redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),"--output",str(output)]),0)
        self.assertEqual(media.sha256(output / "tasks/previsworld_i2c_L1_001/references/reference.mp4"),media.sha256(clip))
        media.verify(output,require_media=True)

    def test_camera_path_is_restored_before_hash_check_and_not_applied_twice(self):
        dataset,mapping,reference = self.annotated_fixture("camera-path")
        output = self.root / "camera-path-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),
                "--output",str(output)]),0)
        actual = output / "tasks/previsworld_i2c_L1_001/references/reference.png"
        self.assertEqual(media.pixel_sha256(actual),media.pixel_sha256(reference))
        self.assertTrue(media.load(output/"processing_report.json")["media"]["previsworld_i2c_001"]
                        ["references"][0]["annotation"]["applied"])
        media.verify(output,require_media=True)
        media.save(mapping,{"previsworld_i2c_001":{"reference_images":{"reference.png":str(actual)}}})
        second = self.root / "already-annotated-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),
                "--output",str(second)]),0)
        media.verify(second,require_media=True)

    def test_annotation_source_mismatch_cannot_become_a_canonical_input(self):
        dataset,mapping,_ = self.annotated_fixture("mismatched-camera-path")
        source = media.load(dataset/"sources.json")
        source["sources"]["previsworld_i2c_001"]["reference_images"][0]["source_time_s"] = 2.5
        media.save(dataset/"sources.json",source)
        output = self.root / "mismatched-camera-path-prepared"
        argv = ["prepare","--data-dir",str(dataset),"--source-map",str(mapping),"--output",str(output)]
        with redirect_stdout(io.StringIO()),redirect_stderr(io.StringIO()):
            self.assertEqual(media.main(argv),1)
        canonical = output/"tasks/previsworld_i2c_L1_001/references/reference.png"
        self.assertFalse(canonical.exists())
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main([*argv,"--inspection-only"]),0)
        report = media.load(output/"processing_report.json")["media"]["previsworld_i2c_001"]
        self.assertFalse(report["canonical_images_ready"])
        self.assertIn("matching unannotated frame",report["references"][0]["annotation_error"])
        self.assertFalse(canonical.exists())

    def test_outside_clip_reference_and_png_pixel_identity(self):
        dataset,mapping,reference=self.fixture("outside-reference")
        output=self.root/"prepared-outside"
        with redirect_stdout(io.StringIO()):
            status=media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),"--output",str(output)])
        self.assertEqual(status,0)
        media.verify(output,require_media=True)
        actual=output/"tasks/previsworld_i2c_L1_001/references/reference.png"
        self.assertNotEqual(media.sha256(actual),media.sha256(reference))
        self.assertEqual(media.pixel_sha256(actual),media.pixel_sha256(reference))
        with Image.open(actual) as image:
            self.assertGreater(image.getpixel((80,60))[2],240)
        report=media.load(output/"processing_report.json")
        self.assertTrue(report["media"]["previsworld_i2c_001"]["canonical_images_ready"])
        self.assertFalse(report["network_access"])
        from clay_eval.cases import inspect_case
        from clay_eval.models import EvaluationSpec
        inspect_case(EvaluationSpec("previsworld_i2c_L1_001","i2c",output/"tasks/previsworld_i2c_L1_001",
                                  output/"media/previsworld_i2c_001/reference.mp4"))

    def test_harbor_contains_localized_images_and_byte_preserved_query(self):
        dataset,mapping,_=self.fixture("harbor-fixture")
        processed=self.root/"harbor-inputs"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),"--output",str(processed)]),0)
            target=self.root/"harbor-export"
            prepare_harbor.prepare(processed,target)
        task=target/"tasks/previsworld_i2c_L1_001"
        self.assertEqual((task/"query.md").read_bytes(),(dataset/"tasks/previsworld_i2c_L1_001/query.md").read_bytes())
        self.assertTrue((task/"tests/definition/references/reference.png").exists())
        self.assertTrue((task/"environment/inputs/reference/input.png").exists())
        import tomllib
        config=tomllib.loads((task/"task.toml").read_text())
        self.assertEqual(config["metadata"]["instance_id"],"previsworld_i2c_L1_001")
        try:
            from harbor.models.task.task import Task
        except ImportError:
            pass
        else:
            Task(task)

    def test_modified_query_is_rejected(self):
        dataset,_,_=self.fixture("modified-query")
        (dataset/"tasks/previsworld_i2c_L1_001/query.md").write_text("changed")
        with self.assertRaisesRegex(ValueError,"checksum"):
            media.verify(dataset)

    def test_visual_video_skips_pixel_audit_but_still_requires_correct_dimensions(self):
        dataset, mapping, _ = self.fixture("visual-video")
        folder = dataset / "tasks/previsworld_i2c_L1_001"
        metadata = media.load(folder / "case.json")
        metadata.pop("ordered_references")
        metadata.update(modality="v2c", reference_video="references/reference.mp4")
        media.save(folder / "case.json", metadata)
        row = json.loads((dataset / "manifest.jsonl").read_text())
        row["modality"] = "v2c"
        row["definition_sha256"] = {p.name:media.sha256(p) for p in folder.iterdir()}
        (dataset / "manifest.jsonl").write_text(json.dumps(row) + "\n")
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        record.update(modality="v2c", reference_images=[], reproduction={"status":"visual_accepted"},
                      benchmark_video_pixel_sha256="0" * 64, benchmark_video_timing_sha256="1" * 64)
        media.save(dataset / "sources.json", document)
        clip = self.root / "visual-video-input.mp4"
        media.clip_video(self.source, clip, 2, 4, fps="30", width=160, height=120, duration=2, threads=1)
        media.save(mapping, {"previsworld_i2c_001":{"path":str(clip), "kind":"processed_clip"}})
        output = self.root / "visual-video-prepared"
        argv = ["prepare", "--data-dir", str(dataset), "--source-map", str(mapping),
                "--output", str(output), "--verified-only"]
        with patch.object(media, "video_pixel_sha256", side_effect=AssertionError("No pixel audit")), \
             patch.object(media, "video_timing_sha256", side_effect=AssertionError("No timing-hash audit")), \
             redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(argv), 0)
            media.verify(output, require_media=True)
        report = media.load(output / "processing_report.json")["media"]["previsworld_i2c_001"]
        self.assertTrue(report["canonical_video_ready"])
        self.assertFalse(report["video"]["pixel_check_required"])
        record["clip"].update(width=320, height=240)
        media.save(dataset / "sources.json", document)
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(media.main(argv), 1)
        self.assertFalse((output / "tasks/previsworld_i2c_L1_001/references/reference.mp4").exists())

    def test_visual_reference_draws_guide_on_new_base_and_does_not_annotate_twice(self):
        dataset, mapping, _ = self.fixture("visual-reference")
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        record["reproduction"] = {"status":"visual_accepted"}
        ref = record["reference_images"][0]
        ref["source_time_s"] = 2.5
        recipe = dataset / "annotations/polyline.json"
        media.save(recipe, {"format":"previsworld-camera-path-polyline-v1", "width":160,"height":120,
                            "points":[[20,10],[30,10],[30,20]],"color":[255,25,50],"stroke_width":3})
        ref.update(annotation_required=True, annotation={"path":"annotations/polyline.json", "sha256":media.sha256(recipe)})
        media.save(dataset / "sources.json", document)
        output = self.root / "visual-reference-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare", "--data-dir", str(dataset), "--source-map", str(mapping),
                                        "--output", str(output), "--verified-only"]), 0)
        actual = output / "tasks/previsworld_i2c_L1_001/references/reference.png"
        with Image.open(actual) as image:
            self.assertEqual(image.getpixel((25,10)), (255,25,50))
            self.assertGreater(image.getpixel((80,60))[0], 240)
        report = media.load(output / "processing_report.json")["media"]["previsworld_i2c_001"]
        self.assertTrue(report["canonical_images_ready"])
        self.assertEqual(report["references"][0]["annotation"]["method"], "polyline")
        media.verify(output, require_media=True)
        media.save(mapping, {"previsworld_i2c_001":{"reference_images":{"reference.png":str(actual)}}})
        second = self.root / "visual-reference-provided"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare", "--data-dir", str(dataset), "--source-map", str(mapping),
                                        "--output", str(second)]), 0)
        second_ref = second / "tasks/previsworld_i2c_L1_001/references/reference.png"
        self.assertEqual(actual.read_bytes(), second_ref.read_bytes())
        self.assertNotIn("annotation", media.load(second / "processing_report.json")["media"]["previsworld_i2c_001"]["references"][0])
        media.verify(second, require_media=True)

    def test_direct_guide_rejects_points_outside_the_canvas(self):
        target = self.root / "invalid-polyline.png"
        Image.new("RGB", (160,120), "blue").save(target)
        recipe = {"format":"previsworld-camera-path-polyline-v1", "width":160,"height":120,
                  "points":[[20,10],[160,10]],"color":[255,25,50],"stroke_width":3}
        with self.assertRaisesRegex(ValueError, "within the reference canvas"):
            media.apply_annotation(target, recipe)
        with Image.open(target) as image:
            self.assertEqual(image.getpixel((20,10)), (0,0,255))

    def set_reference_identity(self, dataset, reference):
        document = media.load(dataset / "sources.json")
        ref = document["sources"]["previsworld_i2c_001"]["reference_images"][0]
        ref.update(sha256=media.sha256(reference), pixel_sha256=media.pixel_sha256(reference))
        media.save(dataset / "sources.json", document)
        folder = dataset / "tasks/previsworld_i2c_L1_001"
        for filename, key in [("case.json", "ordered_references"), ("references.json", "references")]:
            value = media.load(folder / filename)
            value[key][0]["sha256"] = media.sha256(reference)
            media.save(folder / filename, value)
        row = json.loads((dataset / "manifest.jsonl").read_text())
        row["definition_sha256"] = {p.name:media.sha256(p) for p in folder.iterdir()}
        (dataset / "manifest.jsonl").write_text(json.dumps(row) + "\n")

    def test_contain_processing_keeps_geometry_and_pads_black(self):
        target = self.root / "contain.mp4"
        media.clip_video(self.source, target, 0, 1, width=160, height=90,
                         resize_mode="contain", scale_filter="bicubic", threads=1)
        image = self.root / "contain.png"
        media.extract_frame(target, image, 0)
        with Image.open(image) as actual:
            self.assertLess(max(actual.getpixel((5,45))), 5)
            self.assertGreater(actual.getpixel((80,45))[2], 240)

    def test_processed_clip_reference_ignores_original_source_crop(self):
        dataset, mapping, reference = self.fixture("processed-reference")
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        record["clip_processing"] = {"resize_mode":"contain", "scale_filter":"bicubic", "threads":1}
        clip = self.root / "processed-reference-gold.mp4"
        media.clip_video(self.source, clip, 2, 4, fps="30", width=160, height=120,
                         duration=2, **record["clip_processing"])
        media.extract_frame(clip, reference, 0)
        record["reference_images"][0].update(extraction={"stage":"processed_clip", "time_s":0},
            crop_required=True, crop_xywh=[20,10,100,80], crop_reference_size=[160,120])
        media.save(dataset / "sources.json", document)
        self.set_reference_identity(dataset, reference)
        output = self.root / "processed-reference-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare", "--data-dir", str(dataset), "--source-map", str(mapping),
                                        "--output", str(output)]), 0)
        media.verify(output, require_media=True)
        actual = output / "tasks/previsworld_i2c_L1_001/references/reference.png"
        self.assertEqual(media.pixel_sha256(actual), media.pixel_sha256(reference))

    def test_reference_chain_can_precede_current_clip_reencoding(self):
        dataset, mapping, reference = self.fixture("independent-reference")
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        # The reference was frozen from a blue interval; the current clip is red.
        record["reference_images"][0]["extraction"] = {"stage":"reference_clip", "time_s":0,
            "clip":{"start_s":0, "end_s":2, "duration_s":2}, "processing":{"threads":1}}
        media.save(dataset / "sources.json", document)
        clip = self.root / "independent-reference-gold.mp4"
        media.clip_video(self.source, clip, 0, 2, fps="30", width=160, height=120, duration=2, threads=1)
        media.extract_frame(clip, reference, 0)
        self.set_reference_identity(dataset, reference)
        output = self.root / "independent-reference-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare", "--data-dir", str(dataset), "--source-map", str(mapping),
                                        "--output", str(output)]), 0)
        media.verify(output, require_media=True)

    def test_cache_is_invalidated_by_recipe_or_toolchain_change(self):
        target = self.root / "cache-identity.mp4"
        spec = {"start_s":0, "end_s":1, "playback_speed":1, "duration_s":1,
                "width":160, "height":120, "fps":"30/1"}
        real_clip = media.clip_video
        with patch.object(media, "clip_video", wraps=real_clip) as clip:
            media.cached_clip(self.source, target, spec, {"threads":1})
            media.cached_clip(self.source, target, spec, {"threads":1})
            self.assertEqual(clip.call_count, 1)
            media.cached_clip(self.source, target, spec, {"threads":1, "crf":21})
            self.assertEqual(clip.call_count, 2)
            with patch.object(media, "processing_runtime", return_value={"ffmpeg":"different-build"}):
                media.cached_clip(self.source, target, spec, {"threads":1, "crf":21})
            self.assertEqual(clip.call_count, 3)

    def test_video_identity_allows_remux_but_rejects_wrong_content_and_stale_inputs(self):
        dataset, mapping, _ = self.fixture("strict-video")
        folder = dataset / "tasks/previsworld_i2c_L1_001"
        metadata = media.load(folder / "case.json")
        metadata.pop("ordered_references")
        metadata.update(modality="v2c", reference_video="references/reference.mp4")
        media.save(folder / "case.json", metadata)
        row = json.loads((dataset / "manifest.jsonl").read_text())
        row["modality"] = "v2c"
        row["definition_sha256"] = {p.name:media.sha256(p) for p in folder.iterdir()}
        (dataset / "manifest.jsonl").write_text(json.dumps(row) + "\n")
        correct, remux, wrong = [self.root / name for name in ["correct.mp4", "remux.mp4", "wrong.mp4"]]
        media.clip_video(self.source, correct, 0, 2, fps="30", width=160, height=120, duration=2, threads=1)
        media.clip_video(self.source, wrong, 2, 4, fps="30", width=160, height=120, duration=2, threads=1)
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", str(correct), "-c", "copy",
                        "-metadata", "comment=Different MP4 container", str(remux)], check=True)
        self.assertNotEqual(media.sha256(correct), media.sha256(remux))
        self.assertEqual(media.video_pixel_sha256(correct), media.video_pixel_sha256(remux))
        document = media.load(dataset / "sources.json")
        record = document["sources"]["previsworld_i2c_001"]
        record.update(modality="v2c", reference_images=[], benchmark_video_sha256=media.sha256(correct),
                      benchmark_video_pixel_sha256=media.video_pixel_sha256(correct)["pixel_sha256"])
        media.save(dataset / "sources.json", document)
        media.save(mapping, {"previsworld_i2c_001":{"path":str(remux), "kind":"processed_clip"}})
        output = self.root / "strict-video-prepared"
        argv = ["prepare", "--data-dir", str(dataset), "--source-map", str(mapping), "--output", str(output)]
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(argv), 0)
        media.verify(output, require_media=True)
        canonical = output / "tasks/previsworld_i2c_L1_001/references/reference.mp4"
        self.assertTrue(canonical.exists())
        media.save(mapping, {"previsworld_i2c_001":{"path":str(wrong), "kind":"processed_clip"}})
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            self.assertEqual(media.main(argv), 1)
        self.assertFalse(canonical.exists())
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main([*argv, "--inspection-only"]), 0)
        self.assertFalse(canonical.exists())

    def test_already_cropped_image_with_different_png_encoding_is_accepted(self):
        dataset,mapping,reference=self.fixture("local-image")
        record=media.load(dataset/"sources.json")
        ref=record["sources"]["previsworld_i2c_001"]["reference_images"][0]
        # An already cropped PNG is not cropped a second time.
        ref.update(crop_required=True,crop_xywh=[20,10,160,120],crop_reference_size=[200,150])
        media.save(dataset/"sources.json",record)
        local=self.root/"already-cropped.png"
        with Image.open(reference) as image:image.save(local)
        media.save(mapping,{"previsworld_i2c_001":{"reference_images":{"reference.png":{"path":str(local)}}}})
        output=self.root/"local-image-prepared"
        with redirect_stdout(io.StringIO()):
            self.assertEqual(media.main(["prepare","--data-dir",str(dataset),"--source-map",str(mapping),"--output",str(output)]),0)
        media.verify(output,require_media=True)

    def test_v2c_harbor_resolves_reference_in_portable_definition(self):
        dataset,_,_=self.fixture("v2c-reference")
        folder=dataset/"tasks/previsworld_i2c_L1_001"
        metadata=media.load(folder/"case.json")
        metadata.pop("ordered_references")
        metadata.update(modality="v2c",reference_video="references/reference.mp4")
        media.save(folder/"case.json",metadata)
        media.clip_video(self.source,folder/"references/reference.mp4",2,4,fps="30",width=160,height=120)
        task=self.root/"v2c-adapter/tests"
        task.mkdir(parents=True)
        media.save(task/"case_meta.json",{"instance_id":"previsworld_v2c_L1_001","modality":"v2c","language":"en"})
        import shutil
        shutil.copytree(folder,task/"definition")
        from clay_eval.harbor import main
        from clay_eval.cases import inspect_case
        def evaluate(spec,output,**kwargs):
            self.assertEqual(spec.reference,(task/"definition/references/reference.mp4").resolve())
            inspect_case(spec)
            return {}
        with patch("clay_eval.harbor.evaluate",side_effect=evaluate),patch.object(sys,"argv",[
            "clay-harbor-verify","--task",str(task),"--video",str(folder/"references/reference.mp4"),
            "--output",str(self.root/"v2c-harbor-preview"),"--dry-run"]):
            main()


if __name__=="__main__":
    unittest.main()
