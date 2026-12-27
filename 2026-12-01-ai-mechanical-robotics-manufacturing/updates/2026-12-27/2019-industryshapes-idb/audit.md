# 2026-12-27 20:19 — IndustryShapes / Industrial Dexterity Benchmark 审计

## 结论
本批不分配正式 P/D 编号、不镜像数据。发现一项具有完整实际AI基准实验、可访问原始RGB-D数据和明确场景级留出设计的候选：IndustryShapes。但作者项目页声明 CC BY 4.0，而 Hugging Face 数据集页面标记 MIT，许可冲突未由发布者解释，故暂缓进入正式主清单。另记录 Industrial Dexterity Benchmark (IDB)：真实FR3机器人上的多模态Diffusion Policy实验有量化结果，且三块实体基准板的CAD/BOM/制造说明开放；但论文演示轨迹/MCAP/Zarr原始数据没有查到公开下载和数据许可，故仅作为可复现实验平台候选。

## A. IndustryShapes
- 论文：Sapoutzoglou et al., “IndustryShapes: An RGB-D Benchmark dataset for 6D object pose estimation of industrial assembly components and tools”
- 首次公开：2026-02-05，arXiv:2602.05555 v1。DOI：10.48550/arXiv.2602.05555（arXiv DOI，不是期刊DOI）。
- 作者项目页：ICRA 2026；数据集Hugging Face页面列数据集DOI doi:10.57967/hf/6067。
- 数据规模（作者项目页/论文）：5个工业物体；Classic 4,623 RGB-D图像、约6k姿态标注；Extended含10个静态onboarding RGB-D序列（约6.3k帧/标注）及3个复杂测试场景（约10.3k实例）；合计约22.4k标注、>6.6k RGB-D图像、项目页23 scenes。注意论文表格按Classic 21 scenes + Extended 10 onboarding + 3 extended test = 34 scene/sequence groups，项目页“23 scenes”口径显然仅计经典场景与复杂场景或采用不同统计定义，需保留原始口径，不应相加混用。
- 设备/格式：Classic Intel RealSense D455 640×480；Extended close-range Intel RealSense D405；RGB、depth、6D pose、segmentation masks，BOP格式。Hugging Face viewer可见Parquet转换约10.2k rows（不是图像总数或独立场景数）。
- 真实AI实验：EPOS、DOPE、ZebraPose在Classic训练/测试；FoundPose、FoundationPose model-based/model-free直接在Classic与Extended评估而不重训；CNOS检测、SAM-6D分割。BOP VSD/MSSD/MSPD/ADD及AR评估。Classic AR：EPOS .51、DOPE .08、ZebraPose .50；FoundPose .30、FoundationPose MB .67、MF .25。Extended novel-object AR：FoundPose .28、FoundationPose MB .69、MF .33。Detection/segmentation mAP：CNOS bbox .240/.574、seg .203/.512；SAM-6D bbox .270/.527、seg .345/.453（Classic/Extended）。
- 留出与泄漏：Classic明确13 train scenes / 8 test scenes；论文说明训练主要用单物体场景、测试用复杂真实工业场景。Novel-object方法对Classic/Extended不重训，支持零样本对象评估。Extended onboarding sequences与三个复杂测试场景需按sequence/scene整体留出；不要随机拆帧。论文提到部分对象训练场景反而更复杂、测试场景帧数不均，存在场景复杂度与对象分布不平衡。
- 许可冲突：作者项目主页页脚写“Licensed under CC BY 4.0”；Hugging Face数据集页显示License: MIT；未见发布者解释哪一项覆盖数据本体、图片、CAD模型和代码。数据集页面DOI 10.57967/hf/6067。未下载/再分发，待作者确认统一许可与各素材权利。
- 复现信息：BOP评估指标、模型名、训练/测试场景划分与传感器分辨率已公开；使用公开方法代码。论文没有在当前可见材料中提供完整固定环境容器/模型权重哈希。图像级train/test行与scene-level split必须核验。
- 决策：高价值候选；许可解决前不分配正式P/D，不抽取或镜像数据。

## B. Industrial Dexterity Benchmark (IDB) / AG-iDP3
- 论文：He et al., “Industrial Dexterity Benchmark: A Hardware-Software Benchmarking Platform for Industrial Dexterous Manipulation”
- 首次公开：2026-07-15，arXiv:2607.14021 v1；未核实期刊DOI。
- 平台：Franka FR3 + Robotiq 2F-85 + wrist RealSense D405；RGB/point cloud/joint/wrist wrench；数据流15Hz，控制器50Hz，FR3 FCI 1kHz。
- AI方法：AG-iDP3，多模态Diffusion Policy；R3M/ResNet18 RGB编码、PointNet点云编码、关节位置与腕部wrench直接拼接，diffusion U-Net输出15步joint-action chunk；行为树结合传统动作与阶段成功检测。
- 实验：IDB Board #1数据中心光纤清洁/重插；6种传感器配置，每配置48次（4个SC simplex端口×12次）。最佳双视角RGB配置总抓取+插入成功率76%（部分摘要/ADI博客称78%，论文全文表格与结果段写76%，以全文结果为准）；单腕部RGB DP基线36%；egocentric点云iDP3 52%。清洁阶段所有配置成功率100%，不纳入总分。约100条遥操作示范/阶段。
- 复现：演示与部署日志格式MCAP；离线训练Zarr；ROS2、Ubuntu 24.04 RT kernel、RTX 5090；控制链路有具体频率与控制器。论文没有报告随机seed、多次独立训练分布或episode-level train/test manifest；48次是每种policy配置的真实硬件trial数，不是训练轨迹数。
- 开放资产：Analog Devices官方项目页称三块板（数据中心电缆、汽车线束、行星齿轮箱）的CAD/BOM/制造说明/评分标准开放，CC BY-SA；GitHub官方基准仓库用于板件CAD与规格。论文记录的MCAP/Zarr示范数据没有查到可下载的公开原始包或独立数据许可。
- 决策：值得复现实验的公开硬件基准；由于训练/测试轨迹数据不可直接访问，不作为本轮正式数据集条目，不下载或镜像数据。

## 本轮边界
没有可合法确认并可再分发的原始小型数据子集，因此没有提取、清洗、上传数据或计算SHA-256。未将论文许可推定为数据许可。未启动独立子智能体或Exa专用接口；本轮为公开学术全文、作者项目页、Hugging Face数据卡及出版方页面交叉核查。

## C. 检索误报排除：Liaohe-CobotMagic-PnP
某些第三方学术聚合页将arXiv:2509.23111显示为2026-12-03发布；直接核对arXiv官方记录后确认该文于2025-09-27提交，会议说明为IAI 2025（2025-08-21至24）。因此绝不是本轮新近公开研究。摘要虽称多模态视觉/扭矩/关节状态数据及实验改进，但当前可核验官方摘要没有披露可量化AI模型、基准指标、数据版本、规模单位或独立数据许可；仅第三方聚合页标注CC BY 4.0不能替代arXiv/ModelScope数据授权。排除本轮新增与正式主清单。
