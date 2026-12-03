# 2026-12-03 17:42（上海）四方向并行增量与核心纠错

本批新增 **D103–D107** 五个核心数据集/基准条目和 **P93–P94** 两条论文记录，并修正 **D100/P91 BiDex‑100** 的v2标题、版本与URL以及 **P22 UMFDD** 的ScienceDirect PII。机械、机器人、机电一体化、智能制造、跨域检索和既有条目独立复核并行推进；GitHub与本地资料只用于末端核重、合并和交付。

## 纳入结果

| 方向 | 条目 | 实际AI实验 | 关键边界 |
|---|---|---|---|
| 机械 | D103 多轴疲劳LOMO v2 | 1152测试/41域；XGBoost、RF、Ridge与深度模型；五种未见合金328测试 | LOMO仍可能保留实验室/出版来源签名；只有9域/323测试可做LOSO；关联论文仍为revised manuscript |
| 机器人 | D104/P93 ManiLadder | 112任务×50 rollout；三次重采重训；π0.5/GPT6-Astra；8实体任务400 trials | 任务难度按参考策略成绩反复塑形，公开50 seed不是private holdout；preprocessed只覆盖102/112任务 |
| 机电一体化 | D105/P94 PMSM BO-Fusion | 1200台虚拟电机、6000样本、10 seeds、五个参数偏移shell | 同一解析模拟器且无硬件验证；CC BY小包只是代表子集；proposed总体未胜SASEN |
| 智能制造 | D106 晶圆动态重调度 | 5 prompts×2专有模型×50次=500响应/验证；265传统/SA基线 | 无私有留出；P01约束自相矛盾导致验证器误判，480/500 valid不可当干净真值 |
| 机器人/制造 | D107 G1 Factory | GR00T N1.7在9×100闭环episodes为69.4%；GR00T 2报告84.7%；DSRL固定300 episode为61.3%→82.0% | 只有train split，训练与评估共享任务/资产/模拟器；无实体G1；GR00T 2权重尚未公开 |

## 原件、版本与可复现处理

- **D103**：完整交付3,637,607-byte Zenodo v2 ZIP，平台MD5与本地SHA-256一致，518项内置清单全部通过；原始1170个Materials Cloud文件不重复分发，但用发布者SHA-256清单精确锁定。
- **D104**：raw固定revision的112个顶层任务与preprocessed固定revision的102个任务逐目录比对；TB级载荷不镜像，只交付官方API/树快照及PickPlacePen的20 episodes、5,888步完整元数据。
- **D105**：13,655,696-byte CC BY 4.0最小ZIP已完整下载、解压并复现134项内置SHA-256；仓库保留全部解压内容与官方MD5/SHA-256而不重复存放ZIP。900样本/180台虚拟电机的ideal原始子集跨七文件参数元组零重合；874 MB完整归档仅保留官方入口。
- **D106**：完整交付1,318,197-byte CC BY 4.0 XLSX，审计17个工作表、500条原始模型响应、500条验证和265条基线；上海日期11月24日与DataCite UTC issued时间分开记录。
- **D107**：交付九任务全部小元数据、公开训练配置和一条完整228,769-byte原始Parquet episode；全量1.30 GB轨迹/视频及模型权重保留固定官方入口。

## 核心纠错

- **BiDex‑100**：P91更新为arXiv v2正式标题、`2026-10-27`修订日和v2 canonical/html/pdf；D100证据URL同步到v2，首次公开日仍为2026-10-18。
- **UMFDD**：P22的ScienceDirect PII由错误的`S0888327026013654`改为DOI实际关联的`S0888327026014263`；数据绑定、发布日期、实验规模和许可不变。

机器可读新增见 [datasets_added.csv](datasets_added.csv)、[papers_added.csv](papers_added.csv)，逐字段修正见 [corrections.csv](corrections.csv)，所有纳入与暂缓决定见 [candidate_review.csv](candidate_review.csv)。
