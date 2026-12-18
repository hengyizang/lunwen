# P303 / D505 — Interpretable ML for welded-joint fatigue life: cross-study validation

审计日期：2026-12-18（Asia/Shanghai）

## 论文与日期
Khan, M. F., Tiwari, S., Park, N. et al., “Interpretable machine learning for fatigue life prediction of welded joints: cross-study generalization and materials effects,” *Scientific Reports* (2026), DOI: https://doi.org/10.1038/s41598-026-82210-5.

出版方明确：Received 2026-09-18；Accepted 2026-11-20；Published online 2026-12-17。以首次在线日期为论文发布日期。

## 数据：D505
出版方Supplementary Information提供ZIP、DOCX及XLSX三个附件；XLSX是论文使用的整理数据表。论文报告的计数口径必须分开保留：
- 45,315 S–N observations；
- 5,797 parameter records；
- 清洗后用于ML分析的12,982 records；
- 来源覆盖1,502 publications。

这几个数字不是同一统计单位，不能相加，也不能将12,982误写成独立试样数。当前未确认XLSX逐行是否一行对应一个试验、S–N observation或整理后的参数组合；复现时应以附件字段定义为准。数据版本记为“Scientific Reports Supplementary Information，随2026-12-17在线论文发布”，未见独立DOI或独立版本号。

官方入口：https://www.nature.com/articles/s41598-026-82210-5
DOI：https://doi.org/10.1038/s41598-026-82210-5

许可：文章页面标示CC BY-NC-ND 4.0。允许非商业分享原件并要求署名，但不允许传播改编材料；本仓库仅记录官方入口，不复制或改写XLSX，不生成衍生再分发子集。若补充材料中有单独第三方权利声明，应以其优先。

## 实际AI实验
作者比较Random Forest (RF)、Gradient Boosting (GB)与Multilayer Perceptron (MLP)，以焊接接头S–N数据预测疲劳寿命，并使用SHAP分析特征影响。

常规随机train/test split：MLP test R² = 0.7154；RF R² = 0.7013；GB R² = 0.6847。

按publication分组的5-fold cross-validation：RF R² = 0.4302 ± 0.0674；GB R² = 0.4285 ± 0.0549。

publication-wise folds对RF与GB相同。随机拆分相较publication-wise结果显著偏高，说明同一论文/试验研究内的相关观测若分散到训练与测试，会夸大跨研究泛化能力。应将publication作为分组单位；同一焊接批次、材料炉批、试样系列若能从补充字段识别，还应做更严格的group holdout。SHAP识别应力范围、试样厚度、屈服强度与载荷比为重要特征。

## 质量与复现限制
1. 本轮核实到出版方提供XLSX附件，但未下载附件字节，因此没有报告文件大小、SHA-256或本地提取结果。
2. 未找到独立数据DOI、冻结的外部数据版本或公开训练代码/环境锁定文件；附件随论文版本是当前可追溯工件。
3. 45,315、5,797和12,982为不同口径；在未检查XLSX列定义前不能将其视为独立物理试样数。
4. 随机切分R²约0.70不应作为跨论文泛化性能。publication-wise CV约0.43更有参考价值，但仍不是leave-one-material-out、leave-one-welding-process-out或外部实验室测试。
5. 论文使用汇编文献数据，跨研究单位、应力定义、材料测试标准与runout处理的异质性可能残留；应保留来源publication ID并在后续复现中进行来源分组。
6. 未声称模型在真实生产线部署，也不将S–N数据库结果等同于结构件寿命认证。

## 准入结论
纳入论文主清单P303；纳入可访问的补充数据记录D505，但标记为“论文补充材料、CC BY-NC-ND 4.0、不可改编再分发”。不复制数据文件。
