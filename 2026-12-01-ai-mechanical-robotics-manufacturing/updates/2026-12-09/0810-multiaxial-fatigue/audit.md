# 2026-12-09 08:10 — 多轴疲劳寿命AI实验审计

## 纳入决定
- 新增 D247：Chen et al., *A deep learning dataset for metal multiaxial fatigue life prediction*，Materials Cloud官方归档。
- 新增 P236：Seidi & Kaviari, *Artificial intelligence-driven physics-informed feature engineering for multiaxial fatigue life prediction of metallic materials with Bayesian optimization*，Springer 2026。
- 这是旧数据配新论文：数据首次版本为2024年，P236出版方版本记录日期为2026-06-24。未把数据发布日期与论文日期合并。

## 一手来源与可核验字段
1. Springer全文：https://link.springer.com/article/10.1186/s40323-026-00334-9
   - DOI: 10.1186/s40323-026-00334-9
   - Published / Version of Record: 2026-06-24
   - 模型：LSBoost、XGBoost、Deep Forest；36个物理特征；Gaussian-process Bayesian optimization。
   - 最终建模数据589条，25种材料；XGBoost测试R² 0.9357、Pearson R 0.9681、RMSE 0.2351 log10 cycles；LSBoost测试R² 0.9225、RMSE 0.2580；Deep Forest测试R² 0.8967、RMSE 0.2978。
2. Materials Cloud当前归档：https://archive.materialscloud.org/records/bdezc-6ph93
   - 当前页面显示v3，发布日期2024-10-10，1195条数据点，40种材料，48条加载路径；压缩包约1.8 MiB。
   - P236实际引用版本化DOI 10.24435/materialscloud:ad-xk（v2，2024-08-07）；不能把v3的1195条说成P236训练条数。
   - 数据页显示Open，但没有看到明确的CC许可证。故仅保留官方入口，不镜像、不提取、不再分发。
3. 2024数据描述论文：https://www.nature.com/articles/s41597-024-03862-4
   - DOI 10.1038/s41597-024-03862-4；首次发表2024-09-19；40种材料、1167样本、48加载路径。数据源为36篇文献及其他公开文献/报告，样本不是单一实验室同一批试件。

## 清洗口径与审计
P236方法部分明确：
- 1167原始记录；
- 814条双轴加载路径（剔除353条缺失路径/单轴或无效记录）；
- 798条（再剔除16条缺失值）；
- 642条（过滤非正弦或不规则加载）；
- 589条（只保留样本数至少10的25种材料）。
摘要和正文均以最终589条/25材料作模型实验口径。论文在数据准备段先提到1167条和82 unique material types，与源数据描述的40种材料不一致；正文最终保留25种。此处保留原文口径，不擅自调和，作为元数据/分类映射疑点。

## 划分与泄漏风险
- 外层80/20按“材料类型×加载类型”分层随机划分，471 train / 118 test。
- 内层训练集重复3-fold CV、10次重复；特征筛选仅在训练子集上完成，测试集未参与调参。
- 但该协议不是leave-one-material-out：材料类型被刻意分层到训练与测试两侧，无法证明对未见合金的泛化。
- 数据从36篇文献汇编，论文未报告按来源论文、实验室、试验机或原始campaign分组；同源试验条件/材料记录跨train/test的相关性风险仍存在。
- runout标志是试验结果信息；用于回顾性数据库分析可以解释，但前瞻设计时不可预知。作者给出的无runout配置XGBoost R²=0.5504应作为更接近部署的指标。
- 仅恒幅正弦多轴加载；作者承认随机/变幅/非正弦载荷不在适用范围。残差左偏，存在危险的寿命过估风险。

## 复现与再分发
- Springer论文采用CC BY 4.0，补充材料含研究使用的S1数据表。
- 底层Materials Cloud记录页面未见明确数据许可证。虽然页面标记Open且可下载，不等于允许镜像或再分发；本轮未下载原始压缩包、未抽取样本、未计算本地SHA-256。
- 原始数据包含来自多篇文献的汇编数据；即使数据整理者授权，仍需核对源文献/第三方材料权利后才能再分发。
- 官方入口保留：https://archive.materialscloud.org/records/bdezc-6ph93

## 本轮不纳入的近邻候选
- FineART已在仓库D241/P228登记，本轮仅做重复核重，不重复编号。
- ABC-130K虽有3,553小时/134,806 episodes及DiT/VLA实验，但本轮未取得可核验的正式作者身份/稳定许可与数据版本证据，暂不登记。
- GD-HDD已发现真实机器人谐波减速器多模态数据，但出版方摘要未展示与公开版本绑定的具体AI模型训练/测试表；且当前官方README给出CC BY-NC 4.0，不能作为可商业再分发数据，暂不新增。
- CrackMNIST DIC数据为真实疲劳裂纹位移场并有固定split，但数据描述论文只展示技术验证/基线脚本，尚未核实足够量化的原创AI benchmark，暂缓。

## 校验
本轮未下载数据文件，因此没有本地SHA-256。只核验来源页面、DOI、版本、样本单位、实验结果与划分协议。