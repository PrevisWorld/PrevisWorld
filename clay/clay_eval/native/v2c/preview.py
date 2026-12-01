"""Build native V2C window and recheck requests offline, without assigning scores."""
import argparse
import json
from pathlib import Path
import time
import types

import v2c_judge as judge


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("case-dir", "video", "reference", "out", "trace", "work"):
        parser.add_argument("--" + name, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--deadline-s", type=float, default=27000)
    args = parser.parse_args()
    case = judge.load_case(args)
    root = Path(args.trace)
    root.mkdir(parents=True, exist_ok=True)
    work = Path(args.work)
    work.mkdir(parents=True, exist_ok=True)
    records = []

    class Capture:
        def generate(self, system, parts, tag, deadline):
            record = {"tag": tag, "system": system,
                      "parts": [{"type": "text", "text": p["text"]} if p["type"] == "text"
                                else {"type": "image", "file": p.get("_file")} for p in parts]}
            records.append(record)
            (root / (tag + ".json")).write_text(json.dumps(record, ensure_ascii=False, indent=2))
            head = json.loads(parts[0]["text"].split("\n\n", 1)[0])
            return json.dumps({"results": [{"id": c["id"], "outcome": "unverifiable",
                                           "observation": "Offline request capture", "time_ranges": [[0, min(8.0, duration)]]}
                                          for c in head["CHECKLIST"]]})

    duration = judge.probe(args.video)[1]
    deadline = time.time() + args.deadline_s
    capture = Capture()
    results, windows, timeline, render_duration, reference_duration = judge.judge_windows(
        case, args.video, work, capture, args.workers, deadline)
    rechecked = judge.recheck(case, args.video, results, work, capture, deadline)
    # Placeholder outcomes only drive request construction; they are never exported as verdicts.
    report = {"dry_run": True, "is_score_valid": False, "requests": records, "windows": windows,
              "timeline": timeline, "render_duration": render_duration, "reference_duration": reference_duration,
              "recheck_requests_covering_checkpoints": rechecked}
    Path(args.out).write_text(json.dumps(report, ensure_ascii=False, indent=2))
    print(json.dumps({"dry_run": True, "requests": len(records), "recheck_checkpoints": rechecked}))


if __name__ == "__main__":
    main()
