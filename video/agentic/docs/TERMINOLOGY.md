# Paper-Aligned Dimension Terminology

Names follow Tables 8–9 and the experiment-table legends in *PrevisWorld: Benchmarking Agentic Video Creation through Multi-Level 3D Previsualization*.

Proxy-to-video evaluation uses 11 primary dimensions with 1–5 ratings in 0.5-point increments. The 35 subordinate checks organize nonnumeric evidence. `L1` remains the stored Instruction Following metric ID for API/JSON/CSV compatibility; IF is its paper-facing label. Proxy abstraction levels L1/L2/L3 are a separate concept.

| ID | Dimension |
| --- | --- |
| R1 | Spatial Layout Fidelity |
| R2 | Camera Motion Fidelity |
| R3 | Shot Structure Fidelity |
| R4 | Motion Trajectory Fidelity |
| R5 | Event Fidelity |
| R6 | Subject and State Consistency |
| R7 | 3D Consistency |
| IF (`L1`) | Instruction Following |
| Q1 | Physical Plausibility |
| Q2 | Visual and Temporal Quality |
| Q3 | Perceptual Realism |

Protocol details, anchors, evidence requirements, numerical tolerances, null/status handling, tool names, and schema IDs are retained. The default protocol language is English; `_zh` files preserve Chinese source documents. Chinese task prompts and verbatim source quotations remain in their original language.

Identifier note: the paper displays Instruction Following as IF and also labels it I1 in Table 8; this package retains its historical `L1` wire/storage ID. These labels refer to the same metric, not proxy level L1.
