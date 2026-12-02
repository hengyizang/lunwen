# 2026-12-02 19:02（上海）AI × 机器人增量

本批新增 **D54 RoboUniverse-10K / P52**。论文于 2026-11-23 首发，公开数据 revision `0775b483…` 于 2026-11-26 发布；两者没有混作同一日期。

## 为什么进入主清单

- 官方发布包含 10,807 个独立 Harbor/Isaac Sim 环境：4,132 个单臂 Franka、6,675 个双臂 AgileX；目录记录的任务 ZIP 合计 18,598,873,430 字节（17.322 GiB）。
- 500 个固定留出任务有完整文件清单，覆盖 200 Franka、300 AgileX 和八类任务。作者在其余 10,307 个训练任务中收集约 17K 条 GPT-6 Astra 多轮轨迹。
- 实际 AI 评测覆盖 11 个具身 coding agent。500 任务单次尝试成功率从 GLM-5.3-Flash 的 2.6% 到 GPT-6.2 Astra 的 85.8%；DeepSeek V4.1 Flash 是表中最佳开源基线，10.0%。用约 17K 条轨迹微调后，Qwen3.6-35B-A3B 从 0.8% 提升到 21.2%。
- 环境、任务指令、reference controller、verifier、固定 split 和每个 ZIP 的 SHA-256 均可获取。项目原创代码与任务内容采用 Apache-2.0，但第三方资产、视频派生图像及外部依赖不被重新授权。

## 本批实际下载和审计

本批从固定 revision 下载了完整 `catalog.csv`（1,785,642 字节）与 `heldout500.csv`（51,245 字节），并执行以下检查：

- 10,807 个 case、archive path 和 SHA-256 均唯一，SHA-256 格式全部有效；
- 目录中 AgileX/Franka 为 6,675/4,132，官方留出为 300/200；
- 500 个留出 case 全部存在于目录，0 个重复、0 个 robot 字段冲突；
- 实际下载最小 AgileX 包与一个非留出 Franka 包，字节数和 SHA-256 均与目录逐字节一致；两包都含 instruction、solution、verifier 与 tests。

再分发文件包括完整固定留出表、10 条目录代表样本、八类留出统计、官方许可/NOTICE/第三方说明和可复跑审计脚本。两个任务 ZIP 含混合来源资产，因此只保存下载证据和校验和，不二次上传。

## 评测与泄漏边界

1. **公开答案泄漏：**任务包含 `solution/oracle.py`、verifier 与 tests。只有在官方隔离机制中隐藏这些文件，成绩才有意义。
2. **任务留出不等于域留出：**测试任务不用于收集 SFT 轨迹，但训练/测试来自相同上游数据域和 Real2Sim 流水线；尚不是 source-dataset-held-out。
3. **harness 混杂：**GPT 系列运行在 Codex，其他模型运行在 Claude Code，表中差异不能全归因于底座模型。
4. **复现缺口：**约 17K 条教师轨迹没有随 18.6 GB 环境包公开；完整 SFT 还报告约 1,500 H100 等效 GPU 小时。
5. **实机证据有限：**论文只有一次真实 Franka 绘图展示，没有重复试验成功率。

官方入口：[项目页](https://lab.einsia.ai/robo-universe/) · [论文](https://arxiv.org/abs/2611.31002) · [固定数据发布](https://huggingface.co/datasets/Einsia/RoboUniverse-10K)
