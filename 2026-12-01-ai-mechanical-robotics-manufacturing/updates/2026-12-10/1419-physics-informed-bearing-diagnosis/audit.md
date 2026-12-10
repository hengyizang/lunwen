# P243 — Physics-informed envelope-order features for few-label bearing diagnosis

审计日期：2026-12-10（Asia/Shanghai）
正式论文：Weiwei Zhang, Can Yang, “Effectiveness of Physics-Informed Representations and Sample Relation Modeling in Few-Label Machinery Fault Diagnosis,” Sensors 2026, 26(23), 7643.
DOI: https://doi.org/10.3390/s26237643
出版方全文：https://www.mdpi.com/1424-8220/26/23/7643
出版方标注首次发表：2026-12-03。不要把卷期编号或其他数据库收录日期当作首次公开日期。

## 主要AI实验
- 主干：1D residual CNN + global average pooling + linear softmax classifier；输入对照为原始时域窗口与高频包络阶次谱（5–10 kHz、256 bins、orders 0–20）。
- PU：三分类（healthy / outer-race / inner-race），few-label预算为每类4个有标签bearing；每个split训练12 labelled + 7 unlabeled bearings，验证5 bearings、测试5 bearings；5 splits、每种输入5 seeds。
- CWRU：固定二分类；MFPT：三分类；两者作为fully-labelled boundary experiments，不等同于PU few-label设置。
- 主文报告：PU Macro-F1 Time-S 0.5241±0.1662 vs envelope 0.7693±0.1886（+0.2453）；CWRU 0.6095±0.2861 vs 0.9086±0.1721（+0.2990）；MFPT 1.0000±0.0000 vs 0.9477±0.0783（-0.0523）。这些是validation-based development结果，不能统称为独立测试集成绩。
- 冻结PU split-specific checkpoint：5个留出bearing中4个正确，instance Macro-F1 0.7778、balanced accuracy 0.8333；这是小样本点估计，且bearing身份可在其他development splits出现。
- 关系学习审计：候选关系31/43同类（72.1%）；关系-free/nearest-neighbor Macro-F1均0.7489，shuffled关系降至0.6403；unseen-node relation ROC-AUC 0.6577。作者最终关闭relation loss，保留包络阶次分类器。不能把relation module描述为带来性能提升。
- 跨域补充：JNU四种转速迁移；CWRU跨工况；SEU复合工况。CWRU Source-Only balanced accuracy 0.7621，PIUDA 0.5779（差-0.1842，95% CI [-0.2417,-0.1242], p=0.000615）。

## 数据、版本与可复现性
- 论文使用历史公开数据，不是新数据集：Paderborn University Bearing DataCenter（PU）、CWRU、MFPT、JNU、SEU。
- 官方Data Availability Statement链接：PU https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download ; CWRU https://engineering.case.edu/bearingdatacenter/download-data-file ; MFPT https://www.mfpt.org/fault-data-sets/（当前重定向至MFPT Society信息页）；JNU和SEU论文所列链接为GitHub镜像，本项目不将其作为选题/事实证据或再分发依据。
- Paderborn官方基准已在本库D242登记；其余来源保留上游入口，不在本批创建重复数据记录。
- 论文将机械实例/原始记录先划分，再切窗；PU按bearing identity隔离，CWRU/MFPT按original record隔离。每个非重叠窗口65,536 samples。PU各split 12 labelled+7 unlabeled training bearings、5 validation、5 test bearings。工况可能跨分区共享，因此不是condition-held-out。
- CWRU/MFPT只有原始记录级隔离，作者明确不将其解释为独立物理bearing身份泛化。
- 110 main representation runs：PU每种输入25 runs，CWRU/MFPT每种输入各15 runs。AdamW lr=0.001，batch size PU/CWRU/MFPT为64/64/32，epoch ceiling 8、patience 3；checkpoint按validation instance/group Macro-F1选择。
- 原始数据许可证须按各上游源分别核验；论文开放许可不自动赋予底层数据再分发权。本批不下载、不镜像原始信号、不生成SHA-256。

## 风险与解释
1. PU holdout是bearing identity holdout，但工况可共享；不能称为未见工况测试。
2. CWRU/MFPT是record-disjoint，不是可证明的跨物理bearing测试。
3. PU冻结holdout仅5 bearings，单个预测就改变20个百分点的bearing accuracy。
4. Envelope-order收益并非普遍：MFPT上time-domain更好。
5. 关系学习没有带来额外增益，错误关系会负迁移。
6. JNU/SEU辅助实验不能替代主研究的统一、预注册held-out协议。
7. 训练/验证/测试应以bearing或原始record为组，不能随机拆分高度相关窗口。

## 证据
- 出版方全文及发布日期、摘要、DOI：见sources.md。
- 具体协议、架构、数据来源和指标均来自出版方全文表格及正文，不依赖GitHub或本地资料作科学事实来源。
