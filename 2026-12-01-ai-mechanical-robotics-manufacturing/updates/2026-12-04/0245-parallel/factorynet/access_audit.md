# 独立复核报告（2026-12-04 02:53 CST）

## 结论

本轮确认 **FactoryNet v4 / 论文 v5 是一个应进入“待交付但必须限缩覆盖”队列的实质候选**；当前核心清单尚无 `FactoryNet`/`2605.09081`，因此不是修改已有 D/P 行，而是补一个高优先级增量。不能把论文的 **56,591 episodes / 113M logged timesteps** 写成当前公共快照已经完整可复现：作者数据页明确说公开快照仍携带旧的 Isaac Sim 4.5.0 synthetic campaign，论文所报 Isaac Sim 5.1 / Isaac Lab 2.3、五臂 **41,744 episodes / 79M timesteps** 尚在上传。当前可确认的是所有 real subsets 已 final，synthetic 论文规模仅作论文结果范围。

此外，论文主规模与 counterfactual 必须分开：**56,591 = 14,847 real + 41,744 simulated**；**另有 1,553 real counterfactual episodes**，不能将其并入主规模后仍称“论文规模”，也不能把 113M timesteps 自动外推到这 1,553 条。

## FactoryNet v4 / paper v5 核验

### 时间、版本与标识

- 论文：*FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models*。
- arXiv `2605.09081`：v1 首次公开 `2026-05-09 17:45:36 UTC`；v5 `2026-10-08 21:18:53 UTC`。v5 才是 57k/113M、七 embodiment、四 task 和完整 transfer study 的口径。
- DOI `10.48550/arXiv.2605.09081` 是 arXiv/DataCite DOI，不是 ICML workshop proceedings DOI。论文状态仅写 “Accepted at AI4Physics and FMSD, ICML 2026”。
- 官方作者数据页 `Forgis/FactoryNet` 当前固定 commit `3bea3cfc10545d898604f93170108576fd46d518`，`lastModified=2026-10-08T21:23:10Z`，公开、非 gated；API `usedStorage=26,215,447,506 bytes`，数据卡说明 `data/` 的 Parquet 为约 13.7 GB，余量含配对 sim-to-real 工件。

### 数据规模：必须拆写

| 层级 | 论文 v5 数量 | 公共快照覆盖判断 |
|---|---:|---|
| Lab real UR3 | 8,863 episodes / ~11M timesteps | final |
| Lab real KUKA KR10 | 1,799 / ~4M | final |
| voraus-AD (Yu-Cobot) | 2,122 / ~16M | final、改写为 S-E-F-C |
| AURSAD (UR3e) | 2,045 / ~3M | final、改写为 S-E-F-C |
| UMich CNC | 18 / ~18K | final、改写为 S-E-F-C |
| 主 real 小计 | **14,847** | final |
| Isaac Sim 5.1 五臂 | **41,744 / ~79M** | **论文报告范围；当前快照未完整上传** |
| 主规模 | **56,591 / ~113M** | **不得标成完整公开覆盖** |
| 另附 real counterfactual | **1,553 episodes** | 主表之外，不能并入 56,591；timesteps 未单列 |

Synthetic 41,744 是 50,000 生成 episode 通过两阶段 gate 后的数量（10,316 nominal + 31,428 fault）；gate 要求 fault 留下可测物理痕迹，故它系统性偏向“更易检测”的 fault，不能把其故障难度分布当真实工业分布。

### 逐子集许可

顶层元数据正确标成 `license: other / per-subset`，不能统一写 MIT：

| 子集 | 许可 |
|---|---|
| `factorywave_*` 实验室数据 | MIT |
| `simulations_*` 合成数据 | MIT |
| `voraus_*` | CC BY-NC-SA 4.0（NonCommercial + ShareAlike） |
| `aursad_*` | CC BY 4.0 |
| `cnc_*` / UMich CNC | 源条款；论文 v5 的来源注记明确为 CC0 Public Domain |

因此，若抽取或再分发代表子集，必须按文件前缀保留归属与许可；尤其不能把 voraus-AD 随 MIT 汇总包再发布。匿名审稿镜像 `FactoryNet4/factorynet` 的顶层 `license: mit` 与逐子集事实不一致，不应作为许可依据。

### 可核对 AI 实验

1. **单机异常检测**：在 voraus-AD 官方 split 上，948 healthy episodes 训练、1,174 labelled episodes 测试（419 healthy / 755 anomalous）。三层 MLP 用 18 Setpoint 预测 6 Effort，24 signals 得到 mean AUROC 83.2%；角色消融中 Setpoint→Feedback torque 为 94.8±0.3（5 seeds），高于论文引用的 130-channel MVT-Flow 93.6，但这只是同一 benchmark/architecture-family 的角色搜索结果。
2. **迁移实验**：MiniRocket + ridge，64-sample windows、stride 32；phase 用 macro-F1/7-stage balanced accuracy，fault 用 AUROC。Simulation leave-one-arm-out 的测试单位为 episode（fault 每 arm 1,000 episodes；phase 2,059–2,131 windows），UR-family transfer 明显好于跨 manufacturer；KR10 held-out fault AUROC 0.576，且落在作者有限 shuffled-label 诊断范围内，不宜写成稳健跨制造商迁移。
3. **真实 fault**：真实 fault test 限定在单个 two-class recording session 内，以 episode 切 A/B 两半；UR3 case-study A/B 为 55/48 与 54/51 nominal/fault，KR10 每半 21 nominal。真实 test set 是单 session，不是跨站点/跨天泛化。
4. **sim-to-real 限界**：未校准 simulator 对真实 fault 无可检测信号；只在单一 UR3 payload fault 上校准 motor-current channel 后恢复。论文明确将其定义为 case study，而非通用 sim-to-real 成果。

### split 与泄漏/混杂风险

- 正面：voraus-AD baseline 使用官方 episode split；sim-to-sim 留一整个 arm；real fault 的 A/B 是 episode 单位而非窗口随机拆分；bootstrap 在存在 counterfactual baseline 时按 baseline group。
- 高风险边界：记录 program、source、calendar day、speed override 可预测 fault label。作者报告 program/source/day AUROC 分别可达 0.745/0.818/0.937；同一 UR3 program 内 day/session 也达 0.90/0.91。session identification 为 chance 的 3–5 倍。因此跨 session split 同时在测 session transfer 与 fault detection，不能当独立 fault 泛化。
- KR10 部分 fault 与速度强混杂；作者单独给出 speed-clean fault 结果。任何二次清单若只摘最高 AUROC 而不保留 speed/session 条件，会夸大有效性。
- Synthetic validity gate 依赖“故障产生可测 trace”，造成选择偏差；此外 paper v5 还披露主合成 corpus 的 commanded joint position 提前一 tick、payload feedforward 符号错误、部分 protective-stop 失效等实现偏差。这些不等于标签泄漏，但限制 sim-to-real 解释。
- 论文曾有一个十通道 synthetic set，其中 TCP “tracking error” 实为到 pick/place target 的距离，直接编码 phase/reach；最终 transfer study 明确未使用该通道。后续复现必须确认走 v5 六 TCP channel protocol，不能误用旧十通道集。

## 本时窗最新候选排除复核

- **A Pilot of Robots' Last Exam**, arXiv `2612.04318v1`（2026-12-02）：有九模型、16 workflows、80 independently initialized subtasks 的真实评测，以及 300 sim / 90 physical trials 的 paired real-transfer 实验；但项目页写明 open-source release “planned for December 2026”，当前仅网站/leaderboard，无可访问原始 benchmark 包或数据许可。暂缓，不进入主清单。
- **ActiveBench**, arXiv `2612.04350v1`（2026-12-02）：648 flights、9 methods、6 scenes、4 dynamic levels、3 repeats，论文措辞仍是 “will release the benchmark”；当前无可核对原始 benchmark release，暂缓。
- **EmbodiVerse** 当前官方主分支仍是 98 task shards；固定 v1.0.0 的 100-task release 与主分支 98 active shards 的既有记录没有被本轮推翻，许可仍为 `other`，无需修正现有延期结论。

## 建议给主智能体的落地动作

1. FactoryNet 可作为本轮实质新增，但建议状态写成“**部分公开 / synthetic paper-scale 待补齐**”，不要给“完整数据已开放”的 D 级措辞。
2. 新条目至少固定论文 v5、官方 HF commit `3bea3cf...`，并把 `56,591`、`1,553 add-on` 与“当前 snapshot 的旧 synthetic campaign”分三列记录。
3. 下载/抽取只选许可明确且小型的代表文件；优先 `cnc_000.parquet`（约 1.1 MB，CC0 来源）或 MIT 的 lab/synthetic 小 shard。不要将 CC BY-NC-SA 的 voraus 文件放入统一 MIT 包。
4. 评价栏必须保留 session/program/day/speed confound 与 synthetic gate selection bias；real fault 泛化的实验单位写 episode/session，不能写 row/window split。

## 一手证据入口

- 论文元数据与版本：<https://arxiv.org/abs/2605.09081>
- 论文 v5 全文：<https://arxiv.org/html/2605.09081v5>
- 官方数据页：<https://huggingface.co/datasets/Forgis/FactoryNet>
- 固定数据 commit：<https://huggingface.co/datasets/Forgis/FactoryNet/tree/3bea3cfc10545d898604f93170108576fd46d518>
- 官方数据 API：<https://huggingface.co/api/datasets/Forgis/FactoryNet>
- Robots' Last Exam 论文：<https://arxiv.org/html/2612.04318v1>
- Robots' Last Exam 发布计划：<https://robots-last-exam.com/contribute/>
