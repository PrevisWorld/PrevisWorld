"""Reference previews must end with the video stream, even when audio runs longer."""
import importlib.util
from pathlib import Path
import subprocess
import tempfile
import unittest


spec = importlib.util.spec_from_file_location(
    "harbor_reference_sheet", Path(__file__).resolve().parents[1] / "harbor/contact_sheet.py")
sheet = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sheet)


class HarborReferenceSheetTests(unittest.TestCase):
    def test_longer_audio_does_not_request_frames_after_the_video_ends(self):
        with tempfile.TemporaryDirectory(prefix="harbor-sheet-test-") as directory:
            root = Path(directory)
            video = root / "audio-tail.mp4"
            subprocess.run([
                "ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=c=blue:s=64x48:r=30:d=1",
                "-f", "lavfi", "-i", "sine=frequency=440:duration=2", "-c:v", "libx264",
                "-pix_fmt", "yuv420p", "-threads", "1", "-c:a", "aac", str(video)], check=True)
            output = root / "sheet.jpg"
            metadata = sheet.make_sheet(video, output, count=4, width=64)
            self.assertTrue(output.is_file())
            self.assertAlmostEqual(metadata["duration_s"], 1.0)
            self.assertEqual(len(metadata["samples"]), 4)
            self.assertLess(metadata["samples"][-1]["timestamp_seconds"], 1.0)


if __name__ == "__main__":
    unittest.main()
