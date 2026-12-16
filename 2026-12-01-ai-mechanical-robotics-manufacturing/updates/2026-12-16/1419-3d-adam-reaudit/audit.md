# D140 / P235 3D-ADAM：2026-12-16 复核补充

## 本轮结论
这是既有 D140 / P235 的实质审计补充，不是新数据集或新论文编号。数据与论文首次公开时间必须分开记录。

## 一手来源与时间
- 论文：Paul McHard et al., *3D-ADAM: A Dataset for 3D Anomaly Detection in Additive Manufacturing*.
- arXiv v1 首次提交：2025-07-10，arXiv:2507.07838。
- ICRA 2026：会议日期 2026-06-01 至 06-05；IEEE Xplore 收录日期检索结果显示 2026-09-30；DOI 10.1109/ICRA57385.2026.11697283。
- 作者/机构论文归档：University of Glasgow Enlighten，2026-05-28 存档，标记 Accepted for Publication。
- 原始数据入口：作者 Hugging Face 数据集 https://huggingface.co/datasets/pmchard/3D-ADAM ，HF 数据 DOI 10.57967/hf/5526。

## 数据、单位与许可
论文摘要/统计表报告 14,120 次高分辨率扫描、217 个独立零件实例、27,346 个缺陷区域标注（12类）和27,346个机器元素标注（16类）；采集使用四种工业深度传感器（MechMind LSR-L、MechMind Nano、Intel RealSense D455、Stereolabs ZED 2i），数据为RGB与3D点云。
HF官方数据卡当前显示9,000 rows、总文件体积669 GB，数据按part-instance分开。9,000行是当前托管/预览记录口径，不应与论文14,120次扫描相互替代；应理解为平台行数与论文采集扫描数的不同统计口径，尚未逐文件映射。
HF明确许可为 CC BY-NC-SA 4.0（非商业、相同方式共享）；不得把论文或机构稿件的CC许可套用于数据，也不得在本仓库重新分发全量数据。只保留官方入口。

## AI实验与可复现性
论文明确评估监督式3D异常检测及RGB+3D异常检测/定位，报告对多种领先方法的基准比较；论文背景讨论PointNet/PointNet++特征体系、Shape-Guided Dual-Memory、DADA/3DSR、CPMF及TransFusion等相关方法。该数据集的主要价值是跨相机、多模态、真实工业采集条件下的监督检测与定位，而不是把它误写成纯无监督数据。
论文称数据包含29个part category（表格统计）与摘要所述28 categories，且正文称传感器均衡子集为12,192 scans、统计表合计14,120 scans；这两处口径冲突必须保留为未解决的数据字典问题，不应静默修正。217 unique parts是零件实例数，不是类别数。
数据集跨传感器、零件类别和扫描视角。随机拆分单张扫描可能使同一零件实例、同一缺陷或近重复视角跨训练/测试集。复现实验应至少按part-instance分组；跨传感器泛化另做leave-one-sensor-out，并报告每个传感器的样本数。原论文公开摘要/预印本信息不足以确认所有基准的精确split manifest及其是否按零件实例隔离，需进一步核对作者发布的benchmark配置。

## 下载与再分发状态
本轮未下载669 GB数据，未提取或清洗子集，未计算本地SHA-256；没有生成任何镜像文件。官方HF预览与数据卡可访问，足以确认当前体积、托管行数和许可，但不构成完整文件校验。

## 本轮决策
- 保留既有 D140 / P235，不分配新编号。
- 更新审计：数据许可、文件体积、平台行数、论文日期层次及统计口径冲突。
- 不上传原始数据；只提交审计和官方来源链接。
