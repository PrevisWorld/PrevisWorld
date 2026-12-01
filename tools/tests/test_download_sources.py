"""Complete-source transfer and public-rendition regression checks, without network access."""
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import download_sources as downloader
import prepare_inputs as media


class CompleteSourceDownloadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temporary = tempfile.TemporaryDirectory(prefix="previsworld-download-tests-")
        cls.root = Path(cls.temporary.name)
        cls.segments = []
        for index, color in enumerate(["blue", "red"]):
            path = cls.root / f"segment-{index}.mp4"
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "lavfi", "-i",
                            f"color={color}:s=160x120:r=30:d=1", "-c:v", "libx264", "-threads", "1",
                            "-pix_fmt", "yuv420p", str(path)], check=True)
            cls.segments.append(path)

    @classmethod
    def tearDownClass(cls):
        cls.temporary.cleanup()

    def test_transfer_keeps_the_complete_file_and_uses_cache_only_for_matching_bytes(self):
        output = self.root / "direct"; output.mkdir()
        record = {"media_id":"previsworld_v2c_001", "source":{
            "url":self.segments[0].as_uri(), "reproduction_download":{
                "method":"direct", "extension":"mp4", "expected":media.probe(self.segments[0])}}}
        first = downloader.download(record, output)
        self.assertTrue(first["full_download_complete"])
        self.assertEqual(first["sha256"], media.sha256(self.segments[0]))
        # Replacing the file with another valid video must invalidate the cached identity.
        shutil.copyfile(self.segments[1], first["path"])
        second = downloader.download(record, output)
        self.assertEqual(second["sha256"], first["sha256"])

    def test_verified_selection_includes_visual_approval_and_skips_excluded_sources(self):
        mids = ['previsworld_v2c_001','previsworld_v2c_002','previsworld_v2c_003']
        records = {mid:{"media_id":mid,"reproduction":{"status":status}}
                   for mid,status in zip(mids,['exact','visual_accepted','excluded_by_user'])}
        output = self.root / 'accepted-selection'
        def download(record, *args):
            return {"path":str(self.segments[0]), "kind":"full_source", "full_download_complete":True}
        with patch.object(downloader, "selected", return_value=[{"media_id":mid} for mid in mids]), \
             patch.object(downloader, "load", return_value={"sources":records}), \
             patch.object(downloader, "download", side_effect=download) as calls:
            self.assertEqual(downloader.main(['--output',str(output),'--verified-only']), 0)
        self.assertEqual([call.args[0]['media_id'] for call in calls.call_args_list], mids[:2])
        self.assertEqual(set(media.load(output/'source-map.json')), set(mids[:2]))

    def test_incomplete_transfer_is_not_promoted(self):
        class Response(io.BytesIO):
            headers = {"Content-Length":"12"}
        target = self.root / "incomplete.mp4"
        with patch.object(downloader.urllib.request, "urlopen", return_value=Response(b"short")):
            with self.assertRaisesRegex(ValueError, "Incomplete"):
                downloader.transfer("https://example.invalid/video", target)
        self.assertFalse(target.exists())
        self.assertFalse(target.with_suffix(".mp4.part").exists())

    def test_ready_video_is_returned_as_a_processed_clip_without_editing(self):
        output = self.root / "ready-video"; output.mkdir()
        record = {"media_id":"previsworld_v2c_001", "input_kind":"processed_clip", "source":{
            "url":self.segments[0].as_uri(), "reproduction_download":{
                "method":"direct", "extension":"mp4", "expected":media.probe(self.segments[0])}}}
        result = downloader.download(record, output)
        self.assertEqual(result["kind"], "processed_clip")
        self.assertEqual(media.sha256(result["path"]), media.sha256(self.segments[0]))

    def test_rate_limit_waits_before_retrying_the_complete_file(self):
        class Response(io.BytesIO):
            headers = {"Content-Length":"6"}
        target = self.root / "rate-limited.png"
        error = downloader.urllib.error.HTTPError("https://example.invalid/image",429,"rate limit",{"Retry-After":"120"},None)
        with patch.object(downloader.urllib.request,"urlopen",side_effect=[error,Response(b"abcdef")]), \
             patch.object(downloader.time,"sleep") as sleep:
            downloader.transfer("https://example.invalid/image",target)
        sleep.assert_called_once_with(120)
        self.assertEqual(target.read_bytes(),b"abcdef")

    def test_final_images_keep_order_and_pixels_and_refresh_corrupt_cache(self):
        refs = []
        for index, color in enumerate(["red", "green"], 1):
            image = self.root / f"final-{index}.png"
            Image.new("RGB", (32+index,24), color).save(image)
            refs.append({"name":f"ref_{index:02d}.png", "url":image.as_uri(),
                         "width":32+index,"height":24,"pixel_sha256":media.pixel_sha256(image)})
        record = {"media_id":"previsworld_i2c_046","input_kind":"reference_images","reference_images":refs}
        output = self.root / "final-images"; output.mkdir()
        result = downloader.download(record, output)
        self.assertEqual(list(result["reference_images"]), [r["name"] for r in refs])
        for ref in refs:
            self.assertEqual(media.pixel_sha256(result["reference_images"][ref["name"]]["path"]), ref["pixel_sha256"])
        Path(result["reference_images"]["ref_02.png"]["path"]).write_bytes(b"corrupt")
        restored = downloader.download(record, output)
        self.assertEqual(restored["reference_images"], result["reference_images"])

    def test_bilibili_downloads_all_segments_before_local_concatenation(self):
        payload = {"code":0, "data":{"quality":64, "durl":[
            {"url":"https://example.invalid/0"}, {"url":"https://example.invalid/1"}]}}
        calls = []
        def transfer(url, target, headers):
            index = int(url.rsplit("/",1)[1]); calls.append(index)
            shutil.copyfile(self.segments[index], target)
        target = self.root / "complete-durl.mp4"
        with patch.object(downloader.urllib.request, "urlopen", return_value=io.BytesIO(json.dumps(payload).encode())), \
             patch.object(downloader, "transfer", side_effect=transfer):
            downloader.bilibili_download("https://www.bilibili.com/video/BV1SE42157rn", target,
                                         {"cid":1532258193, "quality":64})
        self.assertEqual(calls, [0,1])
        self.assertAlmostEqual(media.probe(target)["duration_s"], 2, places=2)
        self.assertEqual(media.video_pixel_sha256(target)["frame_count"], 60)

    def test_bilibili_quality_fallback_is_rejected(self):
        payload = {"code":0, "data":{"quality":16, "durl":[{"url":"https://example.invalid/0"}]}}
        with patch.object(downloader.urllib.request, "urlopen", return_value=io.BytesIO(json.dumps(payload).encode())), \
             patch.object(downloader, "transfer") as transfer:
            with self.assertRaisesRegex(ValueError, "different quality"):
                downloader.bilibili_download("https://www.bilibili.com/video/BV1SE42157rn", self.root/"fallback.mp4",
                                             {"cid":1532258193, "quality":64})
        transfer.assert_not_called()

    def test_missing_youtube_fragment_cannot_be_reported_as_a_complete_download(self):
        import yt_dlp
        output = self.root / "missing-fragment"
        output.mkdir()
        fragment = self.segments[0]
        class FragmentedDownload:
            def __init__(self, options):
                self.options = options
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def extract_info(self, url, download):
                shutil.copyfile(fragment, self.options["outtmpl"])
                # A skipped one-second segment would be within the duration
                # tolerance, so only strict fragment handling prevents promotion.
                if not self.options.get("skip_unavailable_fragments", True):
                    raise yt_dlp.utils.DownloadError("Source fragment is unavailable")
                return {"format_id": "137"}
        record = {"media_id": "previsworld_v2c_001", "source": {
            "url": "https://example.invalid/video", "reproduction_download": {
                "method": "yt_dlp", "format_id": "137", "extension": "mp4",
                "expected": {**media.probe(fragment), "duration_s": 2}}}}
        with patch.object(yt_dlp, "YoutubeDL", FragmentedDownload):
            with self.assertRaisesRegex(yt_dlp.utils.DownloadError, "fragment is unavailable"):
                downloader.download(record, output)
        self.assertFalse((output / "previsworld_v2c_001.download.json").exists())


if __name__ == "__main__":
    unittest.main()
