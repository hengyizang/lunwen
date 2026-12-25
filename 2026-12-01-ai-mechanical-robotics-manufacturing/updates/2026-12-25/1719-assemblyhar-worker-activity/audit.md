# P266 / D477 — AssemblyHAR 与制造现场工人活动识别数据审计

审计日期：2026-12-25 17:19（Asia/Shanghai）

## 结论
纳入候选主清单。该资源满足“可访问原始数据 + 实际机器学习基准”门槛：论文报告了两套制造场景数据，并在各自数据上训练/测试LSTM、Random Forest、Transformer、ResNet与SqueezeNet。数据许可由Zenodo数据记录明确标注CC BY 4.0。原始压缩包下载在本轮运行环境失败，因此未提取、清洗、镜像或计算本地SHA-256；不能声称完成本地复现。

## 论文与数据版本（分开记录）
- 论文：Andrea Sbaragli, Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition”, Sensors 2026, 26(20), 6665.
- DOI：10.3390/s26206665。
- 出版方首次正式发表：2026-10-21（Received 2026-09-21; Revised 2026-10-04; Accepted 2026-10-19; Published 2026-10-21）。
- 数据：Zenodo “Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU”, DOI 10.5281/zenodo.23266446，v1，页面发布日期2026-10-09，Modified 2026-10-20。
- Zenodo文件：WAR_Dataset.zip，82.9 MB（单文件大小）；页面显示记录Data volume 2.3 GB，统计口径与压缩文件大小不同，不能混用。
- Zenodo记录许可：Creative Commons Attribution 4.0 International（CC BY 4.0）。

## 数据组成与单位
1. RMS Gross WAR：814,065 positioning samples；8个production setups，每个setup重复两次；涉及40余名工人。UWB RTLS六个anchors，覆盖约70 m²；工人标签10 Hz，工作站标签1 Hz。任务类别包括工位邻近、Robot、Travel、Storage等。
2. Assembly Fine WAR：50次完整多级离心泵装配，由3名工人完成；约7小时、超过1,000,000个样本。两只IMU（惯性数据52 Hz）分别佩戴在优势手和上背；RFID智能手套10 Hz记录取放交互。五类活动：P/D、Hex、Jack、Phillips、Manual。
3. 论文将Fine Transformer的特征窗口表示为19,278 labelled windows × 30 features；CNN使用接近百万原始样本。窗口数、样本数、完整装配次数是不同统计单位。

## 实际AI实验
### Gross WAR
- LSTM：单层、hidden size 256、278,536参数；128样本窗口、stride 1；Adam lr=1e-4、seed=1、300 epochs。
- Random Forest：70棵树、entropy。
- Industrial DBSCAN：epsilon=0.17 m、min points=15、时间合并阈值1 s等固定参数。
- 70/15/15划分；同一recording day × setup尽量分组，两个例外仅在operator边界处分开。特征在划分后提取。
- 汇总micro-F1：DBSCAN 87%、LSTM 86%、RF 82%。作者选择LSTM作为目标应用baseline，因Storage类F1为92%（DBSCAN为64%）。

### Fine Assembly WAR
- Transformer（76,233参数，特征窗口）、ResNet（1,106,181参数，raw IMU）、SqueezeNet（360,325参数，raw IMU）。
- 128样本窗口；Transformer窗口50% overlap；Adam lr=1e-3、seed=42、最多300 epochs、validation macro-F1早停。
- 训练/验证/测试目标比例70/15/15：完整装配Days 1–3 train、Day 4 validation、Day 5 test；Participant 3 basic-operation session被切成不重叠repetition windows后随机分配。
- 测试aggregate macro-F1：SqueezeNet 85.2%、ResNet 84.3%、Transformer 82.0%；Manual最难，SqueezeNet F1 73.5%。

## 泄漏与外推限制
- Gross split以day/setup为主，且operator保持在单一subset；但Day 2 Setup 5在train/validation间、Day 2 Setup 8在validation/test间按operator分开。论文提供GrossSplit.xlsx以重建精确分配。
- Fine完整装配部分按完整录制日隔离，降低相邻时间窗泄漏；但Participant 3 basic-operation windows随机分配到不同subset，同一参与者可能跨split，故不是严格participant-independent测试。
- Fine不同模型还同时改变架构与输入表示（Transformer特征窗口 vs CNN原始IMU），不应把全部差异归因于网络架构。
- 仅3名工人完成Fine assembly；论文明确将更多受试者与跨工业设置泛化留作未来工作。
- Gross的Travel类别最难，F1仅29–52%；不要只引用总分。
- 人体数据已匿名化；论文称录制视频在一周后删除，公开包包含传感器数据、标注与日志，不含可识别身份链接。

## 可复现信息与覆盖
- 官方Zenodo固定版本v1，数据DOI可引用。
- 提供Raw/Processed数据、标注、BLE logs、metadata、XES event logs、windowed datasets与预定义split；Fine的range.xlsx/DataSplit.txt、GrossSplit.xlsx用于重建划分。
- 本轮未下载成功（容器下载请求失败）；因此没有检查ZIP内部清单、没有提取合法子集、没有清洗或生成本地SHA-256。Zenodo页面给出的MD5为583700a349432d6e9a311bdac5c72ac4，但它不是本地计算的校验值。
- 官方入口：https://zenodo.org/records/23266446
- 论文全文：https://www.mdpi.com/1424-8220/26/20/6665
- DOI：https://doi.org/10.3390/s26206665

## 编号
- P266：论文记录。
- D477：Zenodo数据集v1。
- 仅登记原始数据官方入口；不在仓库复制数据文件。
