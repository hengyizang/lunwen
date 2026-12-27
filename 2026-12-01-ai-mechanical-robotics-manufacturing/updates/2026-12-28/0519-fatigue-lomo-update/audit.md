# 多轴疲劳跨材料验证：LOMO审计工件补充

审计日期：2026-12-28（Asia/Shanghai）
关联既有候选审计：PR #307；不新增P/D编号，不改变原始数据许可判断。

## 新发现的独立审计工件
- 标题：Audited leave-one-material-out benchmark of machine-learning models for multiaxial fatigue life prediction: code, predictions and uncertainty intervals
- 作者：Hamdi Kuleyin、Erkan Caner Ozkat
- Zenodo DOI：10.5281/zenodo.22973713
- 版本：v1；Zenodo发布日期2026-09-26
- 归档大小：页面文件清单为708.4 kB（ZIP单文件）；记录还显示该版本数据量30.5 MB，统计口径与压缩文件大小不同，应分别保留。
- 许可：CC BY 4.0。

## 内容与实验复核价值
该工件为论文稿件“Multiaxial fatigue life prediction for untested alloys: a leave-one-material-out machine-learning benchmark”提供代码和逐测试结果。页面说明包括：
- 40个名义合金牌号映射为41个material-condition domains；
- 审计识别12条物理不一致记录；
- 完整分析流水线；
- 每个模型的逐测试LOMO与随机划分预测；
- 每个domain的conformal coverage；
- 各随机seed分数及网络超参数；
- SOURCE_CHECKSUMS.sha256覆盖1170个原始源文件。

注意：这不是新的原始疲劳数据集。Zenodo明确说明底层测量数据来自Chen等人的Materials Cloud数据（DOI 10.24435/materialscloud:ad-xk），本Zenodo记录不再分发原始测量数据。原始数据需从Materials Cloud独立获取；不能把本工件CC BY 4.0许可延伸到上游原始数据。

## 与Seidi & Kaviari (2026)候选论文的关系
Seidi & Kaviari的论文使用同一上游多轴疲劳数据集的筛选子集，按材料类型与载荷类型做样本级随机留出；材料身份会同时出现在训练和测试集合，因此不能声称未见合金泛化。
该Zenodo LOMO工件提供更严格的跨材料评估协议与逐测试结果，可作为该候选研究的独立方法学补充，但在未取得并审读配套稿件全文、核验各LOMO模型指标前，不报告未核实的跨材料性能数值。

## 原始数据版本与口径
- 上游Scientific Data数据描述：Chen et al., 2024-09-19，DOI 10.1038/s41597-024-03862-4，论文报告1167个样本、40种金属、48条加载路径。
- Materials Cloud当前可访问归档版本v2（2024-08-07）页面报告1195点；v3（2024-10-10）页面仍报告1195点。与论文1167样本存在口径/版本差异，不能合并为一个无差别计数。
- 每个疲劳试验数据点对应一条241×2加载历史时序（轴向与切向应力或应变），并有材料属性汇总表。

## 复现与风险
LOMO按material-condition domain留出，较普通随机样本切分更接近未见材料评估；仍需从ZIP核实每个domain定义、seed数、conformal校准集的独立性，以及上游源数据校验文件的比对方式。工件的CC BY 4.0只授权该工件自身；上游测量数据许可在本轮可访问的Materials Cloud记录中仍未明确，故不下载/镜像/再分发上游数据。

## 决定
将其作为既有疲劳候选审计的补充证据；不新增数据编号、不更新正式主清单、不复制原始测量数据。本轮下载该708.4 kB ZIP的尝试失败，故没有提取、清洗、重打包或计算本地SHA-256。

## 一手来源
- Zenodo工件及版本、文件大小、许可、内容范围：https://zenodo.org/records/22973713
- 上游Materials Cloud v2：https://archive.materialscloud.org/record/2024.119
- 上游Materials Cloud v3：https://archive.materialscloud.org/records/bdezc-6ph93
- Scientific Data论文：https://www.nature.com/articles/s41597-024-03862-4
- NLM Dataset Catalog许可索引：https://datasetcatalog.nlm.nih.gov/dataset?q=0003338761
