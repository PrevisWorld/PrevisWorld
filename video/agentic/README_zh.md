# V2V Agentic Evaluation

[English](README.md)

白模条件视频生成的绝对评分工具。每个成片独立评 R1–R7、L1、Q1–Q3，共 11 个维度；各维 1–5 分，允许 0.5 分。评分细则见 [docs/RUBRIC_zh.md](docs/RUBRIC_zh.md)，取证流程见 [docs/HARNESS_zh.md](docs/HARNESS_zh.md)。

`runtime/` 包含合同生成、视频抽帧与取证、裁判调用、评分检查和结果导出。`scripts/evaluate.py` 是批量入口；`scripts/run.sh`、`setup.sh`、`stop.sh` 分别用于运行、安装和停止。输入格式见 `examples/manifest.template.json`。

需要 Python 3.11+、FFmpeg/FFprobe、curl 和 TrueType 字体。系统找不到字体时，设置 `V2V_FONT` 为字体文件路径。安装依赖：

```bash
bash scripts/setup.sh
```

设置 `JUDGE_BASE_URL`、`JUDGE_API_KEY` 和 `JUDGE_MODEL`。裁判接口需要兼容 Responses API 的图像输入、函数工具和推理档位；`JUDGE_EFFORT` 默认 `xhigh`。

将白模、生成视频、可选参考图和 manifest 放在本地数据目录。manifest 内填写完整 V2V Prompt；`media.*.path` 填本地文件路径。媒体和冻结合同的相对路径默认从 manifest 所在目录解析；如果 manifest 在别处，用 `--data-dir` 指定数据目录。绝对本地路径也可使用。同一 `source_case` 的多个成片需共用白模和 Prompt。

```bash
.venv/bin/python scripts/evaluate.py doctor --run-dir /path/to/run
bash scripts/run.sh --manifest /path/to/data/manifest.json \
  --run-dir /path/to/run --generate-contracts \
  --workers 8 --prepare-workers 4
.venv/bin/python scripts/evaluate.py verify --run-dir /path/to/run
```

已有冻结合同的样本在 manifest 中填 `contract_path`，运行时省略 `--generate-contracts`。合同在查看生成视频前由源 Prompt 确定，同一 case 共用。`--run-dir` 用于保存输入清单、合同、取证图、请求响应、逐条评分和 `scores.csv`；同一目录续跑会跳过已完成的评分。用 `scripts/evaluate.py status --run-dir /path/to/run` 查看进度。
