# AI × 机电一体化：行星齿轮箱与跨设备轴承诊断（2026-12-23 08:19 上海）

本批新增 P267 / D478 行星齿轮箱数据；另新增 P268 跨数据集诊断论文（不新增D编号）（其原始数据均为既有公开数据，不新增D编号）。

## P267 / D478 — SNU planetary gearbox

- 论文：Yoo et al., “A planetary gearbox dataset for fault diagnosis across multiple operating conditions, fault types, and severity levels”, *Scientific Data*，首次在线发表 2026-12-19；DOI: [10.1038/s41597-026-09117-8](https://doi.org/10.1038/s41597-026-09117-8)。
- 数据：SNU Planetary Gearbox Dataset，Figshare V7，DOI [10.6084/m9.figshare.32025606.v7](https://doi.org/10.6084/m9.figshare.32025606.v7)，CC BY 4.0。
- 规模：14个完整振动—编码器配置（7 stationary、7 nonstationary）；每配置约100分钟，振动采样25,600 Hz；7种健康状态（1正常+6人工故障，归为3种故障模式）；压缩数据15.41 GB，验证代码包8.94 GB。
- AI基准：论文提供可复现SVM-RBF参考基线。7个stationary配置按时间切分，60/20/20约分为train/validation/test，分区之间设60秒guard interval；非重叠5秒窗口，训练集统计量标准化，RBF-SVM用验证集macro-F1选择正则参数。held-out test accuracy 94.43%，macro-F1 0.9426。
- 重要边界：94.43%来自同一台单级固定齿圈试验台的7个stationary配置，不等于跨设备泛化；14配置的全部原始数据可访问，但论文的主参考AI基线只使用7个stationary配置。建议额外按故障几何/严重度、运行模式和整条采集记录分组测试；不能把重叠窗口随机分配到不同集合。
- 复现：官方Figshare包内含MATLAB技术验证脚本和Python SVM reference benchmark；代码说明MATLAB R2025b及Signal Processing/Statistics and Machine Learning Toolboxes。论文声明独立研究者在另一台计算机验证图表复现。
- 下载/镜像：本轮未下载15.41GB原始包或8.94GB代码包，未提取/清洗/镜像，也未计算SHA-256；保留官方Figshare入口。数据可再分发依据为该数据记录CC BY 4.0，仍须保留作者署名和来源。

## P268 — 跨数据集轴承故障识别与决策阈值（不新增D编号）

- 论文：Güngüneş, “AI-Based Bearing Fault Classification Using Vibration Sensor Data: Effects of Signal Representations and Decision Thresholds”, *Sensors* 26(24), 7947；首次发表 2026-12-16；DOI [10.3390/s26247947](https://doi.org/10.3390/s26247947)，论文CC BY。
- 主实验：59条MCC5–THU V1源振动记录；16特征多通道spiking neural network（SNN），按运行工况分组的nested validation训练模型和阈值。源ROC-AUC 0.9504；对32条Ottawa UOEMD-VAFCVS V2原始记录，固定源模型ROC-AUC 0.7285；源阈值0.8766时正确25/32（默认0.5时21/32），16条故障记录全部检出。
- 其他外部测试：UODS-VAFDC V1、KAIST V6及NLN-EMP V4。NLN-EMP以26个speed–experiment conditions为主要评价单位（9 healthy、17 bearing fault），不是805个嵌套segments独立样本；S9 SNN 17/26正确，ET 14/26。探索性ET在Ottawa 31/32正确，但同时对96条非轴承电机故障记录全部报警，说明特异性不足。
- 原始数据入口及许可：MCC5–THU V1 DOI [10.17632/6s3dggj9mw.1](https://doi.org/10.17632/6s3dggj9mw.1)、UOEMD-VAFCVS V2 DOI [10.17632/msxs4vj48g.2](https://doi.org/10.17632/msxs4vj48g.2)、UODS-VAFDC V1 DOI [10.17632/y2px5tg92h.1](https://doi.org/10.17632/y2px5tg92h.1)、KAIST V6 DOI [10.17632/ztmf3m7h5x.6](https://doi.org/10.17632/ztmf3m7h5x.6)，均由论文确认CC BY 4.0；NLN-EMP V4 DOI [10.4121/2b61183e-c14f-4131-829b-cc4822c369d0.v4](https://doi.org/10.4121/2b61183e-c14f-4131-829b-cc4822c369d0.v4)，CC0 1.0。研究软件、训练模型、派生数据、补充数值表和图源另存Zenodo [10.5281/zenodo.25087267](https://doi.org/10.5281/zenodo.25087267)。
- 防泄漏与局限：source使用按operating-condition group nested CV，所有窗口留在所属recording/group；外部测试固定source模型与source阈值，不用目标数据拟合。Ottawa原始cohort只有两个physical motors，motor identity与bearing condition不能拆开；因此该结果不是无混杂的跨设备泛化证明。NLN-EMP 26个条件而非每段signal是主评价单位。论文还发现表示排名在MCC5–THU与Ottawa之间反转。
- 数据日期：以上数据版本均早于2026-12论文，不能把论文日期当作数据首发日。本轮未下载原始记录或Zenodo工件，未镜像、未计算SHA-256。

## 本轮不收录的相邻研究

- 2026-12-17钻井管柱机械手XGBoost+知识图谱研究虽有262天、约2,264万条1Hz记录及实际AI结果，但出版方数据声明明确原始运行监测、故障与维修资料受保密/所有权限制，仅可向作者申请，故不满足公开原始数据门槛，不进主清单。
- IntelliMan 2026-11-04触觉数据（900个事件记录、8通道2kHz，MLP/1D-CNN）是高价值候选；本轮未从Zenodo记录中核实明确数据许可，因此不作可再分发声明，也不新建D编号。

## 来源与核验

见同目录 `audit.md` 和 `sources.md`。本轮没有下载任何原始数据，因此没有生成本地SHA-256或数据镜像。
