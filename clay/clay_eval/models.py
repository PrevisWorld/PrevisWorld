"""Portable task specifications and bounded judge execution settings."""
from dataclasses import dataclass, asdict
from pathlib import Path
import json
import math
import re


def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    temporary.replace(path)


@dataclass(frozen=True)
class EvaluationSpec:
    task_id: str
    modality: str
    case_dir: Path
    video: Path
    reference: Path | None = None
    language: str | None = None
    candidate_model: str = "candidate"
    duration_s: float | None = None

    def __post_init__(self):
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", self.task_id):
            raise ValueError("task_id must be a single portable directory name")
        if self.modality not in ("t2c", "v2c", "i2c"):
            raise ValueError("modality must be t2c, v2c or i2c")
        if self.language not in (None, "en", "zh"):
            raise ValueError("language must be en or zh")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", self.candidate_model):
            raise ValueError("candidate_model must be a single portable name")
        if self.duration_s is not None and (not math.isfinite(float(self.duration_s)) or float(self.duration_s) <= 0):
            raise ValueError("duration_s must be finite and positive")
        for name in ("case_dir", "video", "reference"):
            value = getattr(self, name)
            if value is not None:
                object.__setattr__(self, name, Path(value).expanduser().resolve())

    @classmethod
    def from_dict(cls, data, base=None):
        data = dict(data)
        base = Path.cwd() if base is None else Path(base)
        for name in ("case_dir", "video", "reference"):
            if data.get(name) is not None:
                path = Path(data[name]).expanduser()
                data[name] = path if path.is_absolute() else base / path
        return cls(**data)

    @classmethod
    def from_file(cls, path):
        path = Path(path).resolve()
        return cls.from_dict(load_json(path), path.parent)

    def to_dict(self):
        return {k: str(v) if isinstance(v, Path) else v for k, v in asdict(self).items()}


@dataclass(frozen=True)
class JudgeConfig:
    workers: int = 4
    decode_workers: int = 2
    max_attempts: int = 10
    deadline_s: float = 27000
    process_timeout_s: float = 28800

    def __post_init__(self):
        for name in ("workers", "decode_workers", "max_attempts"):
            value = getattr(self, name)
            if type(value) is not int or value < 1:
                raise ValueError(name + " must be a positive integer")
        for name in ("deadline_s", "process_timeout_s"):
            if not math.isfinite(getattr(self, name)) or getattr(self, name) <= 0:
                raise ValueError(name + " must be finite and positive")
