# 航空柱塞泵候选独立审计

## 结论

**建议状态：有价值但仅可条件收录；在拿到并核对 AI 论文方法表、精确划分和基线表前，不应作为“已完整复现核验”的主清单条目。**

候选满足“公开原始数据 + 可核对 AI 任务/主结果”的基本门槛，但公开可检索的出版方内容只足以核对模型、任务、主指标及“strict chronological/sequence-based split”声明；精确 split 比例、窗口/stride、样本数、基线表和训练代码仍未从可访问的出版方全文核到。更重要的是，完整 ZIP 的流式审计发现了会直接影响 99.60% 结论解释的类别相关采样协议差异、两条通道截断、单位矛盾和单泵/少 run 边界。

## 可核对来源与日期

- 数据：Mendeley Data，[10.17632/xw8gjjk9km.1](https://doi.org/10.17632/xw8gjjk9km.1)，版本 1；Mendeley API 给出的首次发布日期为 **2025-10-11 10:43:30.279 UTC**，许可 **CC BY 4.0**。
- 数据论文：Wang, Ma, Fu, “Multi-mode fault dataset for aviation piston pump based on standard test procedure”，[10.1016/j.dib.2025.112336](https://doi.org/10.1016/j.dib.2025.112336)。[PMC 全文](https://pmc.ncbi.nlm.nih.gov/articles/PMC12769818/)明确显示 2025-12-03 首次电子公开；2026-02 是卷期月，不能替代首次公开日。文章许可为 CC BY-NC 4.0。
- AI 论文：Ogaili et al., “Multimodal Sensor Data Fusion for Hydraulic Piston Pump Fault Diagnosis Using a Spectrographic Residual Attention Network”，[10.1016/j.rineng.2026.111655](https://doi.org/10.1016/j.rineng.2026.111655)，PII `S2590123026026782`，CC BY 4.0。
- AI 论文日期：Crossref 的 DOI `created` 为 **2026-06-30T20:48:10Z**；Unpaywall 的 VOR OA 日期和 Scilit 的出版日也为 2026-06-30。Crossref 只给 `published-print/published = 2026-12`（卷 32），没有 `published-online`。因此本清单应写“**最迟 2026-06-30 已公开；2026-12 为卷期月**”，不能把 12 月卷期误当首次公开。

原始证据快照见 `sources/`；Mendeley API、Crossref、OpenAlex、Unpaywall 和 PMC BioC JSON 均已保留。

## AI 实验（已核到与未核到）

已核到的出版方事实：

- 任务：四分类——健康、调节阀磨损、伺服活塞磨损、斜盘轴承衬套磨损。
- 输入与表示：同步压力、振动信号转换为 2D STFT RGB 谱图。
- 模型：`Res-MSCNN-SE-BiLSTM`，包含 SE 通道重标定、并行多尺度残差卷积和 BiLSTM。
- 公开摘要主结果：accuracy **99.60%**、Macro G-mean **99.73%**、AUC **0.9999**。
- 出版方摘要/Highlights 声称采用 strict chronological / sequence-based train-test split，以避免 sliding-window leakage。

当前仍不能从可访问的一手全文核定：

- train/validation/test 的精确比例与各类样本数；
- 窗长、stride/重叠率，是否先 split 后 window，边界是否留 gap/buffer；
- 是否按独立 CSV recording/run 分组；
- 归一化/STFT 参数是否只在训练集拟合；
- 基线名称及每项精确结果、随机种子、重复次数、置信区间；
- 训练代码、锁定依赖和可直接运行配置。

因此不得把摘要的“strict”自动解释为 run-level 或 pump-level 独立泛化。

## 完整 ZIP 流式审计

官方文件：`Experimental Data for Aviation Piston Pumps Processed_Retaining Valid Segments.zip`

- 压缩包：196,394,316 B；SHA-256 `65499ab3d3fb79c012cb3792024105290d6860d773778c9028b02e93c68ab8d9`，与 Mendeley API 一致。
- `zipfile.testzip()`：PASS；11 个 CSV；未压缩 CSV 合计 803,579,005 B。
- 总物理行数 8,881,597（含 11 个表头）；数据行 8,881,586。
- 每 CSV 22 列，按 11 组 `(timestamp, value)` 交错；全文件最大列数均为 22。
- 状态/run：健康 2；调节阀磨损 3；伺服活塞磨损 3；斜盘轴承衬套磨损 3。
- 精确逐文件行数、字节、CRC32、解压后 CSV SHA-256 在 `inventory.csv` / `inventory.json`。
- 每个 run×通道的非空样本数、首末时刻、时间步推断频率在 `signal_profile.csv`。

### 关键异常

1. **强烈表明触发 Excel 行上限。** 调节阀磨损 run 2、run 3 的 control-port pressure 恰为 1,048,575 个值（Excel 单工作表扣除表头后的数据行上限），都停在 524.287 s；同文件其他 1 kHz 通道分别持续到 549.149 s、594.599 s。这一精确边界和文章“stored in Excel”的说明共同强烈支持导出截断判断；后段缺失不能当成正常同步终止。
2. **类别相关采样协议。** 两个健康 run 的 output pressure 为约 3 kHz、inlet pressure 为 100 Hz；九个故障 run 的 output pressure 为 1 kHz、inlet pressure 为 1 kHz。数据论文 Table 2 统一写 output pressure 1 kHz、inlet pressure 100 Hz。若模型使用这些压力通道且未做严格统一重采样/带宽控制，模型可能利用采集链路而非故障物理特征。
3. **温度字段缺失。** 仓库描述和数据论文文字多次列出 temperature，但 11 个 CSV 的 11 个信号对中没有温度。
4. **单位不一致。** `swashplate bearing bush/2.csv` 的原始表头明确写 vibration `m/s2`、flow `L/h`；数据论文 Table 1 写 `g` 和 `L/min`。其他十个 CSV 的英文通用表头不带单位。代表子集只保留原值和原始表头，不做未经证明的换算。
5. **记录时长不等于 110 s。** 按时间列，11 个记录约 252.0–594.6 s；数据论文所述一次标准流程为 110 s。可能包含重复流程/拼接的有效段，但没有 run 级分段元数据。

## 划分与泄漏判断

“sequence-based split”有两层不同含义：

- 若在原始时间流上先按时间切开，再在每个 split 内独立滑窗，并丢弃至少一个窗口宽度的边界，则可以避免**同一原始样本或重叠窗口**同时进入 train/test。
- 即便如此，只要切分发生在同一 CSV recording 内，train/test 仍来自同一台泵、同一人为磨损部件、同一采集链、同一标准工况程序，边界两侧还是强自相关邻域。这不是独立 run 泛化，更不是跨泵泛化。

目前可访问的一手摘要没有给 split 比例、window/stride、边界 gap，也没有写 grouped-by-run。故不能确认是否彻底排除了相邻窗口跨界；只能确认作者声称使用 chronological split。

实验单位应按 **recording/run** 计，而不是把 8.88M 行或大量重叠窗口当独立样本。数据有 11 run，类别 run 数为 2/3/3/3。健康类只有 2 run，无法在三路 train/validation/test 中都提供独立健康 run。论文和数据文章均没有证明多台实体泵；在外推层面应视为单泵或泵数量未知，不能声称跨设备泛化。

## 可再分发代表子集

- `representative_subset_long.csv`：每个 CSV、每个信号通道的首 3/末 3 个非空观测，规范成长表；共 726 行。保留原始表头、原始值、源行号、状态和 run，不进行有争议的单位换算。
- `representative_subset.csv.gz`：每个 CSV 的前/后原始行小样，用于验证异步列尾空值与表结构。
- 数据子集依据 Mendeley 数据记录的 CC BY 4.0 合法再分发。归属：Jiming Ma / “Experimental Data for Aviation Piston Pumps”，DOI 10.17632/xw8gjjk9km.1。子集为审计生成的抽样与格式转换，未获原作者背书。

## 可复现性边界

数据获取和本次审计可复现：固定版本 DOI、官方 ZIP、官方大小与 SHA-256、逐 CSV SHA-256、流式脚本都已保存。AI 结果当前不满足完整可复现实验要求：数据虽公开，但未核到代码仓库、环境锁、精确 preprocessing/window/split 和基线配置。若主清单要求“可直接重跑论文结果”，本候选暂不合格；若允许“有真实 AI 实验但复现等级受限”，可条件收录并明确上述缺口与高风险。

## 文件说明

- `audit_summary.json`：可机读结论与风险。
- `audit_zip.py`：完整 ZIP 流式校验、逐文件行数/列数/哈希及原始小样提取。
- `profile_signals.py`：异步通道计数、时间范围、频率推断及规范化长表子集。
- `inventory.csv`, `inventory.json`：逐 CSV 文件清单。
- `signal_profile.csv`：121 个 run×channel 轮廓。
- `representative_subset_long.csv`, `representative_subset.csv.gz`：合法代表子集。
- `sources/`：一手元数据与全文结构化快照。
- `SHA256SUMS`：本整合包文件校验和（不含自身）。
