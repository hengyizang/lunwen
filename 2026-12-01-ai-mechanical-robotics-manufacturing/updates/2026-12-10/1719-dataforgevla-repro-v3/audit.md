# DataForgeVLA P07：Zenodo复现工件 v3 更新审计

- 2026-11-24创建、2026-12-06修改；DOI：https://doi.org/10.5281/zenodo.24503848
- 版本：v3；Zenodo页面显示2.3 MB本版本，全部版本8.0 MB；许可证CC BY 4.0。
- 类型为Software documentation，不是原始机器人示范数据集，也不是论文新版本。
- 元数据列出完整Python实现/依赖、图5–10、表5–8 CSV、源域CV结果与record-level predictions、Ottawa分类/校准/阈值、group bootstrap、特征统计、实验协议、原始数据checksums、软件环境及预测指标独立复核报告。
- 实验：MCC5–THU 59条source recordings；UOEMD Ottawa 32条target recordings；5种特征/时间配置、11个分类模型、4种决策规则。包含physical-time SNN、memoryless SNN、传统机器学习和ensemble。训练/校准/阈值选择仅在source数据上完成，nested stratified group CV：3 outer folds × 2 inner folds；Ottawa target不做参数更新，record-level分析属于探索性比较。
- 原始信号未在工件中重新分发，仍由原始Mendeley数据页提供；Zenodo工件文件被明确标记Restricted，公开页面可读不等于工件可下载。故可复现性证据增加，但当前公开访问仍受限。
- 本轮未下载工件，未重新计算其内部校验值；只记录Zenodo官方页面显示的版本/元数据。