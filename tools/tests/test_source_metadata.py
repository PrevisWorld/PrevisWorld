"""Source-table regression tests for shared, per-image, and out-of-clip references."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from source_metadata import apply_reference_note, crop_instructions, source_case_keys


class SourceMetadataTests(unittest.TestCase):
    def test_speaker_note_uses_the_updated_canvas_and_corner_coordinates(self):
        names = [f"ref_{n:02d}.png" for n in range(1,4)]
        note = "3 张参考图均由对应时刻的原视频帧 (2202×1440) 按像素框 (209,98,1995,1319) 裁剪，去掉四周黑边"
        crop = crop_instructions(note,names,[2560,1440])
        self.assertEqual(crop["crop_reference_size"],[2202,1440])
        for value in crop["reference_images"].values():
            self.assertEqual(value["crop_xywh"],[209,98,1786,1221])

    def test_safe_full_reference_and_individual_crops_remain_distinct(self):
        names = [f"ref_{n:02d}.png" for n in range(1,5)]
        note = "ref_01 为原视频整帧；ref_02–04 按像素框 (x0,y0,x1,y1) 裁剪：ref_02 (299,0,854,480)，ref_03 (273,96,854,480)，ref_04 (290,48,726,456)"
        crop = crop_instructions(note,names,[854,480])["reference_images"]
        self.assertFalse(crop["ref_01.png"]["crop_required"])
        self.assertEqual(crop["ref_03.png"]["crop_xywh"],[273,96,581,384])
        self.assertEqual(crop["ref_04.png"]["crop_xywh"],[290,48,436,408])

    def test_rocket_reference_range_and_invalid_crop_are_checked(self):
        names = [f"ref_{n:02d}.png" for n in range(1,5)]
        note = "原视频帧 (1920×1080) 按像素框 (x0,y0,x1,y1) 裁剪：ref_01 (384,0,1536,886)，ref_02–04 (442,43,1402,886)"
        crop = crop_instructions(note,names)["reference_images"]
        self.assertEqual(crop["ref_01.png"]["crop_xywh"],[384,0,1152,886])
        for name in names[1:]:
            self.assertEqual(crop[name]["crop_xywh"],[442,43,960,843])
        with self.assertRaises(ValueError):
            crop_instructions("帧 (100×100) 裁剪 (0,0,101,99)", ["reference.png"])
        with self.assertRaisesRegex(ValueError,"frozen input"):
            apply_reference_note({"reference_images":[{"name":"reference.png","width":90,"height":90}]},
                "帧 (100×100) 裁剪 (0,0,99,99)")

    def test_source_ids_are_shared_across_levels_with_independent_category_counts(self):
        rows = [{"task_id":f"previsworld_i2c_{level}_{n:03d}","base_id":f"previsworld_i2c_{n:03d}",
                 "modality":"i2c","category":category,"level":level}
                for n,category in [(1,"product"),(2,"human"),(3,"product")]
                for level in ["L3","L1","L2"]]
        keys = source_case_keys(rows)
        self.assertEqual(keys["previsworld_i2c_L2_003"],("i2c","product/L2/case_0002"))
        self.assertEqual(keys["previsworld_i2c_L3_002"],("i2c","human/L3/case_0001"))


if __name__ == "__main__":
    unittest.main()
