"""White-clay video evaluation, independent of the generation harness."""
from .models import EvaluationSpec, JudgeConfig
from .runner import evaluate

__version__ = "0.1.2"
__all__ = ["EvaluationSpec", "JudgeConfig", "evaluate"]
