# 2026-12-04 独立审计报告（04:28 轮）

## 结论

本路没有找到比同日早先批次更新、且同时满足公开原始数据、真实 AI 实验和完整可复现信息的全新候选。发现一项应优先交付的**实质修正**：既有 `D12 ArmnetBench — SO-101 ring insertion demonstrations` 只覆盖 50 条 ring-insertion 示教，已严重低估官方 `ArmnetBench v0.1` 最终发布；建议保留 D12 编号，升级为完整数据集条目，并把目前未见于本地核心索引的基准论文 arXiv:2607.24481 作为独立论文条目加入。数据说明论文 arXiv:2611.03168 已有 P11，可与新基准论文共同绑定 D12。

这是数据集覆盖修正，不应误写成 2026-12-04 新发布。旧的 50 条 ring-insertion 数据应标为完整发布之前的来源子集/先行版本；最终数据、基准论文、数据说明论文分别标时。

## 一手证据核验

| 审计项 | 核验结果 | 一手证据 |
|---|---|---|
| 论文与版本 | 基准论文 arXiv:2607.24481v1 首次公开 2026-07-27 14:16:43 UTC，DOI `10.48550/arXiv.2607.24481`。数据说明论文 arXiv:2611.03168v1 公开 2026-11-02，v2 为 2026-11-19，DOI `10.48550/arXiv.2611.03168`。二者均为 arXiv 时间，不存在把未来期号当发布日期的问题。 | [基准论文摘要页](https://arxiv.org/abs/2607.24481)、[基准论文全文](https://arxiv.org/html/2607.24481v1)、[数据说明摘要页](https://arxiv.org/abs/2611.03168)、[数据说明 v2 全文](https://arxiv.org/html/2611.03168v2) |
| 真实 AI 实验 | 12 个真实 SO-101 桌面任务；每任务同一 50 条人工遥操作示教预算；实际训练/微调并上机评估 ACT、Diffusion Policy、SmolVLA、π0、π0.5、GR00T N1.7、MolmoAct 2。核心 leaderboard 的严格成功率依次为 π0.5 47.6%、π0 35.1%、GR00T N1.7 29.4%、Diffusion 26.7%、ACT 19.2%、MolmoAct 2 18.9%、SmolVLA 15.0%；`cable_clip` 无策略成功。正式数据卡给出全部 12×7 精确 checkpoint 入口。 | [基准论文全文](https://arxiv.org/html/2607.24481v1)、[官方 RoboMeter 数据卡](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer) |
| 核心基准与完整发布 | 核心基准 3,118 episodes = 600 示教 + 2,518 策略 rollout；另有 600 个额外 rollout 不计 leaderboard，完整发布 3,718 episodes = 600 示教 + 3,118 rollout。不能把完整发布的标签总数拿来重算核心 leaderboard。 | [官方 RoboMeter 数据卡](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer)、[数据说明 v2](https://arxiv.org/html/2611.03168v2) |
| 完整发布规模 | 单臂 2,499 episodes、1,127,881 frames、约 15.7 h；双臂 1,219 episodes、743,964 frames、约 10.3 h；合计 3,718 episodes、1,871,845 LeRobot frames、约 26 h 同步时长。RoboMeter 每 episode 三个相机行，故 11,154 行/视频片段；若把三个相机逐个相加才是约 78 h，不能误作物理交互时长。 | [单臂正式数据页](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101)、[双臂正式数据页](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101)、[RoboMeter 正式数据页](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer) |
| 标签统计 | 单臂：915 successful、1,532 failure、52 suboptimal；双臂：409 successful、756 failure、54 suboptimal；完整发布合计 1,324/2,288/106。3,118 个策略 rollout 中 2,288 个 failure，约 73%。这不是核心基准标签总数。 | [数据说明 v2](https://arxiv.org/html/2611.03168v2)、本轮对固定 `v1.0` Parquet 的独立计数 |
| 格式、硬件与采样 | 三个共址 SO-101 cells（两个单臂、一个双臂）；每 episode 三相机，240p、20 fps；LeRobot v3.0 含多相机、关节状态与 actions；RoboMeter 是按相机展开的奖励模型格式。 | [数据说明 v2](https://arxiv.org/html/2611.03168v2)、三个正式数据页 |
| 许可与访问 | 三个正式数据仓均公开、非 gated，数据卡声明 Apache-2.0；`v1.0` 标签可固定下载。论文许可不可替代数据许可，主条目应写数据仓 Apache-2.0。 | [RoboMeter](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer)、[单臂 LeRobot](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101)、[双臂 LeRobot](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101) |
| 可复现入口 | 正式数据卡列明 12×7 checkpoint、固定 tag、加载示例；三套数据格式可下载。需要同时固定论文版本和数据 `v1.0`，不能只写浮动 `main`。 | [RoboMeter v1.0](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer/tree/v1.0)、[单臂 v1.0](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101/tree/v1.0)、[双臂 v1.0](https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101/tree/v1.0) |

## Split、实验单位与泄漏审计

1. **实验单位是 episode，不是 RoboMeter 行。** 同一 episode 的三个 camera rows 共享任务、动作过程和标签；随机按行切分会把同一轨迹的不同视角泄漏到 train/test。必须从 `id` 去掉相机后缀，按逻辑 episode 分组；更严格的泛化研究还应按 task、policy、cell 或时间批次留出。
2. **终止时长泄漏标签。** successful/suboptimal episode 在完成时被截断，failure 则运行到操作者停止；`next.done` 对 failure 反映操作者停止。长度、尾部静止帧、终止模式可能直接预测质量标签。奖励模型实验应报告去长度/尾帧特征的对照，或统一裁剪/掩码。
3. **策略身份可被视觉/采集瑕疵代理。** 论文说明相机问题影响除 MolmoAct 2 外的策略；模型可能从摄像差异推断策略身份，再利用策略总体成功率，而非识别任务进度。需按 policy 分层或 leave-one-policy-out 验证。
4. **环境泛化有限。** 每任务只在一个 cell、同一房间/环境光下采集；人工随机化的初始位置没有记录；物体随采集磨损。当前结果不能支持跨 cell、跨房间或跨硬件泛化宣称。
5. **标签与重复执行偏差。** 单一操作者标注全部 rollout；目标原为每 task-policy 30 次，但重跑后完整 corpus 出现 29–60 次。必须按 episode 计数并报告每 task-policy 的实际 `n`，不能假设完全平衡。
6. **核心 leaderboard 不可由完整元数据无歧义重建。** 正式数据说明承认发布元数据没有标记哪 2,518 个 rollout 属于核心、哪 600 个属额外 runs；因此不可用完整 3,718 corpus 声称逐条复算论文 leaderboard。论文表格是基准结果，数据可用于后续研究但需另定 split。

## 时间、版本与规模口径建议

- `first_data_release`：保留既有 2026-06-19 的 50 条 ring-insertion 先行来源，但明确它不是最终 12 任务发布；完整 RoboMeter 仓库创建于 2026-06-28，两个 LeRobot 仓库创建于 2026-07-03。
- `benchmark_paper_publication`：2026-07-27（arXiv v1）。
- `data_note_publication`：2026-11-02（v1）；实质更新 2026-11-19（v2）。
- `dataset_version`：固定 `v1.0` 并记录三个 tag commit；不要把当前 `main` 的 2026-09-30 `lastModified` 误写成首次发布，也不要杜撰未在官方页明确给出的 tag 创建日。
- `scale_primary`：3,718 episodes / 26 h synchronized / 12 tasks / 7 policies / 2 embodiments；另列 1,871,845 LeRobot frames。RoboMeter 的 11,154 rows 和约 78 camera-hours 只能作为格式衍生量。

## 纳入建议

**建议纳入，优先级高：**

- 将 D12 标题改为 `ArmnetBench v0.1 final release`，不另造重复数据集 ID；保留原 50-demo 子集的时间与来源作为历史层。
- 新增基准论文 `ArmnetBench v0.1`（arXiv:2607.24481v1，DOI `10.48550/arXiv.2607.24481`），因为它提供真实七策略上机实验与 leaderboard；P11 则是完整数据说明，两者职责不同。
- 主清单显式区分 `core benchmark 3,118` 与 `full release 3,718`，以及 episode / camera row / frame / synchronized hour 四种单位。
- 将上述六条泄漏/泛化风险写入条目，不给预制 train/validation/test split 的错觉。正式发布只有 `train` 配置；研究者需自行按 episode 分组设计 split。

**暂缓：**

- 任何声称“官方 train/test split”或“可从完整发布逐条重建官方 leaderboard”的表述；正式资料不支持。
- 将 2026-09-30 仓库修改时间写成 v1.0 首发日；正式页没有给出标签创建日。
- 将完整发布 73% failure 直接当作七策略核心 leaderboard 的失败率；完整 release 含额外 600 runs。

## 本轮合法提取产物

- `artifacts/armnetbench_v1_episode_sample.csv`：按 episode 去相机重复的 28 行代表样本，覆盖可用的任务×质量组合。
- `artifacts/armnetbench_v1_stats.json`：固定 `v1.0` 两个 Parquet 的独立计数和原始 SHA-256。
- `artifacts/official_metadata_snapshot.json`：三个正式仓库的公开元数据、tag commit、许可与存储量快照。
- `PROVENANCE.md`：固定入口、变换规则、覆盖边界和全部校验和。

这些文件可作为本轮交付的可审计小型子集；完整视频、状态和 action 数据继续保留官方入口。
