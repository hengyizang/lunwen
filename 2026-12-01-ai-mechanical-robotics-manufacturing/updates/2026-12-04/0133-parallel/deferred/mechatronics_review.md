# AI × 机电一体化增量检索复核（2026-12-04 上海批次）

## 结论摘要

- **优先时间窗（2026-12-03 17:33 UTC 之后）未发现可直接纳入的合格新条目。** 对 arXiv eess.SY、MDPI Actuators/Machines/Sensors 近期页及 Zenodo 电机/执行器/机电故障数据发布页的扫描，没有出现同时满足“真实 AI 实验 + 原始数据可访问 + 版本/规模/许可/划分可核验”的新条目。
- 发现一个此前未交付、但发布时间早于优先窗的高相关候选：**Driver or Fueling Fault? A Fuel-Trim Fault Screen with a Driving-Style Indicator for Vehicle Fleets Without Joint Cause Labels**（arXiv:2612.01717v1）。
- 对该候选的最终建议为 **暂缓纳入主清单（可列审计候选，不设 D 条目）**。原因不是缺乏 AI 实验，而是论文把 Zenodo `Driving Events Dataset` 写成“3 drivers”，并据此报告 leave-one-driver-out AUC；原始 Zenodo v1 明确写的是 **single driver on three trips**。该冲突使一项关键外部验证的实验单位与泄漏控制不可核对。其余主实验较扎实，但尚不足以消除这一来源级矛盾。

## 候选 P：arXiv:2612.01717v1

### 书目信息

| 字段 | 核验结果 |
|---|---|
| 标题 | Driver or Fueling Fault? A Fuel-Trim Fault Screen with a Driving-Style Indicator for Vehicle Fleets Without Joint Cause Labels |
| 作者/机构 | Alexander Apartsin（Holon Institute of Technology）；Yehudit Aperstein（Afeka Academic College of Engineering） |
| 首次公开 | **2026-12-01 12:55:22 UTC**，arXiv v1；不是 12 月 2 日浏览页日期，更不是未来期号 |
| 标识符 | arXiv:2612.01717v1；arXiv DataCite DOI `10.48550/arXiv.2612.01717`（页面显示 pending registration）；无期刊 DOI |
| 论文许可 | CC BY 4.0 |
| 原文 | https://arxiv.org/abs/2612.01717 ，全文 https://arxiv.org/html/2612.01717v1 |
| 本地/既往核重 | 候选确定后以题名、`2612.01717`、`fuel-trim` 检索既往交付目录，无命中 |

### 实际 AI / 统计学习任务与结果

1. **预期燃油回归**：梯度提升回归树预测每趟燃油，所有预测采用按车辆分组的 GroupKFold out-of-fold；条件模型中不放入四个驾驶风格特征。VED 上 boosted model `R²=0.673`，ridge `0.663`，random forest `0.640`；包含发动机状态通道可到 `0.738`，作者因这些是故障响应而主动排除。
2. **驾驶风格分类**：速度幅值四特征 logistic signature；UAH-DriveSet 的 940 个 30 秒窗（172 aggressive、768 normal），按驾驶员留一，logistic AUC `0.829`、RF `0.808`；冻结的四特征 signature AUC `0.694`。
3. **独立惯性数据验证**：论文称 Driving Events 上 logistic leave-one-driver-out AUC `0.958`（95% CI `[0.927,0.981]`），RF `0.79`，并给出三个“per-driver”值。但原始数据只含一名驾驶员三趟行程，不能按驾驶员做三折外推；这项数字至多能解释为 leave-one-trip-out，需作者更正。
4. **两原因归因/选择性分类**：把从 UAH 和 LiU-ICE 冻结的效应注入 11,304 个真实 VED 行程；window operating point 下 likelihood-ratio fusion `0.846`，trip point `0.879`。作者明确写明这是 synthetic consistency，**不是现场故障准确率**；燃油量控制模型仅 `0.496`。
5. **车辆级报警**：89 辆至少 45 个 trim-covered trips 的车辆，200 次随机半分；每车 50 个随机故障起点。所有检测器调到 held-out vehicles 上每车年 1 次误报。3-of-5 双边规则对 +10 percentage-point trim step 的五趟内检出率 `0.93`，+6pt `0.72`，+3.49pt `0.37`。

### 数据、版本、规模、许可与访问

| 数据源 | 实际使用规模/单位 | 时间/版本 | 许可 | 官方/原始入口与注意事项 |
|---|---:|---|---|---|
| VED | 383 原始车辆、约 374,000 miles；筛后 197 cars/14,460 trips；trim panel 136 cars/11,304 trips，1 Hz | 2017-11 至 2018-11 采集；数据论文 2022 | Apache-2.0（论文数据可用性声明） | 原始维护入口 https://github.com/gsoh/VED （仅作数据访问，不作为事实来源）；数据论文 DOI 由参考文献给出 |
| UAH-DriveSet | 6 drivers/vehicles，40 recordings；论文切成 940 × 30 s windows | 2016，DOI `10.1109/ITSC.2016.7795584` | free for research use / 非开放再分发许可 | IEEE 出版页说明 6 人、3 种行为、两种道路、>500 min；原服务器不可用，论文承认从 public mirror 获取且不再分发，复现可持续性偏弱 |
| LiU-ICE 2024 benchmark | 1 nominal + 7 fault runs；20 Hz；WLTP，含 4/6 mm 泄漏、传感器增益故障 | 官方 2024 页面 latest update 2024-06-10；arXiv:2408.13269 | **官方 2024 页面未给明确数据许可**；新论文仅称 open | https://vehsys.gitlab-pages.liu.se/diagnostic_competition/index_competition_24 。注意根页面已被 2027 比赛内容替换，不能把 “Latest update July 18th, 2027” 当当前版本时间 |
| Driving Events Dataset | 169 events；183.0 MB；26 non-aggressive、143 aggressive；**1 driver / 3 trips** | Zenodo v1，published 2022-05-22，modified 2022-05-23 | CC BY 4.0 | https://zenodo.org/records/6570972 ，DOI `10.5281/zenodo.6570972`；页面给出逐文件 MD5。该原始说明与候选论文“3 drivers”冲突 |
| EngineFaultDB | 56 conditions / 55,999 samples | 2023 数据论文 | GPL-3.0 | 候选论文声明原始入口及许可证；仅用于排放签名 |
| HCRL fixed-car | 10 drivers / 46,336 s，1 Kia，20 sessions | 2016 | academic use | http://ocslab.hksecurity.net/Datasets/driving-dataset |
| This Car is Mine! | 4 drivers / 28 trips，1 Sonata | 2020 | IEEE DataPort；未核到可再分发许可 | DOI `10.21227/qar8-sd42` |
| Opel OBD2 panel | 335 h / 17 months / 28 fill-ups | 2026 数据条目 | CC BY 4.0（候选论文数据声明） | Kaggle 原始入口；用于燃油量对加油量复核 |

论文使用多源异构数据且许可证混合；其中 UAH、HCRL、IEEE DataPort 与 LiU-ICE 都不具备清晰统一的可再分发条件，因此**不应打包任何混合原始数据子集**。若以后纳入，只保留官方入口与覆盖说明。

### 划分、实验单位与泄漏审计

| 环节 | 正面证据 | 风险/缺口 |
|---|---|---|
| VED 预期燃油模型 | GroupKFold 按车辆；车辆从未被见过其行程的模型评分 | 车辆基线仍包含该车常用驾驶员/路线，作者也承认 vehicle-baseline 不是已确认机械原因 |
| UAH signature | leave-one-driver-out，六名驾驶员；每名驾驶员/车辆成对，避免同一驾驶员窗跨训练测试 | 驾驶员与车辆完全绑定，无法区分跨驾驶员泛化和跨车辆差异；原服务器失效、采用镜像，镜像版本/校验和未给 |
| Driving Events 外部验证 | 论文声称 leave-one-driver-out 与 permutation test | **严重冲突：原始数据只有一人三趟**。若实际按 trip 留一，训练测试仍共享同一驾驶员/车辆，不能支持跨驾驶员结论；论文 “per-driver” 标签错误 |
| 注入归因实验 | 校准车辆与测试车辆不重叠；102 calibration / 34 held-out，在 200 次车辆分割上审计；基础行程是真实 VED | 两个注入方向恰好沿冻结 signature；fusion 在所假定高斯模型下是 Bayes-optimal，84.6% 大部分是模型一致性而非真实场景泛化 |
| 车辆级 alarm | 89 辆车辆随机半分、held-out vehicle 上统一每车年误报率；200 splits、50 onsets/vehicle | 无维修记录；“未注入”序列上的报警全部算误报，但不能确认没有潜在真实故障。所有故障敏感性仍是 bench/injected，不是 field confirmed |

### 可复现性

- 论文明确给出公开代码入口并声称可重建全部数字；代码只能作为复现实验入口，未用作本次事实来源。
- 数据入口、过滤流水线、模型族、GroupKFold、效应注入、风险控制、车辆级报警划分和主要指标在全文中均有说明。
- 但 UAH 依赖非官方镜像且没有镜像版本/校验和；LiU-ICE 2024 数据页无明确许可；最关键的是 Driving Events 单人/三人的冲突。综合判定为 **可部分复现，外部泛化结论不可按论文措辞复核**。

### 纳入判定

**暂缓。** 可作为 P 候选列入审计队列；不新增 D。若作者将 “three drivers / leave-one-driver-out / per-driver” 更正为与 Zenodo 一致的实验单位，并提供相应重新计算结果，可重新评估为 P-only。即使更正，主清单也必须把 84.6% 标成 synthetic injected consistency，而不是现场故障诊断准确率。

## 本轮其他候选

| 候选 | 结论 | 原因 |
|---|---|---|
| MDPI Actuators 15(12) 642, Sensorless Position Estimation… | 排除 | 2026-12-02，递推估计/无 AI 数据实验；不满足实际 AI 基准 |
| MDPI Actuators 15(12) 643, impact actuator dynamics | 排除 | 2026-12-02，动力学/无 AI 数据实验 |
| ESTOGU v2 | 排除当前主清单 | 2026-06-10，数据 embargo 到 2028，原始数据当前不可访问 |
| “A novel robot motor fault diagnosis model…” `10.1016/j.patrec.2026.09.020` | 排除本轮 | DOI 表明首次在线在 2026-09；摘要有 -15 dB 下 88%，但未核到公开原始数据及许可，且非本时间窗增量 |
| “Fault Diagnosis Framework for Mechatronics Systems…” `10.1016/j.procs.2026.02.141` | 排除本轮 | 2026-02 老条目，未核到公开原始数据与许可 |

## 给主智能体的可执行建议

1. 本批不向主清单提交“合格新增”；提交一条**实质审计修正/暂缓记录**即可。
2. 若需要保留候选，P 记录必须显式写入：`Driving Events = 1 driver, 3 trips, not 3 drivers`，并将其所谓 LODO 结果标成不可复核。
3. 不下载或再分发混合数据；仅在后续作者更正后，考虑把 Zenodo 的小型 `Labeled_events_*.csv` 作为合法 CC BY 4.0 代表性子集，但当前不要用它支持跨驾驶员实验。
