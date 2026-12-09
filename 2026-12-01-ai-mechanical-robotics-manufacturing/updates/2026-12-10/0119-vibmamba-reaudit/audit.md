# MS-VibMambaNet / D55 二次审计（2026-12-10）

## 结论
这是既有 P112 / D55 的实质补充，不新增论文或数据集编号。论文为 Sherif Said、Emrah Aslan、Yıldırım Özüpak，*Eng* 2026, 7(12), 679，DOI: 10.3390/eng7120679，出版方 Version of Record 日期为 2026-12-01。论文采用四通道多传感器振动输入，提出 MS-VibMambaNet（多尺度卷积tokenizer、sensor-attention融合、双向选择性状态空间块）。

## 原始数据
- OEDI: Gearbox Fault Diagnosis Data，https://data.openei.org/submissions/623
- 数据最初发布：2018-06-02；OEDI元数据最后更新：2025-10-08。
- 20个原始文本记录：健康10个、断齿10个；每类对应0%至90%十个负载等级；四个方向的振动传感器。
- 官方下载ZIP约35.05 MB；Data.gov目录明确标注CC BY 4.0。
- 设备：SpectraQuest Gearbox Fault Diagnostics Simulator，两级齿轮箱。
- 原始记录/文件才是可用独立划分单位；文件编号不同并不证明是独立机械试验或独立采集批次。

## 实际AI实验
论文主任务为健康/断齿二分类。报告 MS-VibMambaNet accuracy 0.981、F1 0.982、ROC-AUC 0.997、PR-AUC 0.997、Brier 0.021、ECE 0.018。最强 CNN–BiLSTM–GRU 基线 F1 0.979、ROC-AUC 0.995，绝对提升仅0.003和0.002。模型0.91M参数，论文报告每窗口2.8 ms，但未提供足以核验硬件与计时协议的元数据。

论文描述先按原始文件/负载分组，再生成非重叠窗口；另有leave-one-load-out（LOLO），每折把该负载的两条原始记录留出。1024点非重叠窗口只是论文给出的透明计数示例，不应误认为主分析实际完整分段清单。

## 关键限制与复现风险
1. 数据只有20条原始记录、单一台架、健康/断齿两类；不是多故障或跨机器实验。
2. LOLO只测同一台架内的负载迁移，不等于新齿轮箱/新采集批次泛化。
3. 论文未提供原始run-level partition manifest、逐窗口预测文件、权重、完整主分析分段参数、温度/Conformal拟合集成员、阈值选择日志及详细推理计时元数据。
4. 文中2000条主分析预测缺少与20个原始文件对应的source-indexed segmentation ledger；窗口级DeLong/McNemar和bootstrap未说明按记录聚类，可能低估采集层级不确定性。
5. 论文没有在相同split上复现直接的VibrMamba基线，因此不能据此宣称优于该模型。
6. 论文明确承认温度校准与conformal拟合的独立性/交换性条件未在独立采集层级建立；报告的覆盖率是经验窗口级结果，不是新设备上的有限样本保证。

## 许可与数据处理
论文为MDPI CC BY开放论文；原始数据以Data.gov/OEDI元数据明确的CC BY 4.0为准。本轮尝试下载官方ZIP失败，因此没有声称已提取、清洗或计算原始文件SHA-256，也没有镜像数据。保留官方入口。

## 清单处理
- 论文：保留 P112，更新其审计说明。
- 数据：保留 D55，补充关联 P112。
- 不新增编号，不覆盖任何原始数据。
