"""Expose native scores and coverage without inventing verdicts for missing evidence."""
import math


def normalize(raw, modality, case):
    expected = {c["id"] for c in case["checkpoints"]}
    actual = set(raw["checkpoints"])
    if actual != expected:
        raise ValueError("native evaluation checkpoint IDs differ from selected definition")
    if set(raw["rubrics"]) != {r["id"] for r in case["rubrics"]}:
        raise ValueError("native evaluation rubric IDs differ from selected definition")
    if modality == "t2c":
        checkpoint = raw["accuracy"]["checkpoint"]["accuracy"]
        rubric = raw["accuracy"]["rubric"]["accuracy"]
        pending = raw["accuracy"]["checkpoint"]["unresolved"]
        eligible = len(expected)
        scored = raw["accuracy"]["checkpoint"]["pass"] + raw["accuracy"]["checkpoint"]["fail"]
        protocol = "T2C-case-level-v2"
        finished = raw["status"] == "complete"
    else:
        protocol = {"i2c": "I2C-window-paired-v4", "v2c": "V2C-H-A10"}[modality]
        if raw.get("scoring_version") != protocol:
            raise ValueError("native scoring version changed")
        if modality == "v2c" and raw["judge"].get("recheck") is not True:
            raise ValueError("V2C must run its native recheck protocol")
        checkpoint, rubric = raw["scores"]["checkpoint"], raw["scores"]["rubric"]
        active = [c for c in case["checkpoints"] if c.get("scored") is not False
                  and not (modality == "v2c" and c.get("all_pass_filtered"))]
        eligible = len(active)
        scored = sum(raw["checkpoints"][c["id"]]["outcome"] in ("matched", "violated") for c in active)
        pending = sum(raw["checkpoints"][c["id"]]["outcome"] == "unverifiable" for c in active)
        if raw["scores"]["scored_checkpoints"] != scored:
            raise ValueError("native scored checkpoint count disagrees with verdicts")
        if modality == "i2c" and raw["scores"]["pending_checkpoints"] != eligible - scored:
            raise ValueError("native I2C pending checkpoint count disagrees with verdicts")
        finished = True
    for value in (checkpoint, rubric):
        if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or not 0 <= value <= 1):
            raise ValueError("native scores must be null or finite values in [0, 1]")
    # I2C's native pending count includes not_applicable; preserve it verbatim.
    native_pending = raw["scores"]["pending_checkpoints"] if modality == "i2c" else pending
    status = "unscored" if checkpoint is None or rubric is None else "complete" if finished and native_pending == 0 else "partial"
    return {"schema_version": 1, "status": status, "modality": modality, "scoring_version": protocol,
            "reward": checkpoint, "checkpoint": checkpoint, "rubric": rubric,
            "reject_ckpt": checkpoint, "reject_rubric": rubric,
            "reject_ok": int(status == "complete"), "is_score_valid": status == "complete",
            "pending_checkpoints": native_pending, "unverifiable_checkpoints": pending,
            "eligible_checkpoints": eligible, "scored_checkpoints": scored,
            "coverage": scored / eligible if eligible else 0.0}


def summarize(results):
    scored = [r for r in results if r.get("reward") is not None]
    complete = [r for r in scored if r.get("is_score_valid")]
    def mean(rows, key):
        values = [r[key] for r in rows if r.get(key) is not None]
        return sum(values) / len(values) if values else None
    return {"selected_tasks": len(results), "complete_tasks": len(complete),
            "partial_tasks": sum(r.get("status") == "partial" for r in results),
            "unscored_tasks": sum(r.get("status") == "unscored" for r in results),
            "failed_tasks": sum(r.get("status") == "failed" for r in results),
            "prepared_tasks": sum(r.get("status") == "prepared" for r in results),
            "complete_checkpoint_mean": mean(complete, "checkpoint"),
            "complete_rubric_mean": mean(complete, "rubric"),
            "scored_task_checkpoint_mean": mean(scored, "checkpoint"),
            "scored_task_rubric_mean": mean(scored, "rubric"),
            "scored_task_mean_denominator": len(scored),
            "pending_checkpoints": sum(r.get("pending_checkpoints", 0) for r in results),
            "by_modality": {m: {"selected": len([r for r in results if r.get("modality") == m]),
                                  "checkpoint_mean": mean([r for r in scored if r.get("modality") == m], "checkpoint")}
                            for m in ("t2c", "v2c", "i2c")}}
