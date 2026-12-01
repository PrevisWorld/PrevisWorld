"""Run native judges in subprocesses with input identity, logs and resume checks."""
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
import fcntl
import hashlib
import json
import os
import signal
import shutil
import subprocess
import sys

from .cases import inspect_case, prepare_i2c, sha256
from .models import EvaluationSpec, JudgeConfig, load_json, write_json
from .results import normalize

HERE = Path(__file__).resolve().parent


def environment(modality, config):
    env = dict(os.environ)
    prefix = {"t2c": "JUDGE", "i2c": "I2C_JUDGE", "v2c": "V2C_JUDGE"}[modality]
    for suffix in ("API_KEY", "BASE_URL", "MODEL", "EFFORT"):
        unified = env.get("CLAY_JUDGE_" + suffix)
        if unified:
            env[prefix + "_" + suffix] = unified
    # Modality-specific values take precedence over the generic historical key.
    env.setdefault(prefix + "_API_KEY", env.get("JUDGE_API_KEY", ""))
    env.setdefault(prefix + "_BASE_URL", env.get("JUDGE_BASE_URL", ""))
    if modality == "t2c":
        if env.get("CLAY_JUDGE_BUCKETS"):
            env["JUDGE_BUCKETS"] = env["CLAY_JUDGE_BUCKETS"]
        elif not env.get("JUDGE_BUCKETS"):
            model = env.get("CLAY_JUDGE_MODEL", "gpt-6.1-sol")
            effort = env.get("CLAY_JUDGE_EFFORT", "xhigh")
            env["JUDGE_BUCKETS"] = f"{model}:responses:{effort}:128000"
        env.setdefault("JUDGE_INFLIGHT", str(config.workers))
        env.setdefault("JUDGE_RPM", "60")
    env["V2C_JUDGE_MAX_ATTEMPTS"] = str(config.max_attempts)
    return env


def public_settings(env, modality):
    prefix = {"t2c": "JUDGE", "i2c": "I2C_JUDGE", "v2c": "V2C_JUDGE"}[modality]
    keys = [prefix + "_" + s for s in ("BASE_URL", "MODEL", "EFFORT", "MAX_OUTPUT")]
    if modality == "t2c":
        keys += ["JUDGE_BUCKETS", "JUDGE_RETRY_BUCKETS"]
    return {k: env[k] for k in keys if env.get(k)}


def identity(spec, case, config, env):
    native = HERE / "native" / spec.modality
    files = [*case["files"], spec.video, *HERE.glob("*.py"), HERE / "native_sources.json",
             *native.glob("*.py"), *native.glob("*.md"), *native.glob("standards/*.json")]
    record = {"spec": spec.to_dict(), "config": asdict(config), "judge": public_settings(env, spec.modality),
              "inputs": [{"path": str(p), "sha256": sha256(p)} for p in sorted(set(files))]}
    return {"sha256": hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest(), "record": record}


def scrub(message, env):
    for key, value in env.items():
        if value and any(word in key.upper() for word in ("KEY", "TOKEN", "SECRET", "PASSWORD")):
            message = message.replace(value, "[REDACTED]")
    return message


def call(command, env, folder, timeout):
    # Logs stay local to this evaluation; no credentials are placed in argv.
    log = folder / "native.log"
    try:
        with log.open("a", encoding="utf-8") as output:
            output.write("COMMAND " + json.dumps([str(x) for x in command]) + "\n")
            output.flush()
            process = subprocess.Popen([str(x) for x in command], env=env, stdout=output,
                                       stderr=subprocess.STDOUT, start_new_session=True)
            try:
                code = process.wait(timeout=timeout)
            except BaseException:
                try:
                    os.killpg(process.pid, signal.SIGTERM)
                except ProcessLookupError:
                    pass
                try:
                    process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                    process.wait()
                raise
    finally:
        # Redact after timeout/failure as well as after successful native calls.
        log.write_text(scrub(log.read_text(encoding="utf-8", errors="replace"), env), encoding="utf-8")
    if code:
        raise RuntimeError(f"Native judge exited with {code}; inspect {log}")


def command(spec, case, config, output, dry_run):
    native = HERE / "native" / spec.modality
    work = output / ("preview" if dry_run else "native")
    work.mkdir(parents=True, exist_ok=True)
    if spec.modality == "t2c":
        args = [sys.executable, native / "t2c_judge.py", "prepare" if dry_run else "judge",
                "--request-manifest", spec.case_dir / "request_manifest.json", "--query", spec.case_dir / "query.md",
                "--checkpoints", spec.case_dir / "checkpoints.json", "--rubrics", case["rubrics_path"],
                "--video", spec.video, "--model", spec.candidate_model, "--work", work,
                "--workers", config.workers, "--decode-workers", config.decode_workers]
        return args, work
    if spec.modality == "i2c":
        prepared = output / "prepared"
        prepare_i2c(case, prepared)
        shutil.copyfile(spec.case_dir / "query.md", prepared / "query.md")
        args = [sys.executable, native / "i2c_judge.py", "--case-dir", prepared,
                "--video", spec.video, "--lang", case["language"], "--workers", config.workers,
                "--max-attempts", config.max_attempts, "--deadline-s", config.deadline_s,
                "--out", work / "evaluation.json", "--trace", work / "trace", "--work", work / "tmp"]
        if dry_run:
            args.append("--dry-run")
        return args, work
    args = [sys.executable, native / ("preview.py" if dry_run else "v2c_judge.py"),
            "--case-dir", spec.case_dir, "--video", spec.video, "--reference", case["references"][0]["path"],
            "--workers", config.workers, "--deadline-s", config.deadline_s,
            "--out", work / ("requests.json" if dry_run else "evaluation.json"),
            "--trace", work / "trace", "--work", work / "tmp"]
    return args, work


def evaluate(spec: EvaluationSpec, output, *, config=None, dry_run=False, resume=False):
    config = config or JudgeConfig()
    output = Path(output).expanduser().resolve()
    # Native judges delete their temporary directories. Keep output outside inputs.
    if (output == spec.case_dir or spec.case_dir in output.parents or output in spec.case_dir.parents
            or output == spec.video or output in spec.video.parents):
        raise ValueError("evaluation output must be separate from case definitions and candidate media")
    output.mkdir(parents=True, exist_ok=True)
    with (output / ".lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("another evaluator is using this output directory") from None
        case = inspect_case(spec)
        env = environment(spec.modality, config)
        current = identity(spec, case, config, env)
        if (output / "identity.json").exists():
            if load_json(output / "identity.json")["sha256"] != current["sha256"]:
                raise ValueError("inputs or judge configuration changed; use a new output directory")
        elif any((output / n).exists() for n in ("reward.json", "native", "preview")):
            raise ValueError("existing output has no verified input identity; use a new output directory")
        if (output / "reward.json").is_file() and not dry_run:
            if not resume:
                raise ValueError("result exists; use resume=True or a new output directory")
            saved = load_json(output / "reward.json")
            if saved.get("status") == "complete":
                # Verify the native output again rather than trusting only a success flag.
                try:
                    raw_path = Path(saved["native_evaluation"])
                    verified = normalize(load_json(raw_path), spec.modality, case)
                    for key, value in verified.items():
                        if saved.get(key) != value:
                            raise ValueError("saved reward differs from native evaluation")
                except Exception:
                    (output / "reward.txt").unlink(missing_ok=True)
                    raise
                (output / "reward.txt").write_text(str(saved["reward"]) + "\n")
                return saved
        write_json(output / "identity.json", current)
        args, work = command(spec, case, config, output, dry_run)
        write_json(output / "plan.json", {"spec": spec.to_dict(), "dry_run": dry_run,
                   "command": [str(x) for x in args], "judge": public_settings(env, spec.modality)})
        now = datetime.now(timezone.utc).isoformat()
        write_json(output / "status.json", {"status": "running", "started_at": now, "dry_run": dry_run})
        try:
            if not dry_run:
                prefix = {"t2c": "JUDGE", "i2c": "I2C_JUDGE", "v2c": "V2C_JUDGE"}[spec.modality]
                missing = [name for name in (prefix + "_API_KEY", prefix + "_BASE_URL") if not env.get(name)]
                if missing:
                    raise ValueError("Configure " + ", ".join(missing) + " or CLAY_JUDGE_API_KEY / CLAY_JUDGE_BASE_URL")
            call(args, env, output, config.process_timeout_s)
            if identity(spec, case, config, env)["sha256"] != current["sha256"]:
                raise ValueError("input files changed during evaluation; use a new output directory")
            if dry_run:
                result = {"status": "prepared", "task_id": spec.task_id, "modality": spec.modality,
                          "is_score_valid": False, "request_directory": str(work)}
                write_json(output / "dry_run.json", result)
            else:
                matches = list(work.glob("*/L*/results/*/cases/*/evaluation.json")) if spec.modality == "t2c" else [work / "evaluation.json"]
                if len(matches) != 1 or not matches[0].is_file():
                    raise RuntimeError("expected exactly one native evaluation")
                result = normalize(load_json(matches[0]), spec.modality, case)
                result.update(task_id=spec.task_id, candidate_model=spec.candidate_model,
                              native_evaluation=str(matches[0]), input_identity=current["sha256"])
                write_json(output / "reward.json", result)
                if result["is_score_valid"]:
                    (output / "reward.txt").write_text(str(result["reward"]) + "\n")
                else:
                    (output / "reward.txt").unlink(missing_ok=True)
            write_json(output / "status.json", {"status": result["status"], "started_at": now,
                       "finished_at": datetime.now(timezone.utc).isoformat(), "dry_run": dry_run})
            return result
        except BaseException as exc:
            (output / "reward.txt").unlink(missing_ok=True)
            write_json(output / "status.json", {"status": "failed", "started_at": now,
                       "error": scrub(f"{type(exc).__name__}: {exc}", env), "dry_run": dry_run})
            raise
