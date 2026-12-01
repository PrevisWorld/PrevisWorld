# 白模视频评测 RewardKit

[PrevisWorld](../README.md) · [统一评测说明](../docs/evaluation.md)

本目录将最近使用的 T2C、V2C、I2C 原生评测脚本整理成可安装的 Python 包，参考 BlenderWorld 的包、CLI、外部数据和可选 Harbor 适配结构。统一入口保留各模态自己的提示词、视频采样、复核和计分规则。

评测输入是已生成的白模视频及对应题目定义。T2C 对照 query；I2C 对照 query 和有序参考图；V2C 对照 query 和参考视频。`.blend` 的渲染、工程结构检查和模型生成仍由原有工作流负责。

## 安装和试跑

需要 Linux、Python 3.11+，以及 `PATH` 中的 `ffmpeg`、`ffprobe`。本版已验证 FFmpeg 4.4.2。

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[rewardkit]'
clay-eval doctor
python scripts/make_demo.py --output /tmp/clay-demo
clay-eval batch --manifest /tmp/clay-demo/manifest.jsonl \
  --output /tmp/clay-demo-preview --dry-run
```

`make_demo.py` 生成三套小型合成样例。`--dry-run` 实际执行原生采样和请求构建，保留请求 JSON、采样图及复核预览，不调用模型，不输出评分。只使用 CLI 时可安装 `-e .`，无需 RewardKit 的依赖。

RewardKit 使用真实 `reward_kit` 模块的 `@reward_function`、`EvaluateResult`、`MetricResult`。本版验证的 SDK 为 `reward-kit==0.4.1`；其导入接口依赖 MCP 1.x，安装 extra 已约束 `mcp<2`。

## 正式评测

通过环境变量提供支持图片的流式 Responses 服务和实际可用的模型别名：

```bash
export CLAY_JUDGE_BASE_URL='https://YOUR_ENDPOINT/v1'
export CLAY_JUDGE_API_KEY='YOUR_KEY'
export CLAY_JUDGE_MODEL='YOUR_MODEL_ALIAS'
export CLAY_JUDGE_EFFORT='xhigh'

clay-eval evaluate --modality i2c --task-id previsworld_i2c_L1_001 \
  --case-dir /path/to/PrevisWorld/runs/data/tasks/previsworld_i2c_L1_001 \
  --video /path/to/clay.mp4 --output /path/to/run/previsworld_i2c_L1_001
```

T2C 需在 case 目录内提供 `request_manifest.json`。三种模态均将本地图片直接随 API 请求发送，无需对象存储；T2C 保留原始图片字节，不额外缩放或重编码。评审接口需支持 base64 图片 data URL。V2C 通过 `--reference /path/to/source_clip.mp4` 提供本地参考视频。完整变量见 [.env.example](.env.example) 和 [配置说明](docs/configuration.md)。`CLAY_JUDGE_*` 覆盖对应的原生模态变量；未设置时仍支持 `JUDGE_*`、`I2C_JUDGE_*`、`V2C_JUDGE_*`。

也可使用 JSON spec 或 [批量模板](examples/manifest.template.jsonl)。每行独立指定任务、模态、定义、候选视频及所需参考。路径相对 spec/JSONL 所在目录解析。

```bash
clay-eval evaluate --spec /path/to/task.spec.json --output /path/to/run/one
clay-eval batch --manifest /path/to/candidates.jsonl --output /path/to/run/batch
```

同级开源数据可直接使用：T2C/V2C 选择 `<category>/<level>/definitions/cases/<case>/`；I2C 的 `I2C/<case>/l3/` 使用 `rubric.json`、`checkpoints.json`、`references.json`、`query.md`。旧 I2C 定义缺少时长字段时，按该级 query 的要求提供 `--duration-s`，不能用候选视频时长替代。第一张图不会自动绑定为 0 秒，I2C 的 `source_clip.mp4` 不进入评委目标。

## RewardKit 调用

```python
import json
from clay_eval.rewardkit import clay_reward

result = clay_reward(
    messages=[{"role": "assistant", "content": json.dumps({"video": "/path/to/clay.mp4"})}],
    ground_truth=json.dumps({
        "task_id": "previsworld_i2c_L1_001", "modality": "i2c",
        "case_dir": "/path/to/PrevisWorld/runs/data/tasks/previsworld_i2c_L1_001",
    }),
    output="/path/to/run/candidate_0001",
)
if result.is_score_valid:
    print(result.score, result.metrics["rubric"].score)
```

`ground_truth` 是题目规格，也可传 spec 文件路径；候选视频来自 assistant 的 JSON/路径，或显式 `video=`。支持 `RewardFunction(func=clay_reward, mode="local")`。每个候选使用独立输出目录。

## 结果和续跑

统一 `reward.json` 中保留原生 checkpoint/rubric 分数、计分版本、已决/未决数量、覆盖率和原生完整结果路径。标量 reward 等于原生 checkpoint 分数。

未获得分数时保留 `null`；有未决项的阶段性分数保留原值并标为 `is_score_valid=false`。仅完整评测产生 `reward.txt`。RewardKit 的浮点字段必须有值，因此空分在 SDK 中使用 **有效性为 false 的零占位值**；调用方需检查有效性标志。执行失败抛出异常，不伪造有效零分。

三种模态的未决分母不同，详见 [原生协议](docs/evaluation.md)。批量 `results.json`/`results.csv` 分别报告完整题均分、所有已有分数题均分及实际分母，单列失败和缺分题。

`--resume` 会核对 query、定义、参考、视频、代码和评委配置的哈希，并重新验证原生结果；输入变化需新建输出目录。已有原生请求状态可按评测器能力复用。本包不提交、停止或重提远端作业。

[Harbor 适配](docs/harbor.md) 使用同一套评测包。[源码清单](docs/native_sources.json) 记录来源和便携性修改，[验证记录](docs/validation.md) 说明本版实际执行的测试。

615 份 query、checkpoint 和 rubric 位于仓库 [data/tasks/](../data/tasks/)，编号统一为 `previsworld_<模态>_<等级>_<序号>`。媒体通过[来源链接](../data/SOURCES.md)自行获取；[离线后处理工具](../tools/prepare_inputs.py)负责视频节选、抽帧、图片裁剪与输入一致性检查。
