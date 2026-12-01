"""Real Fireworks RewardKit adapter; install this package with [rewardkit]."""
import json
from pathlib import Path
from typing import List, Optional

try:
    from reward_kit import EvaluateResult, Message, MetricResult, reward_function
except ImportError as exc:
    raise ImportError("Install clay-eval-rewardkit[rewardkit] to use the RewardKit adapter") from exc

from .models import EvaluationSpec
from .runner import evaluate


def video_from_messages(messages):
    for message in reversed(messages):
        role = message.role if hasattr(message, "role") else message.get("role")
        if role != "assistant":
            continue
        content = message.content if hasattr(message, "content") else message.get("content")
        if not isinstance(content, str):
            continue
        try:
            data = json.loads(content)
        except json.JSONDecodeError:
            data = content.strip()
        video = data.get("video") if isinstance(data, dict) else data if isinstance(data, str) else None
        if video:
            return video
    raise ValueError('Pass video explicitly or return {"video": "/local/path/clay.mp4"} in the assistant message')


@reward_function(id="clay-video-native-v1")
def clay_reward(messages: List[Message], ground_truth: Optional[str] = None, **kwargs) -> EvaluateResult:
    """ground_truth is a JSON task spec or a local spec filename; video is the delivered candidate."""
    if kwargs.get("dry_run"):
        raise ValueError("RewardKit scoring requires a real evaluation; use the CLI for offline previews")
    value = kwargs.get("spec") or ground_truth
    if isinstance(value, EvaluationSpec):
        data, base = value.to_dict(), Path.cwd()
    elif isinstance(value, dict):
        data, base = dict(value), Path.cwd()
    elif isinstance(value, str):
        try:
            data = json.loads(value)
            base = Path.cwd()
        except json.JSONDecodeError:
            path = Path(value).resolve()
            data, base = json.loads(path.read_text()), path.parent
    else:
        raise ValueError("RewardKit requires a task spec in ground_truth or spec")
    if not isinstance(data, dict):
        raise ValueError("task spec must be a JSON object")
    data["video"] = kwargs.get("video") or video_from_messages(messages)
    spec = EvaluationSpec.from_dict(data, base)
    output = kwargs.get("output")
    if output is None:
        raise ValueError("Pass output: a unique local evaluation directory per candidate")
    result = evaluate(spec, output, config=kwargs.get("config"), resume=kwargs.get("resume", False))
    valid = result["is_score_valid"]
    reason = (f"{spec.modality} {result['scoring_version']}; status={result['status']}; "
              f"scored={result['scored_checkpoints']}/{result['eligible_checkpoints']}; "
              f"pending={result['pending_checkpoints']}; native={result['native_evaluation']}")
    metrics = {name: MetricResult(score=result[name] if result[name] is not None else 0.0,
                                  is_score_valid=valid, reason=reason)
               for name in ("checkpoint", "rubric")}
    metrics["coverage"] = MetricResult(score=result["coverage"], is_score_valid=True,
                                       reason="Definite native checkpoint verdicts / eligible checkpoints")
    # RewardKit requires a float. A null native score becomes an explicitly invalid placeholder,
    # while reward.json retains null. Operational failures raise rather than returning scored zero.
    return EvaluateResult(score=result["reward"] if result["reward"] is not None else 0.0,
                          is_score_valid=valid, reason=reason, metrics=metrics)
