# AI × 机械本轮复核报告（上海时间 2026-12-04）

## 结论摘要

| 候选 | 结论 | 原因 |
|---|---|---|
| Crashtral / Mistral Crash Dynamics（arXiv:2612.04257v1） | **暂缓，不进主清单；也不建议仅以 P-only 绕过** | AI 实验充分，但 55,049 个派生仿真语料没有官方可下载 release、固定 revision、许可、split manifest 或校验和；权重官方明确到 2027-01 才发布，当前无固定权重 revision/许可；主要跨车与细网格结论不能独立复核。 |
| Experimental and OFAT-Augmented Dataset for Vickers Hardness Prediction in Hot-Stamped 22MnB5 Steel（10.17632/76gyw5fkrt.1） | **已收 D80，不重复新增** | 官方描述声称含 23/93 条数据及 Python/XGBoost 代码，但 v1 实际只含一个 12,212-byte xlsx；本轮复核再次得到 88 行、40 个唯一五元组，前后 44 行完全重复，无公式、代码、超参数或模型评估结果。与现有 D80 的审计结论及 SHA-256 完全一致。 |

## A. Crashtral 复核

### 1. 时间、版本与 DOI

- arXiv v1：`2612.04257v1`，提交时间 **2026-12-02 18:02:05 UTC**，即上海时间 **2026-12-03 02:02:05**。
- arXiv 页面：<https://arxiv.org/abs/2612.04257v1>
- 全文：<https://arxiv.org/html/2612.04257v1>
- arXiv DataCite DOI：`10.48550/arXiv.2612.04257`，页面标注 pending registration；没有出版商 DOI，也没有未来期号可误作发布日期。
- 论文文本许可：**CC BY 4.0**；这只是论文许可，不是 55,049 个仿真语料或未来权重的许可证。
- Mistral 官方发布页：<https://mistral.ai/news/mistral-crash-dynamics/>

### 2. 数据规模、任务与实际 AI 实验

- 完整派生语料：**55,049 个 full-vehicle simulations**，10 个 base vehicles；约 `1.2×10^7` CPU core-hours，平均 219 core-h/simulation。
- 预训练：**39,824 个 simulations / 8 vehicles**；每个仿真 24–40 个 5 ms query times；每 epoch 1,309,068 个 simulation×time samples；12 epochs / 245,460 updates；64 GPU、global batch 64。
- 模型：Armadillo / Crashtral，29M、358M、1.48B 参数；任务为从静态 FE mesh、材料/厚度/连接件、撞击速度、barrier distance 和 query time 预测 nodal displacement、shell von Mises stress、effective plastic strain。
- 单车架构基准：在 Pickup 1 上对 Transolver、Transolver++、Transolver-3、GeoTransolver、CrashSolver、SMART、MGN-T；Armadillo S/M/L displacement error 为 7.80/7.33/7.11 mm，强基线 SMART 为 9.22/8.81/8.48 mm；bending error 0.71°，最佳基线 0.92°。
- 多车 generalist vs specialists：1.48B generalist 相对同规模 specialists，displacement `+2.7%`、plastic strain `+4.8%`，stress 持平；29M generalist 仍落后，体现规模效应。
- 未见车辆适配：Pickup 3 / Small 2，100-simulation 配置分别为 `100 train / 32 val / 522 test` 与 `100 / 32 / 139`；100-sim fine-tuned trajectory L2 为 16.9 / 10.5 mm，scratch 为 45.1 / 22.7 mm。
- 细网格：Large 2 由约 0.92M nodes 加密到 11.56M nodes，总计 303 sims；全训练池 250、val 7、test 46。100-sim 配置为 `100 / 7 / 46`。10 个 fine-tune sims 已达 3% threshold；scratch 约 180，故 18× 是下界。
- crashworthiness：8 个预训练车辆各 16 个 held-out crashes，共 128；OLC MAE 0.56 g (`R²=0.96`)，peak deceleration MAE 2.1 g (`R²=0.97`)，ΔV MAE 0.35 km/h (`R²=0.93`)；steering-column / firewall / toe-pan peak intrusion MAE 为 2.1 / 5.2 / 4.0 mm。
- Mistral 官方页另报告 Pickup 1 上 873 个 held-out crashes 的同规模基线比较，OLC / peak deceleration / ΔV 相对误差分别低 14% / 23% / 19%。

### 3. 可访问性、版本、许可与复现性判定

已公开的是 CCSA/NHTSA 的十个**基础车型 FE 模型入口**，不是训练使用的 55,049 个 morph / thickness / material / connector variants 及其 OpenRadioss 输出。论文给出 OpenRadioss release `latest-20260728`、扰动类别、质量门槛和训练超参数，但没有公开：

1. 55,049 个派生仿真的下载页或对象清单；
2. 数据固定 release/revision、数据许可证和每文件 checksum；
3. 设计参数与随机抽样 seed；
4. 完整 train/val/test manifest；
5. 转换后的 OpenRadioss 模型、修复脚本与仿真输出；
6. 当前可下载的模型权重、模型代码、固定 revision 与权重许可。

Mistral 官方页明确写明：当前是 early preview，**权重将于 2027 年 1 月发布到 Hugging Face**，并称开放 benchmark 仍在与 NVIDIA 建设中。因此论文结论中的 “We release the model weights” 不能在 2026-12-04 当成已完成发布；应以机构当前发布页为准。

官方证据：

- Mistral early preview / January 2027 weights：<https://mistral.ai/news/mistral-crash-dynamics/>
- arXiv 数据、训练、评估与附录：<https://arxiv.org/html/2612.04257v1>
- CCSA 基础模型（论文引用的存档入口）：<https://web.archive.org/web/20261115002021/https://www.ccsa.gmu.edu/models/>

### 4. split、实验单位与泄漏风险

- 实验基本单位是**一个由同一 base vehicle 衍生的 design-variant crash simulation**，每个 simulation 又在 5 ms 网格上产生 24–40 个 query-time training samples。query time 不是独立物理试验，不能把 1,309,068 samples 当成独立 crashes。
- 预训练车辆上的 held-out test 仍与训练集共享同一基础车型、mesh topology 和扰动生成机制；它检验 within-base-design interpolation / extrapolation，不是新车型独立验证。
- Pickup 3、Small 2 在 pretraining vehicle level 上确实留出，但适配阶段先在同一目标车型的 10–250 个 variants 上 fine-tune，再测同车型 variants；因此是 few-shot adaptation，不是 zero-shot cross-vehicle generalization。
- Large 2 fine mesh 与预训练中的 coarse Large 2 是同一车型；论文明确部分 refined designs 与 coarse mesh 具有相同设计参数的 twins，但没有发布 split manifest。无法排除 fine-mesh test design 与 coarse pretraining design 参数重合，故分辨率迁移结论存在需要 manifest 才能排除的设计级泄漏风险。
- Pickup 3 的 scratch 达标样本数约 1,200，是把最多 250-sim 实测曲线外推所得；不应写成已实际训练到 1,200。Large 2 的 18× 中，Crashtral 端在最小测试预算 10 已达标，因此为下界。
- scaling-law 置信区间按 test crashes bootstrap，论文明确未覆盖不同 training seeds 的变异，属于 optimistic interval。
- crashworthiness 不是直接对真实撞击测试：作者把模型与 FE reference 比较；基础 FE 模型曾由开发者对物理测试校准，但派生 variants 未逐个物理验证。

### 5. 与 AeroPartBench 的核重

- **内容不重复**：AeroPartBench 是汽车外流场气动代理模型评估，数据为 DrivAerStar/DrivAerML，输出聚焦 surface pressure / drag / part-level error；Crashtral 是显式结构碰撞 FE surrogate，数据为十个 crash base vehicles 的变体，输出 displacement / stress / strain / crashworthiness metrics。
- **交付状态重复**：本地仅在候选完成外部核验后用于核重。现有 `updates/2026-12-04/0133-parallel/aeropartbench/independent_review.md` 已把 Crashtral 记为 deferred；主论文表没有 Crashtral。因此本轮不是新的主清单条目，只能对已有 deferred 记录做实质校正：Mistral 已明确当前无权重、计划 2027-01 发布。

### 6. 最终处置

**暂缓，不建议现在转成 P-only。** 虽然论文包含强实验、公开 SHIFT-Crash 子基准和充分的超参数，但论文核心的 foundation-model / cross-vehicle / fine-mesh 结论依赖未公开派生数据与当前未发布权重。用户规则要求主清单条目具有可访问原始数据、版本、许可和可复现实验信息，Crashtral 目前不满足。

建议复核触发条件：2027-01 官方 Hugging Face 权重出现后，核验 model card、license、immutable revision/hash、推理代码、预处理格式；只有在 55,049 数据或至少固定 split manifest / 可复现实验包正式发布后，才考虑升格主清单。

## B. 22MnB5 热冲压硬度数据集复核

### 官方元数据

- 官方页：<https://data.mendeley.com/datasets/76gyw5fkrt/1>
- DOI：`10.17632/76gyw5fkrt.1`
- Version 1，发布 2026-12-02；CC BY 4.0。
- 页面声称：23 条初始实验记录（20 unique）、93 条 OFAT 扩增记录（89 unique）、可复现 Python/XGBoost nested 5-fold CV 代码与超参数。

### 实际文件核验

- 官方 API 只列一个文件：`database.xlsx`，12,212 bytes。
- file id：`b4f915ec-e704-451b-93b9-48f0a2c15cad`
- SHA-256：`b5d39e681507387dfb0ad5de4f95655a8b6c12d855d9e5ed71a58af8fc10521e`
- 实际 workbook：1 个 sheet，范围 A1:H89；5 个非空列 `T aust, t aust, T def, Cooling rate, Hardness`。
- 88 个数据行，只有 **40 个唯一五元组**；前 44 行与后 44 行完全相同。无公式、注释、超链接、代码、模型结果或 hyperparameter sheet。
- 值域亦与描述冲突：实际文件 hardness 为 173–518 HV，没有描述所称 128–542 HV 的完整 augmented range。

### 处置

候选经外部核验后才查本地核重，发现已经作为 **D80** 收录并完成独立 ExtraTrees / 1-NN 实验与泄漏审计；现有记录的文件大小、SHA-256、88 行、40 个唯一五元组、44 行整块重复均与本轮复核一致。因此**不重复新增，也不重复再分发**。页面所称 XGBoost / nested-CV 仍不能视为已公开复现资产；继续保留 D80 的“实包与描述冲突”和随机行拆分泄漏警告。

