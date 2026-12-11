# P256 — Machine learning condition monitoring systems for rotating machinery

核查日期：2026-12-11（Asia/Shanghai）

## 结论
新增论文 P256。本文满足“有实际AI实验”的准入条件；但其原始数据不是直接下载型开放数据，而是作者承诺无不当限制地按请求提供。因此不创建独立数据集编号，不镜像、不再分发原始波形。

## 一手论文信息
- Mahazani, Muhamad Mursyied; Oktaviadri, Muchamad; Mat Yahya, Nafrizuan; Ahmad Razlan Yusoff, A.
- *Machine learning condition monitoring systems for rotating machinery fault detection*
- Frontiers in Mechanical Engineering，2026-11-12 首次发表（不是卷期推算日期）
- DOI: 10.3389/fmech.2026.1979480
- https://doi.org/10.3389/fmech.2026.1979480

## 实验与数据
- 台架：0.37 kW 三相感应电机、20 mm钢轴、6204 ZZ轴承；无外部负载，记录转速约1300 rpm（21.7 Hz）。
- 传感：电机壳体压电加速度计 + 轴承座三轴MEMS加速度计；采样率25.6 kHz。
- 状态：健康基线，以及轴承污染、质量不平衡、轴错位三类故障各三个严重程度，共10种状态。
- 独立实验单位：3次装配重复 × 10种状态 = 30条完整记录。论文另切出3,570个重叠的一秒窗口；窗口不是独立实验数。
- 每窗口提取60个描述符，筛至18个特征。
- 六类分类器：KNN、MLP、RBF-SVM、Random Forest、Gradient-Boosted Trees、1D CNN（raw spectra）。
- 严重程度回归：对污染质量、不平衡质量、轴错位偏移量建模。
- 部署：gradient-boosted trees，ThingsBoard dashboard；论文报告单窗口11.3 ms（完整pipeline），端到端中位延迟约1.4 s。

## 结果
- Gradient-boosted trees：窗口级准确率98.9% ± 0.4，macro-F1 0.988 ± 0.003，MCC 0.985；按窗口多数票，30/30完整记录分类正确。
- 1D CNN：平均准确率99.1% ± 0.6；与GBDT差异未作统计检验，作者未声称显著优越。
- RF 98.6%；SVM 97.3%；MLP 96.9%；KNN 94.2%。
- 严重程度：轴承污染质量MAE 0.31 g（三级间距2 g）；不平衡质量MAE 1.8 g（间距10 g）；错位偏移MAE 0.19 mm（间距2 mm）。只覆盖三个离散等级，不是连续寿命预测。

## 划分与泄漏审计
- 外层三折 leave-one-replication-out；每折按完整装配重复留出10条记录（覆盖所有状态），在切窗前划分，防止相邻重叠窗口跨训练/测试。
- 标准化、ANOVA排序、RFE和超参数搜索均在外层训练数据内执行。
- 限制：每个外层训练集仅有两次replication，内层分组无法完全按replication隔离；作者明确承认内层特征/超参数选择可能利用replication特征。外层测试replication未参与开发。
- 单一台架、单一无负载转速；没有跨机器、跨速度、跨负载、复合故障或工业现场验证。作者也指出最高排名特征超过轴承传感器额定带宽，且campaign-specific特征贡献尚未排除。
- 30条独立记录才是主要统计单位；3,570窗口是相关样本，不能将窗口当独立n。

## 原始数据、许可与复现
- Data Availability：作者声明原始数据可由作者“without undue reservation”提供；未见匿名直接下载URL、数据DOI、固定数据版本或文件清单。
- 论文开放许可不自动赋予未公开原始数据独立再分发许可。本仓库仅登记论文及作者请求访问方式，不复制波形。
- 补充材料列出每外层折最终超参数；随机搜索、RFE、网络初始化seed在作者数据仓库中。数据仓库当前未能从公开入口确认，因此完整环境/原始文件校验值尚未独立复核。
- 建议复现：按3次完整装配replication先分折，再切窗；所有标准化、筛选和调参限定在外层训练折；另行增加跨转速/负载/实体机器留出。

## 准入判断
P256列入论文主清单。未创建新D编号：数据是作者请求提供型，未有独立版本化数据发布记录。未下载、提取、清洗或计算SHA-256。
