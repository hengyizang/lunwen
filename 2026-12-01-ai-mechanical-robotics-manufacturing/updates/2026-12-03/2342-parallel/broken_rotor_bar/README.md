# 机电一体化候选：跨负载断条转子诊断的泄漏安全基准

## 纳入建议

建议作为**论文增量**纳入主清单；原始数据集是 2020 年旧数据，应在主清单中与 2026 年新论文分开标明，不能把数据集误记为 2026 年新发布。

### 新论文

- **题名**：*Do Time-Series Foundation Models Generalize Across Load? A Leakage-Safe Current-Signature Benchmark for Broken-Rotor-Bar Diagnosis*
- **作者**：Pedro Henrique Oliveira Silva
- **标识与版本**：arXiv:2611.39203v1；公开记录显示提交时间为 2026-11-29 01:15:42 UTC，arXiv 日列表/外部索引日期为 2026-12-01。没有 DOI；不得把未来期号或索引日期写成正式期刊发布日期。
- **公开入口**：[arXiv 摘要](https://arxiv.org/abs/2611.39203)；[arXiv PDF](https://arxiv.org/pdf/2611.39203)

### 实际 AI 实验

- 任务：由三相感应电机定子电流诊断 0–4 根相邻断条；同时派生 severity、maintenance 与 abstention 问题。
- 对比：约 0.2M 参数 1D-CNN；冻结 MOMENT + 线性头；MOMENT-LoRA + 线性头；Qwen3-0.6B + 文本化频谱/统计描述；MOMENT→Qwen3-0.6B 的 question-conditioned soft-token bridge（冻结和 LoRA 适配版本）。
- 统一输入：各学习模型采用相同的电流 envelope-window 表示，便于控制比较。
- 主要证据：跨负载插值时 recording accuracy 为 CNN 0.82、冻结 MOMENT 0.59、冻结 bridge 0.62、MOMENT-LoRA 线性头 0.79、MOMENT-LoRA bridge 0.82；适配 bridge 相对冻结 bridge 的 recording accuracy 差为 +0.19，95% CI [+0.14,+0.24]，McNemar p<10^-20；适配 bridge 与 CNN 无显著差异。高负载训练→低负载测试时所有方法仅 0.22–0.40 recording accuracy。
- 统计/评估：window 与 recording accuracy、macro-F1、bar-count MAE、ECE、验证集温度缩放、AURC；对重叠窗口使用 recording-level McNemar 和 5,000 次 bootstrap，而不是把窗口当独立样本。
- 物理一致性分析：从 0.5 到 4 N·m，估计 slip 由 0.004 增至 0.039，下边带距基频从 0.5 Hz 增至 4.7 Hz，healthy–four-bar 对比由约 2.4 dB 增至 16.9 dB，说明低负载失败与可观测性下降相关，但论文明确不作完整因果分解。

## 原始数据（旧数据，单列）

- **题名**：*Experimental database for detecting and diagnosing rotor broken bar in a three-phase induction motor*
- **作者**：Aline Elly Treml、Rogério Andrade Flauzino、Marcelo Suetake、Narco Afonso Ravazzoli Maciejewski
- **版本/时间**：IEEE DataPort，2020-09-16；页面更新记录为 2020-09-24。
- **DOI**：[10.21227/fmnm-bn95](https://doi.org/10.21227/fmnm-bn95)
- **访问**：IEEE DataPort 原始入口；公开访问需要免费 IEEE 账号登录。
- **规模与单位**：论文审计后使用 399 个有效 recording；每个原文件约 1,001,000 点、50 kHz，即约 20.02 s。实验设计为 5 种转子状态（健康及 1–4 根相邻断条）×8 个负载（0.5–4.0 N·m）×10 次重复，本应 400 个 recording，实际有效 399 个。信号包含三相电压、三相电流和 5 路加速度/振动；本论文仅使用三相电流。原数据页文字称每次 18 s，与文件点数对应的约 20.02 s 不一致，应同时记录该差异，分析以文件实测为准。
- **许可**：IEEE DataPort 数据按其 Terms of Use 置于 Creative Commons Attribution（CC BY）许可；IEEE/Harvard 数据管理说明均确认须署名。版本号为 CC BY 3.0 US 的判断来自 DataPort 条款说明，但原数据元数据页没有独立的许可字段；交付中应写成“CC BY（DataPort 条款；常被标注为 3.0 US）”，避免把版本号当作数据页明示事实。

## 划分、实验单位与泄漏审计

- **正确实验单位**：recording，而非窗口。作者先把完整 recording 分配到 split，再在各 split 内切窗，并运行自动泄漏检查；因此同一 recording 的重叠窗口不会跨 train/test。
- **跨负载插值**：训练负载 0.5/1.5/2.5/3.5 N·m；测试负载 1/2/3/4 N·m，200 个测试 recording。
- **负载外推**：高负载训练，0.5/1.0 N·m 低负载测试；99 个测试 recording（原始 400 设计中有 1 个无效 recording）。
- **域内**：随机留出完整 recording；公开全文摘要指出 79 个测试 recording。
- **少标签**：仅使用训练 recording 的 10% 标签；仍以完整 recording 为分割单位。
- **残余风险**：MOMENT 预训练语料是否含此公开数据无法排除，存在 foundation-model 预训练污染风险；作者也说明当前只有 1 台电机、MOMENT-LoRA 仅 3 seeds（其他方法 5 seeds）、适配 bridge 只完成 load-interpolation、leave-one-load-out 与经典 slip-aligned MCSA 基线仍在计划中。因此主清单不得把“评估协议已列出”误写成“所有实验已完成”。

## 复现性

- 论文提供明确的四个场景、recording-level 分割原则、自动泄漏检查、指标、seed 数、置信区间与校准流程；原始数据可从 DOI 入口获得。
- 代码状态：论文写明 **available on request**，不是公开仓库；因此只能标记为“部分可复现”，不能标“开箱即复现”。
- 论文还把 leave-one-load-out、slip-aligned 经典 MCSA、bridge-vs-rules、paraphrase consistency、更多 seeds 和第二台电机/数据集明确列为未完成/计划项。

## 再分发决定

本轮**不复制原始数据或代表性子集**：原始入口需要 IEEE 登录，且没有在本轮从出版方入口取得可校验的原文件；仅保留 DOI/官方入口、覆盖范围和许可依据，避免使用非作者镜像代替源文件。若后续以 IEEE 账号合法下载，应对原始 MAT/ZIP 逐文件记录 SHA-256，并以 recording ID 生成只含索引/划分的轻量 manifest，而不是把重叠窗口作为“样本”再分发。

## 核验来源（不使用本地/GitHub作事实来源）

1. [arXiv 论文记录](https://arxiv.org/abs/2611.39203) —— 版本、时间、作者、摘要与实验结论。
2. [arXiv 论文 PDF](https://arxiv.org/pdf/2611.39203) —— 模型、场景、表格、统计检验、限制、数据与代码可得性。
3. [IEEE DataPort 数据 DOI](https://doi.org/10.21227/fmnm-bn95) —— 原始数据持久入口与归属。
4. [MathWorks 官方预测性维护示例](https://www.mathworks.com/help/predmaint/ug/broken-rotor-fault-detection-in-ac-induction-motors-using-vibration-and-electrical-signals.html) —— 明示引用该 DOI、50 kHz 和 2020-09-24 更新记录，用作独立交叉核验。
5. [Harvard Biomedical Data Management 对 IEEE DataPort 的仓储说明](https://datamanagement.hms.harvard.edu/share-publish/data-repositories/ieee-dataport) —— 登录/开放访问与 CC BY 许可政策的独立核验。

