"""Validate native definitions and localize reference paths without changing criteria."""
from collections import Counter
from pathlib import Path
import hashlib

from .models import load_json, write_json


def sha256(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as file:
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def items(path, key):
    data = load_json(path)
    data = data[key] if isinstance(data, dict) else data
    if not isinstance(data, list) or not data:
        raise ValueError(f"{path}: expected nonempty {key}")
    return data


def inspect_case(spec):
    root = spec.case_dir
    if not root.is_dir() or not spec.video.is_file():
        raise FileNotFoundError("case_dir and candidate video must exist")
    metadata = load_json(root / "case.json") if (root / "case.json").is_file() else {}
    query = root / "query.md"
    if not query.is_file():
        raise FileNotFoundError(query)
    if metadata.get("query_sha256") and sha256(query) != metadata["query_sha256"]:
        raise ValueError("case query SHA-256 mismatch")
    language = spec.language or metadata.get("language") or "en"
    if language not in ("en", "zh"):
        raise ValueError("unsupported case language")
    rb_path = root / "rubrics.json"
    if not rb_path.is_file():
        rb_path = root / "rubric.json"
    if spec.modality == "i2c" and (root / "definition.json").is_file():
        definition_path = root / "definition.json"
        definition = load_json(definition_path)
        if "levels" in definition:
            raise ValueError("Select one I2C level before evaluation")
        cps, rbs = definition["checkpoints"], definition["rubrics"]
        definition_files = [definition_path]
        if definition.get("query_sha256") and sha256(query) != definition["query_sha256"]:
            raise ValueError("definition query SHA-256 mismatch")
    else:
        cps = items(root / "checkpoints.json", "checkpoints")
        rbs = items(rb_path, "rubrics")
        definition = {}
        definition_files = [root / "checkpoints.json", rb_path]
    cp_ids = [c["id"] for c in cps]
    rb_ids = [r["id"] for r in rbs]
    if not cp_ids or not all(cp_ids) or not rb_ids or not all(rb_ids) or len(cp_ids) != len(set(cp_ids)) or len(rb_ids) != len(set(rb_ids)):
        raise ValueError("checkpoint and rubric IDs must be nonempty and unique")
    mapped = [cid for rb in rbs for cid in rb["checkpoint_ids"]]
    if Counter(mapped) != Counter(cp_ids):
        raise ValueError("every checkpoint must belong to exactly one rubric")
    references = []
    files = [query, *definition_files]
    if metadata:
        files.append(root / "case.json")
    duration = spec.duration_s or definition.get("duration_s") or definition.get("duration") or metadata.get("duration_s")
    if spec.modality == "t2c":
        manifest_path = root / "request_manifest.json"
        manifest = load_json(manifest_path)
        if manifest.get("schema_version") != 2 or manifest.get("manifest_kind") != "case_level":
            raise ValueError("T2C requires a schema_version=2 case_level request manifest")
        category, level, case_id = manifest["case_key"].split("/")
        for value in (category, level, case_id):
            if value in ("", ".", "..") or "/" in value or "\\" in value:
                raise ValueError("invalid T2C case_key")
        members = [cid for group in manifest["groups"] for cid in group["checkpoint_ids"]]
        if Counter(members) != Counter(cp_ids):
            raise ValueError("every T2C checkpoint must occur in exactly one request group")
        # Explicit local paths override historical CPFS paths in native manifests.
        files.append(manifest_path)
    elif spec.modality == "i2c":
        if not duration:
            raise ValueError("I2C needs duration_s in its definition or in the evaluation spec")
        if metadata.get("ordered_references"):
            refs = metadata["ordered_references"]
        elif (root / "references.json").is_file():
            source = load_json(root / "references.json")
            refs = source["references"] if isinstance(source, dict) else source
            files.append(root / "references.json")
        else:
            refs = definition.get("references", [])
        if not refs:
            raise ValueError("I2C requires ordered reference images and explicit in_output roles")
        for number, ref in enumerate(refs, 1):
            if ref.get("index", number) != number or type(ref.get("in_output")) is not bool:
                raise ValueError("reference order and in_output must be explicit")
            path = Path(ref.get("path") or ref.get("name") or ref.get("image") or "")
            path = path if path.is_absolute() else root / path
            # Only use a declared local name for relocation; never substitute reference.png.
            if not path.is_file() and ref.get("name"):
                path = root / ref["name"]
            if not path.is_file():
                raise FileNotFoundError(path)
            if ref.get("sha256") and sha256(path) != ref["sha256"]:
                raise ValueError(f"reference {number} SHA-256 mismatch")
            t = ref.get("t_output")
            if ref["in_output"] and (t is None or not 0 <= float(t) <= float(duration)):
                raise ValueError("in-output reference timestamp must lie within duration_s")
            references.append({**ref, "index": number, "path": str(path.resolve()), "sha256": sha256(path)})
            files.append(path)
    else:
        reference = spec.reference
        if reference is None:
            value = metadata.get("reference_video")
            value = value.get("video") if isinstance(value, dict) else value
            if value and not Path(value).is_absolute():
                reference = root / value
            else:
                for parent in [root, *root.parents]:
                    candidate = parent / "reference_videos" / (str(metadata.get("clip_id")) + ".mp4")
                    if candidate.is_file():
                        reference = candidate
                        break
        if reference is None or not reference.is_file():
            raise ValueError("V2C requires a local reference video; set reference explicitly")
        references = [{"path": str(reference.resolve()), "sha256": sha256(reference)}]
        files.append(reference)
    return {"metadata": metadata, "language": language, "duration_s": duration,
            "checkpoints": cps, "rubrics": rbs, "references": references,
            "rubrics_path": str(rb_path), "files": sorted(set(files))}


def prepare_i2c(case, target):
    target = Path(target)
    definition = {"case_id": case["metadata"].get("source_case_id") or case["metadata"].get("case_id"),
                  "duration_s": case["duration_s"], "rubrics": case["rubrics"], "checkpoints": case["checkpoints"]}
    # Query bytes are copied by the caller; do not normalize line endings.
    write_json(target / "definition.json", definition)
    write_json(target / "references.json", {"references": case["references"]})
