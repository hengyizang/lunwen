# AWKN-Mark / Awaken-Human-Sim 审计

审计时间：2026-12-28 12:19（上海）

状态：合格研究条目 P266 / D477；数据仅按EngineAI非商业研究许可使用，不得镜像或再分发。

## 论文与日期

Fan et al., *AWKN-Mark: A Stage-Level Benchmark for Whole-Body Humanoid Loco-Manipulation with Real-to-Sim Validation*，arXiv:2612.41209 v1，首次提交2026-12-24。arXiv DOI 10.48550/arXiv.2612.41209。arXiv官方HTML页眉为2612.41209v1；一个PDF镜像抽取副本页脚排印为2612.1209v1，按官方abs/HTML为准。论文CC BY-NC-SA 4.0不覆盖数据或模型资产。

## 基准与AI实验

EngineAI T800 Pro（43 DoF），18项任务、62个阶段。阶段有语言指令及接触/空间/稳定性物理完成条件；完成后连续切换指令，不重置机器人或场景。

六种方法：Awaken-HI、π0.5、Ψ0、GR00T N1.7、WB-WAM，以及Awaken-RUA（coding agent按任务写控制器，无示范）。五个学习策略在相同示范集上微调40,000 updates；seed=42、AdamW、global batch=32。Awaken-RUA用128 exploration episodes开发控制器，探索不计入排行榜。

| 方法 | ID SR | OOD SR |
|---|---:|---:|
| Awaken-RUA | 85.00% | 59.17% |
| Awaken-HI | 60.56% | 42.78% |
| WB-WAM | 52.78% | 35.83% |
| π0.5 | 45.56% | 33.61% |
| Ψ0 | 28.61% | 22.22% |
| GR00T N1.7 | 24.72% | 17.78% |

4,320次仿真trial = 6方法×18任务×2条件×每任务每条件20个matched starts。61组同task/condition且整体成功率相同的模型配对中，48组平均stage score仍不同。OOD主要改变机器人/物体初始位置；place/release阶段ID-OOD下降23.4个百分点，hand setup/grasp下降22.0个百分点，approach/alignment仅下降1.3个百分点。

另280次zero-shot sim-to-real trial仅比较Awaken-HI和GR00T N1.7，四个任务/组。八个policy-task pairs Pearson r=0.902、MMRV=0.0625；但仿真在8组中有7组低估真实成功率，排序相关不等于绝对性能预测准确。

## 数据版本、规模与许可

官方数据卡：https://huggingface.co/datasets/EngineAI-Embodied/Awaken-Human-Sim

- 数据release v1.0.0-rc.3，release commit 75a5d63e7edb429ceba82348cb6a348cf266322b。
- README/split澄清快照：c6f1f69。
- release commit页面显示“约9天前”，未给可核实绝对日期；因此不把估算写成精确首发日。
- 1,795 episodes、968,852 frames、30Hz、约8小时58分、3,590个双目视频文件、3.80GB归档。
- Train 1,615 episodes/868,902 frames；test 180/99,950 frames。
- 每任务90 train+10 test，18任务；每帧左右双目224×224 RGB、57维状态、57维动作目标和阶段指令。
- 论文称采集1,800 demos；官方公开1,795。附录说明从1,620个训练候选中剔除5条异常轨迹，最终训练1,615，测试180。
- 发布方manifest中的归档SHA-256：c4677d796f2fb4da557af297c32d5bd45e497a9e4a2b1611d8ea5c37be8010a6。本轮未下载，未本地复算。

EngineAI Awaken Human Sim Research License 1.0仅允许非商业学术研究/教学；明确禁止再分发原始数据或修改子集。商业使用、发布由数据训练/微调的模型权重/adapter/delta，以及论文/会议展示截图或视频均须事先取得书面授权。本轮不下载、不镜像、不抽取或清洗任何数据。

## 划分与复现风险

- episode ID互斥，但官方卡明确collection session可能横跨train/test；不能把episode互斥写成session互斥。
- 每个任务都同时出现在train/test（90/10），不是unseen-task测试。
- OOD主要是初始位置变化，不等同于未见对象、场景、任务或机器人本体。
- 公开test可离线评测；闭环评测需要SimLab环境、T800资产/控制器和策略权重。
- 1,199 episodes来自SimLab 5.1（GMR targets），596来自SimLab 6.2（runtime execution references）；须按source_map追踪版本，避免混淆动作目标语义。
- 禁止逐帧随机切分；动作窗口不得跨episode。训练统计只用train split。
- 基准自动提供当前阶段指令，不测高层目标自主分解和子任务切换决策。
- 真机对照仅两策略、四任务/组，且样本量有限；仿真多数低估绝对真机成功率。

结论：满足实际AI实验、可访问原始数据、版本、规模、许可和复现审计门槛；正式纳入P266/D477，但明确非商业研究专用、不可再分发。
