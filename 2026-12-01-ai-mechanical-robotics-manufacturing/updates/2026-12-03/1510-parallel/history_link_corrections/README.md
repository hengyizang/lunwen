# P03→D04 与 P22→D28 证据门槛独立核查

核查日期：2026-12-03（Asia/Shanghai）
范围：只提出候选修正，不修改核心文件。既有 GitHub/本地文件仅用于定位 `paper_id`、题名和待复核 `dataset_ids`；下述事实全部来自论文全文、出版方或作者/机构数据页。

## 结论

| 外键 | 被指数据对象 | 判定 | 建议 |
|---|---|---|---|
| P03→D04 | AIRoA MoMa 5k | 数据身份可高置信恢复，但**不能作为 P03 的实验数据外键**：论文模型使用独立冻结、成员映射未公开的 15,952 小时/75 任务内部 collection；公开 5,025.1 小时 artifact 来自同一 raw pool 的不同严格筛选且含内部集合冻结后的录制，并非论文实验的固定数据版本 | 清空 P03 的 `dataset_ids`；不要恢复 D04 到主清单。可另列为“公开数据资源/无绑定实验” |
| P22→D28 | Universal Machinery Fault Diagnosis Dataset (UMFDD) v2 | 身份和论文绑定明确，不是 ID 迁移错误；但可访问的一手页面未给出冻结划分、窗口构造、源记录分组、随机种子，且 8.06 GB 压缩包尚未完成内容/上游许可审计 | 暂清空 P22 的 `dataset_ids`；D28 待全文与归档审计补齐后再恢复 |

## P03→D04：AIRoA MoMa 5k

### 身份、时间、版本与访问

- 论文：*AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training*，arXiv:2611.40310v1；官方 arXiv 页面记载 2026-11-30 提交。
- AIRoA 官方发布公告发表于 2026-08-03，并明确写明数据于 2026-07-31 公开。
- 官方数据页：`airoa-org/airoa-moma-5k`，当前公开形式为 LeRobot v3.0，仅包含成功执行；页面同时说明旧 v2.1 原始树。
- 官方规模：1,184,259 个成功 PA episodes、180,905,084 frames、5,025.1 小时（10 Hz）、425,518 个重建 SHT executions、93 个 SHT templates、531 个定义/358 个观察到的 PA labels、1,985 个不同 PA sequences、44 台物理 HSR、5 个场地。当前训练拆分约 4.0 TiB、13,318 个打包文件；v2.1 原始树为 3,552,783 个文件。采集期为 2025-04 至 2026-01。
- 许可：官方自定义 `airoa-public-dataset-terms`。研究/开发用途；禁止商业转售，也禁止向第三方再分发数据集、衍生数据集或衍生模型。因此本候选包不下载或再分发样本。

### 实际 AI 实验核对

论文的 VLA 持续预训练不是在公开 5,025.1 小时 artifact 上完成，而是在独立冻结、成员映射未公开的内部 training collection 上完成：15,952 小时、75 个任务。公开 artifact 与其来自同一 raw pool，但应用不同严格筛选并包含内部 collection 冻结后的录制；论文没有给 episode 对照，不能假设二者零重合，也不能把公开 artifact 当作论文实验版本。训练描述为 250k updates、batch size 2048、64×H200；视觉编码器 LoRA rank 16，Gemma-2B 语言骨干冻结。

实机验证报告：

- Direct FT：35/42，83.3%；
- CPT→FT：60/70，85.7%；
- 覆盖五个任务中的 14 个 PA。

但两组预算不同：Direct FT 200k updates、每 PA 3 次试验；CPT→FT 50k updates、每 PA 5 次试验。论文也明确将其描述为非严格受控比较。该指标不能归因于公开 5k 数据。

### 划分与泄漏风险

- 官方公开页只给 `train`，未给冻结 train/validation/test。
- 同一 SHT 的 PA 片段必须按 execution UUID 成组划分，否则相邻片段会跨集合泄漏。
- 只有约 2.6% 记录是完整链；数据仅含成功执行。
- 最大两个站点约占 60.7% 与 30.6%；论文未报告公开 5k 上的 held-out-site 实验。

### 判定

D04 的历史对象几乎确定就是 AIRoA MoMa 5k，但 P03→D04 的实验归属错误。按“主清单数据条目必须绑定可核对的实际 AI 实验”的规则，应该解绑，而不是把 D04 恢复进主清单。

## P22→D28：UMFDD v2

### 身份、时间、版本与访问

- 论文：*A Semi-Self-Supervised framework for universal Multi-Domain Machinery fault diagnosis via unit normalized Selective Embedding and Cross-Domain contrastive Alignment*；出版方 DOI `10.1016/j.ymssp.2026.115269`。
- Mendeley Data 官方 v2：*Universal Machinery Fault Diagnosis Dataset (UMFDD)*，2026-11-23 发布，DOI `10.17632/3bz24t6tf4.2`，CC BY 4.0。
- v1 于 2026-04-02 发布，DOI `10.17632/3bz24t6tf4.1`；因此应明确采用 v2，而不能只写“2026 数据集”。
- 官方归档：`universal_machinery_datasets.zip`，8.06 GB；统一四类：健康、轴承故障、齿轮箱故障、感应电机故障。
- Mendeley 相关论文链接的 PII 为 `S0888327026014263`，对应上述 P22，故 D28 身份及论文绑定明确，并非 ID 迁移错误。

### 实际 AI 实验核对

出版元数据摘要说明框架包含 UNSE、CDCA 与 masked signal modeling；使用七个公开数据集。汇总规模约 457M 单通道样本、913M 双通道样本、四类。100% 微调标签时准确率为 97.60%±0.74；25% 标签时与最强全标注基线相当。

Mendeley 页面列出的上游来源包括 CWRU、UOEMD、UORED、HUST、IM-VACD 和 multi-mode gearbox dataset，但页面可见清单只有六项，与论文摘要的“七个公开数据集”存在待全文消解的计数差异。

### 划分、许可与泄漏阻断项

当前可访问的一手页面未暴露以下复现实验要件：

1. 冻结的 train/validation/test manifest；
2. 窗长、步长、重叠率与归一化顺序；
3. 是否按原始记录/机器/工况分组后再切分；
4. 随机种子和各标签比例的完整结果；
5. 压缩包内部文件清单、文件级校验和及各上游数据的再许可链。

机械故障诊断常把同一长记录切成高度重叠窗口。若窗口级随机切分，同一原始记录的邻近窗口可能同时进入训练与测试，97.60% 不能解释为跨机器或跨机构泛化。8.06 GB 压缩包未完成上述审计，因此本包不提取或再分发样本。

### 判定

D28 应指 UMFDD v2，且与 P22 绑定关系由官方数据页直接确认；不是 ID 迁移错误。然而严格主清单要求的划分和泄漏核查尚不可完成，因此建议先解绑 P22，待获取全文方法/补充材料并审核归档后再恢复 D28。

## 建议补丁

见 `suggested_papers_patch.csv`。这是语义建议，不是对核心 CSV 的直接修改。

## 一手来源

见 `source_manifest.csv`。URL 均为论文、出版方、作者或机构的原始入口；没有把 GitHub 或本地材料列为事实证据。
