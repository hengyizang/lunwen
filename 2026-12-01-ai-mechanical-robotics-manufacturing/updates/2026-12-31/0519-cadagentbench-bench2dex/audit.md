# 2026-12-31 05:19（上海）增量审计

## P263 / D475 实质更新：CADAgentBench完整200任务公开

论文：Jiale Liu et al., *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*。arXiv:2612.06015v1首次提交2026-12-03 16:26:33 UTC；DOI 10.48550/arXiv.2612.06015（arXiv DOI，非期刊DOI）。

此前主索引只登记5-task preview。本轮作者项目页与HF数据卡均明确当前为完整200-task public set，沿用P263/D475，不重复建号。任务分为100 reconstruction和100 design；进一步细分94 standard/casting reconstruction、6 revision、57 scratch design、43 lightweighting。

实验：11种LLM agent配置。Gemini 4 Argon总体75.0%，GPT-6.1 Sol 73.0%；Gemini重建89.0%，GPT-6.1 Sol设计可行率70.0%；DeepSeek V4.1 Flash设计48.0%、重建20.0%。强模型在50+尺寸密集图纸上的重建率约29–32%；可见载荷检查的98%可行率在未见10%过载/方向变化后降至70%。这些为论文结果，非本轮重跑。

评测与防泄漏：从约450k工业CAD候选筛选，去除零件名称并扰动驱动尺寸；参考实体和保留载荷扰动不进入agent容器，独立离线verifier评分。公开200任务包含canary，官方明确evaluation data only、禁止训练。基础模型可能见过公开教材/标准/零件先验，仍是潜在预训练污染风险。

许可：HF卡片列CC BY 4.0与GPL-3.0；3个由Original Prusa i3改编的任务适用GPL-3.0，其余任务CC BY 4.0；评测代码Apache-2.0；CalculiX solver GPL-2.0。必须按任务/组件分别遵守。

复现：Linux x86-64、Docker、Python>=3.12、git-lfs；Design任务单次可能需要32GB RAM。项目提供Harbor quickstart、oracle sanity check与评分脚本。公开200-task集合含评测任务和canary，不能拿来训练。需报告容器/solver版本、agent harness、模型版本、seed/预算和成本。

数据单位：200个任务容器，不是200条独立训练样本；HF viewer为200 rows。HF Size <1K是页面估算字段，不代表任务包总字节数；本轮未核验全部LFS对象总量。没有可确认的固定训练/验证集；任务是evaluation set。

本轮没有下载、提取、清洗或计算本地SHA-256；保留官方入口。

## P266 / D477：Bench2Dex Tactile 2.0

论文：Zhenjie Yang et al., *Bench2Dex: Benchmarking Visuo-Tactile Bimanual Dexterous Manipulation Across Dexterous Hands*。arXiv:2609.15726v1首次提交2026-09-14；DOI 10.48550/arXiv.2609.15726。

数据更新：ModelScope Bench2Dex/Bench2Dex_tactile2.0页面显示2026-12-11更新、397.96GB、Apache License 2.0。论文首发与数据版本更新日期分开记录。

基准：26个长时程双臂任务、12种手/臂手本体、约1.3K人类遥操作示范；每帧8类同步模态，包括RGB、depth、joint state、object state、共享视触觉表征、2D/3D boxes和occupancy grids。任务覆盖工具使用、关节物体操作和多阶段双手协作。

实际AI实验：ACT、Diffusion Policy、π0.5、GR00T N1.5。26 task–embodiment settings × 4 policies × 4 generalization channels × 50 rollouts = 20,800 evaluation episodes。None matched condition：GR00T 631/1300=48.5%，ACT 383/1300=29.5%，π0.5 355/1300=27.3%，DP 168/1300=12.9%。Full combined perturbation：GR00T 258/1300=19.8%，π0.5 256/1300=19.7%，ACT 13.0%，DP 3.8%。四通道平均：GR00T 28.3%、π0.5 20.3%、ACT 18.0%、DP 7.1%。

划分/泄漏：task-partitioned deterministic episode seeds；每episode保存resolved seed和扰动参数。策略默认逐task–embodiment训练，因此这不是单一策略零样本跨本体迁移。50 rollouts是评估episodes，不是独立训练seed重复；论文明确没有估计训练随机性。

限制：触觉为仿真共享表示，由局部接触几何生成，不模拟特定物理传感器；论文不主张其替代真实触觉。当前Tactile 2.0数据卡为默认模板，未给详细changelog或不可变revision，故仅确认页面级更新，不能确认逐文件差异。第三方机器人模型/资产许可仍须单独审查。

本轮未下载397.96GB数据、未提取子集、未清洗、未计算本地SHA-256；保留官方入口。

## 排除观察

Open Industrial IoT Datasets for Smart Manufacturing Systems，arXiv:2612.16578于2026-12-10首次提交，期刊DOI 10.1016/j.iot.2026.102189。论文描述6个全厂IIoT数据集、24小时生产周期、设备/传感器/PLC/AGV消息、空间与运行上下文，并附数字模型及消息生成/日志扩展。但当前论文未给可核验的AI模型训练/测试基准和量化AI性能，故不满足主清单AI实验门槛。预印本CC BY-NC-ND 4.0不自动等于数据许可。

IOP bearing paper DOI 10.1088/2631-8695/aec7a2于2026-12-04发表，CWRU加第三方in-house数据，−5dB AWGN下准确率93.31%/91.06%，Jetson Orin NX推理延迟2.206/2.566ms；但关键in-house数据不可公开，故不纳入可访问原始数据主清单。

## 执行边界

本轮完成学术/官方发布页检索、论文/数据卡核验和GitHub交付。没有实际启动独立子智能体；没有下载数据或计算本地SHA-256；没有镜像任何数据。
