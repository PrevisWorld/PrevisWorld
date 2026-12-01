# 视频端到端评测

本包对成片评 V1–V7 七个基础维度；提供原始图像或视频时，可另评 R1–R5 参考维度。音频不参与评分。

## 目录

| 路径 | 内容 |
| --- | --- |
| `scripts/evaluate_base.py` | 文本合同、视频观察、基础评分、HTML/CSV/JSON 导出 |
| `scripts/evaluate_reference.py` | 原始 I/V 参考审计、合同编译、对照评分 |
| `scripts/export_reference.py` | 导出参考评分 CSV |
| `runtime/` | 基础评测、接口调用、结果校验和报告生成 |
| `ivref/` | I/V 参考媒体、合同与评分校验 |
| `protocols/base/` | V1–V7 Rubric 和提示词 |
| `protocols/reference/` | R1–R5 Rubric 和提示词 |
| `examples/` | 输入清单模板 |

## 安装与配置

需要 Python、FFmpeg 和 FFprobe。安装 Python 依赖：

```bash
python -m venv .venv
.venv/bin/pip install -r requirements.txt
```

运行前设置 `EVAL_API_BASE_URL`、`EVAL_API_TOKEN`、`EVAL_OBSERVER_MODEL`、`EVAL_SCORER_MODEL`。接口需支持视频输入的 `chat/completions` 和评分用的 `responses`。模型名称与凭据均从环境变量读取。

## 基础七维评分

把 `examples/base_manifest.template.json` 复制为数据目录中的 `manifest.json`，填写 `prompt` 或 `prompt_path`、`video_path`，以及可选的 `labels`。相对路径从数据目录解析；每个成片占一个 `cases` 条目。省略 `--data-dir` 时使用当前目录。

```bash
.venv/bin/python scripts/evaluate_base.py --data-dir /path/to/evaluation_data --run-dir /tmp/video_eval_base --concurrency 8
```

结果在 run 目录的 `index.html`、`scores.csv`、`metrics.json`、`REPORT.md`；合同、观察、评分和证据也保存在该目录。同一清单和 run 目录可续跑。仅重新生成报告时使用 `--publish-only`。

## I/V 参考评分

把 `examples/iv_manifest.template.json` 复制为参考数据目录中的 `manifest.json`。`cases` 写源文本、成片目标及原始图像或视频路径；`evaluations` 写对应的生成视频、状态和分组标签。相对路径从数据目录解析。I2C 使用单张首帧图像；V2C 使用完整原视频。

```bash
.venv/bin/python scripts/evaluate_reference.py audit --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py compile --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py prepare --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/evaluate_reference.py evaluate --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref
.venv/bin/python scripts/export_reference.py --data-dir /path/to/reference_data --run-dir /tmp/video_eval_ref --output /tmp/video_eval_ref/reference_scores.csv
```

`audit` 和 `prepare` 不调用模型；`compile` 冻结源合同，`evaluate` 生成 R1–R5 评分记录。
