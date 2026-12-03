# 跨平台最新数据扫描（上海日期 2026-12-03 23:42 批次）

## 结论

本轮未发现可作为**新主清单条目**且尚未交付的合格数据集。最近公开的高质量候选中，RoboEscape、HUMANO、Bi3、Mendeley 铣削入口数据和热冲压硬度数据已经在既有交付中出现；其余最新候选尚缺当前可访问的原始数据、明确数据许可或完整发布，因此只进入暂缓清单。

## 已公开但核重为既有条目

| 候选 | 本轮公开证据 | 核验结论 |
|---|---|---|
| RoboEscape | arXiv v1（2026-12-01 UTC），100 个关卡、5 难度、11 模型、560 次计分尝试；最佳单房间 60%，多房间 18.8%；官方 Hugging Face 数据入口和 Apache-2.0 代码入口均已公开。论文：https://arxiv.org/abs/2612.02012；数据：https://huggingface.co/datasets/FudanCVL/RoboEscape；项目：https://fudancvl.github.io/robotics/roboescape/ | 本地仅在完成公开发现后核重：已是既有数据/论文条目及 2026-12-03/1356-parallel 交付，不重复。 |
| HUMANO | arXiv v1（2026-11-30 UTC）；100 任务、8 套件、90 场景、2K+ 资产、5K ID 示教、30K OOD 示教、17.5K OOD 评估回合；官方 HF 数据卡 Apache-2.0，公开仓库约 27.5 GB。论文：https://arxiv.org/abs/2611.41337；数据：https://huggingface.co/datasets/Symbiosis-Robotics/HUMANO | 已是 D25/P19；既有交付已固定 HF 修订和 100 个 ZIP 的字节数/校验，不重复。 |
| Bi3 | Zenodo v1，landing page Published 2026-12-01，technical metadata Created/Modified 2026-12-02；41.7 GB + 368.8 kB README，CC BY-SA 4.0；论文为 2026-05-07 的旧 arXiv v1，74 人、两站点、五控制器、10.5 h。数据：https://zenodo.org/records/24715011；论文：https://arxiv.org/abs/2605.06863 | 已是 D88/P79，并已有日期与参与者划分修正，不重复。 |
| 铣削入口力/振动数据 | Mendeley v1，2026-12-02，DOI 10.17632/y93db8mvhm.1；54 条 recording × 1,440 样本，12 kHz，3 力 + 3 振动通道；7 模型、654 个聚合分数、35,316 个 recording-level 决策；数据 CC BY 4.0、作者代码 MIT；3 MB ZIP + 22.2 kB 文件索引。https://data.mendeley.com/datasets/y93db8mvhm/1 | 已在 2026-12-03/1227-parallel 交付，不重复。 |
| 22MnB5 热冲压硬度 | Mendeley v1，2026-12-02，DOI 10.17632/76gyw5fkrt.1；23 条原始记录（20 个唯一组合）+ 93 条 OFAT 扩增（89 个唯一组合），nested 5-fold XGBoost，CC BY 4.0。https://data.mendeley.com/datasets/76gyw5fkrt/1 | 已在 2026-12-03/1043-parallel 交付；扩增点与原始锚点若跨 fold 会泄漏，既有条目已记录风险，不重复。 |

## 暂缓候选（未满足主清单公开性门槛）

### PAMM / How Should Robots Act?

- arXiv v1：2026-12-01 16:04:46 UTC，arXiv:2612.02116。
- 真实 AI 实验充分：2,684 条轨迹（2,284 RoboCasa + 400 Unitree G1D）、11.48M 控制步、234 个测试任务；比较 imitation、process-reward RL、VLM harness 与 code-as-policy。Flow-SDE PPO 将 Safety PC 从 8.62% 提至 76.04%；PyRUA-Lean/Astra 的 Categorical PC 52.65%，而 VLA-backed π0.5/Astra 为 5.57%。
- 划分较清楚：491 条原始训练轨迹；204 条 held-out 原始轨迹；训练扩增至 2,284，held-out 不扩增；held-out 来自 8 个保留厨房。但物体/语义类别是否跨厨房复用仍需数据发布后审计。
- **不合格原因**：官方项目页明确写明“Code, benchmark environments, 2,684 trajectories, and model checkpoints are scheduled for public release before December 15, 2026.” 截至本轮尚无可访问原始数据，不能写成已公开数据集。
- 证据：https://hcplab-sysu.github.io/PAMM/；https://arxiv.org/abs/2612.02116

### LiRA-Bench

- arXiv v1：2026-12-01 16:35:45 UTC，arXiv:2612.02179。
- 真实 AI 实验充分：7 个 ManiSkill3/SAPIEN 任务，31 个单因素外观维度、9 个复合光照、3 个严重度；π0.5、OpenVLA、OpenVLA-OFT 的基线成功率分别 66.1%、78.3%、79.2%，重要套件平均绝对下降 7.2、15.0、8.1 个百分点；物理 PiPER 上每个任务/光照组合 30 次试验。
- 实验配对设计较好：同一随机种子固定布局、机器人初始化和策略随机性，仅改变光照；Stage II 使用相同 episode、模型初始化、示教数和优化预算。
- **不合格原因**：论文与项目页能够核验实验，但本轮找不到作者数据发布页中的可下载原始示教/评测结果、数据版本、数据许可或可固定修订。项目页 `https://lumine2-ai.org/` 目前未向检索器暴露数据清单；不能仅凭论文中的“reproducible”表述视为数据已开放。
- 证据：https://arxiv.org/abs/2612.02179；https://arxiv.org/html/2612.02179v1

### RoboSimReady

- arXiv v1：2026-12-01，arXiv:2612.00957，论文 CC BY 4.0。
- 真实 AI 实验充分：三条 Real2Sim 轨道、两种仿真引擎、6 个 coding agents；物理检查 + 机器人 articulation/grasp/replay；最高综合分 43/100。
- 官方 Hugging Face 组织下存在 `RoboSimReady/agent-runs`，检索页显示约 56 条/项并在近期更新。
- **不合格原因**：本轮无法从官方数据卡核对完整规模单位、数据集许可、固定版本/commit 和三个轨道的覆盖关系；论文仍使用“will be made publicly available”的未来式。不能把部分 agent runs 等同于完整 benchmark。
- 证据：https://arxiv.org/abs/2612.00957；https://robosimready.github.io；https://huggingface.co/datasets/RoboSimReady/agent-runs

### LocoMan（本次 121 任务人形基准，非旧同名项目）

- arXiv v1：2026-12-01，arXiv:2612.01678；121 任务、14,510 条示教、301 物体、42.37 h、384 个 3DGS 场景；6 类策略/四类下游评测，WB-WAM 总体 62.95%，4 个物理任务各 10 次 sim-to-real。
- **不合格原因**：作者当前尚未公开代码与完整数据；第三方全文评述也明确指出“code and dataset are not yet publicly available”。论文许可不能替代数据许可。
- 证据：https://arxiv.org/abs/2612.01678

### Persistent Belief Filtering (PBF)

- arXiv:2612.02168；PBF 在 17.5 cm 楼梯 128 次随机种子试验中成功率 71.9%，高于无记忆 38.3%、DWL 32.8%、DreamWaQ 21.9%；真实 Unitree G1 楼梯上/下各 7/7 成功。
- **不合格原因**：官方作者页明确显示 `Code (Coming Soon)`，仅有视频与交互演示；没有可访问训练/评测原始数据和数据许可。
- 证据：https://seokju-lee.github.io/pbf/；https://arxiv.org/abs/2612.02168

## 日期陷阱：Rec-PdM 不应作为 12 月首次公开论文

ScienceDirect 当前把 `Rec-PdM: Decision-calibrated recursive multi-agent systems for uncertainty-aware prescriptive maintenance in smart manufacturing` 放在 Journal of Manufacturing Systems, volume 89, December 2026, pp. 260–279，DOI 为 10.1016/j.jmsy.2026.08.012。DOI 月份和 2026-09-15 已存在的报道说明其至少在 12 月期号前已公开；因此“December 2026”是期号日期，不能当作 2026-12-01/02 的首次公开日期。

论文确有真实实验：C-MAPSS、AI4I、CWRU、Paderborn、MIMII-DCASE、XJTU-SY 六个公开基准；Rec-PdM 在无意外故障的成本制度中 98.3% 位列前二，在 240 个资源受限场景中 88.8% 位列前二，漂移下未服务故障由 70 降至 5。但本轮应归类为旧论文进入 12 月卷期，而非最新增量。

证据：https://doi.org/10.1016/j.jmsy.2026.08.012

## 泄漏审计要点

- PAMM：扩增轨迹只能来自训练布局；论文称 held-out 204 条不扩增且 8 个厨房保留，较好。仍需发布后确认物体模型、布局模板和原始状态 ID 不跨 split。
- LiRA-Bench：基线/扰动成对使用同一 seed 是控制变量，不是训练泄漏；但必须确认训练示教 seed 与所有评测 seed 隔离。论文未公开可审计 seed manifest。
- RoboSimReady：已知良好资产、故意损坏资产和正式测试项必须按原始资产族分组；否则同一几何的破坏变体跨训练/测试会高估缺陷识别。
- LocoMan：121 任务的 unseen-task 评估必须按对象、场景、目标组合分组，而非仅按轨迹；当前数据未公开，无法独立核验。
- PBF：大量并行仿真 episode 不是独立机器人/环境；应以 terrain family + seed 作为评估单位，真实结果仅每方向 7 次，不能与 4,096 并行训练环境混为规模。

