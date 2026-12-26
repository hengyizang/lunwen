# Soft-Disagreement-Based Adaptive Uncertainty Regulation for Fuzzy Servo Control — 审计

## 判定
候选研究记录，不分配正式P/D编号：论文具备真实工业伺服台架、SVM/FCM学习实验和闭环控制对比，但公开Zenodo文件是从原始测量中筛选、平衡后的特征表，并非完整原始时序plant log；故不满足主清单“可访问原始数据”硬门槛。可作为候选补录，待作者开放原始日志或提供完整试验级分组信息后再升级。

## 论文与数据身份
- 论文：Dosti Kheder Abbas、Sadegh Abdollah Aminifar, *Soft-Disagreement-Based Adaptive Uncertainty Regulation for Fuzzy Servo Control*, Actuators 15(9), 476 (2026).
- 出版方首次发表：2026-09-03；DOI: 10.3390/act15090476。不要将卷期信息误作首发日期。
- 数据：Zenodo v1，2026-07-07发布，DOI: 10.5281/zenodo.21233963；CSV文件页面列为60.6 kB，Zenodo记录Rights为CC BY 4.0。
- 设备：Delta ASDA-B2 400 W工业伺服驱动/电机，Raspberry Pi嵌入式控制平台；六种状态：正常、重载、外部扰动、饱和、振荡、非线性区域。
- 数据表：1,000条特征样本，约166–167条/类；8个性能特征（上升时间、调节时间、超调、稳态误差、IAE、控制能量、跟踪误差标准差、最大控制量）+类别标签。Zenodo页面明确说明该文件是从原始工业测量中筛选、剔除无效/非信息记录并按工况平衡的后处理子集，不是原始按时间顺序的完整plant log。

## 实际AI与控制实验
- 多分类SVM：六类工况；80/20分层随机拆分；训练集内五折分层交叉验证；标准化仅在训练集拟合；Platt scaling输出后验概率。独立测试集准确率94%，平均precision 94.3%、recall 93.5%、F1 93.9%。
- 无监督FCM：六簇；Silhouette 0.71、Davies–Bouldin 0.43、Xie–Beni 0.18。
- SVM概率与FCM membership经cross-tabulation映射后，以Bhattacharyya coefficient计算soft disagreement，调节Interval Type-2 Takagi–Sugeno控制器的FOU。
- 真机闭环基线：PID、Type-1 TSK、固定FOU IT2 TSK。平均IAE 1.08；较PID改善55.6%、较固定FOU IT2改善27.5%；平均超调2.2%、调节时间约0.24 s；Raspberry Pi监督计算4.55 ms/周期。重载下IAE 1.15 vs PID 2.81；外扰下位置误差0.05° vs 0.55°。

## 复现与泄漏审计
- 论文给出MATLAB/Simulink v2023、Delta ASDA-Soft v7.1.1.0、Modbus采集、Raspberry Pi实现等环境信息。
- SVM采用80/20分层随机样本拆分，五折CV仅在训练集；归一化参数来自训练集，流程上避免了标准化泄漏。
- 但论文未提供明确的原始trial/run ID或按完整动作试验、采集批次分组的留出清单。每个样本由约5–10秒的单次响应提取；若同一试验/同一连续运行产生多个相关样本，随机样本拆分可能导致run-level泄漏。当前公开表未显示可验证的run ID，因此无法排除该风险。
- FCM与SVM使用同一特征集；必须确认cross-tabulation矩阵只由训练集估计，避免测试标签流入监督映射。论文描述为offline training，但公开材料不足以逐行审计实现。
- 控制器闭环试验是实机评估，不等同于独立设备/跨伺服型号泛化；只有单一Delta ASDA-B2 400 W平台。

## 原始数据覆盖与许可证
- Zenodo v1提供的CSV可访问，CC BY 4.0，允许署名再利用；但它是平衡后的特征级衍生数据，不是完整原始时序信号。完整连续日志未公开。
- 本轮尝试下载Zenodo CSV至工作容器失败；未解压、未清洗、未生成本地SHA-256。Zenodo页面提供的MD5 ee31df11fc4fa98ab759ca1de7d52b3c是托管端校验信息，不冒充本地校验。
- 因未取得文件字节，本轮不报告CSV行级复核、列值统计或本地哈希。

## 升级正式清单前置条件
1. 作者提供完整原始时序plant logs或明确说明公开CSV即唯一可发布实验数据；
2. 提供trial/run ID、采集顺序及固定group split；
3. 发布训练脚本、SVM/FCM超参数和cross-tabulation生成代码；
4. 复核测试集独立性并补充run-level holdout。
