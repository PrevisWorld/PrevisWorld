#!/usr/bin/env python3
"""Build self-contained Harbor tasks from downloaded PrevisWorld definitions and media."""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path
import shutil
import sys

from prepare_inputs import ROOT, load, save, selected, verify

ASSETS = Path(__file__).resolve().parent / "harbor"
VERSIONS = {"harbor": "0.23.0", "blender": "4.5.3", "codex": "0.153.4", "claude-code": "2.1.263"}


def task_toml(row):
    quote = json.dumps
    text = ('schema_version = "1.4"\nartifacts = ["/workspace/exports", "/workspace/work"]\n\n'
            f'[task]\nname = "PrevisWorld/{row["task_id"]}"\n'
            'description = "Agentic 3D previsualization with native binary checkpoints"\n'
            f'keywords = ["blender", "previsworld", "{row["modality"]}", "{row["level"]}"]\n\n'
            '[metadata]\n')
    metadata = {k: row[k] for k in ["modality", "language", "category", "level", "checkpoint_count", "rubric_count"]}
    metadata.update(instance_id=row["task_id"], query_sha256=row["definition_sha256"]["query.md"])
    text += "".join(f"{k} = {quote(v)}\n" for k, v in metadata.items())
    text += ('\n[agent]\ntimeout_sec = 36000\n\n[environment]\nbuild_timeout_sec = 7200\n'
             'cpus = 24\nmemory_mb = 65536\nstorage_mb = 102400\ngpus = 1\nworkdir = "/workspace"\n'
             '\n[[environment.mcp_servers]]\nname = "blender"\ntransport = "stdio"\n'
             'command = "/usr/local/bin/clay-blender-mcp"\nargs = []\n'
             '\n[verifier]\ntimeout_sec = 28800\nenvironment_mode = "separate"\n'
             '\n[verifier.environment]\nbuild_timeout_sec = 7200\ncpus = 8\nmemory_mb = 32768\n'
             'storage_mb = 102400\ngpus = 0\nworkdir = "/workspace"\n\n[verifier.env]\n')
    env = {name: "${" + name + "}" for name in ["CLAY_JUDGE_BASE_URL", "CLAY_JUDGE_API_KEY", "CLAY_JUDGE_MODEL"]}
    env["CLAY_JUDGE_EFFORT"] = "${CLAY_JUDGE_EFFORT:-xhigh}"
    if row["modality"] == "t2c":
        env.update(CLAY_JUDGE_BUCKETS="${CLAY_JUDGE_BUCKETS:-}", JUDGE_RETRY_BUCKETS="${JUDGE_RETRY_BUCKETS:-}")
    return text + "".join(f"{k} = {quote(v)}\n" for k, v in env.items())


def prepare(dataset, output, patterns=None):
    dataset, output = Path(dataset).resolve(), Path(output).resolve()
    if output.exists() or output.is_relative_to(dataset):
        raise ValueError("Choose a new output directory outside the downloaded dataset")
    rows = selected(dataset, patterns)
    verify(dataset, rows, require_media=True)
    wheel = ROOT / "clay/dist/clay_eval_rewardkit-0.1.2-py3-none-any.whl"
    if not wheel.is_file():
        raise FileNotFoundError("Build the clay distribution before preparing Harbor tasks")
    output.mkdir(parents=True)
    sheet_spec = importlib.util.spec_from_file_location("previsworld_contact_sheet", ASSETS / "contact_sheet.py")
    sheets = importlib.util.module_from_spec(sheet_spec)
    sheet_spec.loader.exec_module(sheets)
    for row in rows:
        source = dataset / row["path"]
        task = output / "tasks" / row["task_id"]
        inputs, tests = task / "environment/inputs", task / "tests"
        refs, resources = inputs / "reference", inputs / "resources"
        refs.mkdir(parents=True)
        resources.mkdir()
        shutil.copytree(source, tests / "definition", ignore=shutil.ignore_patterns("source_clip.mp4"))
        query = (source / "query.md").read_bytes()
        (task / "query.md").write_bytes(query)
        (inputs / "query.md").write_bytes(query)
        meta = load(source / "case.json")
        media_notes = []
        if row["modality"] == "i2c":
            for ref in meta["ordered_references"]:
                shutil.copyfile(source / ref["path"], refs / ref["name"])
                alias = refs / f"ref_{ref['index']:02d}.png"
                if not alias.exists():
                    shutil.copyfile(source / ref["path"], alias)
                media_notes.append(f"- `/workspace/reference/{ref['name']}`: index={ref['index']}, "
                                   f"in_output={str(ref['in_output']).lower()}, t_output={ref['t_output']}.")
            first = source / meta["ordered_references"][0]["path"]
            for alias in ("input.png", "reference.png"):
                if not (refs / alias).exists():
                    shutil.copyfile(first, refs / alias)
        elif row["modality"] == "v2c":
            shutil.copyfile(source / "references/reference.mp4", refs / "reference.mp4")
            sheets.make_sheet(refs / "reference.mp4", refs / "sheet_full.jpg")
            media_notes.append("- `/workspace/reference/reference.mp4`: full task reference clip.")
            media_notes.append("- `/workspace/reference/sheet_full.jpg`: timestamped overview for inspection.")
        context = (f"\n\n---\n\n## PrevisWorld execution context\n\nTask `{row['task_id']}`.\n\n"
            + "\n".join(media_notes) + "\n\n"
            "The original query is at `/workspace/inputs/query.md`. The environment maps "
            "`/workspace/reference` and `/workspace/resources` to the task's inputs. "
            "Use Blender 4.5.3 LTS and the configured Blender MCP or Blender CLI. "
            "Place final deliveries under `/workspace/exports/` and intermediate previews under `/workspace/work/`. "
            "Both directories are collected. Preserve all native representation, timing, and output requirements.\n")
        (task / "instruction.md").write_bytes(query + context.encode())
        (task / "task.toml").write_text(task_toml(row), encoding="utf-8")
        save(tests / "case_meta.json", {"instance_id": row["task_id"], "modality": row["modality"], "language": row["language"]})
        (tests / "evaluator").mkdir()
        shutil.copyfile(wheel, tests / "evaluator" / wheel.name)
        for name in ("install_blender.sh", "install_ffmpeg.sh", "mcp_bridge.py", "blender_startup.py", "LICENSE"):
            shutil.copyfile(ASSETS / name, task / "environment" / name)
        shutil.copyfile(ASSETS / "Dockerfile.agent", task / "environment/Dockerfile")
        for name in ("install_ffmpeg.sh", "LICENSE", "test.sh"):
            shutil.copyfile(ASSETS / name, tests / name)
        shutil.copyfile(ASSETS / "Dockerfile.verifier", tests / "Dockerfile")
        (tests / "test.sh").chmod(0o755)
        shutil.copyfile(ASSETS / "contact_sheet.py", resources / "contact_sheet.py")
        save(resources / "runtime.json", {"task_id": row["task_id"], "versions": VERSIONS,
             "blender_command": "blender", "exports": "/workspace/exports", "work": "/workspace/work"})
    for agent in ("codex", "claude-code"):
        save(output / "profiles" / (agent + ".json"), {"job_name": "previsworld-" + agent,
             "jobs_dir": "jobs", "n_attempts": 1, "n_concurrent_trials": 1,
             "environment": {"type": "docker", "delete": True},
             "agents": [{"name": agent, "kwargs": {"version": VERSIONS[agent]}}],
             "datasets": [{"path": "tasks"}]})
    save(output / "manifest.json", {"format": "previsworld-harbor-v1", "tasks": [r["task_id"] for r in rows], "versions": VERSIONS})
    print(f"Prepared {len(rows)} Harbor tasks at {output}")
    return rows


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, required=True, help="Downloaded dataset root")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--task", action="append", help="Public task ID or glob")
    args = parser.parse_args()
    try:
        prepare(args.dataset, args.output, args.task)
    except (ValueError, RuntimeError, OSError) as error:
        parser.exit(1, f"{type(error).__name__}: {error}\n")
