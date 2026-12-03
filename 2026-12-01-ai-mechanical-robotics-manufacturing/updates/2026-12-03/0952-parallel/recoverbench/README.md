# RecoverBench v1.2.0：机器人操作错误恢复基准

## 合格性判断

**合格，可作为 AI × 机器人新增条目。** RecoverBench 公开固定错误状态、恢复轨迹、训练与评估协议，并在 NeurIPS 2026 论文中实际评测 BC-RNN 与 π0.5 的 Nominal FT / Recovery 变体。官方结果中 π0.5（Recovery）在六任务上的非加权平均恢复成功率为 **48.6%**，任务范围为 pick_place 的 **31.7%** 到 stack 的 **76.7%**。评估对每个错误场景只运行一次，最多 500 个环境步，采用首次成功判据；π0.5 的动作采样具有随机性。

## 数据、版本与许可

- 数据仓首次创建于 2026-05-07，但首次实际上传两个数据包是在 **2026-07-26**。
- 当前固定版本为 **v1.2.0**。2026-11-03 对齐相机就绪论文并调整发布内容，11-04 增加数据查看器配置与仅评估下载说明。当前四个数据包总计约 9.2 GB。
- 测试集含 **1,360** 个仿真错误场景，覆盖 6 个任务、12 类 Error Skill、两个难度，形成 136 个可行的 task × subtype 单元，每单元 10 个场景。
- 训练场景池含 **5,038** 个场景。恢复语料的 **10,598** 条轨迹由 973 条人工遥操作、668 条 MimicGen 生成轨迹和 8,957 条增强轨迹组成，不能解释为 10,598 次独立人工采集。
- 作者将 RecoverBench 代码、错误场景与恢复轨迹标为 MIT。生成来源 MimicGen 数据为 CC BY 4.0，仓库中引入的 MimicGen 代码及模板保留 NVIDIA Source Code License。

## 本轮完整数据审计

本轮完整下载并核验官方 `eval_data.tar`（26,173,440 bytes）与 `training_scenes.tar`（99,297,280 bytes），SHA-256 与 v1.2.0 清单一致。逐个读取 6,398 对 JSON/NPZ 后得到：

- 1,360 个评估状态全部唯一，136 个评估单元均恰有 10 个场景。
- 评估与训练之间的 scene ID 和 `post_sim_state` 哈希均为 **0 重合**。
- 5,038 个训练场景中有 5,026 个唯一状态，发现 **12 组两两重复**。这些重复组的 NPZ 文件逐字节相同，占训练场景约 0.48%（重复行）或 0.24%（超出唯一状态的冗余行）。
- 评估场景仅来自 109 条基础干净轨迹，训练场景来自 107 条，其中 **106 条基础轨迹两边共用**。例如 pick_place 的 240 个评估场景只源自 10 条基础轨迹，单条最多派生 35 个评估场景。因此场景级样本并非统计独立。这个来源复用不等同于状态泄漏，因为训练/评估的错误后状态没有重合，但置信区间和误差分析应按基础轨迹聚类。

[审计摘要](derived/audit_summary.json) · [逐任务来源复用](derived/source_reuse_by_task.csv) · [训练状态重复组](derived/duplicate_training_states.csv) · [136 单元计数](derived/evaluation_cell_counts.csv)

## 可复现与代表性原始数据

`representative_scenes/` 从官方测试包按固定规则选择每个任务、每个难度一条场景，共 12 个场景、24 个未改写的 JSON/NPZ 文件。清单记录原始成员名、字节数、SHA-256、数组字段和状态长度。原始数据归属 RecoverBench 作者团队，按上游 MIT 条款保留。

执行 `python audit_release.py` 可重新核验两个完整数据包，执行 `python build_representative_subset.py` 可重新抽取代表场景。依赖 Python、NumPy 和 pandas（后者只用于人工复核表，不是审计脚本依赖）。

## 解释边界

这是 MuJoCo/robosuite 仿真基准，不能替代真实机器人恢复测试。论文的 48.6% 是六任务恢复成功率的非加权均值，不是把 1,360 个场景直接合并后的比例。π0.5 每场景只运行一次且动作采样随机，精确复现还需要作者训练权重、训练数据清单、评估种子与成功判据。训练池内部的 12 组重复状态应在后续训练时去重或按权重处理。

## 一手来源

- [官方 Hugging Face 数据页](https://huggingface.co/datasets/ErrorRecovery/ErrorRecoveryBenchmark)
- [固定 v1.2.0 文件树](https://huggingface.co/datasets/ErrorRecovery/ErrorRecoveryBenchmark/tree/v1.2.0)
- [官方代码与评估协议](https://github.com/ErrorRecoveryBenchmark/ErrorRecoveryBenchmark)
- [NeurIPS 2026 论文页面](https://neurips.cc/virtual/2026/poster/139223)

