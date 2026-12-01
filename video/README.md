# PrevisWorld Video Evaluation

[PrevisWorld](../README.md) · [Shared evaluation guide](../docs/evaluation.md)

The video stage has two complementary evaluators. Choose the evaluator according to the reference you want to measure.

| Evaluator | Reference | Main result |
| --- | --- | --- |
| [Agentic V2V](agentic/README.md) | The animated 3D proxy and the complete V2V prompt | R1–R7 proxy fidelity, IF, and Q1–Q3 quality |
| [End-to-end](end_to_end/README.md) | The original task text; optional original image/video reference | V1–V7 finished-video ratings; optional original-reference ratings |

Both components can be run after the root installation:

```bash
python -m pip install -r requirements.txt
python video/agentic/scripts/evaluate.py doctor --run-dir runs/v2v
python video/end_to_end/scripts/evaluate_base.py --help
```

Run these commands from the repository root. The detailed guides include standalone installation instructions for each component.

The V2V `REF` is the **3D proxy video**. The optional end-to-end reference is the **original source image or video**. Their reference metric IDs belong to different protocols; keep the two result sets separate when reporting scores.
