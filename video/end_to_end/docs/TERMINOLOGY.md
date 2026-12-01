# Paper-Aligned Dimension Terminology

Names follow Tables 8–9 and the experiment-table legends in *PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization*.

End-to-end evaluation uses integer 1–5 ratings. V1–V7 assess the original task and finished-video quality. Optional original-reference R1–R5 are a separate module: I2V uses R1–R3, with R2/R3 at t=0 and R1 also tracking full-video identity; V2V uses applicable R1–R5. Runtime manifest modalities I2C/V2C denote the construction routes and remain unchanged. These R IDs are scoped to original references and are distinct from proxy-to-video R1–R7.

| ID | Dimension |
| --- | --- |
| V1 | Instruction Following |
| V2 | Temporal Consistency |
| V3 | Visual Quality |
| V4 | Physical Plausibility |
| V5 | Motion Naturalness |
| V6 | Expressiveness |
| V7 | Aesthetic Quality |
| R1 | Subject Fidelity |
| R2 | Spatial Layout Fidelity |
| R3 | Camera and Shot Fidelity |
| R4 | Event and Causal Fidelity |
| R5 | Temporal Alignment and Completeness |

Protocol details, anchors, evidence requirements, numerical tolerances, null/status handling, tool names, and schema IDs are retained. The default protocol language is English; `_zh` files preserve Chinese source documents. Chinese task prompts and verbatim source quotations remain in their original language.

The paper also presents the original-reference R1–R5 module as S1–S5 in experimental analyses to distinguish it from proxy-reference R1–R7; the package retains its R1–R5 storage IDs.
