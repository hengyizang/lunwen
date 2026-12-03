# AI × 机电一体化公开增量检索报告（05:24 批次）

- 截止时间：2026-12-04 05:24（Asia/Shanghai）
- 工作范围：电机、执行器、机电系统状态监测与故障诊断；仅以出版方、作者/机构数据页、DOI 注册记录和学术全文为事实证据。
- 仓库使用边界：本地仓库只用于最终核重；未以 GitHub 或已有本地材料发现、选择或证明候选；未修改主仓。

## 结论

**本轮没有达到全部硬门槛且尚未交付的新增条目，也没有需要改写核心索引的实质修正。**

本轮证据最完整的候选是 UMFDD v2 与其关联论文，但在完成独立文件级、实验级和泄漏风险复核后，才用本地仓库核重，确认它已经作为 `D28` / `P22` 交付，且既有 `2026-12-03/1627-parallel/umfdd_p22_audit` 已覆盖同一实质更新。因此不应重复建 ID、重复上传数据或重复改索引。

其余发现至少缺少一个不可放宽的条件：公开原始数据、明确许可、非 GitHub 的机构/出版方数据入口、可核验版本，或足以判断 split 与泄漏的实验信息。它们不进入主清单。

## 独立复核：UMFDD v2 / UMFD 论文（已交付，排除新增）

### 数据、版本和许可

| 项目 | 核验结果 | 一手入口 |
|---|---|---|
| 数据集 | Universal Machinery Fault Diagnosis Dataset (UMFDD) | [Mendeley Data v2](https://data.mendeley.com/datasets/3bz24t6tf4/2) |
| DOI / 版本 | `10.17632/3bz24t6tf4.2`，v2 | [DataCite DOI](https://doi.org/10.17632/3bz24t6tf4.2) |
| 时间 | v1：2026-04-02；v2：2026-11-23 18:51:37Z | [v1](https://data.mendeley.com/datasets/3bz24t6tf4/1)；[v2](https://data.mendeley.com/datasets/3bz24t6tf4/2) |
| 更新性质 | v1、v2 的单一 ZIP 文件 ID、字节数和 SHA-256 相同；v2 是 DOI/日期及关联论文元数据更新，不是原始字节更新 | [官方文件 API](https://data.mendeley.com/public-api/datasets/3bz24t6tf4/files?folder_id=root&version=2&%24start=0&%24limit=1000) |
| 许可 | 聚合记录标注 CC BY 4.0；其中第三方来源原值的再分发仍须逐来源核对，不能只凭聚合页推定 | [Mendeley Data v2](https://data.mendeley.com/datasets/3bz24t6tf4/2) |
| 原始归档 | `universal_machinery_datasets.zip`，8,651,604,818 bytes；SHA-256 `ff70d134a7102c27a5ebe370e0158451b033a356a1a9fd9b2ce9ac3b9d68c571` | [官方文件 API](https://data.mendeley.com/public-api/datasets/3bz24t6tf4/files?folder_id=root&version=2&%24start=0&%24limit=1000) |
| 实际覆盖 | 远程 ZIP64 中央目录独立解析得到 817 项（812 CSV + 5 目录）；CSV 为健康 163、轴承 337、齿轮箱 108、电机 204；总解压字节 22,386,433,473 | 同上归档，Range 读取中央目录 |

### 论文与实际 AI 实验

- 论文：*A Semi-Self-Supervised framework for universal Multi-Domain Machinery fault diagnosis via unit normalized Selective Embedding and Cross-Domain contrastive Alignment*。
- DOI：[`10.1016/j.ymssp.2026.115269`](https://doi.org/10.1016/j.ymssp.2026.115269)。DOI 记录创建/在线公开时间为 2026-11-20；`Mechanical Systems and Signal Processing 263 (2027) 115269` 是未来卷期，不是首次公开日期。
- 模型/任务：UNSE + CDCA + MSM，对七来源机械振动/声学记录做健康、轴承、齿轮箱、感应电机四分类；与 SSPL 等基线及 10%/25%/50%/100% 下游标注比例比较。
- 可核验成绩：10% / 25% / 50% / 100% 标注微调的准确率为 `84.67±1.48 / 92.53±1.19 / 95.61±0.97 / 97.60±0.74%`（五个随机种子）；最强对照 SSPL 为 `93.03±2.16%`。这些成绩属于 844 文件混合实验快照，不是纯 UMFDD v2 指标。
- 实验单位：论文快照为 UMFDD 归档的 812 CSV，加外部 KAGB 32 文件，合计 844 文件。输入窗长 2048 点、50% 重叠；patch 128、嵌入维度 256；Adam、学习率 `1e-4`、batch 32、200 epochs、余弦退火；H100。
- split：先按原始文件做 70/15/15 划分，再切重叠窗口，并报告五个随机种子。这样避免同一原始文件的相邻窗跨 train/test，是可接受的抗切窗泄漏设计。
- 仍存风险：七个上游来源都同时出现在训练和测试中，因此不是 unseen-domain、unseen-machine 或 leave-one-dataset-out 泛化；CDCA 预训练使用类别标签，所谓 25% 标注只约束下游微调；固定 split/pair manifest 与完整实现未公开，无法逐样本重放论文数值。

### 核重结论

最终核重命中：

- 数据主表：`D28`，DOI `10.17632/3bz24t6tf4.2`；
- 论文主表：`P22`，DOI `10.1016/j.ymssp.2026.115269`；
- 既有审计：`updates/2026-12-03/1627-parallel/umfdd_p22_audit/`。

既有条目已经写明 v2 为元数据关联更新、812 + 32 文件实验快照、70/15/15 文件级划分、标签使用边界和未知域外推限制。本轮没有产生实质修正。

## 独立抽样产物（仅复核，不建议重复交付）

为验证官方归档能够按公开接口实际读取，并核验 CSV 模式，本轮从官方 ZIP 的 `3_induction_motor_faults/77.csv` 做了单文件 Range 提取和最小清洗。该产物只用于本轮独立核验；由于 D28 已交付，不应再上传到主仓。

| 文件 | 处理 | 行数 / 字节 | SHA-256 |
|---|---|---:|---|
| `sample/induction_motor_77.csv` | 官方归档中的原始成员 | 5,005 行（1 header + 5,004 records）/ 233,820 bytes | `64a968ab6139939a01c6c5710f0e8febe5ad7816af61fc773666fa2a532c50db` |
| `sample/induction_motor_77_clean.csv` | 仅把首行元数据 `Dataset / SamplingRate_Hz / RPM` 向下填充；信号值不变 | 5,005 行 / 358,893 bytes | `f88e139ec2613b0199dca4a70fe38c0b1a25aba16a682bee6d5e4bddf753b36a` |

样本元数据：`Dataset=UOIMD`，`SamplingRate_Hz=499.5008983829108`，`RPM=2700`。两信号列均 5,004 个有限数。来源数据集为 University of Ottawa Electric Motor Dataset，版本 DOI [`10.17632/msxs4vj48g.2`](https://doi.org/10.17632/msxs4vj48g.2)，Mendeley 页面标注 CC BY 4.0、v2 发布于 2026-02-09；该来源说明采集 8 台电机、每次约 10 秒、42 kHz，UMFDD 中该成员是后续重采样/单位规范化版本，不能冒充上游原始 42 kHz 文件。

## 未纳入项与硬门槛原因

| 候选 | AI 实验证据 | 排除原因 |
|---|---|---|
| *Structural Looseness Detection in a Mobile Robot Using CNN and LSTM Models*，DOI [`10.3390/technologies14010025`](https://doi.org/10.3390/technologies14010025) | CNN/LSTM；4.55M 样本；72.25/12.75/15 split；报告 R² 等评估 | 出版方 Data Availability 为“向作者索取”，没有可访问原始数据，未过原始数据硬门槛。 |
| MCC5-THU Motor Dataset，DOI [`10.17632/6s3dggj9mw.1`](https://doi.org/10.17632/6s3dggj9mw.1)；数据论文 DOI [`10.1016/j.dib.2026.112583`](https://doi.org/10.1016/j.dib.2026.112583) | 282 次运行、12.8 kHz；论文给出模型评估 | 已有同一 DOI 的先前交付/候选审计；本轮未发现版本或原始字节实质更新，不重复。 |
| Smartphone motor-condition dataset，DOI [`10.17632/rs4vz8n3t5.2`](https://doi.org/10.17632/rs4vz8n3t5.2)；数据论文 DOI [`10.1016/j.dib.2026.112916`](https://doi.org/10.1016/j.dib.2026.112916) | 36 场景、6 类、3 转速 × 2 负载、100 Hz、每场景 15 min；RF/KNN/SVM，60/20/20 分层划分，RF 98.08% | 既往材料已经完整覆盖同一 v2 与论文；未见本轮实质更新，不重复。 |
| 液压执行器 PHM 论文，DOI [`10.36001/ijphm.2026.v17i1.4337`](https://doi.org/10.36001/ijphm.2026.v17i1.4337) | 有实际故障诊断实验 | 原始数据只指向 GitHub，无法以出版方/作者机构数据发布页闭合版本、许可和文件清单；不纳入。 |
| GD-HDD / TMECH 论文，DOI [`10.1109/TMECH.2026.3699839`](https://doi.org/10.1109/TMECH.2026.3699839) | 有机电健康诊断实验 | 原始入口主要为 GitHub/网盘，许可和可核验版本不足；不纳入。 |

## 交付动作

- 新增主清单条目：`0`
- 实质修正：`0`
- 建议上传批次：`否`
- 主仓修改：`无`

