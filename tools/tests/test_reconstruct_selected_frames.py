"""Exact frame-order reconstruction from complete local source files."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prepare_inputs as media
import reconstruct_selected_frames as selected_frames


class FrameSelectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="previsworld-frame-selection-")
        self.root = Path(self.temp.name)
        self.source = self.root / "complete-source.mp4"
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
            "color=blue:s=160x120:r=30:d=3", "-vf", "drawbox=color=red:t=fill:enable='gte(t,1)'",
            "-c:v", "libx264", "-crf", "0", "-threads", "1", "-pix_fmt", "yuv420p", str(self.source)], check=True)
        expected = self.root / "independent-reference.mp4"
        # The conventional speed/FPS chain independently produces the same
        # blue-then-red sequence as the explicit repeated-frame schedule.
        media.clip_video(self.source, expected, 0, 2, speed=2, fps="30/1", width=160,
                         height=120, duration=1, preset="veryfast", crf=0, threads=1)
        self.spec = {"start_s":0, "end_s":2, "playback_speed":2, "duration_s":1,
                     "width":160, "height":120, "fps":"30/1"}
        self.profile_path = self.root / "profile.json"
        self.profile = {"format":"previsworld-frame-selection-v1", "nominal_clip":self.spec,
                        "decode_window_s":[0,2], "decoded_source_frames":60,
                        "source_frame_indices":[0]*15+[30]*15, "color_metadata":{}}
        self.record = {"clip":self.spec, "clip_processing":{"preset":"veryfast","crf":0,"threads":1,
                        "resize_mode":"stretch","scale_filter":"bicubic"},
                       "benchmark_video_pixel_sha256":media.video_pixel_sha256(expected)["pixel_sha256"],
                       "benchmark_video_timing_sha256":media.video_timing_sha256(expected)}
        self.write_profile()

    def write_profile(self):
        media.save(self.profile_path, self.profile)
        self.record["frame_selection"]={"path":"profile.json","sha256":media.sha256(self.profile_path)}

    def tearDown(self):
        self.temp.cleanup()

    def test_complete_source_is_retained_and_full_output_matches_independent_reference(self):
        before = media.sha256(self.source)
        output = self.root / "selected.mp4"
        result = selected_frames.reconstruct(self.record, self.source, output, self.root)
        self.assertEqual(media.sha256(self.source), before)
        self.assertEqual(media.probe(self.source)["duration_s"], 3)
        self.assertEqual(result["full_source_sha256"], before)
        self.assertEqual(result["pixel_sha256"], self.record["benchmark_video_pixel_sha256"])
        self.assertEqual(result["timing_sha256"], self.record["benchmark_video_timing_sha256"])
        self.assertEqual(result["frame_count"], 30)
        self.assertFalse(output.with_suffix(".decoded-window.yuv").exists())

    def test_changed_frame_map_invalidates_cache_and_clears_failed_output(self):
        output = self.root / "cached.mp4"
        selected_frames.reconstruct(self.record, self.source, output, self.root)
        self.profile["source_frame_indices"]=[0]*30
        self.write_profile()
        with self.assertRaisesRegex(ValueError, "differ from the frozen"):
            selected_frames.reconstruct(self.record, self.source, output, self.root)
        self.assertFalse(output.exists())

    def test_stale_interval_and_invalid_frame_index_are_rejected(self):
        output = self.root / "invalid.mp4"
        self.record["clip"]={**self.spec,"start_s":.1,"end_s":2.1}
        with self.assertRaisesRegex(ValueError, "predates"):
            selected_frames.reconstruct(self.record, self.source, output, self.root)
        self.record["clip"]=self.spec
        self.profile["source_frame_indices"]=[60]*30
        self.write_profile()
        with self.assertRaisesRegex(ValueError, "Decoded source frames differ"):
            selected_frames.reconstruct(self.record, self.source, output, self.root)
        self.assertFalse(output.exists())

    def test_cli_preserves_image_only_maps_and_relative_crop_overrides(self):
        media.save(self.root / "sources.json", {"sources": {"previsworld_i2c_001": {}}})
        source_map = self.root / "original-map.json"
        media.save(source_map, {"previsworld_i2c_001": {"reference_images": {
            "ref_01.png": {"path": "local-image.png", "crop_xywh": [1, 2, 3, 4]}}}})
        output = self.root / "corrected-map"
        self.assertEqual(selected_frames.main(["--data-dir", str(self.root), "--source-map",
            str(source_map), "--output", str(output)]), 0)
        entry = media.load(output / "source-map.json")["previsworld_i2c_001"]
        self.assertEqual(entry["reference_images"]["ref_01.png"], {
            "path": str(self.root / "local-image.png"), "crop_xywh": [1, 2, 3, 4]})


if __name__ == "__main__":
    unittest.main()
