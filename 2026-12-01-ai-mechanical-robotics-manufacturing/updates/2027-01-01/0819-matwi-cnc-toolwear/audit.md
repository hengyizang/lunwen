# 2027-01-01 08:19（Asia/Shanghai）审计：MATWI 多模态 CNC 刀具磨损

## 正式新增 D478 / P266

### 数据集
- MATWI — Multimodal Automatic Tool Wear Inspection dataset；KU Leuven Research Data Repository DOI 10.48804/GK6LHH，V1.0。
- 官方数据记录发布日期 2025-07-24；17.7 GB ZIP；17支硬质合金铣刀从新刀到失效，共1,663次切削测量（测量单位，不是刀具数量）。
- 每次测量配对刀刃图像、加速度、麦克风、三轴切削力及专家后刀面磨损测量；图像5496×3672。
- 数据许可：CC BY-SA 4.0。配套论文CC BY 4.0，二者不能混同。
- 官方入口：https://doi.org/10.48804/GK6LHH

### 新AI论文
Ahangar et al., “Trustworthy Multimodal Tool-Wear Prediction: Bias Auditing, Lifecycle Mitigation, and the Data-Adequacy Limits of Algorithmic Correction”, AI 2026, 7(10), 400，DOI 10.3390/ai7100400。出版日期2026-10-03；收到2026-07-15、接受2026-09-25。论文日期与数据日期分开记录。

ResNet-18抽取512维图像特征，融合84维力/加速度/声学特征，采用XGBoost分位数回归预测磨损。测试MAE：融合30.9 μm、图像51.4 μm、传感器68.3 μm。30.9 μm按单个极端750 μm真实磨损计分；同一实验若按训练目标上限450 μm截断，则MAE为30.2 μm，并非不同模型或数据版本。≥200 μm磨损区MAE 85.5 μm，健康区21.3 μm；磨损区均值约239 μm却预测约154 μm。

### 划分与泄漏审计
原始17工具、1,663测量。排除Set 2、3、17（力通道长期不活跃）和Set 14（pilot参数非最终），并要求图像、传感器、标签齐全，得到1,144 cuts / 13 tools。按整工具隔离：训练Sets 1,5,7,8,10,12（501 cuts）；验证Sets 6,13,15（247）；测试Sets 4,9,11,16（396）。同一工具不跨split，scaler/imputer只在训练集拟合，避免同一刀具生命周期相邻切削泄漏。测试工具只有4支，高磨损尾部极稀疏，切削测量不能视为独立刀具样本。

重要限制：论文明确承认Model 3 mitigation组合及部分超参数比较在test metrics上筛选（oracle protocol），这些缓解结果是上界，不是诚实部署估计。Model 2未缓解基线的30.9 μm与此问题分开解释。完整notebooks和精确split在论文中称可向通讯作者索取；本轮未确认已公开，故端到端复现工件不完整。

### 文件与再分发
KU Leuven官方记录有17.7 GB ZIP、公开文件清单及文件级MD5；本轮未下载二进制、未提取/清洗、未计算本地SHA-256。虽然CC BY-SA 4.0允许在遵守署名和相同方式共享条件下再分发，本轮没有实际文件，故只保留官方入口。

## 既有资源核重（不新增编号）
MSM milling anomaly dataset 已是D120，HBAF研究已是P107；本轮不重复登记。MSM原始论文DOI 10.1038/s41597-026-07255-7，首次在线2026-04-24；数据DOI 10.34740/kaggle/ds/8392825，CC BY 4.0。总时长8h12m23s、切削时长4h44m38s，三台CNC，含MTConnect、加速度、声音、电流与NC程序（工业NC因保密未提供）。

HBAF新论文DOI 10.3390/a19110915，2026-10-24出版。其模型使用MSM的MTConnect/标签/XML，不使用高频音频、视频或独立原始传感器模态。数据单位是cutting path；两台实验机分别927 paths/19 experiments与1585 paths/37 experiments。开发评估563 paths/11 experiments；冻结内部172 paths/5 experiments；第二机器曾被历史检查，不是严格独立source-only确认。HBAF开发MCC/PR-AUC 0.6383/0.8552，冻结内部0.4587/0.5820，跨机器0.1040/0.2809。复杂融合未能解决跨机迁移。

低优先级：UDI论文DOI 10.1108/JIMSE-05-2026-0020（2026-08-28）使用同一MSM，XGBoost+SHAP，报告93.75% accuracy/95.0% F1；但仅见分层75/25路径切分，未见按实验分组证据，代码仅向作者索取，故不新增主清单。ExtraDrey v1.0 DOI 10.15480/882.17237（2026-06-02）是纵向车削传感器数据候选，但本轮未核实配套AI论文的完整实验与许可，不新增。

本轮未调用独立Exa接口、未启动真正独立子智能体；不把这些工作记作已完成。
