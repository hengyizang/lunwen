# 2026-12-23 06:19 — Enhanced-piFNO crack-front SIF follow-up

**状态：候选研究补充，不进入正式P/D主清单；不新增P/D编号。**

本记录审计 Liao et al., *Multi-source data-driven prediction of crack-front stress intensity factors using Enhanced-piFNO*, Scientific Reports. DOI: 10.1038/s41598-026-75809-1. 出版方标明首次在线发表 2026-10-28（收到 2026-03-30，接受 2026-10-09）；不是2026-12的新论文。

研究提出Enhanced-piFNO，用于复杂裂纹前沿完整应力强度因子（SIF）分布预测。论文分别使用三种数据源，不将其混为一个数据集：
1. 作者自建压气机叶片有限元模拟：Q235钢，约150,000单元，三种载荷路径，Mode I–III；每路径20个裂纹扩展步、每步177个裂纹前沿点。该数据当前不可公开下载。
2. 上海交通大学提供的DIC位移点云反演SIF：约1,750个非均匀三维点/步，步骤1502–1601；按裂纹条件和载荷类型分组划分train/validation/test。原始点云并非该文公开发布。
3. 既有SIFBench公开基准：仅选取部分场景，使用固定8:1:1 train/validation/test；SIFBench数据由其原始来源提供，不是本论文新发布的数据。

AI实验：Enhanced-piFNO与DeepONet（自建模拟和SIFBench）及标准FNO（DIC-derived）比较。DIC分组验证报告Mode I/II的R²分别0.9977/0.9986；在所选SIFBench场景中，b/t=0.5 TT-CC三种载荷的NMAE最低，b/t=0.05 bearing案例的normalized L2 error最低。以上是论文报告值，不代表所有SIFBench场景的全面胜出。

复现边界：公开SIFBench可支持其所选公开基准部分的再评估；作者自建叶片模拟与DIC-derived数据不可公开取得（论文Data Availability称可向通讯作者合理申请），且未发现公开训练代码。因此完整三源实验不能由公开材料独立复现，本条不进入正式主清单。

重要划分与泄漏审计：
- 叶片模拟：前19个裂纹扩展步预测第20步；同一裂纹路径的步序存在强时间相关性，不能把点/步随机拆分。
- DIC：按裂纹条件和载荷类型分组，避免同一条件跨split；但数据采集层面的相机标定、成像与重复试验不确定性不在论文评估范围内。
- SIFBench：论文报告固定8:1:1划分；应沿用官方case/geometry split，不应把同一几何上的多个载荷响应随机分散到训练与测试。
- 三个来源分别训练/评估，没有混合成全局随机划分。

许可：论文为CC BY-NC-ND 4.0；这不自动授予作者新建模拟/DIC数据的再分发权。SIFBench数据许可须遵循其原始发布记录，不能从论文许可推断。没有下载数据、没有提取/清洗子集、没有计算SHA-256。

相关既有记录：Fracture-Bench 已在 PR #325 / P266-D477 登记；本批不重复。该研究与SIFBench不同，不把它们混作一个数据集。

本批仅作为研究补充与复现边界记录，不修改核心索引。
