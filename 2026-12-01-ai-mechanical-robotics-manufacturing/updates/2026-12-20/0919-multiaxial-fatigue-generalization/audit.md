# AI × 机械：多轴疲劳跨材料泛化审计（2026-12-20）

## 结论
本记录为候选审计，不进入正式P/D主清单：论文有可核验AI实验且原始疲劳数据可访问，但Materials Cloud数据记录页面未显示明确的数据再分发许可；不得从论文开放许可推定数据许可。此项不分配P/D编号。

## 新论文
Ebrahim Seidi、Farnaz Kaviari, “Artificial intelligence-driven physics-informed feature engineering for multiaxial fatigue life prediction of metallic materials with Bayesian optimization”, *Advanced Modeling and Simulation in Engineering Sciences*, 2026-06-24, DOI: 10.1186/s40323-026-00334-9.
出版方：https://link.springer.com/article/10.1186/s40323-026-00334-9

## 实际AI实验
- 任务：由多轴恒幅载荷历史与材料性能预测 log10(Nf)。
- 模型：LSBoost、XGBoost、Deep Forest；36个物理特征；Bayesian optimization。
- 作者所述源数据初始1167项；过滤无效/单轴记录353项、缺失记录16项、非正弦记录156项后得到642项；排除少于10条的材料后，最终589项、25种材料。
- 80/20分层随机留出：471 train、118 test；分层因子为material type × loading type；特征选择仅在训练集进行；训练内重复3-fold CV、10次重复。
- 测试集：XGBoost R²=0.9357、RMSE=0.2351 log10 cycles；LSBoost R²=0.9225、RMSE=0.2580。
- 复现细节：每条加载路径为241×2（轴向、剪切）序列；原始数据含材料性能、加载路径和失效循环数。论文说明Bayesian优化固定随机初始化，但需要取得作者完整代码/参数配置才能做到严格复现。

## 数据来源、版本与单位
- 原始数据：Chen et al., “A deep learning dataset for metal multiaxial fatigue life prediction”, *Scientific Data*, 2024-09-19, DOI: 10.1038/s41597-024-03862-4。
- Materials Cloud官方记录：https://doi.org/10.24435/materialscloud:ad-xk
- 当前官方归档页面标注v2、2024-08-07，页面描述40种金属、1195个数据点、48种加载路径；Scientific Data论文正文则报告1167个样本。该1195/1167口径差异必须保留，不能将其视为相同冻结版本。
- 数据结构：单次疲劳试验/数据点；每条路径241个离散时间步、2个通道（轴向与剪切）；CSV路径文件及汇总材料属性表。
- 许可：本次可访问的Materials Cloud记录未明确显示CC许可。状态记为“许可未核实”，不下载镜像、不再分发、不纳入正式主清单。论文开放获取许可不自动覆盖其引用的数据。

## 泛化与泄漏审计
- 外层随机分层使25种材料均可能同时出现在train/test；这验证的是已见材料内的样本泛化，不是对未见合金的跨材料泛化。
- 论文摘要中的“generalization”不应被解读为leave-one-material-out。
- 多篇原始文献被汇总到同一数据库；同源研究/材料批次可能相关。更严格的复现应按原始出版物、合金牌号或material-condition domain分组，并另做leave-one-material-out。
- 同一加载路径文件对应单次试验；禁止把241个时间步展开后随机拆分。
- 物理特征中材料强度参数和目标寿命均来自同一材料文献数据，部署时必须确认这些材料属性在预测时可获得，避免标签/后验信息渗入。

## 相关的独立审计工件（不是同一篇论文）
Zenodo 10.5281/zenodo.22973713，v1，2026-09-26，708.4 kB，CC BY 4.0。它提供40个名义合金到41个material-condition domains的审计映射、12条物理不一致记录、代码、逐测试预测、LOMO与随机划分结果、conformal coverage、seed分数及超参数。它明确不再分发Chen原始测量数据，需从Materials Cloud另行取得；来源文件校验清单覆盖1170个文件。该工件可作为跨材料验证协议参考，但不能把其CC BY 4.0许可扩展到原始测量数据。

## 决定
候选观察；不分配P/D编号、不镜像原始数据、不计算本地哈希。若Materials Cloud记录明确许可，或作者补充了可公开再分发许可与固定数据版本，再评估正式准入。
