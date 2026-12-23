# 审计记录 — 2026-12-23 08:19 上海

## 准入决定

### P267 / D478：SNU行星齿轮箱数据集 — 收录

通过条件：
1. 2026-12-19出版方Scientific Data Data Descriptor首次公开，DOI明确；
2. 原始数据可由Figshare V7直接获取，记录明确CC BY 4.0；
3. 有可核对的AI参考实验：RBF-SVM，明确输入特征、非重叠窗口、chronological 60/20/20、60s guard、validation macro-F1调参及held-out test指标；
4. 代码包提供Python benchmark和MATLAB技术验证脚本。

风险：
- SVM基线仅覆盖7个stationary configurations；nonstationary配置虽在原始数据中，但不能把该结果外推到它们。
- 单一试验台、人工诱导故障；跨设备、跨制造批次、自然退化泛化未证明。
- 14个完整配置不是14台独立齿轮箱，也不能把窗口数当作独立设备样本。
- 数据包约15.41GB，代码包约8.94GB；本轮未下载，不声称已验证文件级SHA-256或解压内容。

### P268：跨数据集SNN轴承诊断 — 收录论文，不新增数据编号

- 出版方日期2026-12-16，DOI核对无误。
- Source训练/阈值选择基于MCC5–THU 59条记录，nested operating-condition group CV。
- 32条Ottawa记录的外部结果必须注明仅来自两个physical motors，motor identity与bearing condition混杂。
- NLN-EMP的26个speed–experiment conditions为主要评价单位；805 segments为嵌套观测，不是805次独立实验。
- 四个CC BY 4.0数据版本及一个CC0 V4由论文Data Availability逐项列出；代码、模型和派生材料Zenodo DOI另列。
- 研究展示source-to-target表示排序反转和阈值迁移风险；不应只引用source AUC 0.9504而隐去Ottawa AUC 0.7285及non-bearing false alarms。

## 排除项

钻井机械手XGBoost+KG论文数据不可公开下载，出版方明确称数据受专有/保密限制。IntelliMan触觉数据页显示Open，但本轮没有核实license字段；Open access状态本身不等于可再分发授权。

## 数据操作记录

- 未下载任何大数据包。
- 未提取、清洗或镜像数据。
- 未计算SHA-256。
- 未创建数据子集。
