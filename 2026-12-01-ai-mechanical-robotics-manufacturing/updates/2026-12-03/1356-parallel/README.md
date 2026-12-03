# 2026-12-03 13:56（上海）四方向并行增量

本批新增 **6 个数据集条目（D89–D94）和 5 条论文记录（P81–P85）**。机械、机器人、机电一体化和智能制造四路独立检索，另设原始数据审计与跨方向复核；主任务统一核重、版本/时间/许可校验和泄漏复核。GitHub与本地资料仅用于核重和交付，不作为选题或事实来源。

## 纳入结果

| 条目 | 时间/版本 | 实际 AI 证据 | 关键复核 |
|---|---|---|---|
| D89/P81 RoboEscape | 2026-12-01；HF固定revision `09e972…` | 11模型、100关、560次物理仿真评分 | 560 cell全部唯一；单次rollout无CI、覆盖不等、harness/reasoning混杂，36.5GB不镜像 |
| D90/P82 AI4I + RAFS-FL | 数据2020；新论文2026-12-01 | MLP联邦client选择、3基线与5消融 | 完整522KB官方CSV；20 client均为人工分割；代表拆分86.8%测试行紧邻训练UID |
| D91/P83 PVD AlCu v2 | v1 2025-08-15；论文2026-08-25；v2 2026-10-17 | 旧v1 XGB/RF/DT；本轮v2 ExtraTrees | 5208×178真实Infineon记录；v1成绩不移植；随机R² 0.7135降至时间0.6173 |
| D92/P84 KlaskTron-IL | 数据2026-04-22；论文11-02 | PPO/BC/GAIL/BC+RL，多种子仿真与真实部署 | 完整人类层隔离核验；交付10完整episode；速度观测近乎泄漏差分动作，官方只有train split |
| D93 Rangpur馈线故障 | Mendeley v1，2026-12-01 | ANN/XGBoost/CNN-LSTM/GRU/RF存档结果与独立ExtraTrees | 19,904纯仿真事件；group零跨分区；fresh2仅位置外推，不是拓扑或现场验证 |
| D94/P85 PMSM多位置v2 | v1 2026-04-24；v2 08-21；论文09-25 | 1D-CNN–BiLSTM+TMP及四后处理 | 450条真实10秒记录；Loc A/B未见位置，但每类仅一台设备、类别与设备身份混杂 |

## 数据交付边界

- 完整保留AI4I官方CSV（522,048 bytes）。
- 交付PVD v2的160行设备×时间代表子集、KlaskTron 10个完整episode/6,514行泄漏缓解子集、馈线360行分组子集及PMSM单条官方记录前200行。
- RoboEscape 36.5GB、馈线618.6MB、PMSM 268.1MB、KlaskTron 838MB和PVD 15.3MB原件均保留固定官方入口、覆盖和平台哈希，不镜像大包。
- 三个PMSM模型权重已核验平台MD5但不随本批重复交付；RoboEscape模型输出仍服从各provider条款。

## 暂缓

RoboBuilder虽有实际精密装配实验，作者仍写明任务和指标“will release”；SAGE-LabBench、LocoMan、PersonaRobotBench和LumiBench也存在数据未发布或许可缺口，暂不进入核心。BLDC_LSEC、EV traction simulation与UMFDD v2未找到与当前版本绑定的实际AI实验。

机器可读新增见 [`datasets_added.csv`](datasets_added.csv)、[`papers_added.csv`](papers_added.csv)，完整决定见 [`candidate_review.csv`](candidate_review.csv)。
