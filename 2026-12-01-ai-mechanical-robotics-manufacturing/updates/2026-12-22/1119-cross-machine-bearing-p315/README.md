# 2026-12-22 11:19 — Cross-machine bearing diagnosis

新增P315：Shawon, Khalil & Kumar, “From Cross-Machine Collapse to a Physics-Anchored Margin: Selective Bearing Fault Diagnosis Across Machines”, Vibration 9(4), 96, 2026-12-18, DOI 10.3390/vibration9040096.

本批只新增论文，不新增数据集编号。使用Paderborn、CWRU、HUST三个既有公开原始数据源；Paderborn与D242对应，CWRU/HUST保留官方入口与原许可边界。2,300个唯一1秒窗口，按Paderborn物理轴承分组、CWRU/HUST bearing+condition分组；跨机器实验每个窗口在不同source→target pair中重复评分，不能将4,600次pair-scoring当独立样本。主结论：RF同机准确率约0.87–0.88、跨机器三分类均值0.464；免训练缺陷频率规则二分类跨机器均值0.775，加入峰显著度后两阶段三分类均值0.702；margin在20% coverage下准确率0.968，属于选择性覆盖结果而非全样本准确率。

未下载/镜像原始信号；未提取子集或计算SHA-256。论文CC BY 4.0不覆盖底层数据。完整审计见audit.md，来源见sources.md。