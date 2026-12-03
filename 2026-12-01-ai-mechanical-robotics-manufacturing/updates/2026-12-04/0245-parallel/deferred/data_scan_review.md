# 官方数据发布增量审计（上海 2026-12-04 01:45 后）

## 结论

**没有一个 01:45 后更新的数据集同时满足主清单的全部门槛。** 唯一可证实的实质更新是 SUDA-400K，但当前版本仍是手工门控、无许可证声明，无法核验 README/划分，也不能合法再分发，因此只能列为跟踪项，不能进入主清单。

另独立复核了 FactoryNet。它有真实 AI 实验和可访问原始数据，可作为“旧发布、当前固定快照”的高质量候选；但必须把**当前 Hub 快照**与**论文 v5 的完整 113M 时步语料**分开写。论文所述新版五机械臂合成数据仍未完整上传，不能把论文规模冒充当前公开规模。

## 1. 截止时间后的唯一实质变化：SUDA-400K（暂缓）

- 官方入口：[数据页](https://huggingface.co/datasets/AmurBear/SUDA-400K)；固定 revision：`d967881278a317c39a99bcce9c36d305ba97fc6e`。
- `lastModified=2026-12-03T18:45:11Z`，即上海时间 `2026-12-04 02:45:11`，晚于本轮 01:45 截止。
- `usedStorage=410,355,658,107` bytes，28,951 个文件条目。相较此前 `2026-12-03T17:34:37Z` 快照的 `389,577,713,573` bytes，增加 **20,777,944,534 bytes**，不是只改卡片。
- 树目录计数：`compensation/` 17,304；`subsets/` 7,007；`dynamics/` 4,627；`index/` 5；`reproduction/` 3；`tools/` 2；另有根文件。
- card 只声明两个技术配置：`visual_parts/train -> index/parts.csv` 与 `dynamics_parts/train -> index/dynamics.csv`；未提供论文级训练/验证/测试留出说明。
- 不合格原因：`manual` gating；未认证请求读取 README 返回 401；card 中无 license；因此只能看到上述技术 `train` 配置，无法闭合实验留出、版本说明与合法再分发边界。即使相关 SUDA-Bench 论文有实验，也不满足本项目对可访问原始数据与许可的硬条件。

结论：记录为**发布监控项**，待作者公开许可证并开放可审计元数据后再评估。

## 2. FactoryNet 固定版本审计（可条件纳入，非本轮新发布）

### 身份、版本与当前公开规模

- 官方数据页：[Forgis/FactoryNet](https://huggingface.co/datasets/Forgis/FactoryNet)；固定 revision：`3bea3cfc10545d898604f93170108576fd46d518`。
- 创建：`2026-03-03T17:48:12Z`；最后更新：`2026-10-08T21:23:10Z`。不是 01:45 后新增。
- 当前仓库：6,668 文件条目；API `usedStorage=26,215,447,506` bytes（含版本历史语义，不宜当作当前 release 下载体积）。
- 当前 datasets-server 对 `data/*.parquet` 的精确统计：**13,687,820,412 bytes、40,592,518 rows、125 columns**，只有一个技术 split `train`。这个 `train` 不是论文实验的留出划分。
- 完整文件树分组：`data/` 120；`real_csv/` 3,077；`sim_csv/` 1,155；`gap_reports/` 1,155；`pick_configs/` 1,155；`summary/` 3；根文件 3。

### 论文与公开快照不能混写

- 论文：[FactoryNet, a pretraining corpus for industrial time-series](https://arxiv.org/abs/2605.09081)，当前 v5（2026-10-08；首次 v1 为 2026-05-09）。
- 论文口径：56,591 episodes（14,847 real + 41,744 simulated）、113M timesteps、7 embodiments、4 tasks、27 anomaly types。
- 数据卡明确警告：当前 Hub 仍包含早期 **Isaac Sim 4.5.0** 合成 campaign；论文的 41,744-episode 五机械臂版本使用 **Isaac Sim 5.1 / Isaac Lab 2.3**，并标为“being uploaded during review”。当前 loader 只有 40.59M rows，远小于论文 113M timesteps，证实完整论文语料尚未公开。
- 因此推荐主清单写法：把条目限定为“当前公开快照 + voraus-AD 可复现实验”；论文完整语料另列“未完整公开”，不能宣称全量可复现。

### 可核对的真实 AI 实验

1. **voraus-AD 单机异常检测协议**：948 个健康 episode 训练；1,174 个标注 episode 测试（419 healthy、755 anomalous）。作者的 S-E-F-C MLP 以 18 个 setpoint 通道预测 6 个 torque feedback 通道；24 signals 的平均 AUROC 83.2%，角色消融最佳 `Setpoint → Feedback torque sensor` 为 `94.8 ± 0.3`（5 seeds），MVT-Flow 130-channel baseline 为 `93.6 ± 5.7`。
2. **sim→real 任务阶段识别**：MiniRocket + ridge；合成预训练在 UR3 和 KR10 上分别恢复真实训练上限约 76% 与 67%。
3. **校准后 sim→real 故障检测案例**：单通道、单 fault、单 robot 的校准后 motor-current AUROC 0.91–0.98，对照未校准 0.61；tracking-error 为 0.76–0.79，对照 0.59–0.67。论文明确把它限定为 case study，不应泛化成跨故障结论。

### 许可与泄漏风险

- 数据卡总体为 `license: other`，因为各子集不同：作者自采 `factorywave_*` 与合成 `simulations_*` 为 MIT；`voraus_*` 为 CC BY-NC-SA 4.0；`aursad_*` 为 CC BY 4.0；`cnc_*` 沿用原始来源条款。
- 不应把整个仓库标成 MIT，也不应从混合许可目录直接再分发代表性样本。
- 论文明确：真实故障评估要留在同一 2-class recording session 内；program/day/speed override 部分预测 fault；KR10 只有 2/4 fault types 不受 speed confound；校准案例中类别还存在 gripper dwell 差异。必须把这些视为潜在泄漏/采集混杂，而不是一般化性能。

结论：**可条件纳入历史候选**，仅以当前公开的真实子集和 voraus-AD 协议闭合；若主清单条目意图代表论文的完整 113M corpus，则应暂缓，等待新版合成 campaign 全量上传并重新固定 revision。

## 3. 其余核查

- HubEgo-100K Release 3：CC BY 4.0，数据规模大且可访问；但当前论文只覆盖 v1.0（10,124 h / 72,754 episodes），并明确将 benchmark 留给后续版本，没有模型训练或 AI 基准结果，故不满足“真实 AI 实验”硬条件。
- EmbodiVerse-100：最后修改上海 00:36:55，早于截止；card 仅写 `license: other`，且 README 显示 100-task headline 中 2 个已撤回，实际活跃 98 个；无本轮新增资格。
- 截止后还扫描到 Reachy Mini 商店数据、ALE robotics task logs、Pollen fleet usage、PAROL6 MuJoCo test dataset、robot previews；均缺少论文实验闭环或明确许可证，未进入主清单。

## 4. 交付文件

- `post_cutoff_inventory.csv`：截止后候选与决定。
- `factorynet_inventory.csv`：FactoryNet 当前树、loader 规模、论文规模与实验单位。
- `factorynet_api.json` / `factorynet_size.json` / `factorynet_README.md`：官方 Hub/API 快照。
- `factorynet_v5.pdf` / `factorynet_v5.txt`：论文 v5 与文本抽取，用于核验实验细节。
- `suda_api.json`：SUDA-400K 的官方 API 快照。
- `checksums.sha256`：交付文件 SHA-256。

本目录未修改主仓库，也未使用本地/GitHub 内容作为候选来源；本地仅用于核重。
