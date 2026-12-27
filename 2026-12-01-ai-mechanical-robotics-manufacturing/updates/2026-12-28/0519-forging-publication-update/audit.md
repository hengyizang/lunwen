# Open-die cold forging：出版状态与数据复核补充

审计日期：2026-12-28（Asia/Shanghai）
关联候选：PR #391；不新增P/D编号，不重复建立候选记录。

## 出版状态修正
- 论文：John S. Weeks, Ahmet B. Coksaygili, Aaron P. Stebner, “Machine Learning Surrogate Model-Based Optimization of Multi-Hit Sequences in Open-Die Cold Forging”.
- 出版方 DOI：10.1007/s40192-026-00492-z。
- 本轮Zenodo官方记录已明确标注该论文发表于 *Integrating Materials and Manufacturing Innovation*（2026）；不再沿用早期“submitted for publication”的旧描述。
- 数据记录：10.5281/zenodo.21272165，v1，Zenodo发布日期2026-07-20。论文在线日期与数据版本日期必须分别记录。

## 可核对的AI实验
神经网络代理模型逼近带应变率相关弹塑性本构的ABAQUS有限元锻造仿真；目标包括表面位移和最大主应力。Zenodo官方记录报告：
- 表面位移平均L2误差：3 μm；
- 最大主应力MAE：6 MPa；
- 相对有限元仿真报告约3000×计算成本降低；
- 遗传算法优化100–150击的长序列；
- 相比短视野MPC序列，在最终几何相近时峰值应力降低17%–32%。

这属于FE仿真代理建模及算法优化证据，不是独立实物锻造试验的成功率或现场产线部署。

## 数据版本、规模与许可
Zenodo v1记录列出37个文件、合计37.5 GB：ABAQUS模型、GA迭代数据、应力数据、MPC数据、随机/结构化种子数据、代理模型、脚本及README。文件大小约737.3 MB至7.1 GB。Zenodo记录列出CC BY 4.0与MIT两种许可；必须按文件类型分别保留归属与许可证，不将代码许可套用到数据，或反之。

页面给出逐文件MD5，但本轮未能下载README或归档，未自行计算SHA-256、未提取或清洗子集。不能将Zenodo MD5称作本地校验和。

## 复现与泄漏风险
本轮可核验的公开记录足以确认任务、模型类别、关键指标和归档规模；但尚未从README/脚本独立核实训练/测试切分是否按几何、初始坯料、FE轨迹、GA种子和迭代轮次隔离。随机行切分可能令同一锻造轨迹的相邻状态进入不同集合。还需核实GA优化出的候选是否经高保真FE重新评估，及网格、本构、边界条件和收敛标准。

复现实验需下载37.5 GB归档，并可能需要ABAQUS兼容环境/许可。当前结论：公开可复现工件充足但本轮未完成独立重跑；维持候选，不宣称已复现。

## 一手来源
- 出版方DOI：https://doi.org/10.1007/s40192-026-00492-z
- Zenodo v1记录及文件清单：https://zenodo.org/records/21272165
- NLM Dataset Catalog元数据：https://datasetcatalog.nlm.nih.gov/dataset?q=0003181285
