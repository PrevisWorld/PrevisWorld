# Source notes

The directory organization is based on the public BlenderWorld Python package / CLI / optional Harbor integration pattern: https://github.com/QwenLM/BlenderWorld. BlenderWorld's scoring formulas and scene inspectors are not used for the clay-video checkpoint evaluation.

Bundled native scripts come from the locally used core60 clay evaluation task sources. The exact source filenames, SHA-256 hashes and portability changes are recorded in `docs/native_sources.json` and the installed `clay_eval/native_sources.json`. The package preserves the source prompts and modality scoring functions. The additional wrapper, CLI, RewardKit adapter, offline V2C capture, examples and tests were prepared for this code release.

Fireworks RewardKit is an optional third-party dependency (https://github.com/fireworks-ai/reward-kit, installed as `reward-kit`, imported as `reward_kit`); it is not vendored or renamed here. Dataset references and candidate media stay outside the Python distribution and retain their existing terms and provenance.
