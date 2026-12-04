# 文献阅读笔记

日期按首次公开、正式上线或期刊卷期标注。修订日见各条记录。PDF 由原站提供，个别期刊依订阅状态开放。

### P16 · A Computer Vision-Based Intelligent Framework for Real-Time Defect Detection and Corrective Control in Fused Filament Additive Manufacturing

在桌面熔融丝材打印中，用 RGB 图像识别五种缺陷与正常状态，并经时间窗口复核后触发纠正操作。 论文报告 6,240 张标注图，留出测试集上 YOLO 的 F1 为 0.86，传统视觉基线为 0.71；结果不能直接外推到其他设备或材料。

2026-12-01 · Electronics · [原文](https://www.mdpi.com/2079-9292/15/23/5645) · [PDF](https://www.mdpi.com/2079-9292/15/23/5645/pdf)

### P01 · RoboFailAtlas: Structured Reward Learning from Diverse Robot Failures

RoboFailAtlas 将机器人失败轨迹按事件、结果和恢复状态标注，用于学习结构化奖励。 124,354 条轨迹中的 29,500 条具有细粒度标注；按任务和平台划分能检验失败诊断的迁移。

2026-11-30 · arXiv · 数据 D02 · [原文](https://arxiv.org/abs/2611.41560v1) · [PDF](https://arxiv.org/pdf/2611.41560v1)

### P02 · RealMobility-117K: A Realistic Articulated Object Dataset via Aligning Video Motion with 3D Generation

从运动视频和三维重建生成有关节的可动物体，可用于关节估计与机械交互仿真。 质量、摩擦等由视觉语言模型估计；人工核验外观与运动结构并不能验证动力学参数。

2026-11-30 · arXiv · 数据 D03 · [原文](https://arxiv.org/abs/2611.41540v1) · [PDF](https://arxiv.org/pdf/2611.41540v1)

### P03 · AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training

移动操作平台将真实机器人数据转换为可独立访问的基本动作，保留其上层任务上下文。 公开子集只有成功动作；用完整任务的 UUID 分组，避免相邻动作跨训练与测试。内部预训练小时数单列。

2026-11-30 · arXiv · 数据 D04 · [原文](https://arxiv.org/abs/2611.40310v1) · [PDF](https://arxiv.org/pdf/2611.40310v1)

### P04 · DCAFNet: deformable context-aware fusion network for steel surface defect detection

使用可变形上下文融合检测钢带表面缺陷，在东北大学 NEU-DET 上报告 mAP50 为 78.7%。 这是新论文在已有基准上的结果；与其他方法比较时要匹配测试划分和指标阈值。

2026-11-30 · Engineering Research Express · 数据 D05 · [原文](https://doi.org/10.1088/2631-8695/aebff6)

### P05 · CAD-from-Code: A Programmatic Data Engine for CAD Synthesis and Deterministic Evaluation

同一份可执行几何描述生成零件、尺寸图、标注和装配任务，支持从工程图重建三维 CAD 的确定性评测。 85 项任务包含 44 项图纸重建、28 项标注恢复、13 项装配；归档数据的独立许可未核实。

2026-11-27 · arXiv · [原文](https://arxiv.org/abs/2611.37262v1) · [PDF](https://arxiv.org/pdf/2611.37262v1)

### P06 · RoboTrack: Point Tracking for Real-World Robotic Manipulation

以 307 段真实机器人/人手操作视频、2,522 条人工核验点轨迹评测 Tracking Any Point。统一 TAP-Vid first 协议下，RoboTracker 将 AllTracker(Kubric+mix) 的 AJ 从 62.56 提高到 63.40，RoboTracker-Warp 将 CoWTracker 从 63.87 提高到 65.98。两者都在 Kubric/RoboTrack-15M 50/50 混合上微调 10,000 步并使用最终步；实机移液跟踪策略为 17/20，替代方案最多 8/20。

D06 的 307 段完整基准中，官方重分发 metadata 有 265 段，余下 42 段 Ego-Exo4D 只给片段索引并保留原许可。D07 是 300 个住宅、1,500 回合、两相机、3,000 视频、15M 轨迹的合成 train-only 数据；同宅、同回合双视角不得跨留出集合。仅 Franka 抓取、可见性深度规则标签噪声和非 DROID 子源的小样本使跨机器人结论仍需谨慎。

日期分开记录：Ai2 项目/博客 2026-11-23 公开；arXiv v1 为 2026-11-25；训练集数据卡当前 revision `b2d8d2417b70c4ed87e76c8d7e682e491548dbb7` 于 2026-12-02 核验，无 DOI。

2026-11-25 · arXiv · 数据 D06、D07 · [原文](https://arxiv.org/abs/2611.35306v1) · [Ai2 页面](https://allenai.org/papers/robotrack) · [PDF](https://arxiv.org/pdf/2611.35306v1)


### P07 · DataForgeVLA: Fully Synthetic Manipulation Demonstrations for Vision-Language-Action Training

把少量实采种子扩展为合成操作视频，再从 RGB 恢复运动轨迹用于微调。 340 个合成回合中 300 个通过作者质检。实机结果来自单一物品和每个策略 20 次试验，跨物品能力待验证。

2026-11-25 · arXiv · 数据 D08 · [原文](https://arxiv.org/abs/2611.34287v1) · [PDF](https://arxiv.org/pdf/2611.34287v1)

### P08 · An infrared thermal image dataset for failure detection in fused filament fabrication

公开熔融丝材制造热像、工艺参数和三人质量评判，可按打印件预测失败或观察失败演变。 778,065 帧来源于 256 个打印件。按打印件划分训练与测试可防止相邻帧泄漏，并应保留三人投票中的分歧。

2026-11-23 · Scientific Data · 数据 D09 · [原文](https://www.nature.com/articles/s41597-026-08207-x) · [PDF](https://www.nature.com/articles/s41597-026-08207-x.pdf)

### P09 · OAT3D: A Generative Model for 3D Shape- and Resolution-Free Structural Topology Optimization

用边界条件和载荷生成三维拓扑密度场，支持跨分辨率的结构设计研究。 按边界条件或载荷家族划分更能检验外推能力；数据卡未明确物理单位和独立许可。

2026-11-22 · arXiv · 数据 D10 · [原文](https://arxiv.org/abs/2611.29253v1) · [PDF](https://arxiv.org/pdf/2611.29253v1)

### P10 · AeroZoo: A Benchmark of Well-Posed Flow Problems for Foundation Models of Aerodynamics

将几何、边界条件和流动参数作为输入，检验流场代理模型对新形状和新边界布置的泛化。 基准中 2,816 个时均稳定案例可用于主评测；全部已完成案例、稳定子集和发布附带的展示样本各有不同口径。

2026-11-12 首版，2026-11-23 修订 · arXiv · 数据 D11 · [原文](https://arxiv.org/abs/2611.17152v2) · [PDF](https://arxiv.org/pdf/2611.17152v2)

### P11 · Rollout then Recycle: 3,718 Labelled Real-Robot Episodes from Benchmarking 7 Policies on 12 Tasks

汇总 SO-101 机械臂示教和策略执行轨迹，记录成功、次优及失败结果；收录的装环表属于示教部分。 全集含 600 条遥操作示教与 3,118 条策略执行回合。装环示教单任务只有 50 回合，不能代表七种策略的成功率。

2026-11-02 首版，2026-11-19 修订 · arXiv · 数据 D12 · [原文](https://arxiv.org/abs/2611.03168v2) · [PDF](https://arxiv.org/pdf/2611.03168v2)

### P12 · CADENA: Stepwise CAD Reverse Engineering

把终态三角网格反推为分步 CAD 构造序列，按零件类别评价逆向工程模型。 作者移除了与训练数据字节级相同的 108 个网格；小样本工装与量具类仅 17 件。

2026-08-01 首版，2026-11-18 修订 · arXiv · 数据 D13 · [原文](https://arxiv.org/abs/2608.00799v2) · [PDF](https://arxiv.org/pdf/2608.00799v2)

### P13 · Development and Model-in-the-Loop Validation of a Neural-Network Algorithm for the Detection and Isolation of Faults in PMSM Drives for UAV Propellers

通过模型在环仿真评估神经网络识别永磁同步电机驱动故障的能力。 运行工况、Monte Carlo 扰动和类别标签来自仿真。真实驱动器上的有效性需要独立数据。

2026-10-14 · Actuators · 数据 D14 · [原文](https://doi.org/10.3390/act15100539) · [PDF](https://www.mdpi.com/2076-0825/15/10/539/pdf)

### P14 · PyScrew: A Comprehensive Dataset Collection from Industrial Screw Driving Experiments

从拧紧过程时序研究螺纹磨损、摩擦、装配差异和注塑工艺对质量监测的影响。 数据于 2026 年 11 月修订部分工况标签；复现实验应固定到 v1.2.4。

2025-05-17 · arXiv · 数据 D15 · [原文](https://arxiv.org/abs/2505.11925v1) · [PDF](https://arxiv.org/pdf/2505.11925v1)

### P15 · Remaining useful life prediction for a cracked rotor system via moving feature fusion based deep learning approach

融合连续振动特征估计裂纹转子剩余寿命；配套发布按轴提供连续采集段。 R2 是作者指定的测试轴。其特征已有加工，训练与测试应按轴分开；数据说明注明部分训练轴与论文寿命记录存在差异。

2025-01 · Measurement · 数据 D16 · [原文](https://doi.org/10.1016/j.measurement.2024.115433)

## AI 证据补充批次

### P17 · Ground-Wing: A Parametric 3D Wing-in-Ground-Effect Dataset for Benchmarking Neural Surrogate Models

六个神经代理模型预测近地翼面的压力和剪应力。 三套工况划分考察插值与离群表现；CFD 标签适用于指定几何和流动设定。

2026-11-03 首版，2026-11-23 修订 · arXiv · D23 · [原文](https://arxiv.org/abs/2611.04571v3)

### P18 · Blueprint2CAD: Benchmarking Foundation Models on Engineering Drawing-to-CAD Render Correspondence

冻结视觉编码器和视觉语言模型将工程图匹配到 CAD 渲染。 视角未知时检索更困难；生成式几何族与实际企业图纸的分布差异待验证。

2026-11-02 首版，2026-11-11 修订 · arXiv · D24 · [原文](https://arxiv.org/abs/2611.02433v3)

### P19 · HUMANO: A Large-Scale Benchmark for Generalist Humanoid Loco-Manipulation

在 100 个仿真人形全身操作任务上比较六种策略，并按八类任务报告成功率。 区分模拟的固定评估库和每模型实测运行数；同分布与分布外条件分开报告。

2026-11-30 · arXiv · D25 · [原文](https://arxiv.org/abs/2611.41337v1)

### P20 · DexEngine: Scaling Human Demonstrations into Physically Executable Whole-Robot Data

将人手操作重定向为可执行仿真轨迹，用训练出的策略检验数据效用。 视觉变体共享基础动作；真实机器人外部测试很少。

2026-11-25 · arXiv · D26 · [原文](https://arxiv.org/abs/2611.33579v1)

### P21 · TriSeq: soft triaxial force sensor with sequential excitation and temporal reconstruction

从时序电极信号重建三轴接触力，在留出加载方向上比较神经网络和静态模型。 独立校准三只传感器；单速率对照和合并速率对照须分开。

2026-10-05 · Research Square · D27 · [原文](https://doi.org/10.21203/rs.3.rs-11031287/v1)

### P22 · A Semi-Self-Supervised framework for universal Multi-Domain Machinery fault diagnosis via unit normalized Selective Embedding and Cross-Domain contrastive Alignment

用单位归一化的嵌入及跨域对比学习进行多机械域故障诊断。 数据发布方列为关联论文。期刊卷期为 2027 年 1 月，线上首发日和该版本的测试指标仍待核实。

线上首发日待核对 · Mechanical Systems and Signal Processing · D28 · [原文](https://doi.org/10.1016/j.ymssp.2026.115269)

### P23 · LangFabric: A Language-Annotated Multimodal Fabric Dataset for Fabric Defect Detection

用 LangFabric 训练 AA-CLIP，在 AITEX 与 VisA 上外部测试织物异常检测。 图文配对数与缺陷样本数差异大，罕见缺陷的类级性能需独立核查。

2026-11-22 · Scientific Data · D29 · [原文](https://www.nature.com/articles/s41597-026-08651-9)

### P24 · A Dataset and Benchmark for End-of-Life Desktop Disassembly

用真实拆解过程评测检测、分割、视觉语言推理与动作策略；独立评测的机器可避免逐帧切割导致的泄漏。 论文把 54 台非测试机进一步分为 48 台训练、6 台验证；研究记录中还要区分人工拆解步和机器人示教。

2026-11-30 · arXiv · D30 · [原文](https://arxiv.org/abs/2611.41449v1)

### P25 · Uncertainty-Aware Active Learning Enables Multi-Objective Process Optimization of High-Performance LPBF TA15 Alloy

将高斯过程与期望超体积改善用于 TA15 激光粉床熔融的试验选点，并完成四轮闭环实验。 两个 Mendeley 存档的工作簿 SHA-256 相同，仅计一个数据集。

2026-09-29 · SSRN · D20 · [原文](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7540142)

### P26 · Multi-Class Error Detection in Industrial Screw Driving Operations Using Machine Learning

以四类时序分类器识别工业拧紧错误，在 2,500 次作业上做分层五折。 历史实验使用 v1.2.2；v1.2.4 标签有更新，性能需按版本解读。

2025-08-07 · ITISE 2025 · D15 · [原文](https://www.mdpi.com/2673-4591/101/1/15)

### P27 · TacMind: Benchmarking and Modeling Tactile Interaction for Robotic Manipulation

机器人 · 2026-10-30，修订于 2026-11-27。以预测触觉状态辅助策略生成动作，对 28 个标准任务做域内与域外测试。 表 2 的 34.1% 和 20.2% 是仿真任务成功率。版本以 v2 正文标题为准。

[出版方或作者原文](https://arxiv.org/html/2611.00455v2)

### P28 · TacInno: Teaching Vision-Language-Action Models the Contact Dynamics Beyond Vision and Action

机电一体化 · 2026-11-19，修订于 2026-11-25。把双指触觉信息用于闭环动作控制。六项任务各测 100 个独立种子，平均成功率 87.5%，对照为 76.8%。 公开 800 段均为仿真，论文所用六任务以外的两个任务与另外的实机实验在表中区分。

[出版方或作者原文](https://arxiv.org/html/2611.26405v3)

### P29 · Multi-Objective optimization of injection molding parameters: an experimental SHAP-Guided memetic NSGA-II approach

智能制造 · 2026-10-26。在同一注塑设备上训练工艺代理并用 SHAP 引导多目标优化，七个帕累托设置回到机器上复测。 四组通过批内重量波动门槛。目录中的质量分级实验是对公开表另做的验证。

[出版方或作者原文](https://link.springer.com/article/10.1007/s00170-026-19387-6)

### P30 · Robot-to-Robot Transfer of Public VLA Checkpoints: Policy-Specific Failure Modes and Training-Free Corrections

机器人 · 2026-11-30。替换夹爪外观与物理配置，以成对回合测不同 VLA 对图像或机械设置修正的响应。 正文比较五种策略。纠正实验逐回合附件包含四种；结果限于 LIBERO-Spatial 仿真。

[出版方或作者原文](https://arxiv.org/html/2611.41730v1)

### P31 · DexHOI: A Dataset of High-Speed Hand-Object Interactions for Understanding and Learning Dexterous Manipulation

机器人 · 2026-11-29。用高速多视角手物动作重建轨迹，训练仿真灵巧手按 400 Hz 的转笔参考轨迹追踪。 结果以笔未掉落的参考时长占比衡量。官方高帧率实录数据需注册领取。

[出版方或作者原文](https://arxiv.org/html/2611.39826v1)

### P32 · Rosetta Touch: a force-matched tactile dataset across sensors

机电一体化 · 2026-11-30。以 9 个压头、三台设备采集的配对触觉信号适配编码器，再用线性模型读出接触力。 原设备未见压头上法向力 R² 为 0.92–0.99；两台额外 DIGIT 为 0.62 与 −0.02。全量采集有 23 个压头；原始数据目前需向作者申请。

[出版方或作者原文](https://arxiv.org/html/2611.41552v1)

### P33 · Deep learning enables 3D manufacturing inspection from a single image

智能制造 · 2026-11-20。用 3,700 个 CAD 模型的渲染图训练单图三维工业测量模型，在 50 个实体零件上测试。 小件数码相机测量误差 71 µm，大件手机为 164 µm。未核到作者开放的全量训练图像文件。

[出版方或作者原文](https://www.nature.com/articles/s44334-026-00123-7)

### P34 · CAE-Bench: Benchmarking AI Agents for Reusable CAE Solver Development

机械 · 2026-11-16，修订于 2026-11-26。让模型从公开工况开发可复用 CAE 求解器，再以未见工况评分。v2 包括 43 道流体题，涉及 340 个工况。 15 个模型中 GPT-6.2 Astra 在可变物理输入任务上的留出平均分为 42.48/100。该平均分覆盖范围大于流体题子集；数据包需审核。

[出版方或作者原文](https://arxiv.org/html/2611.21273v2)

### P35 · Enhancing weld defect detection in low-resolution environments via selective aggregation transformer super-resolution

智能制造 · 2026-11-25。将选择性聚合 Transformer 超分辨率模型置于焊缝缺陷检测器前端，比较退化图像上的检测质量。 四倍双三次退化时 mAP50 从 0.49 提高到 0.52。这个差值对应特定模拟退化条件。

[出版方或作者原文](https://www.nature.com/articles/s41598-026-82193-3)

### P36 · SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning

机器人 · 2026-11-30。从单次人类仿真示范扩展不同物体与位姿，再在真实双臂机器人上评估零样本迁移。 三项任务各超过 96% 的成功率对应论文最大训练规模。收录的三批 300 段示范可用于查看数据结构。

[出版方或作者原文](https://arxiv.org/html/2611.41502v1)

### P37 · Machine learning and symbolic regression enabled process–performance prediction and inverse design for TOPCon solar cells

智能制造 · 2026-11-20。将工艺参数映射到发射极描述符和电池性能，用机器学习代理及符号回归做预测与逆向设计。 高效配方的公开表以 TCAD 为参考，入库误差单位为效率百分点；这里没有产线或电池实测效率。

[出版方或作者原文](https://pubs.rsc.org/en/content/articlelanding/2026/ee/d6ee06674g)

### P38 · Perception Before Simulation: Sketch-Based Generation of Multibody Simulation Code With Vision Language Models

机械 · 2026-11-30 首次提交。作者从 23 个参数化多体模型生成 115 个标准草图，以 12 个开源权重 VLM 比较直接生成、草图加文字和先提取中间表示的方案。纯草图中，先抽取中间表示再由固定代码模型生成 Exudyn 代码，平均成功率为 48.0%，直接由 VLM 生成代码为 23.9%。成功需要通过执行、拓扑、参数和轨迹核对。

复现边界需要单列。115 张标准草图由真值程序渲染，每张包含求解所需的完整信息。三组手绘图只有 8 个模型，其中 A 组参与管线开发，B、C 组重画 A 的布局和参数。论文声明代码、提示词和草图可获取，但其独立制品许可未在本轮核实，因此只收论文和论文表格，不建立核心数据集 ID。

[论文 HTML](https://arxiv.org/html/2611.41871v1) · [arXiv 记录](https://arxiv.org/abs/2611.41871)

### P39 · PULSE: A Synchronized Five-Modality Dataset for Sensorimotor Coordination in Long-Horizon Daily Activities

五模态均对齐到 100 Hz，任务同时覆盖活动识别、细粒度动作、抓握预测、缺失模态与压力/手姿重建。论文采用志愿者不交叉的五折协议；T1 中 SyncFuse Macro-F1 为 0.440±0.063，但相对 CTR-GCN 的差异不显著（p=0.849）。T2 的 DailyActFormer 在 27 人池上取得 verb、noun、joint action top-1 0.292、0.261、0.097。

2026-11-29 · NeurIPS 2026 Evaluations and Datasets Track（Spotlight） · 数据 D43 · [原文](https://arxiv.org/abs/2611.39720v1) · [数据](https://huggingface.co/datasets/velvet-pine-22/PULSE)

### P40 · SafeCasa: A Benchmark Dataset for Physical Safety in Household Robotic Manipulation

六个零样本 VLM 与两个微调模型判断家务操作轨迹的安全、危险起点和理由。975/140 条遥操作/生成轨迹用于训练/测试，另有 249 条策略回放独立测试；Qwen3-VL-8B 与 LLaVA-v1.5-7B 在后者的 Macro-F1 为 69.60 与 67.10。测试的不安全网格按真值危险起点居中，起点定位结论需谨慎。

2026-11-28 · RSS 2026 Workshop · [原文](https://arxiv.org/html/2611.38430v1) · [PDF](https://arxiv.org/pdf/2611.38430v1)

### P41 · Robo-EMG: A Teleoperator EMG Dataset for Learning Robot Manipulation Policies

八通道肌电仅作为训练期辅助监督，推理时不需生理信号。论文在九项真实操作任务上把平均成功率从 40.9% 提升到 58.9%；但本轮没有核到可访问的版本化原始数据页和数据许可，所以只列论文。

2026-11-29 · arXiv · [原文](https://arxiv.org/abs/2611.39508v1) · [PDF](https://arxiv.org/pdf/2611.39508v1)

### P42 · WorldOlympiad 2.0: Evaluating Embodied World Models with a Self-Evolving Agent Harness and Continuous Action Evaluation

论文从 1,100 个参考案例中为五个具身世界模型各分配 500 例（400 公开、100 构造），共执行 2,500 次 rollout。共享 500 例的双臂组中，Fast-WAM、Long-WAM、LingBot-VA 总分为 0.454、0.496、0.519。单臂原生协议下 Cosmos3 与 GR00T 为 0.439、0.643，但两者及双臂组不是完全相同的案例集合，不能按五模型同集榜单解读。GR00T 的 CAE 路径/速度分数仅 0.239/0.146，说明高视觉总分可掩盖动作轨迹漂移或停顿。

自动视觉轨使用 Qwen3-VL-8B-Instruct，连续动作轨从 RGB 恢复；全部失败 rollout 也保留计分。十名人工评审给出的五模型均值排序与自动排序 Spearman ρ=0.90，但前两名相反。公开案例来自既有数据集，存在与模型预训练语料重叠且未量化的风险；200 个构造案例更接近新增评测，但仍按体现匹配分配，而非五模型共享的统一盲测集。

2026-11-30 · arXiv · 数据 D44 · [论文 HTML](https://arxiv.org/html/2611.41757v1) · [固定数据修订](https://huggingface.co/datasets/Chengzhiwww/WorldOlympiad2.0/tree/c1045d937b9344c5845e698fc7575a14d715ae7e)

### P43 · Holosoma-Tracker: Open, Reproducible, and Deployable Humanoid Whole-body Tracking

Holosoma-Local 以约 174,753 段、851.1 小时的五源公开动作语料训练 PPO 全身跟踪器，并在固定 MotionDecode/HumanTracker 协议下与九个已发布基线比较；FastSAC 与 SuperMimic 说明同一跟踪任务也可用更低成本配方训练。Local 的 Locomotion 身体位置误差为 26.81 mm。主 PPO 配方耗约 6,000 L40S GPU·h，MuJoCo Warp 的 SuperMimic 配方为 36 GPU·h，但低误差并不自动等于更高完成率。

在真实 Unitree G1 的四段参考动作上，Global 配合动作捕捉的平均根误差为 0.06 m，Local 与 SONIC v1.1 分别为 0.59/0.65 m；四名操作者的 Kneel-down、Bi-manual、4-in-a-row 遥操作成功率为 72.6%、77.2%、85.2%。作者审计出 HumanTracker 126 段通用步行内容匹配和 MotionDecode 13 段相似步行/慢跑，剔除后排名不变，但训练语料仍覆盖约 90% 的评测工作空间。真机只测四段、遥操作仅四人，不宜把小差异外推为普遍优势。

五个动作源各有自己的访问与许可，组合语料没有独立 DOI、固定版本或统一再分发许可，所以本轮不建立新数据集编号。

2026-11-30 · arXiv · [原文](https://arxiv.org/abs/2611.40248) · [HTML 全文](https://arxiv.org/html/2611.40248) · [本批证据表](../updates/2026-12-02/0424-shanghai/holosoma/)

## P44 · The Mini Wheelbot Dataset: High-Fidelity Data for Robot Learning

作者在多台真实 Mini Wheelbot、三种地面和多类控制参考下记录 1 kHz 主日志、100 Hz Vicon 真值与第三视角视频。论文汇总 383 条轨迹、219.7 分钟、80 次碰撞和约 1,300 万状态转移；Zenodo v2 的 3.9 GB 压缩包采用 CC BY 4.0，当前技术元数据 Created/Modified 为 2026-01-19。论文 Table I 仍将 Racetrack/RL 标为 “Available soon”，所以不能只看总计就断言当前压缩包已覆盖赛车场轨迹。

实际 AI 证据包括：在 100 Hz 状态上用 MLP 做 50 步自回归动力学预测并在一条留出轨迹展示结果；用 Vicon 真值离线核对姿态估计；用小型时间序列 Transformer 从 IMU 序列判断地面、参考类型和机器人实例。Fig. 5 给出准确率随序列长度的曲线，但没有数值表，本批没有从图片像素伪造精确数字。

最大风险是划分信息不足：MLP 只说明一条 hold-out trajectory，Transformer 没有公开固定 split。相邻 1 kHz 行和重叠窗口高度相关，逐行随机划分几乎必然高估性能。复现至少应按 UUID/整轨分组，更强测试应分别留出硬件实例与地面。

2026-01-16 · arXiv v1 · [论文](https://arxiv.org/abs/2601.11394v1) · [数据 v2](https://zenodo.org/records/18260659) · [本批证据表](../updates/2026-12-02/0617-shanghai/mini_wheelbot/)

## P45 · TacVerse：跨视觉触觉传感器的数据与基准

TacVerse 收集七种视觉触觉传感器的 106,800 张真实接触图像：9 类形状 30,094 张、30 类光栅 40,509 张、同步三轴力回归 36,197 张。两种计数维度都能复算到 106,800。论文 2026-06-24 在 arXiv 首发，Advanced Robotics Research 于 2026-09-25 首次上线；数据仓没有版本号或可见 revision hash，因此主清单只固定 2026-12-02 页面快照。

作者先用 SSIM≥0.99 清除相邻近重复帧，再按 contact trial 或完整 trajectory 时间有序切成 60/20/20。MAE 预训练只使用三个任务的训练分区，少样本适配只从目标传感器训练分区抽取 0.5%–10%，验证用于早停、测试保持不动。这比逐帧随机切分可靠，但同一物理形状、压头与传感器仍跨分区；同传感器指标支持新接触试次，不是留一物体泛化。

跨设备下降很大：光栅分类 GelSightMarker 同传感器准确率 0.903，迁移到 MagicGripper/ViTacTip 为 0.054/0.041；力回归 GelSightNoMarker 同传感器 RMSE 0.186、R² 0.590，跨到 ViTacTip 为 1.277/−9.058。MAE 初始化在 Table 5 的四种力回归传感器上均给出最低 RMSE，但在形状和光栅任务并非所有传感器都最优。

数据发布为 CC BY 4.0、总大小 24.7 GB，需要登录 Hugging Face 并同意共享账户信息。由于门控和体量，本批没有下载或镜像原始图像；已保存文件级覆盖、论文精确结果与划分审计。

2026-06-24 · arXiv v1；2026-09-25 · 期刊上线 · [论文 DOI](https://doi.org/10.1002/adrr.70169) · [数据](https://huggingface.co/datasets/Lan-2025/Tactile) · [本批证据表](../updates/2026-12-02/0644-shanghai/tacverse/)

## P46 · PVIS-10K：按物理站点隔离的光伏组件巡检

PVIS-10K v1.0.0 收录 22 个真实屋顶光伏站的 10,065 张全分辨率无人机 RGB 图像，包含 3,516,675 个图像级组件多边形观测，对应 63,632 个物理组件。数据页标示 2026-11-02 发布，技术元数据 Created/Modified 为 11-04/11-05；配套论文于 11-10 首发，日期没有混写。完整发布 31.3 GB，按站点分包，CC BY 4.0。

作者把 12 个宁波站用于训练，6 个不同宁波站用于同城测试，3 个绍兴站和 1 个深圳站用于跨城测试。训练站内部先以 station-disjoint Mask R-CNN 预验证选择 10 epochs，再把四个监督模型从各自原始预训练权重重新初始化，在全部训练站各训练一次。测试站不参与训练或 epoch 选择。SAM 3 不在 PVIS-10K 上训练或微调，但提示 “individual solar panel” 在十张训练图上比较后固定。

HTC 的城市级 Mask AP 在宁波、绍兴、深圳分别为 72.72%、57.98%、90.49%。深圳只有一个测试站，不能把 90.49% 外推成城市总体。SAM 3 在深圳 Mask AP 仅 2.46%，但合并实例后的前景 IoU 仍达 90.28%，说明覆盖指标会掩盖组件合并、拆分与重复，不可代替实例级匹配。

本批已实际取得官方 22 行 station_splits.csv，去除 BOM、规范城市大小写后保存，并复算为训练 5,266 图、测试 4,799 图，总计 10,065。站点隔离能阻止同一屋顶和组件的多视角图像跨训练/测试；不足是最终模型只训练一次、深圳只有一站，发布 COCO 也没有跨图持久物理组件 ID。

2026-11-02 · 数据 v1.0.0；2026-11-10 · arXiv v1 · [论文](https://arxiv.org/abs/2611.13892v1) · [数据](https://doi.org/10.5281/zenodo.23886365) · [本批证据表](../updates/2026-12-02/1256-shanghai/pvis10k/)

## P47 · 模块化机械传动振动基准：7,000 次采集与 20,300 个模型样本

数据 v1 于 2026-01-05 在 Zenodo 公开，包含八种模块化机械传动配置、70 个配置×状态组合，每组合 100 次独立的五秒采集，共 7,000 个 CSV。每文件在 4 kHz 下记录 20,000 个时点，按配置包含 1–4 个三轴加速度计。压缩包为 5.7 GB；官方 README 所述约 15 GB 是解压后的近似规模。数据许可 CC BY 4.0。

论文于 2026-09-14 在 Scientific Data 以已接受、同行评审的 early-access 版本上线；Received 2026-01-07、Accepted 2026-05-11，参考 PDF 生成于 2026-05-19。这些日期分别保留，没有把 PDF 元数据当成发表日。

作者以 21 个统计/频域特征比较 SVM、随机森林、K-Means 与 GMM，并用 1D-CNN 自编码器的 128 维潜变量再次聚类。随机森林在分层五折中达到 0.9926±0.0009 准确率，而 SVM 仅 0.1342±0.0019。统计特征上的 K-Means/GMM ARI 为 0.0732/0.0839；自编码器特征反而降至 0.0085/0.0088，说明无监督表示几乎不能恢复 17 类标签。

关键审计是实验单位。论文分类表 support 合计 20,300，恰好等于官方配置的 7,000 次采集按同步传感器数展开：300+1,000+1,800+1,800+3,300+3,300+4,400+4,400。因此 20,300 是传感器级三轴样本，而非独立机械运行。论文只说明普通 stratified 5-fold，没有按原始 acquisition、采集会话、配置或故障件分组；来自同一五秒运行的多个同步传感器可能跨折，固定装配与传感器位置也可能成为捷径。0.9926 只能视为该随机分层协议内结果，不能解释为跨会话、跨装配或新故障件泛化。

完整 ZIP 体量较大，本批未镜像；实际下载并逐字节核验了官方 README，SHA-256 为 `e59034afa43920168c0cbde7a7fdfb1bd19c102db797d7b4b0281da72b70904d`。论文许可为 CC BY-NC-ND 4.0，故原 PDF 只用于核验，没有上传。

2026-01-05 · 数据 v1；2026-09-14 · 同行评审 early-access · [论文](https://doi.org/10.1038/s41597-026-07435-5) · [数据](https://doi.org/10.5281/zenodo.18151812) · [本批证据表](../updates/2026-12-02/1416-shanghai/vibration_ai/)

## P48 · NeuralActuator：用执行器遥测联合学习动力学、外力与电机状态

NAD 在三种真实机械臂上记录状态、命令与执行器遥测。当前官方 revision `88838bce278e381a830a71af83e27dfbb1dac414` 有 417,146 行、3.31 GB，MIT 许可。任务表合计 485 个轨迹分配；OMX 两个名义 no-force 任务复用 20 条已有轨迹，因此是 465 条独立轨迹。430 个视频覆盖 OMX 与 SO-101；数据卡“430 of 450”是 Franka 加入前没有更新的旧句。

模型是使用九帧历史的 1.44M 参数 Transformer，联合输出可微模拟中的等效力矩代理、三维外力与接触门、以及 Joint 3 电机状态。OMX 在约十秒/600 步滚动中的 J1–J4 MAE 为 3.1/2.8/3.2/3.1 度，推力计聚合 MAE 从 0.08 N@100 到 0.10 N@600。SO-101 在 500 步的力 MAE 为 0.47–0.73 N；Franka 五载荷的平均力 MAE 为 0.28 N@500。电机状态四条留出轨迹上 accuracy/precision/recall/AUC 为 91.0%/84.5%/96.2%/0.95。冻结 NeuralActuator 后，两项真实行为克隆任务分别从 80% 提升到 92.5%、从 85% 提升到 95%，但每任务只有 40 次试验。

划分限制决定了指标含义。OMX/SO-101 的 validation/test 是与训练相同命令轨迹的重复执行；Franka 也共享 lift-and-hold 任务和相同载荷值，只留一条重复 trial。尤其 Franka 输入使用记录的未来位置 q(t+5)，0.28 N 只能称为 future-conditioned offline 结果，不能当作因果在线力估计。任何再训练都应按完整 trajectory 分组，不能随机拆行或重叠九帧窗口。

本批实际下载 Franka 200 g 测试轨迹 `200_006.csv`：929 行、72 列、1,020,944 字节，SHA-256 为 `86d49d30d60821021a6da1a884937f49be601999bba47cda00cb9d3ff7234cf9`。仓库保存前 100 行原始样本及清洗版；清洗只把 force_x/y 的 `-999` 哨兵置空并增加 missing 标记，force_z 的 −1.962 N 保持不变。

2026-07-13 · arXiv v1 / RSS 2026 · [论文 DOI](https://doi.org/10.15607/RSS.2026.XXII.159) · [数据](https://huggingface.co/datasets/frankzydou/NAD) · [本批证据表](../updates/2026-12-02/1601-shanghai/neural_actuator/)

## P49 · LUSITANOv2：真实织物产线检测与时间分区审计

LUSITANOv2 v1 于2026-09-23在Zenodo公开，次日期刊论文上线。数据来自2024年6月至12月实际运行的葡萄牙织物检查线，共25,120张4096×1024 RGB线扫图像：12,654张含缺陷、12,466张无缺陷，原始YOLO框18,557个。官方train/val/test为17,596/5,012/2,512张，完整分包37.6 GB，CC BY 4.0。

论文实际比较三种监督检测器。RT-DETR-L在测试集的mAP@0.5为0.610，Faster R-CNN为0.597，YOLOv12n为0.592；后者只有2.57M参数且mAP@0.5:0.95最高，为0.372。四次独立100-epoch分辨率实验把有效织物内容从256×64提高到640×160，mAP@0.5由0.449升至0.598。统一YOLOv12n的3×3迁移矩阵显示明显域差异：TILDA→LUSITANOv2为0.059，ZJU-Leaper→LUSITANOv2为0.009；反向仅0.035/0.024。九种只用正常图训练的方法中，SuperSimpleNet图像AUROC为0.72，PaDiM为0.68，但作者没有发布可复算极性与逐图分数的统一manifest。

本批实际下载并完整解析457,000字节官方标签包，SHA-256为`b878d857886f11c09cbbabd448f3125ed6ba6e5ca9f1ec95e17ff2de23909c0b`。12,654个文件和18,557行均复算一致。发布的`dataset.yaml`只声明类别0，但标签包有68行类别1、16行类别2，分布于69文件；训练集另有3个零面积框。删除零面积框后为18,554个有效框，恰与论文几何表一致。test中8个含非零ID的文件共有15行，这与论文兼容cohort过滤8个标签异常文件的说明一致。

更重要的是时间分区风险。按文件名毫秒时间戳排序，相邻≤1秒的6,634对中3,029对跨官方分区；以≤1秒间隔形成的连续段中，有1,300段混合多个分区，覆盖6,725个标签文件。76个采集日有72日同时进入三个分区，最近跨分区文件只相差0.448秒。这不能证明相邻图一定属于同一物理缺陷，但在连续线扫产线中强烈提示布料、照明和相邻帧指纹泄漏。官方指标可用于论文可比，实际泛化还需按布卷、生产批次或连续时间块分组留出。

2026-09-23 · 数据v1；2026-09-24 · 期刊上线 · [数据](https://doi.org/10.5281/zenodo.22150068) · [论文](https://doi.org/10.3390/electronics15194403) · [本批证据表](../updates/2026-12-02/1640-shanghai/lusitanov2/)

## P50 / P51 · MFGNet-Gear：公开全量数据晚于实际 AI 实验

MFGNet-Gear 是机械齿轮质量检验的合成三维基准：12 种齿轮设计与 G0/P0/W0/R0 四种质量类完全交叉，每格 500 件，共 24,000 件；每件同时有毫米尺度 PLY 网格和从其表面采样的 100,000 点 XYZ 点云。数据 DOI 的注册记录创建于 2026-04-24，作者镜像的当前网格 revision 为 2026-05-17；arXiv v1 是 2026-07-11，IEEE 正式数据描述是 2026-11-03。这些日期分别保留。

实际 AI 证据来自更早的 2024 Manufacturing Letters 论文：两个 PointNet++ 改造网络分别执行 12 类设计分类与单设计四类缺陷分类，报告最高 100% 和 85% 准确率，并得到 0.681 mm 的最佳采样间距。2026 数据描述明确承认旧实验只使用子集，完整 12×4 组合尚未系统评测。因此 85% 不能写成跨设计泛化成绩，100% 设计分类也主要说明网络能读取齿数和内外径等大尺度几何。

划分风险有三层。第一，同名 PLY 与 TXT 是同一合成零件的两种表示，必须按 filename stem 绑定，不能跨分区。第二，随机实例划分会让相同设计和相同缺陷生成分布同时出现在训练、验证、测试中；跨设计缺陷识别应另做 leave-one-design-out。第三，数据完全合成且不含指定扫描仪噪声，任何随机合成留出都不能代表 synthetic-to-real 部署。

本批从固定作者 revision 实际下载 T20ID10 的四类首个 PLY，记录原文件 SHA-256，并解析二进制小端 float32 顶点与三角面。四个样本均无越界面索引；P0 样本网格显著更密（168,246 个顶点），且有 4,070 个重复坐标。按原顶点序号等距抽取每类 64 点，生成 256 行、保留毫米单位的 CC BY 4.0 代表性子集。全量论文验证另报告 24,000 点云全部通过、23,990/24,000 网格通过严格闭合检查，10 个失败网格全部属于 P0；OD 恢复 MAE 为 0.0067 mm。

2026-04-24 · 数据 DOI 记录；2026-11-03 · IEEE 正式描述；2024-10 · 实际 AI 实验 · [数据](https://doi.org/10.7302/qrdj-n812) · [正式描述](https://doi.org/10.1109/IEEEDATA.2026.3749527) · [AI 实验](https://doi.org/10.1016/j.mfglet.2024.09.159) · [本批证据](../updates/2026-12-02/1737-shanghai/mfgnet_gear/)

### P52 · RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments

论文把多源真实机器人视频经分层去重、Real2Sim 与独立 QA 转成 10,807 个 Isaac Sim 交互任务，并在 500 个专家核验留出任务上评测 11 个具身 coding agent。单次尝试成功率中 GPT-6.2 Astra 为 85.8%，最佳开源基线 DeepSeek V4.1 Flash 为 10.0%；以约 17K 条 GPT-6 Astra 轨迹微调 Qwen3.6-35B-A3B 后从 0.8% 升至 21.2%。

论文于 2026-11-23 首发，固定数据 revision 于 2026-11-26 发布。测试任务未用于收集 SFT 轨迹，但训练与测试仍来自相同上游域和构建流水线；GPT 系列与其余模型使用不同 harness，每任务只运行一次。公开任务包含 oracle、verifier 与 tests，复现评测必须在受控环境中隐藏这些文件。约 17K 条教师轨迹未随环境包发布，真实 Franka 仅有一次绘图展示，不能视作统计性实机验证。

2026-11-23 · arXiv:2611.31002 · [论文](https://arxiv.org/abs/2611.31002) · [项目页](https://lab.einsia.ai/robo-universe/) · [固定数据](https://huggingface.co/datasets/Einsia/RoboUniverse-10K)

### P53 · RGB-based visual encoding of vibration data for gearbox fault diagnosis using U-Net segmentation model

论文使用四方向振动传感器的健康/断齿数据，将每行的最大值、均值和最小值归一化为 RGB，再随机抽样填入 16 个 64×64 block，以六层 U-Net 预测人工特征空间中的二类分割掩码。讨论部分报告十个负载各 500 张图、总计 5,000 张，训练 10 epoch；总体 accuracy 为 99.87%，IoU/mAP 为 99.74%。

高分存在严重的独立性问题：400/100 划分在随机合成图之后实施，没有按原始文件、负载、连续时间段或设备留出；同一原始行可能重复进入训练和测试图像。随机图块的空间邻接也没有物理或时间含义，论文明确说明分割不代表齿轮箱上的故障位置。因此该结果只能视为同一台架、同一二分类样本池中的人工图像分割结果，不能作为跨工况或跨设备泛化证据。

原始数据于 2018-06-02 首发，机构元数据 2025-10-08 更新，论文于 2026-06-22 正式发表。OEDI/Data.gov 将机构数据标为 CC BY 4.0；Kaggle 镜像标为 CC BY-SA 4.0，两者没有混作同一许可版本。

2026-06-22 · PLOS ONE · doi:10.1371/journal.pone.0350838 · [论文](https://doi.org/10.1371/journal.pone.0350838) · [机构数据](https://catalog.data.gov/dataset/gearbox-fault-diagnosis-data)

## P54 · MouldIt：注塑多任务时序表征学习

MouldIt 从 FORinFPRO-HIMD 的一个真实 Erlanger Träger 混合注塑周期出发，构造压力单模态的六类数据与压力—温度—超声多模态的九类数据。模型是卷积—注意力时序 VAE，同时重构输入并分类已知故障；未知故障分数结合类条件 Mahalanobis 距离和重构误差。对照包括 kNN、逻辑回归、随机森林、PCA、PCA+随机森林和 accept-all。

实验覆盖 50 至 16,000 周期九档规模。每档按类平衡后做 60%/20%/20% 训练、验证、测试划分；未知检测逐个将一种故障模式从训练与验证中完全移除，再放入测试，所有运行重复三种子。16,000 周期时，单压力模态 balanced accuracy 为 99.1±0.5%、unknown AUROC 为 0.937±0.016、排序损失为 6.0±0.7%；多模态排序损失为 1.0±0.3%，与 PCA+RF 的 1.1±0.1% 接近。

最重要的边界是：这些划分只隔离了故障模式标签，没有隔离底层物理来源。所有周期都由同一真实周期、同一零件和同一材料复制扰动而来，故障幅度也没有以真实故障校准。类别人为均衡，5% FPR 对生产可能偏高；KLD/分类权重还在一条也进入最终 sweep 的种子/折上选择。截至本轮未找到公开实现或合成脚本。因此论文能说明“此生成器上的数据效率与开放集检测”，不能证明真实产线或跨零件泛化。

数据 v1 于 2026-06-18 发布、技术元数据 2026-07-30 修改；论文 v1 于 2026-11-10 首发，二者分别记录。

2026-11-10 · arXiv:2611.13646v1 · [论文](https://arxiv.org/abs/2611.13646) · [数据](https://doi.org/10.5281/zenodo.20744054)

## P55 · HiTopAI：AI 辅助人机协同结构逆设计

HiTopAI 将“用户可能希望修改的结构区域”建模为图像分割任务。数据从 TopoDiff 的 30,000 个 64×64 二维拓扑优化设计出发，经筛选、骨架化并自动生成最长构件或最复杂节点掩码；每个保留拓扑再做三次旋转和两种镜像，连同原图形成六个变体，总计 109,722 对。模型是 128×128 U-Net，以 BCEWithLogitsLoss、Adam 5e-4、dropout 0.15 训练，论文报告随机 70%/10%/20% 划分。

21,944 对测试样本上，最长构件和最复杂节点的平均 IoU 分别为 0.58 与 0.45。最长构件测试中，38% 的 IoU 位于 0.3–0.5，16.0% 不高于 0.20；作者指出部分低分来自骨架化生成标签自身的错误或歧义。单个数值 L 形支架演示的线性屈曲载荷提高 39%，设计时间比简化对照多 15 秒；没有实体制造或真实工程师用户实验。

主风险是划分顺序。论文先生成六种几何变体，再对 109,722 对随机划分，未说明按原始 TopoDiff 拓扑分组。同一结构的旋转/镜像近重复可能跨训练、验证和测试，因此“true held-out test”并不等于源拓扑独立测试，IoU 可能偏高。109,722/6 推得约 18,287 个基础拓扑，这个推算值应与 pair 数分开报告。更严格协议应以源拓扑 ID 分组，并增加边界条件/载荷场景留一外推。

复现信息还有两个矛盾：方法段一处写 early stopping 基于 test loss，紧接着又写 validation set 用于监控；DataCite 描述称仓储分为 training/testing、可再拆 validation，而论文称固定 70/10/20。当前文件 manifest 应进一步核验。

arXiv v1 于 2026-01-15 首发，Figshare 数据 DOI 于 2026-09-09 发布，正式期刊于 2026-11-10 上线。DataCite rights 字段为 CC BY 4.0，但描述另写仅限学术、教育和研究用途，商业再利用前应澄清。

2026-11-10 · Communications Engineering · doi:10.1038/s44172-026-00818-x · [论文](https://doi.org/10.1038/s44172-026-00818-x) · [数据](https://doi.org/10.6084/m9.figshare.33472327)

## P56 · ME-AD：真实工业机械臂渐进退化异常检测

ME-AD 记录 Mitsubishi Electric RV-7FM-D1-S15 六自由度机械臂的循环拾放运行。作者移除关节 3 减速器润滑脂，使机械磨损从名义健康阶段逐步发展到实际故障。Zenodo v1 含约 17,000 个循环、3 个运动族和 7 个预设任务；每个采样点为六关节的位置、速度、加速度与力矩，共 24 路信号，约 280 Hz。发布包同时提供原始逐循环 CSV、清洗 PKL、低通信号、train/healthy/faulty 划分和处理脚本。

论文对各关节分别拟合高斯过程逆动力学，以预测不确定性归一化力矩残差形成 UACE，再在关节间聚合为 aUACE。核函数比较包括 RBF、参数与半参数形式；基线包括残差动力学、MVT-Flow、LSTM-VAE、Isolation Forest 和 One-Class SVM。SP+aUACE 在强分布偏移场景 5、6 的 AUROC 为 0.989 与 0.972，七个 ME-AD 场景最低不低于 0.972；作者还在 voraus-AD 上做外部方法比较。在线处理报告中位约 0.647 秒/循环、约 1,134 samples/s，高于数据的约 280 Hz 采样率，但这不是实时安全认证。

关键边界是实验独立性。约 17,000 个循环全部来自同一台机器人、同一种关节 3 缺润滑故障和同一次连续 run-to-failure，物理独立寿命样本仍为 n=1。相邻循环共享退化阶段和运动轮廓；任何随机逐循环划分都可能严重泄漏。较可信的复现实验应按时间块、运动族、速度与退化阶段成组，并在 RUL 设置中只以前缀训练、末端寿命盲测。当前结果不能证明跨机器人、跨关节、跨故障机理或独立寿命重复的泛化。

数据 v1 于 2026-06-23 创建并发布；文章 online-first / ePub 为 2026-10-30，卷 104 页面标示 2027-04。未来卷期没有被误写成首次公开日期。

2026-10-30 · Robotics and Computer-Integrated Manufacturing · doi:10.1016/j.rcim.2026.103453 · [论文](https://doi.org/10.1016/j.rcim.2026.103453) · [数据](https://doi.org/10.5281/zenodo.20817531)

## P57 · 变速感应电机同步振动：六模型基准与滚窗泄漏审计

数据来自一台 0.8 kW 三相感应电机。Siemens S7-1500 PLC 和 INVT GD20 VFD 控制 10–50 Hz 五档速度，两只 ADXL355 分别装在轴承座与电机框架，以 4 kHz 在同一中断周期内取得六通道振动。条件覆盖 5 kg/空载和正常、松动、水平错位 3/5 mm、垂直错位 3/5 mm，共 60 个源 CSV。

论文对 100 点滚窗提取 42 项时域、频域和跨传感器特征，RF、XGBoost、MLP 的 12 类 accuracy 为 99.79%、96.73%、92.96%。直接使用 200×6 原始片段时，ResNet、DenseNet、CNN 为 96.32%、95.53%、93.66%。这些是确实在该数据上运行的 AI 实验，但不能按 headline 数字直接解释。

核心问题是评估单位。作者先合并全部速度/负载，描述 IQR 剔除与 StandardScaler，再做滚窗，随后以 random_state=42 随机分层 80:20。同一连续文件中的相邻乃至重叠窗口可跨训练/测试，预处理也可能见到测试分布；论文没有报告留一速度、留一负载或跨设备结果。因此 99.79% 标为 critical 泄漏风险。本批推荐按整文件分组：10/20/30 Hz 训练、40 Hz 验证、50 Hz 盲测，并仅在训练文件拟合预处理器。

原始包实测还修正三项事实。Figshare v1 的四文件总量是 56,019,938 bytes，不是论文所写 1.72 GB；两份原始 ZIP 解压 CSV 为 136,668,734 bytes、2,383,824 个有效行。所有 CSV 都是六列匿名表头 0..5，没有论文表 8 所写 label 列，标签实际来自路径。一个 LOAD_5KG/10HZ 水平错位 3 mm 文件有 78,684 行，约为标称 10 秒记录两倍。清洗子集按每文件等距 100 行覆盖全部 60 文件，保留原始值并增加路径、工况、行号和时间。

数据 v1 于 2026-08-07 发布，CC BY 4.0；论文于 2026-09-14 发布为可引用的已接受同行评审 Article in Press。论文 Data availability 一处把 DOI 误排为 3174634339，表 7、参考文献和 Figshare 官方 API 均确认正确条目为 31746343。

2026-09-14 · Scientific Data · doi:10.1038/s41597-026-08143-w · [论文](https://doi.org/10.1038/s41597-026-08143-w) · [数据](https://doi.org/10.6084/m9.figshare.31746343.v1)

## P58 · PCB-IND：真实量产 PCB AOI 数据的检测基准与批次审计

论文在真实量产 PCB 外层蚀刻 AOI ROI 上评测 YOLOv3-tiny、YOLOv5n、YOLOv8n/s/m/l、YOLO11n、YOLO26n、Faster R-CNN、RT-DETR-r18 和 D-FINE-n。YOLOv8n 的 mAP@0.5 为 0.762，YOLOv8l 的 mAP@0.5:0.95 为 0.581，RT-DETR-r18 的 precision 为 0.806。硬件为 RTX 4090 24 GB，主软件环境为 PyTorch 2.3.1；出版方正文没有报告 epoch、batch size、optimizer 或随机种子，所以只算部分可复现。

数据时间需分开：Zenodo v1 在 2025-12-19 首发，当前 v4 / revision 3 于 2026-04-24 发布，论文于 2026-06-27 上线。官方 v4 ZIP 为 101,336,845 bytes，MD5 `1325f8dffeb73bef4db34fbd22b31ec5`；本轮实际下载并核对一致。

官方称 4,789 张图和 5,932 个实例。逐文件审计表明 YOLO 的确有 5,932 条原始行，但 `5799_t_038` 有一个零高度框；有效 YOLO 框、COCO annotations 和可解析 VOC objects 均为 5,931。`6194_b_017.xml` 还是 249 个 NUL 字节，而对应 YOLO/COCO 标注有效。三份图像副本逐字节一致，但“标注语义严格一致”不成立。

官方 pHash 去重移除了 57 张近重复图，本轮也没有发现逐字节相同图跨 split；但 685 个 BatchID 中有 125 个横跨集合，涉及 1,233 张图。54 个批次跨 train/val，63 个跨 train/test，8 个跨 val/test。因此论文结果只说明官方图像级划分，不能解释为未见生产批次泛化；严格研究应按 BatchID 分组重新划分。

2026-06-27 · Scientific Data · doi:10.1038/s41597-026-07684-4 · [论文](https://doi.org/10.1038/s41597-026-07684-4) · [数据](https://doi.org/10.5281/zenodo.19723114)

## P59 · TrussGraph：917,098 个桁架图的三级 GNN 基准

TrussGraph 以五类对称二维桁架为对象，在每个 typology、panel 数和固定 LHS seed 组合中先生成 5,000 个参数向量，再过滤几何无效项，得到 917,098 个独立 JSON 图。构型规模为 Pratt 175,388、Howe 178,230、K-Truss 100,234、Warren 349,994、Fink 113,252。每个 JSON 同时保存节点、边、面/环、荷载、位移、杆件轴力、Euler 屈曲估计、质量和长度统计。

论文给出确实在数据上运行的三级 AI 实验。4 层 GINE 在 Pratt 8-panel 测试集预测节点位移：Ux 的 MAE/RMSE/R² 为 2.47/4.76/0.906，Uz 为 20.48/39.14/0.824。MPNN 预测杆件轴力的 MAE/RMSE/R² 为 0.217/0.338/0.934，拉压符号正确率 93.79%。由预测边力读出的图级静力作用为 5.60/8.36/0.725。模型、任务、指标三者均可核，但正文只称 test set，没有披露 split 大小、比例或按图/seed/构型的分组规则，也未给 epoch、batch size、optimizer 和训练随机种子。

数据的物理含义必须谨慎。论文使用跨度 20 m、总载荷 1 N、E=1 N/m²、A=1 m² 等名义基准，并明确说明响应是需按实际载荷、弹性模量、截面积、屈服强度和密度缩放的系数。JSON 中 SI 形式的 Units 字段不能把 Ux/Uz、axial_f 或 Mass 自动变成可直接用于工程判断的物理实值。

版本也发生实质变化。旧记录 10.5281/zenodo.18419272 于 2026-01-29 发布；当前记录 10.5281/zenodo.21841194 于 2026-08-07 发布、11-05 更新，未给语义版本号。五个 ZIP 的字节数和 MD5 均与旧记录不同，PKL 文件名也从 imported_graphs_* 改为 imported_JSON_*。本批实下载当前 Fink.zip：291,356,304 bytes，MD5 与平台一致，113,252 个 JSON 与论文计数一致。每个 7/9/11-panel × 10 seeds 组合选最小实际存在 graph_id，共 30 图；全部通过 JSON、路径元数据、有限数值、边引用、连通性与外力平衡检查。

更严格的研究应按 seed 成组留出，并增加留一 typology 或 panel 数外推。否则随机图级 split 只验证同一生成器分布内插值，不能证明跨构型或真实桁架泛化。

2026-10-30 · Scientific Data · doi:10.1038/s41597-026-08450-2 · [论文](https://doi.org/10.1038/s41597-026-08450-2) · [数据](https://doi.org/10.5281/zenodo.21841194)

## P60 · THUD++：动态室内移动机器人的六类 AI 基准与实包口径修正

THUD++ 结合真实移动机器人和 Unity 仿真数据。RGB-D 部分共 90,175 帧，其中 PUDUbot2/Kinect V2 真实采集 5,191 帧，Unity 合成 84,984 帧；覆盖 13 个场景、91 个类别和超过 2,000 万标注。配套资源还包括三场景行人轨迹以及闭环导航仿真器。真实 RGB-D 约 15–30 fps，位姿来自 40 fps V-SLAM 与轮式里程计，论文实测时间对齐仍可能有 0–3 帧误差。

AI 证据覆盖六类任务。3D 检测在真实 Canteen 与合成 Supermarket 比较 F-PointNet、ImVoteNet、DeMF；DeMF 动态/静态 mAP 分别为 28.56/45.43 与 34.51/38.24。RGB-D 分割比较 ACNet、RedNet、ESANet、SA-Gate；SA-Gate MIoU 为 Canteen 58.34%、Supermarket 83.19%。九条固定合成序列用于 ORB-SLAM3、RTAB-Map 与 DynaSLAM 的 ATE/RPE/coverage 评测。Social-GAN、PECNet、Social-STGCNN 在 Gym、Office、Supermarket 做 70%/15%/15% 轨迹预测；Social-STGCNN ADE 为 1.18、1.36、1.55。ORCA、DS-RNN 和 AttnGraph 在包含额外障碍的 500 个随机未见案例上评测成功率、碰撞率、导航时间和社会路径效率。

本批完整下载 419,423-byte Trajectory_Dataset.zip，平台和实测 MD5 均为 946fa5a8c0a77f3a381e51a1a1e38fef。逐行解析三个原始 TXT 得到 37,549 个位置观测、6,343 个场景内唯一 frame ID、1,259 个场景内 pedestrian ID；无坏行、重复键、非有限数值或轨迹倒序。论文正文却写 6,363 frames / 1,257 tracks，摘要还把“over 6,000”描述为 pedestrian trajectories。当前数据包与文本口径不一致，应以固定文件校验和和实际计数报告。另有 307 行超出文件名编码的“valid range”，未擅自删除。

评估独立性仍不足。论文只说轨迹均匀采样后按 70/15/15 划分，未说明是否按 scene+pedestrian_id、时间块或滑窗源分组，也没有 split manifest 或 seed；同一人的重叠/相邻窗口可能跨训练与测试。重定位的两条随机测试序列没有 ID，导航的 500 个随机未见案例也没有 case manifest。轨迹和导航均为 Unity 合成，不能视作真实行人分布或物理机器人安全验证。

时间方面，预印本 2024-12-11 首发；当前 Zenodo 数据 2026-02-04 发布；Scientific Data 论文 2026-08-06 首发；当前 Version of Record 为 2026-11-23。Zenodo 记录为 CC BY 4.0，但官方 README 说明 20GB RGB-D.zip 只是一份 demo，完整 RGB-D 在外部 Google Drive 且没有 Zenodo 文件级校验和。

2026-08-06（当前VOR 2026-11-23） · Scientific Data · doi:10.1038/s41597-026-07993-8 · [论文](https://doi.org/10.1038/s41597-026-07993-8) · [数据](https://doi.org/10.5281/zenodo.18459791)

## P61–P62 · MOTOR：随机窗口高分与时间块泛化落差

MOTOR FAULT DETECTION DATA 来自一台 0.2 kW 三相感应电机台架。三轴振动、三相电流和三相电压共九路信号由 dSPACE 以 50 kHz 同步记录；10 个 20 秒文件覆盖健康/故障、空载、0.4/0.8 Nm、运行中缺相和启动即缺相。Figshare v1 有 22 个文件、总计 5,539,105,703 bytes，包含 CSV/MAT 双格式信号与标签。完整标签 MAT 实测为 19,982 个窗口、13 类；最小类 99，最大类 2,197。

2025 年 Scientific Data 数据论文使用 1000 点窗口、500 点步长，把每窗展平后训练 Random Forest，报告 accuracy 99.82%、precision/recall 0.9982、F1 0.9983。这个实验确实在公开数据上运行，但论文没有披露 train/test 比例、seed 或记录级切分。相邻窗口共享 50% 原始点；若在窗口生成后随机拆分，训练和测试会直接共享采样区间。论文还把公开 CSV 描述为每步 10 个特征，而实包表头是九个信号通道，复现时必须以文件为准。

2026 年 Machines 复核把窗口改为 500 点、无重叠，并比较 Logistic Regression、Linear SVM、Random Forest、Extra Trees 和 MLP。随机分层 80/20 下，RF accuracy/Macro-F1/MCC 为 0.9922/0.9682/0.9914；按每类时间顺序以前 70% 训练、后 30% 测试后，降为 0.6857/0.5856/0.6591。1,000 次 bootstrap 的 95% CI 为 accuracy 0.6747–0.6973、Macro-F1 0.5715–0.5993、MCC 0.6476–0.6712。这一落差直接量化了连续信号窗口随机混合造成的评估偏高。

严格块划分下，振动单模态 RF 的 Macro-F1 为 0.6420，高于全部模态简单拼接的 0.5856；加入频域扩展反而降到 0.5226。振动模型在 30 dB 和 20 dB 特征级高斯扰动下又降到 0.5052 和 0.3252。这里的噪声加在提取后的特征上，不能等同于真实传感器噪声。

“strict block”仍不是完全独立测试：同一 CSV 或采集会话仍可能同时进入训练与测试，只是时间段不同；没有留一会话、留一电机或跨日期验证。论文也没有发布训练代码、固定 split manifest 或模型训练 seed。因此 0.5856 比随机高分更可信，但仍不能代表跨设备泛化，更不能直接当作真实电梯现场性能。

本批完整下载官方标签 MAT，MD5 与 Figshare 一致；对 FILE 1 的官方 byte-range 前缀清洗出 1,000 个完整九通道行。子集中只有 201 个唯一行，999 个相邻对中有 799 对完全相同，进一步说明“采样行/窗口数”远大于独立物理实验数。严格研究应在产生窗口前先按设备、会话、日期或完整记录分组。

2025-08-22 · Scientific Data · doi:10.1038/s41597-025-05437-3 · [数据论文](https://doi.org/10.1038/s41597-025-05437-3) · [数据](https://doi.org/10.6084/m9.figshare.27216219.v1)

2026-08-07 · Machines · doi:10.3390/machines14080903 · [复核论文](https://doi.org/10.3390/machines14080903)



## P63 · 跨显微镜钢铁微组织：配准域偏移基准与随机切分风险

该数据将 20 个淬火或淬火—回火钢样中的贝氏体/马氏体区域，在 Olympus LSM、Leica DM6000 和 Zeiss Axio Imager M2 三台光学显微镜上重复成像。配置覆盖 20×、50×及 LSM 100×，并系统改变光圈、曝光和滤镜。所有 ROI 先对齐到共同参考再标注，因此同一物理位置的标签可以跨成像条件复用。最终为 5,327 张图块：贝氏体 2,477、马氏体 2,850；20×/50×/100×分别为 2,529/2,551/247 张。

论文确实做了 AI 实验。候选骨干为 DenseNet-201、Inception-v4、ResNet50 和 VGG16（含/不含 batch normalization），权重比较随机、ImageNet 和 MicroNet；encoder 全部可训练，loss 为 categorical cross entropy。统一输入为 256 px，20×原生 96 px 图被上采样；扩增只用水平/垂直翻转和随机 90° 旋转，batch size 8，加入 class weights。最佳 Inception-v4 + ImageNet + ImageNet 标准化在全数据随机 80/20 上的 F1 为 99.91%。

跨倍率结果比 headline 更有信息：20×训练、50×验证仅 57% accuracy，反向为 83%；全显微镜 50×训练对 20×也是 83%。Leica 50×迁移到 LSM 100×为 93%，与二者相近的物理像素尺度一致。作者随后把 20×保持在原生 96 px，并把高倍率验证图下采样：50×验证从原流程的 56%升至89%，全数据排除完全相同训练文件的验证从57%升至96%。这直接表明原来的跨倍率失败很大部分来自上采样纹理而非材料信息不足。

本批对官方 XLSX 的 5,327 行全部重算。`(SampleIDHarm, Phase, PatchID)` 只有 228 个物理补丁组；其中 12 组各18个变体、175组各19个、29组各38个、12组各57个。全部图片都有跨成像配置的配准伙伴。若逐图独立随机 80/20，理论期望约 98.8% 的物理补丁组同时跨 train/test。论文未发布 split manifest，所以不能反推出实际跨组数量，但 99.91% 显然不能当作未见材料或未见 ROI 泛化。

论文 Table 1 把 “without leakage” 明确定义为从验证集中排除训练 samples 本身，即使验证来自同一过滤子集；它没有承诺排除同物理位置的配准变体。这里要区分研究目的：用同一 ROI 配准对比较显微镜域，能够控制形貌，是合理的 paired/correlative 实验；但它不独立检验新形貌。更可信的报告应同时给出按 `SampleIDHarm` 留出的新材料测试、按 `(SampleIDHarm, Phase, PatchID)` 成组的未见补丁测试，以及明确标注配对关系的域迁移测试。

数据页标示 v1 于 2026-04-28 发布，技术 Created/Modified 为 2026-05-26；论文 VOR 为 2026-09-25。官方单 ZIP 为 301,907,090 bytes、MD5 `4fc9b0567c218e9e5290985da4d62a74`、CC BY 4.0。本批没有上传不完整全包，而是从官方 ZIP 中精确提取完整元数据和 14 张代表图，逐张验证 CRC32，并发布完整清洗 CSV、中心目录、分组多重性和 SHA-256。

2026-09-25 · Scientific Reports · doi:10.1038/s41598-026-73141-2 · [论文](https://doi.org/10.1038/s41598-026-73141-2) · [数据](https://doi.org/10.5281/zenodo.19851246)


## P64 · PADL：整 Trial 留出的结构动态载荷识别与测试选择风险

论文研究从结构加速度响应反演动态外载荷。数值对象是一座两跨四层框架：梁柱有限元共 80 个单元、216 个自由度，跨度与层高均为 0.4 m。六条 tapered-sine 载荷分别施加在第二层；响应由 Newmark-β 计算，再加入 20% 高斯白噪声，四层各布置一个加速度观测通道。

PADL 先用一个故意很粗糙的 4-DOF 模型做 FRF 反演，生成近似载荷和全状态；这些物理先验与实测响应一起输入两层 LSTM，最后用线性全连接层预测载荷，以 MSE 训练。纯 DL 基线使用相同 LSTM 架构、只输入响应。FEM 基线则保留 216-DOF，但故意把密度设为真值 90%、刚度设为 120%，模拟模型失配。

切分单位是本条目最值得保留的优点：只用 Trial 4 训练，Trials 1–3、5–6 整体测试，没有先切成滑窗再随机混合。论文表1中，PADL在五个测试Trial的R²依次为0.97、0.99、1.00、1.00、0.99，平均0.99；纯DL为0.87、0.92、0.97、0.95、0.76，平均0.89；失准FEM为0.94、0.95、0.92、0.80、0.67，平均0.85。结果说明物理增强在同一结构、同一载荷族内对幅值/频率变化有明显帮助。

但“整Trial留出”不等于无偏盲测。只有1条训练Trial、5条测试Trial，没有独立验证Trial、重复噪声seed或置信区间；论文图3和发布CSV在每个epoch都计算test R²，然后报告epoch 50停止。若停止点或超参数参考了测试曲线，测试集已参与模型选择。本批因此把直接时序泄漏评为低、test-as-validation评为high。所有Trial仍来自同一216-DOF仿真结构和tapered-sine生成族，不能外推到真实结构、不同几何、脉冲/随机载荷或现场噪声。

本批完整下载Mendeley v1的7个CSV，共6,130,008 bytes，逐文件SHA-256与官方API一致。三个矩阵文件无header，必须以216×216数值矩阵读取；默认`pandas.read_csv`会误成215×216。`Section_22_meanR2-test.csv`的首行引号损坏，数据行仍为三列；原件保留，清洗表明确恢复PADL/DL/FEM。

文件还揭示正文近似口径。名义1000 Hz对应实际999.8756 Hz，时间范围0–10.000244 s；六条载荷绝对峰值10.8339、9.6355、9.0232、8.1814、6.4701、4.6858 N，与正文概述的约9.6–3.7 N不完全一致。复现应使用文件时间和载荷列。发布包没有训练代码，也未给滑窗长度数值、hidden size、optimizer、batch、seed和完整归一化实现，所以属于数据与曲线可核、训练过程部分可复现。

2026-08（月精度） · EWSHM 2026 / e-Journal of Nondestructive Testing · doi:10.58286/33748 · [论文](https://doi.org/10.58286/33748) · [数据](https://doi.org/10.17632/xrxgpn9njw.1)


## P65 · RoboInF：任务完成不等于指令忠实执行

RoboInF 把机器人操作的“达到终态”和“按要求执行”拆成两个指标。八项双臂仿真任务各有 6–12 个指令分支；兄弟分支保持相同初始场景和机器人状态，只改变目标对象、手臂、路线、顺序、开合角度、接触区域或运动细节。Task success（TR）只看任务终态，Joint success（JR）还要求轨迹、接触和事件序列满足全部指令约束。

论文的 AI 实验确实暴露了两者差距。八任务等权平均中，π0.5 在 clear 域 c2c 的 JR/TR 为 52.4/79.3%，转到 randomized appearance 的 c2r 为 42.2/68.5%；OpenWAM 对应为 34.0/70.0% 与 19.3/59.1%。只推理 agent 在 clear 域也没有消除差距：GPT-6 Astra 为 17.6/28.9%，Qwen3.8-Flash 为 8.2/14.7%。因此仅报告任务完成率会把“完成了错误对象、错误手臂、错误路线或错误顺序”的执行算作成功。

RoboInF-4K v1.0.0 于 2026-11-23 发布。原始设计的 4,242 个 clear 案例由训练 2,520、验证 861、测试 861 组成；公开带专家轨迹的只有训练+验证 3,381 条。全量约54.5 GB，含 955,781 个同步采样时点、3,823,124 张四视角图像，以及机器人状态/动作、相机标定、关键点、接触、分割与中间表示。测试只公开场景和指令，专家动作、参考判断及隐藏 checker 不公开。

本批完整下载四份公开评测 JSONL 和训练/验证 manifest，并固定数据 revision `1893df2369cd9316f4ef56928252ae309d90471d`。实算 `task+scene_id` 后，训练 336、验证 115、测试 115 个场景单位两两无交集；精确初始场景泄漏得到控制。但三组 split 之间都有同一套 71 条指令文本，这不是未见语言模板测试。同一场景的 6–12 个分支共享初始状态，861 个测试 case 也不能当作 861 个独立场景。`test_clear` 与 `test_random` 更是同一批 861 个 case 和 115 个场景的配对外观条件。

隐藏 test 判断降低针对公开标签调参的风险，却造成复现边界：公开数据不能单独重算论文的测试分数。正式比较必须匹配 RoboTwin 资产、物理、渲染、相机、策略和依赖；仅相同 scene seed 不保证完整初始状态一致。发布包提供运行器与策略接口，但没有模型权重、训练代码或公共评分服务。所有轨迹来自仿真，不能视为真实机器人安全或迁移证据。

2026-11-23 · arXiv:2611.30555v1 · [论文](https://arxiv.org/abs/2611.30555v1) · [数据](https://huggingface.co/datasets/JGuo666/RoboInF-4K) · [项目页](https://sjtu-deepvisionlab.github.io/RoboInF/)


## D67 · 直流伺服电机：最新 v13、分组基线与单次采集边界

该数据来自一台无外部机械负载的 3PI12.06 有刷永磁直流伺服电机和 ELL 14010 四象限晶闸管变流器。四种状态为正常、基础松动、速度调节器失调和电流调节器失调；每种状态再分不反转与手动约4秒反转。最多覆盖1%–100%的13个设定转速，但速度调节器失调受物理限制只到65%。官方定义98个 condition×speed 工况点；电流BIN、振动计WAV、手机M4A和振动计点测XLS按顺序而非同步采集，每种传感器在每个工况只录一次。

数据首次公开于2026-06-18，当前最新v13于2026-10-12发布。Data in Brief数据论文于2026-11-19首次在线可见并明确引用v12。逐文件比较v12/v13的本批98个文件：91份XLS、metadata和四份quality文件等97项ID、大小和SHA-256完全相同；唯一变化是根README被替换，把引用从带版本DOI改为概念DOI。因此实验数据没有因v13改变，论文与最新数据版本仍应分开标注。

官方元数据实际有385个测量文件、8,254,802,598 bytes；理论98×4应为392，少的7份都是低速点测XLS。另有一个normal_with_reversal/100%的电流BIN只有11.264秒而非20秒；94/98个振动计WAV含不超过0.9347%的数字限幅样本；所有WAV/M4A有约0.27/0.40–0.41秒一致静音开头。电流BIN是与安培成比例的伏特值，但没有公开换算系数。

数据论文没有报告AI模型结果，故不计入核心论文表。本批对全部91份点测XLS、2,588条原始读数运行可重做四分类基线。每个工况点仅从velocity、acceleration、displacement提取mean/std/median/min/max/IQR共18项特征；转速、反转标志、日期、路径和标签均不作为输入。固定比较Logistic Regression、RBF-SVM、Random Forest和ExtraTrees，seed=42，无调参。

随机分层5折的最佳Macro-F1为0.3934；留一转速组为0.5307；但完整留出一个condition×reversal采集系列时，最佳RBF-SVM Macro-F1仅0.1913、accuracy 0.2198，接近四分类机会水平。较高的留一转速结果仍共享同一台电机和同一轮采集，不能解释为跨会话、跨设备或跨负载泛化。任何先切窗再随机分配的高分风险更大，因为采样点和窗口并不是独立物理重复。

本批完整重分发91份CC BY 4.0点测XLS、根元数据、质量文件和官方API清单；98个小文件共852,777 bytes，平台与本地SHA-256全部一致。8.25GB波形全量保留官方入口。更严格的后续实验至少需要多台电机、多负载、多日期独立复测，并在产生窗口前按设备/会话分组。

2026-10-12（v13） · [最新数据](https://doi.org/10.17632/g28trvywnx.13) · 2026-11-19 · [数据论文](https://doi.org/10.1016/j.dib.2026.113451) · [本批基线](../updates/2026-12-03/0646-shanghai/servo/baseline/model_results.csv)


## P203 · GADS：可解释排序的总体优势尚未成立

GADS不是直接比较异常设备与正常设备的原始传感值。它先用保留设备身份的XGBoost预测KPI，再对每个CV折的留出观测计算TreeSHAP；每个特征因此得到异常设备和正常设备池两组归因分布，最后用一阶Wasserstein距离排序。这个设计能检测“原始物理分布看似一致、但模型敏感性改变”的机制变化，输出是工程检查优先级，而不是自动确诊。

论文的SECOM Dataset B结果需要按scenario seed而不是按单条记录理解。四个主场景等权MRR为0.739，joint-L2 GLM为0.713，但配对区间包含0，去掉一个场景后总体排序会反转。S2/S3的GADS MRR为0.713/0.873，S4-main降至0.371；S4-null在没有真实根因时FAR@1仍达0.55。生产数据只有806 substrates、765 parameters且未公开，GADS在那里也没有优于全部基线。

SECOM真实公开的是1,567条制造记录、590个匿名sensor columns、标签和时间戳；论文中的设备身份、故障机制与标签是半合成的。作者在80% construction split上拟合中位数与标准化后再应用全表，这不使用标签，却让CV测试折参与了协变量预处理；五折也没有按设备分组。因此结果只支持已知设备的新观测排序，不支持新设备泛化。数据2008年公开，论文2026-12-03上线，两条时间线不能合并。

2026-12-03 · doi:10.3390/bdcc10120416 · [论文](https://doi.org/10.3390/bdcc10120416) · [数据](https://doi.org/10.24432/C54305) · [本批工件](../updates/2026-12-04/1819-parallel/gads_secom/)


## D68 · 纵向车削预测性质量：75件随机参数测试与跨材料落差

汉诺威大学数据来自DMG Mori NTX 1000车铣中心的10 mm干式纵向车削。三种材料为20MnCr5、EN AW-6082和41Cr4，各151次切削，共453次。每次切削记录测力、加速度、主轴/进给轴电流与转矩、位置、速度、位置误差和主轴转速等18路信号，并测量表面粗糙度Ra/Rz和直径误差。完整HDF5为1,029,955,508 bytes，实算SHA-256为`2a2078e2ac91f484220dbd01c2ddc454a106d0e967706b1f3ca457cad6681e19`。

数据于2026-06-01创建并更新，未给语义版本号；Data in Brief论文于2026-10-09首次在线。Crossref把卷69编排为2026-08，但这不是首次上线日。数据许可为CC BY 3.0，论文为CC BY 4.0；两者没有混作同一许可。

实际文件包含8,154个时序数据集、255,691,779个数值。加速度为20 kHz，其余信号存为1 kHz。本批按每路`segment_start/segment_stop`只截取稳定切削段，共31,701,150个数值。HDF5实际信号键为`aX/aY/aZ`和`FX/FY/FZ`，与论文表的`AccX...`、`ForceX...`不同；更严重的是全部8,154个`signal_source`属性都写成`numerical_control`，无法区分测力计、加速度计与控制器信号，复现时必须使用明确映射和论文Table 2，而不能盲信该属性。

数据论文没有训练AI模型，故不进入核心论文表。本批以一次完整切削为独立样本，从18路稳定段各提取mean、std、RMS、median、Q25、Q75、min、max、peak-to-peak共162项特征，并另用切深、切速、进给和材料硬度。材料名、sample ID、时间、measurement ID、Ra/Rz、切后直径和直径误差等均不作为输入。固定比较Ridge、Random Forest、ExtraTrees和HistGradientBoosting，无调参、seed=42。

论文称75次随机参数切削用于测试，三材料各25次，但文件没有split字段。逐条检查发现恰有75个参数三元组在全数据只出现一次，各材料25个，且全部位于论文给定的0.5–1.0 mm切深、100–300 m/min切速和0.1–0.3 mm进给范围；剩余378次为重复网格点。因此本批把这75件作为“推断官方意图测试集”，同时明确它不是作者发布的manifest。

在378→75划分上，仅用工艺参数和硬度的ExtraTrees预测Ra为MAE 0.0845 µm、R² 0.9826，预测直径误差为MAE 2.029 µm、R² 0.9453。加入162项信号后，两项目标的最佳R²反而降至0.9393和0.9241；这说明新刀片、规则工艺网格下的同实体预测主要由工艺设计驱动，不能把高分归功于多传感器。

留一材料暨留一sample ID更严格：工艺+信号的Ra最佳为Random Forest，MAE 0.2646 µm、R² 0.8666；直径误差最佳为Ridge，MAE 5.700 µm、R² 0.6948。此时信号把直径误差的最佳R²从工艺特征的0.4742提高到0.6948，显示传感器对跨材料确有增量信息。但每种材料只有一个sample ID，三折同时混合了材料变化与个体工件变化，仍不能称为跨工件稳定验证。

外推限制还包括：每次都使用新刀片，没有刀具磨损；论文记录部分加速度受切屑撞击溢出、铝材可能有积屑瘤/黏附但没有逐切削标签；同材料70/30时间切分仍共享实体。真正面向产线的验证需要每种材料多根工件、多批次、多刀具寿命和独立日期，并在切窗前先按完整实体/会话划分。

2026-06-01 · [数据](https://doi.org/10.25835/9xffqwnc) · 2026-10-09 · [数据论文](https://doi.org/10.1016/j.dib.2026.113325) · [本批基线](../updates/2026-12-03/0805-shanghai/turning/baseline/model_results.csv)


### D69 · MetaXFam-D: a distinct-rasterisation benchmark for cross-topology generalization of metamaterial homogenization surrogates

新版作者RF随机混合/跨族C11 R² 0.90971/0.33881（20组合中位数）。本轮ExtraTrees每臂训练688条；20个四族组合分别在共同测试样本上对比，混合与跨族R²中位数0.95761/0.66473，20/20混合更高，配对差中位数0.28934。 首发日期对应22族谱系；当前记录11月4日修改。29族扩展池7190行完整包含推荐集3096张，不可合用为训练与独立测试。 [本轮数据审计](../updates/2026-12-03/0900-parallel/metaxfam/)


### D70 · RoboDyna Benchmark v2

每模型每协议在90配置各评估10个留出种子，共5400次仿真。排除20种组合留出的表II同步/异步成功率依次19%/16%、11%/12%、6%/5%。 最早可见数据提交2026-08-18；首次对公众开放的确切日期未披露。11-19更新数据卡。35任务/81配置/1,374,883帧；双格式为相同回合。论文30任务/70配置，其余550条未进入该比较。 实取回合4000完整20,442字节Parquet：95帧的action逐值等于同帧observation.state，此回合做同帧回归会产生平凡零误差。 固定版 hit_target/opt1 的 50 个示教回合共 7,224 帧。逐文件验证上游 SHA-256 后，按相同行和 14 维轴序比较，7,224/7,224 帧的 observation.state 与 action 完全一致，逐标量相等 101,136/101,136 对。 [本轮数据审计](../updates/2026-12-03/0900-parallel/robodyna/)


同批复查既有数据：[D67 跨反转模式的 56 个配对工况](../updates/2026-12-03/0900-parallel/servo/) 与 [D68 训练量相同、测试切削相同的材料留出](../updates/2026-12-03/0900-parallel/turning/)。


### D71 · Data and MATLAB Code for Geometry-Grouped Machine Learning and Prospective CFD Validation of Heat Exchanger Manifold Designs

开发集留一几何复算Additive RSM R² 0.99848。六例冻结预测中压降MAE 4.372 Pa、R² 0.99961；最大流量偏差GPR MAE 0.355百分点、R² -0.57855、MAPE 45.09%。 36个开发工况只来自12个几何体各3档流量，必须按几何分组。六例只改变到未见的19.5/20.5 mm集流管直径，不代表未见拓扑。盲测时间先后只有作者文件声明，没有独立可信时间戳。 [本轮证据](../updates/2026-12-03/0952-parallel/heat_exchanger_cfd/)


### D72 · RecoverBench: A Systematic Benchmark for Error Recovery in Robotic Manipulation

1360场景各运行一次、最多500环境步、首次成功判据；π0.5 Recovery六任务非加权平均RSR 48.6%，pick_place 31.7%，stack 76.7%。 六项仿真任务、12类错误技能、两个难度。10598条由973条人工、668条MimicGen生成与8957条增强轨迹组成。训练与评估错误后状态零重合，但106条基础干净轨迹跨两边共用；训练池有12组两两重复状态。 [本轮证据](../updates/2026-12-03/0952-parallel/recoverbench/)


### D73 · Dataset for integer-cycle aligned windowing and int8 fault diagnosis of a PMSM current-sampling channel

两周期窗LOCO Macro-F1 0.999111，复现发布页0.9991；留一速度0.999037，留一电流命令降至0.409142。固定256点窗LOCO 0.980252、留一电流0.335910。 54个连续采集条件；13500行只有4994个唯一十维向量，但精确重复都限于同一条件，LOCO折间零逐值重合。没有训练脚本、模型、int8权重、固件、延迟或flash记录，标题中的int8部署不可核验。 [本轮证据](../updates/2026-12-03/0952-parallel/pmsm_current/)


### D74 · KM-IAD

正常图训练、正常与真实异常图测试；论文摘要报告图像级AUROC 94.1%。本批未重训；2384产品图按ZIP CRC32与字节数无完全重复。 13产品类；压缩包实测1603正常训练、288正常测试、493异常测试。官方数据页写2385/1604，与压缩包及论文摘要各差1。493掩码中19对跨两个产品类逐字节相同，对应产品图不同。 [本轮证据](../updates/2026-12-03/0952-parallel/km_iad/)


### D75 · Robo-SWE: An Executable Issue-Resolution Dataset Mined from Robot Software Repositories

236项统一执行；当前固定版每任务18次、共4248次完整周期评估。七种设置平均解决率43.9%–56.5%；论文主要五设置的3540次实验另行表述。 103个ROS、63个模拟/物理、32个算法、38个机器人学习任务；五个仓库占133/236。48项带unfair/minor_issues/questionable自动标记，尚未人工双人核验。测试通过不等于真实机器人行为正确。 [本轮证据](../updates/2026-12-03/0952-parallel/robo_swe/)


## P95 · 波纹通道 RF：内插近满分不等于工况外推

4,608个CFD case形成完整离散因子网格。随机80/20同时共享六个几何组和全部Re/Pr/Da/孔隙率/厚度水平，两个目标R²达到0.999143与0.999991；六折LOGO按波幅/波长组留出后仍有0.978920与0.997534。真正完全留出Re水平时，折均值R²却降到-0.409153与-2.907005，说明随机森林在未见Re上的外推比常数基线更差。论文PDF仍是Journal Pre-proof，2026-12只作卷期月；数据v1、DOI注册和v7日期分别记录。

2026-09-16（Crossref DOI首次注册） · [论文](https://doi.org/10.1016/j.aitf.2026.100051) · [v7数据](https://doi.org/10.17632/5b5n3cg32n.7) · [证据包](../updates/2026-12-03/1827-parallel/wavy_channel_v7/)


## P96 · FOREST：真实仓储世界模型，但输入含事后代理

FOREST在ARMBench成功stow上把pre-stow布局、物体属性和动作意图映射为post-stow instance masks。Direct/Sweep随机80/20测试分别为6,558/5,350，FOREST-J新物体N-IoU为0.7021/0.6422；DLO下游MAE为0.0184/0.0280。四步rollout的N-IoU从0.6992降至0.3871，但第四步只有16条链，不能据此下强结论。

关键部署边界是论文在训练和测试都使用从真实post-stow图中提取的canonical新物体mask。作者把它解释为额外接触面相机的proof-of-concept代理；现有induct图并不能直接提供该视角。随机事件拆分也没有证明bin/session隔离。数据本身2025年已发布，2026-10建立官方HF仓、11月才在项目新闻宣布迁移；三者没有混作论文日期。

2026-02-12 · [论文](https://arxiv.org/abs/2602.13347v1) · [官方数据](https://huggingface.co/datasets/amazon/armbench-stow-success-prediction) · [证据包](../updates/2026-12-03/1827-parallel/armbench_stow_forest/)


## P97 · SUSU-IMMF：窗口级99.48%与跨健康电机误报37.01%

三个物理特征引导的卷积/循环自编码器只用健康参考电机训练。每个工况按时间60/20/20分为训练、验证和阈值标定，并在边界前删除三个重叠窗；其他电机条件独立测试，十次运行准确率99.48±0.09%。六个留一频率/负载实验为96.95±0.06%–99.99±0.01%。然而交换健康参考电机后，另一健康电机的误报率达到37.01%，显示设备身份/结构差异是实质域偏移。

窗口数不是独立电机重复，每类故障基本对应单一实体配置。论文M1–M5与当前Zenodo M1–M7编号不一致；转子、轴承和修改健康机可按语义映射，但论文定子M3无法仅凭发布页唯一对应当前M5/M6/M7，精确原始文件复现仍需作者交叉表。

2026-11-19 · [论文](https://doi.org/10.3390/machines14111381) · [数据](https://doi.org/10.5281/zenodo.23046466) · [证据包](../updates/2026-12-03/1827-parallel/susu_immf/)

## P98 · AI4I温度预测：随机窗高分与顺序留出的巨大落差

在10,000条AI4I合成记录上，论文比较四种深度网络与持久性、线性回归、随机森林和MLP。随机重叠窗口下CNN-LSTM-Att的R²为0.899±0.006，按行序70/15/15并purge后降至0.305±0.089；自回归h=1–30也没有深度模型超过持久性。独立审计进一步确认随机测试窗1499/1499都与训练共享原始记录，而顺序协议三组原始记录交集均为0。正文一处把默认间隔写成G=9，但公式、主代码与6993/1488/1489计数实际对应G=10。

2026-11-18 · [论文](https://doi.org/10.3390/machines14111375) · [证据包](../updates/2026-12-03/1934-parallel/ai4i_leakage_controlled/)

## P99 · 自然塑料机器人工作流：2026 protocol不等于新实验

OT-2机器人制备与SVM/ANN主动学习实验首次发表于2024年；2026年新增的是Nature Protocols流程和Zenodo工作簿。当前工作簿可完整重分发，但Active-Learning测试的15/15组成都在训练中，标签也都可由训练行变换复原，因此不能把这份公开划分作为无泄漏验证。固定记录还没有protocol所称的Python代码。

2026-11-16 · [Protocol](https://doi.org/10.1038/s41596-026-01449-4) · [原始实验](https://doi.org/10.1038/s41565-024-01635-z) · [数据](https://doi.org/10.5281/zenodo.20807885) · [证据包](../updates/2026-12-03/1934-parallel/natural_plastics/)

## P100 · RMS振动预测：严格时间顺序，但任务范围很窄

12种统计、深度和基础模型在共同预测起点上使用128步上下文并预测1/8/32步。DB1最低MAE分别为0.0202/0.0283/0.0290 g，但领先监督模型区间重叠。主结果来自一条0 Nm健康录制，14个故障文件只是已故障条件的独立测试，不是故障发生轨迹；滚动origin还重复使用目标点。结论只能用于派生RMS预测，不能解释为诊断、预警或RUL。

2026-08-12 · [论文](https://doi.org/10.3390/s26165118) · [数据v6](https://doi.org/10.17632/ztmf3m7h5x.6) · [证据包](../updates/2026-12-03/1934-parallel/vibration_rms_forecasting/)

## P101 · SPARC：真实赛场系统成绩与离线数据仍未对齐

SuperOdom/SuperLoc、RB-TRG和A*在平坦配置报告100%成功、倾斜配置7/10，但没有基线、消融或置信区间，低层locomotion控制器也非公开。Zenodo有两条ROS2序列共2,268,102 messages和三张地图，但两条序列同机同日同场，无连续外部位姿真值，且没有冻结到逐trial成绩。它可作为真实系统记录，不应冒充可归因到某模块的标准离线基准。

2026-11-11 · [论文](https://arxiv.org/abs/2611.15443v1) · [数据](https://doi.org/10.5281/zenodo.23002951) · [证据包](../updates/2026-12-03/1934-parallel/sparc_lrc/)

## P102 · 启动电流Bayesian GMM：25/25不是普通准确率

论文用25条频谱做100次随机留出，对每个样本的100次类别概率取均值后阈值，GMM二/三分类均为25/25；logistic与soft-max分别为22/25和20/25。每类只来自一台实体电机，标签与设备身份完全混杂，公开43条记录也没有映射到论文25条；分类器/Stan代码、seed和逐split结果均未发布。因此该结果只证明同试件内的聚合判别，不证明跨电机泛化。

2026-03-06 · [论文](https://doi.org/10.3390/en19051328) · [数据](https://doi.org/10.5281/zenodo.17048028) · [证据包](../updates/2026-12-03/1934-parallel/startup_bayesian/)

## P103 · IMU–RTLS WAR：论文范围大于公开文件覆盖

Gross WAR的814,065行真实RTLS样本比较Industrial DBscan、LSTM和RF，aggregate micro-F1为87%、86%、82%；Fine WAR的1,215,951行公开CSV比较Transformer、ResNet和SqueezeNet，macro-F1为82.0%、84.3%、85.2%。然而论文承诺的Gross精确划分sheet实际为空，Fine边界表只有49而不是50个完整装配。公开Fine文件只有单组Acc/姿态字段且无RFID列，不能把系统层的“两IMU+RFID”直接当作公开数据覆盖。

2026-10-21 · [论文](https://doi.org/10.3390/s26206665) · [数据](https://doi.org/10.5281/zenodo.23266446) · [证据包](../updates/2026-12-03/2006-parallel/war_imu_rtls/)

## P104 · VLA推理预算：主要结果可重算，但独立block并非全通过

SmolVLA两个配置和π0.5一个配置各在800配对LIBERO episode上满足原共同主要分析的−5pp界限；从原始JSON重算的成功率分别为61.25→66.75%、61.25→64.125%、89.25→89.375%。首确认B1状态10–19与探索网格最高状态18部分重合；只看B2或B2+B3时，联合S4/K10配置下界为−6.5pp/−5.375pp，均未过界。全部为仿真，56–58%的预测调用延迟降幅不是实体机器人的端到端任务耗时。

2026-11-04 · [论文](https://doi.org/10.3390/robotics15110227) · [v1.2.0数据](https://doi.org/10.5281/zenodo.23610014) · [证据包](../updates/2026-12-03/2006-parallel/vla_inference_budget/)

## P105 · 跨台架轴承诊断：排名依赖方向与监督量

九架构在旧CWRU、PU、SEU上做六个有向迁移和k=0/1/5/10/20目标监督，十个配对种子。官方补充包的216个k0对k20模型对中，106个均值差反号、89个变化经Holm校正支持、31个在两个端点均有方向相反的显著优势，说明不存在稳定的通用排名。PU物理轴承留出分数仅0.378–0.436，而同轴承录制隔离为0.864–0.916；两协议训练量3840与4800不等，所以差值还不能纯归因于轴承外推。

2026-12-01 · [论文](https://doi.org/10.3390/machines14121429) · [证据包](../updates/2026-12-03/2006-parallel/cross_rig_bearing/)

## P106 · DUDU-BLDC 1.5：记录级有效不等于跨电机有效

五台真实BLDC电机产生50条20kHz九通道记录，每条派生8窗。论文正确按`recording_id`做嵌套五折×三重复；两个不受标签—电机群完全混杂的同电机任务BAcc为0.760和0.758。motor-held-out降至0.500和0.554，五台中四台估计为0.500。另三项电气对比因Healthy/Mech与Elec/combined来自不同电机群，只能作探索性结果。

2026-09-07 · [论文](https://doi.org/10.3390/machines14091019) · [数据](https://doi.org/10.5281/zenodo.21776488) · [证据包](../updates/2026-12-03/2006-parallel/dudu_bldc_15/)

## P107 · MSM/HBAF：实验级隔离下保留跨机负结果

开发用563条切削路径/11个实验做5×3成组外层，另有192/3历史验证、172/5冻结内部和1585/37跨机器。HBAF的MCC/PR-AUC从开发0.6383/0.8552降至内部0.4587/0.5820，再降至跨机0.1040/0.2809；XGBoost跨机为0.4068/0.8138。没有实验跨分区，但目标机结构与历史结果曾被查看，不能称严格source-only独立确认；作者当前产物也只复现开发阶段而不声称现行最终Internal/External输出。

2026-10-24 · [论文](https://doi.org/10.3390/a19110915) · [数据](https://doi.org/10.34740/kaggle/ds/8392825) · [证据包](../updates/2026-12-03/2006-parallel/hbaf_msm/)


### P108 · Bearing Fault Diagnosis with Tool-Augmented LLM Agents

在Paderborn与XJTU-SY旧轴承数据上比较峰值匹配、CNN、三种开源LLM、单/多Agent和固定规则。完整轴承划分避免窗口跨集合，但unseen-speed仍复用相同六个轴承。官方逐行结果显示论文摘要中的0.673只属于220-case E1；全360 case的MAS为0.5694，XJTU为0.3875。rules-only已有0.664，且271条受检陈述中151条被工具输出反驳。

2026-11-23 · Information · 数据 D123 · [原文](https://doi.org/10.3390/info17121197) · [审计包](../updates/2026-12-03/2159-parallel/tool_augmented_llm_bearing/)

### P109 · Leakage-Free Evaluation of ML/DL Models for Inverter-Driven PMSM Fault Diagnosis

以连续块五折、guard band和时间内验证评估18种分析模型、19种深度模型及两种集成，正确避免重叠窗口的直接随机泄漏。CatBoost为98.99%，但九类各自只有一条记录；标签、采集顺序和热历史仍完全混杂。温度单独达99.24%，而1°C偏置令CatBoost降到47.41%，所以结论只适用于九条已见记录内部。

2026-11-23 · Electronics · 数据 D124 · [原文](https://doi.org/10.3390/electronics15235458) · [审计包](../updates/2026-12-03/2159-parallel/pmsm_inverter_leakage_free/)

### P110 · Mobile Markerless + IMU Joint-Angle Fusion

30名参与者LOSO下，融合把膝/肩/肘RMSE复现为7.89°/6.88°/8.16°；公开代码与作者结果表逐值一致。仍须注意：主分析先用持出OMC参考筛选162/180条记录，逐记录对齐也使用OMC，MLP含未来±0.5秒，而半幅ROM是健康信号的人为压缩。

2026-12-03 · Sensors · 数据 D125 · [原文](https://doi.org/10.3390/s26237633) · [审计包](../updates/2026-12-03/2159-parallel/joint_angle_fusion/)


## P111 · XAI-grounded LLM：遵循归因不等于找到物理根因

固定包公开了五种分类器、校准/选择性预测、IG归因及1,296条四LLM解释记录。TEP按simulation run分组，XGBoost macro-F1为0.9160；CWRU同录制内1D-CNN为0.9976，但独立3hp仅0.5151。clean EA@1在TEP从0.3854升至0.9792、CWRU从0.3000升至1.0000，说明提示能让LLM跟随所给证据；错误排序对照也表明它会忠实跟随错误归因。

2026-11-26 · [论文](https://doi.org/10.3390/s26237478) · [工件v1.0](https://doi.org/10.5281/zenodo.24284078) · [证据包](../updates/2026-12-03/2232-parallel/xai_llm_fault_diagnosis/)

## P112 · MS-VibMambaNet：记录级设计较严谨，但提升很小

20个OEDI齿轮箱记录按文件/负载隔离，主F1为0.982、LOLO为0.977±0.004，模型0.91M参数且2.8 ms/window；相对CNN–BiLSTM–GRU只高0.003 F1。论文没有公开source assignment ledger、逐样本预测、权重和主分段/校准成员，故可收录方法结果，但不能称已端到端精确复现。

2026-12-01 · [论文](https://doi.org/10.3390/eng7120679) · 数据 D55 · [证据包](../updates/2026-12-03/2232-parallel/xai_llm_fault_diagnosis/)

## P113 · QADST：高伪标签精度没有自动转化成跨工况性能

KAt轴承与齿轮箱都先按完整record留出；六种方法共享编码器和更新预算，十个paired seeds固定测试分区。5%标注时QADST轴承/齿轮准确率为90.33%/37.58%，但FixMatch轴承为93.09%、Mean Teacher齿轮为40.70%。齿轮517个接纳标签中512个集中在健康或最深裂纹；window-random比record-held-out高14.99–20.52pp。KAt公开且CC BY-NC 4.0，准备后的齿轮信号只可索取。

2026-12-03 · [论文](https://doi.org/10.3390/pr14233921) · [证据包](../updates/2026-12-03/2232-parallel/today_rotating_machinery_audit/)

## P114 · ResNet1D–Transformer：99%常规结果不能覆盖域移位

MaFaulDa常规准确率99.34±0.05%，但只比Only-CNN高0.12pp；记录级五折优势不显著（p=0.6231）。同一实验台跨速降至89.12%，未见严重度77.78%，CWRU为83.44±8.65%。先按record/file划分再用50%重叠窗避免直接跨集合泄漏；测试文件全段Z-score在流式部署下仍有未来统计风险。两数据官方页未见标准再分发许可，故只链接。

2026-12-03 · [论文](https://doi.org/10.3390/machines14121445) · [证据包](../updates/2026-12-03/2232-parallel/today_rotating_machinery_audit/)

## P115 · PreDist：真实换热站预警，但没有独立事件测试集

93个换热站提供11,930,730行十分钟数据、73个故障报告和65个normal events。三类AE逐事件训练，训练结束距七天测试窗两周；conditional AE的accuracy/F0.5/precision/recall为0.98/0.83/0.92/0.60，平均提前4.0天。但criticality阈值/超参数与汇总报告复用同一事件语料，人为50:50故障/正常还会高估真实precision/reliability。

2026-04-28 online · [论文](https://doi.org/10.1016/j.energy.2026.141178) · [数据v2](https://doi.org/10.5281/zenodo.19496480) · [证据包](../updates/2026-12-03/2232-parallel/predist/)

## P116 · SMAW DETR：官方test几乎全部与训练共享原始照片

71张原始焊缝照片被切成448个有缺陷tile，再扩增为五折归档。DETR/ResNet-50报告mAP@0.5>0.76、mAP@[0.5:0.95]约0.56和71%专家验证。但文件名可恢复原始拍摄ID：test的47个ID中46个也在train/validation；字节零重复不能消除同源切片/增强泄漏。应按71个原始照片ID重新group split，且需要补回无标注tile才能评估洁净焊缝误报。

2026-08-03 online · [论文](https://doi.org/10.1080/09507116.2026.2708882) · [数据v1](https://doi.org/10.17632/f7j76vz53p.1) · [证据包](../updates/2026-12-03/2232-parallel/smaw/)

## P117 · PhysiOmniDuplex-Bench：真实交互回放，不是机器人运动闭环

1,507个会话比较五个实时多模态服务；目标定位各100会话命中率为3%–81%，说话人感知在130段同源录制的原始/降噪回放上评估，全双工任务报告及时回复与首音频延迟。数据含198真实环境、659采集场地和650模型生成会话，不能全称机器人实录；公开benchmark无封存split，商业API会漂移，语境约束0–3重评分judge仍待核验。

2026-11-30 · [arXiv v1](https://arxiv.org/abs/2611.40424v1) · [固定数据修订](https://huggingface.co/datasets/AgiBot-PhysiOmniDuplex-Bench/PhysiOmniDuplex-Bench/tree/fd7b058c771c852b0493cd1af450b426ae48d774) · [证据包](../updates/2026-12-03/2232-parallel/physiomniduplex_bench/)


## P118 · 跨视图轴承寿命：实体轴承留出优于随机窗，但仍缺字节级复现

冻结Qwen2-VL读取STFT/CWT/GASF，三路CNN残差与数值特征经TCN回归RUL。XJTU-SY按15个轴承轮换留出，RMSE 0.082±0.004；PHM官方6 learning/11 test角色不变，full-run RMSE 0.091±0.004；CWRU按161个记录文件评测，准确率94.4%、macro-F1 0.953。三套旧数据没有明确标准再分发许可，本批只归档CC BY论文的26条逐轴承结果。代码、权重、固定split/prediction manifest和完整prompt未公开。

2026-12-01 · [论文](https://doi.org/10.3390/machines14121423) · [证据包](../updates/2026-12-03/2342-parallel/bearing_life_prediction/)

## P119 · 跨负载断条诊断：先分recording再切窗，低负载仍失败

399个有效recording来自2020旧IEEE DataPort数据。跨负载插值时CNN与MOMENT-LoRA bridge均为0.82 recording accuracy，冻结bridge为0.62；高负载训练到0.5/1.0 N·m测试时所有方法只有0.22–0.40。统计以recording为单位做McNemar和bootstrap，避免重叠窗伪重复；但只有一台电机、代码仅可索取，MOMENT预训练污染无法排除。

2026-11-29 · [arXiv v1](https://arxiv.org/abs/2611.39203v1) · [旧数据DOI](https://doi.org/10.21227/fmnm-bn95) · [证据包](../updates/2026-12-03/2342-parallel/broken_rotor_bar/)

## P120 · APRO：公开480项物理推理评测，但没有隐藏测试集

六个VLM在三个模拟器的11项任务上评测。R1全模型平均从图像49.2%升至oracle evidence 63.1%；R3中Argon十轮内跷跷板96%，Sol推箱100%，却普遍难以主动生成信息性动作。所有config只有公开train split，答案与scene也公开；同一item的多步证据必须按配对条件处理。工具操作每任务10项且纯仿真，未来模型还可能受公开答案污染。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.03204v1) · [数据固定修订](https://huggingface.co/datasets/Kyunnilee/APRO/tree/61aec21c9abb289e7da04ad11a7d67c245b57462) · [证据包](../updates/2026-12-03/2342-parallel/apro/)

## P121 · Neso：18K成功轨迹能蒸馏机器人能力，但不是独立测试集

Neso-27B在LIBERO-Spatial为70.6%，由18,249条成功轨迹蒸馏并继续RL的Neso-4B为71.6%；LIBERO-Enhance固定75 episodes的三级成功率为64/64/36%，RoboDojo general pick-up为60%，OpenArm真机为12/40。数据只有train且只收成功轨迹，随机逐轨迹拆分会泄漏同scene/task/initial-state近邻；训练域、OOD、跨模拟器和真机结果必须分开。真机基线分母不等且无置信区间。

2026-12-01 · [arXiv v1](https://arxiv.org/abs/2612.02557v1) · [固定数据修订](https://huggingface.co/datasets/molinx-ai/Neso-18K/tree/68c367810eb45a50b61722440dd9f293f9b1e8f2) · [证据包](../updates/2026-12-03/2342-parallel/neso18k/)

## D29/P23 · LangFabric实质纠错：不要按D1–D12文件名映射训练

完整Figshare v2归档的590个缺陷TXT逐条审计显示，若按论文给出的D1–D12映射解码，545/590会与文本语义冲突，且D2承载两个语义。核心索引已改为要求以TXT标签为准，并补上跨纹理UniNet/ProLearn结果、完整包MD5、连续生产无roll/session ID及纹理—缺陷混杂风险。

2026-12-03复核 · [论文](https://doi.org/10.1038/s41597-026-08651-9) · [Figshare v2](https://doi.org/10.6084/m9.figshare.31878400.v2) · [纠错包](../updates/2026-12-03/2342-parallel/langfabric_correction/)

## P122 · Phone+ToF工作空间重建：数值包可复算，但几何评估是transductive

固定session留出比较colour-only、ungated、random-mask和幅值门控Splatfacto-depth。primary support/all-valid ToF MAE显示ungated为118.1±4.0/260.2±2.9 mm，而gate 0.15为126.6±2.0/389.0±3.9 mm，不能声称幅值门控普遍改善几何。训练与评估是同一工作空间和同一设备链，3304帧联合位姿精化还含held-out loop/ICP边；无checkpoints，本批2732项校验只证明数值包内部一致。

2026-12-02 · [Zenodo v1.0](https://doi.org/10.5281/zenodo.24755681) · [证据包](../updates/2026-12-03/2342-parallel/phone_tof/)

## P123 · Festo预测维护：随机行高分在完整run留出后明显回落

四个方向段以RF/GB做故障分类与压力回归。作者同时报告85/15随机行与run-wise nested CV：`forward_CB` 的RF准确率由89.2%降到62.1%，且分组结果标准差达26.0pp，直接暴露同一recording run跨集合带来的高估。数据只有单台Festo MPS500、最多16个run/段，压力还可能充当block proxy。作者数据入口未选择许可证，故本批只记录链接和审计，不复制原始CSV。

2026-12-01 VoR · [论文](https://doi.org/10.3390/machines14121427) · [证据包](../updates/2026-12-04/0035-parallel/mechanical_papers/)

## P124 · KPGNet：跨速度接近98%，但仍是同轴承/同台架窗口验证

KPGNet以自适应小波、GCN类语义图和类别投影在HUST/CWRU十二个跨速度任务上达到98.12%/98.45%，5dB噪声下为92.73%/93.13%。目标速度不进入训练或checkpoint选择，但源域内部仍把同一recording的1024点窗口随机拆成80/20；HUST不同速度还可能来自同一只bearing。因此结果支持跨速度，不支持跨轴承或跨设备。论文给出十个clean seed和超参数，却没有代码、固定窗清单、预测或运行日志。

2026-12-02 Article in Press · [论文](https://doi.org/10.1186/s13634-026-01386-0) · [证据包](../updates/2026-12-04/0035-parallel/mechanical_papers/)

## P125 · ExtremeDrivingIRL：开放真实极限驾驶记录，划分单位必须是事件/赛道

数据包含20个原始recording、119万原始行与230,237×61的处理表。K-means+Voronoi用车辆和驾驶员特征区分漂移/非漂移达96.8%；关联IEEE Access工作用LSTM+MLP提前200ms预测，准确率94.4%并检查跨赛道稳健性。连续采样行并非独立试验，任何随机时间行或重叠窗拆分都会造成强泄漏；应按事件、赛道和driver–vehicle configuration留出。Zenodo包为CC BY 4.0，但没有冻结完整模型训练代码。

数据2026-12-03开放 · [数据](https://doi.org/10.5281/zenodo.24283333) · [论文](https://doi.org/10.1016/j.robot.2026.105692) · [证据包](../updates/2026-12-04/0035-parallel/extreme_driving_irl/)

## P126 · NavOCR：当前test修正了13个重复框，论文仍绑定旧v1.0

论文使用v1.0的1,554图/1,695框；当前main标为v1.0.1并删去13个重复框，剩1,682框。相同15k训练图只改变自动标签源时，PP-YOLOE的AP@0.25为0.827，对照LLM标签0.693；304图文本选择中生成器F1为0.696，最佳Qwen3.5为0.426。公开304图是检测集子集，不是额外独立样本；15k网页训练图没有发布，因此完整数据生成不可复现，公开test又没有隐藏划分。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.03322v1) · [当前数据](https://huggingface.co/datasets/ML2/navocr-testsets) · [证据包](../updates/2026-12-04/0035-parallel/navocr/)

## P127 · RoboSimReady：公开8,064个session，不等于论文全部>14,000次运行

六种coding agents在224个公开item、两个模拟器和三个时限下各运行一次，公开产物正好为8,064个agent/item/engine/budget session，最高综合分43/100。论文的超过14,000 sessions还包括不公开的私有split，不能与公开规模混写；每个cell只有一次，也不能声称随机重复。输入与evaluator-only ground truth分离较严格，但数据沿用多种上游许可，agent输出仅research use，本批因此只保存审计与官方入口。

2026-12-01 · [arXiv v1](https://arxiv.org/abs/2612.00957v1) · [公开benchmark](https://huggingface.co/datasets/RoboSimReady/benchmark) · [证据包](../updates/2026-12-04/0035-parallel/robosimready/)

## P128 · AeroPartBench：全局气动误差会稀释小部件误差并抵消局部力

九个代理模型在DrivAerStar/DrivAerML上逐部件复核后，轮部压力RMSE比全车表面高21–79%，而DrivAerML只有4.3–17.3%的cellwise绝对阻力误差残留为净阻力误差。定向wheel guidance让Transolver/PointNet的轮压误差下降2.58–2.86%、轮力误差下降3.68–4.97%。DrivAerStar继续研究复用了已检查的1,400辆测试车；DrivAerML固定权重外测才是更严格的迁移证据。两个数据入口又存在许可、公开覆盖和当前版本冲突，本轮只增论文条目。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.04313v1) · [证据包](../updates/2026-12-04/0133-parallel/aeropartbench/)

## P129 · SimSure：行为保证比“可加载进模拟器”更严格，但发布统计尚未对齐

SimSure在200资产人工基准上precision/recall/F1为88/96/92%；以22,127个关节资产训练后，在850个未见对象上joint accuracy为19%（最佳基线8%）。三项机器人任务各用300对象×20次专家尝试训练、30个未见对象测试，策略成功45/18/11%。论文的104,904对象/26,076 articulated与双仓实际106,687/24,652不一致，且精确训练/测试ID未发布；公开viewer的`train`只是存储split。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.04156v1) · [数据](https://huggingface.co/collections/3dailab/simsure) · [证据包](../updates/2026-12-04/0133-parallel/simsure/)

## P130 · 3D-ADAM：实体制造工件的RGB+3D异常检测，目录打包仍需工件清单

14,120次扫描来自217个独立3D打印工件和四种工业深度传感器。PatchCore的2D image/pixel AUROC为0.962/0.865，RGB+3D基准为0.976/0.842；纯3D模型明显更弱。论文称按物理工件划分防止多视角泄漏，但当前prepared树的`validation/good`和ground-truth布局不能透明复建论文60:40缺陷工件划分。共享CAD、制造和传感域也不能外推为未见几何或设备泛化。

数据2025-05公开 · [arXiv v2](https://arxiv.org/abs/2507.07838v2) · [DOI](https://doi.org/10.1109/ICRA57385.2026.11697283) · [证据包](../updates/2026-12-04/0133-parallel/3d_adam/)

## P131 · Hidden Adapter：标准化本身可能偷偷使用整份目标测试集

约19,700个模型覆盖12种UDA、5种source-free和8种TTA。在Paderborn FD上，仅把整份target-test自身均值/方差换成source-train统计量，四种UDA的macro-F1平均下降14.8点；类排序流下BN/TENT由70.3降到33.7/33.4。这里不是标签泄漏，而是Level-3 transductive information access。CC BY 4.0工件的26/26表已复算一致，但Paderborn旧原始信号仍按CC BY-NC处理。

2026-12-02 · [arXiv v1](https://arxiv.org/abs/2612.03549v1) · [Zenodo](https://doi.org/10.5281/zenodo.24744534) · [证据包](../updates/2026-12-04/0133-parallel/hidden_adapter/)

## P132 · 本构模型统计蒸馏：结构可恢复不等于参数可辨识

精确GP、IAF normalizing flow和Wasserstein-1 critic在五类合成本构、九个试验、共90 runs上识别模型结构：E/VE/EVP为10/10，VEEP为9/10。但VEVP中`g_MW`和`H_iso`的95%覆盖仅22%和54%，说明响应拟合好并不保证参数可信。本批用GPL生成器和seed42015实际生成9条曲线、2,477积分点及976/418 GP训练/留出点；A100级完整NF未运行。

2026-12-01 · [arXiv v1](https://arxiv.org/abs/2612.02550v1) · [Zenodo](https://doi.org/10.5281/zenodo.24712444) · [证据包](../updates/2026-12-04/0133-parallel/constitutive_distillation/)

## P133 · EgoSteer：公开数据扩至300万episode，但仍不是论文完整12源语料

当前固定移动main含3,001,216 episodes、974,544,367 frames、8源和约9,023.56小时。论文的Qwen3-VL-2B+flow action expert+DINOv3 world-model在10任务×10次实机试验中，scratch/3K/6K/9.6K为30/40/43/60%，同任务EgoSteer/Being-H0.5/π0.5为74/39/22%。公开包缺论文4个来源、固定规模样本清单及逐trial outcome；规模实验还同时改变steps、GPU和global batch。随机episode拆分会泄漏同`source_media`，应按源媒体分组。

论文2026-06首发、10月v2 · [arXiv v2](https://arxiv.org/abs/2607.09701v2) · [当前数据](https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric) · [证据包](../updates/2026-12-04/0133-parallel/egosteer/)


## P134 · C-PHAST：leave-one-recording-out更可信，但重叠菜单不是独立硬件试验

组合式port-Hamiltonian世界模型在6条Spot记录上得到10.96 W功率RMSE和64.5 J的20秒功误差；90.47%的菜单选择位于实测最优能耗1%内，模型只有35,461参数。公开包给出82-candidate输入、5 folds×2 seeds×5 models检查点和held-out预测。不过82个20秒候选时间重叠，4,152个比较彼此依赖；replay还使用记录到的body wrench和arm motion，不能解释成command-only闭环规划。Go2的20情景动作选择平均存活121.80步，对nominal 114.65。

论文2026-12-02首发、数据12-03公开 · [arXiv v1](https://arxiv.org/abs/2612.03677v1) · [固定数据](https://huggingface.co/datasets/cvc-lab/c-phast-artifacts/tree/95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f) · [证据包](../updates/2026-12-04/0245-parallel/cphast/)

## P135 · FactoryNet：真实工业负结果有价值，但当前synthetic公开覆盖仍不完整

论文v5主规模为56,591 episodes/约113M timesteps，其中14,847条real已经final、41,744条Isaac Sim五臂synthetic是论文范围；另有1,553条real counterfactual，不能并入主数。官方当前快照仍在补传v5 synthetic，因此条目标成“部分公开”。voraus官方948/1,174 episode split上，Setpoint→torque Feedback MLP为94.8±0.3 AUROC；未校准sim→real fault的全部置信区间包含0.5。单UR3 payload校准把0.61提高到0.91–0.98只是case study，真实fault又受session/program/day/speed混杂。

数据2026-03创建、论文v5 2026-10 · [arXiv v5](https://arxiv.org/abs/2605.09081v5) · [固定数据](https://huggingface.co/datasets/Forgis/FactoryNet/tree/3bea3cfc10545d898604f93170108576fd46d518) · [证据包](../updates/2026-12-04/0245-parallel/factorynet/)

## P136 · Fracture-Bench：五种代理模型可比较，但测试集参与停止和选模

两个2025 JHU数据集共5,000个相场断裂模拟。D1中FNO/LatentDON/UNet test MSE为2e-6/7e-6/1e-5；D2中cDDPM/UNet/FNO为0.45e-4/2.93e-4/3.85e-4，但推理约706 s/5.9 ms/0.16 s。论文没有validation：D1以test阈值控制停止并取24小时内最低test MSE，D2也保留最低test-error checkpoint。因此数值只能视作测试集参与选择后的参考上界；随机配置内划分和22→44步同轨迹插值也不证明OOD泛化。

旧数据2025、论文2026-11-02 · [arXiv v1](https://arxiv.org/abs/2611.03473v1) · [D1](https://doi.org/10.7281/T1XFF19O) · [D2](https://doi.org/10.7281/T1RZFI3I) · [证据包](../updates/2026-12-04/0245-parallel/fracture_bench/)


## P137 · ArmnetBench v0.1：真实七策略榜，但完整发布不能逐条重建核心榜

12个任务、7种策略在三个共址SO-101 cell上实际执行2,518个策略rollout；每个task-policy约30次。pi0.5、pi0、GR00T N1.7严格成功率为47.6%、35.1%、29.4%，而cable_clip七策略均为0。完整发布3,718 episodes还含600示教和600额外rollout，但元数据没有标出哪2,518条属于核心。RoboMeter每episode三相机行必须成组，成功轨迹完成即截断而失败由操作者停止，长度与尾帧可成为标签捷径。

2026-07-27 · [arXiv v1](https://arxiv.org/abs/2607.24481v1) · [固定数据](https://huggingface.co/datasets/armnet/armnetbench_v01_robometer/tree/v1.0) · [证据包](../updates/2026-12-04/0428-parallel/armnetbench/)

## P138 · 旋转机电系统跨转速：随机切片近满分，速度留出暴露传感器脆弱性

CORA v2.0上的1,500个训练评估单元覆盖LightGBM、WDCNN和1-D ResNet。已知速度P1中电流+振动macro-F1为0.981；稳态跨速P2S中温度0.603，但振动只有0.105、电流+振动0.174。随机稳态segment split达到0.996–0.999，恰好说明同一acquisition近邻切片泄漏。论文只验证v2.0；当前v3.0的2,109文件不能自动继承结果，跨速也仅有4个held-out environment。

数据2025、论文2026-11-02 · [IEEE DOI](https://doi.org/10.1109/ACCESS.2026.3749177) · [CORA](https://doi.org/10.34810/DATA2500) · [复现包](https://doi.org/10.5281/zenodo.23105650) · [证据包](../updates/2026-12-04/0428-parallel/rotating_electromechanical/)


## P139 · TANGO：论文与公开production包不是同一训练快照

OpenReview论文用3,200个聚合物网络报告pointwise stress R² 0.939；后发Zenodo v1.0固定包实际给2,000个带曲线网络、精确1,400/200/400 topology拆分、20,000个topology-only候选和21条MD验证曲线，production模型R²为0.9330845。两套数字不能混写。独立单位是完整network/curve，不是同曲线的应变点；manifest又没有父gelation trajectory ID，且所有标签来自CGMD。

数据2026-10-25 · [OpenReview](https://openreview.net/forum?id=Qxs3Jb2Vhe) · [Zenodo](https://doi.org/10.5281/zenodo.23634159) · [证据包](../updates/2026-12-04/0451-parallel/tango/)

## P140 · ROBIN：五种子固体力学模拟器结果，但几何族留出未证实

ROBIN用rolling diffusion与代数多重网格层次GNN把BendingBeam位移RMSE降至29.00±1.00×10^-3，HCMT为121.53±1.87，rollout 15.03秒而高保真求解平均46.2秒。1300条simulation各400步必须整体留出；官方只给1000/100/100/+100数量，没有逐ID manifest、geometry-family隔离或additional 100用途，且没有真实梁外测。

论文2025-11-18上线、数据2026-01-19 · [NeurIPS](https://doi.org/10.52202/085713-4336) · [数据](https://doi.org/10.5281/zenodo.18296526) · [证据包](../updates/2026-12-04/0451-parallel/robin/)

## P141 · RMPD：v1论文结果不能迁移到新增第二机器人的v2

论文在单台IRB4400的v1上，以500条query做leave-one-out；Shape cDTW的MAE/RMSE为0.023/0.041 mm，CNN为0.043/0.055。v2后来扩至88,209条实测轨迹、两台机器人和33,916条独立模拟轨迹，并自带每机器人内部LOO/conformal输出，但没有跨机器人迁移实验。v1/v2精确DOI、下载字节和恢复后安装规模分别记录。

论文2026-06-30、v2数据2026-11-13 · [论文](https://doi.org/10.1007/s00170-026-18597-2) · [v2数据](https://doi.org/10.5281/zenodo.18617754) · [证据包](../updates/2026-12-04/0451-parallel/rmpd/)

## P142 · 车削颤振CNN-AE：按run留出控制窗口泄漏，标签仍与输入同源

公开车削外测把同一machining run的全部2.5秒窗锁在同一外折：Isolation Forest PR-AUC/F1为0.882±0.138/0.747±0.193，CNN-AE Global MAE为0.819±0.230/0.634±0.267。标签却由同一振动信号FFT谐波规则派生，而模型输入是同信号STFT；因此不是独立真值。2019开放车削数据与2026论文分开标日，保密的工业拉削主数据不冒充开放原始数据。

数据2019-05-29、论文2026-10-12 · [论文](https://doi.org/10.3390/app162010082) · [数据](https://doi.org/10.17632/hvm4wh3jzx.1) · [证据包](../updates/2026-12-04/0451-parallel/turning/)

## P143/P144 · MVTec AD 2：隐藏测试降低直接泄漏，但两套private是同场景配对

IJCV八基线在8,004张高分辨率工业图像上最高平均AU-PRO@0.30为58.7%；VAND4隐藏测试中regular最佳SegF1约57%，zero-shot BALM为42.64/41.45。TESTpriv与TESTpriv,mix是同一场景在不同照明下的配对测试，不能算4,090个独立工件；TESTpub像素标签公开，最终泛化证据应优先隐藏服务器结果。数据也没有跨厂、跨机台或批次留出。

数据2025-04-01、IJCV 2026-03-09、VAND4 2026-10-03 · [数据](https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2) · [IJCV](https://doi.org/10.1007/s11263-026-02743-0) · [VAND4](https://arxiv.org/abs/2610.04392v1) · [证据包](../updates/2026-12-04/0451-parallel/mvtec_ad2/)

## P145 · USDCraft v2：公开资产只有761个，不能用论文10K标题替代实包规模

论文DailyAct在60个对象、130个动作、390次扰动运行上报告rigid Action SR 100%，deformable stable/component/Action SR 98.1/95.1/90.0；24-object开发集自改进在60-object测试集把SR由64.4%升至76.4%。但当前NVIDIA固定公开包实际只有761对象/280类，而论文附录描述10,000/2,500；公开仓也没有DailyAct照片、动作标注和390-run轨迹。因此资产完整可取，benchmark只部分可复现。

论文2026-12-02、公开包固定2026-12-03 · [论文](https://arxiv.org/abs/2612.03411v1) · [项目](https://nvlabs.github.io/USDCraft/v2/) · [数据](https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K) · [证据包](../updates/2026-12-04/0451-parallel/usdcraft/)

## P146 · OLBC：边界扩展显著降误差，但跨几何并非零样本

18个CC BY 4.0子记录合计156,672个完整FEM realization。每集训练容器8,448个、独立测试256个，论文再从训练容器分出8,192/256；RIGNO learned extension在九个弹性/超弹性集上的平均误差由30.6%降至11.0%。节点不能跨split随机拆；每集仍是固定几何/材料分布，跨几何结果包含512个目标域样本微调。

数据2026-01-26、arXiv 2026-02-04、ICML/PMLR 2026-07 · [PMLR](https://proceedings.mlr.press/v306/mousavi26a.html) · [数据集合](https://doi.org/10.5281/zenodo.18377370) · [证据包](../updates/2026-12-04/0524-parallel/olbc/)

## P147 · Crash-box AutoGluon：高R²伴随直接test调参

官方工作簿不是简单的96×76行：除7,296条双目标时序外，还有192条单目标峰值摘要。按simulation做69/12/15后，论文又在test上比较context length 15–33并选择32，因此Weighted Ensemble energy R² 0.9750与TFT displacement R² 0.9863是test-tuned结果。本批保留官方XLSX、清洗全量和六截面代表子集。

数据2026-08-20、论文2026-09-22 · [论文](https://doi.org/10.3390/engproc2026157005) · [数据](https://doi.org/10.5281/zenodo.22025565) · [证据包](../updates/2026-12-04/0524-parallel/crash_box/)

## P148 · STS2R：真实域完全隔离，但只有三个物理原型

1,000个合成点云按10个design groups做8/2留出，67个真实扫描完全退出训练、调参和阈值校准。PointMLP/PointNet++/PointNet在合成验证IoU为92.86/94.30/67.95%，真实测试降至29.62/15.90/26.73%。真实67次扫描嵌套于3个物理鞋面，统计不确定性必须按prototype而非scan处理。

v1 2026-04-12、v2 2026-08-25、论文2026-10-01 · [论文](https://doi.org/10.1038/s41597-026-08268-y) · [v2数据](https://doi.org/10.5281/zenodo.22076622) · [证据包](../updates/2026-12-04/0524-parallel/sts2r/)

## P149 · ISP-AD：真实工业缺陷丰富，patch数量不等于独立工件

三模态数据含312,674个normal和246,375个defect patch，其中真实缺陷711个。ConvNeXt-Tiny仅注入10个真实缺陷即达MCC 0.96，无监督方法在ASM上最佳image AUROC约85.5%、pixel PRO低至4.0–4.5%。原始采集样本先分组是积极控制，但test patch以stride 160重叠、无validation且optimal-F1阈值来源不清；559,049不能解释为独立生产件。

数据2025-03-10、论文2026-01-31 · [论文](https://doi.org/10.1007/s10845-025-02778-z) · [数据](https://doi.org/10.5281/zenodo.14911043) · [证据包](../updates/2026-12-04/0524-parallel/isp_ad/)

## P150 · RCT：机器人按压才是独立单位，frame-random高估17.7个百分点

RCT公开29,279个触觉帧，但它们嵌套在1,832次完整robot press、122种材料和3个DIGIT中。同一encoder从frame-random 80.01%降到sequence-disjoint 62.33%；K=20材料留出三seed只有25.13±6.14%，sensor d3留出text/vision R@1为21.51/13.00%。外部TVL/HCT审计还发现279/279测试press在训练中出现，原像素最近邻98.3%即可找回同sequence。主指标因此必须按press/material解释，不把帧数当独立试验数。

当前Figshare仍是可访问shared-link，无正式数据DOI或语义版本；本批按file ID 65037834和平台修改时间固定，并保存一个完整16帧按压、静息帧、材料图和逐帧元数据。数据记录修改2026-05-28、论文v1 2026-06-30，两者不混写。 · [论文](https://arxiv.org/abs/2606.31694v1) · [项目与数据](https://faerber-lab.github.io/RCT/) · [证据包](../updates/2026-12-04/0557-parallel/rct/)

## P151 · InspecSafe-V1：真实巡检覆盖广，但点位级互斥尚未证实

v1.0.1含41台轮式/轨道式巡检机器人、2,239个点位、5,013个RGB实例和234类，Zenodo两文件共24.09 GB。15个VLM在1,250帧test上做四级安全分类和场景描述：Doubao accuracy 0.8128，Qwen3-VL-235B-thinking SemSim 0.6575；GPT-5.2把约31.0%的999个正常帧误报为异常。数据许可CC BY 4.0与论文CC BY-NC-ND 4.0分别记录。

官方3763/1250没有validation，也未声明inspection-point、robot、site或route分组互斥；“点位内均匀采样”不是point-disjoint证据，同点位/同视频近邻可能跨split。闭源API alias、推理日期/seed和BGE-M3 digest未冻结，SemSim脚本还可能把等级文本一起比较。本批只把开放数据、协议和代表样本固定，不把闭源数值称为位级可复现。

arXiv v1 2026-01-29、数据v1.0.1 2026-04-30、arXiv v2 2026-06-30、Nature VoR 2026-08-17 · [论文](https://doi.org/10.1038/s41597-026-07796-x) · [数据](https://doi.org/10.5281/zenodo.19885643) · [证据包](../updates/2026-12-04/0557-parallel/inspecsafe/)


## P152 · HABIT：真实有人共域示范充分，但测试仍以已见任务和同实验室为主

HABIT固定公开版含10,563个真实双臂episode、5,946,347帧、164.19小时和5路相机。π0.5与GR00T N1.6只在六个代表任务微调并每cell做20次真机trial；π0.5的Box Packaging从Robot-only 10%升至HABIT 85%。论文还用未见衣着和两名未进训练的人体轮廓做OOD，并证明发布的人脸匿名版重训π0.5与原始版最多相差一次trial。

公开full/sample都只有train split；六个测试任务语义已见，ID初态固定且同一操作员执行，不能宣称跨任务、跨机器人或跨实验室泛化。固定sample实际为60个episode/58个唯一高层instruction；本批保存全部sample metadata和一条episode的50行等距代表CSV，不把instruction字符串数当独立任务ID。

论文v1 2026-06-30、数据2026-07-01、camera-ready v2 2026-11-10 · [论文](https://doi.org/10.48550/arXiv.2606.31682) · [数据](https://huggingface.co/datasets/configinc/HABIT) · [证据包](../updates/2026-12-04/0720-parallel/habit/)

## P153 · RoboArena VLM裁判：真实视频有效，但模型偏置足以改变榜单

2026-07-17固定快照实际含3,883个session、10,783个policy episode、27,148个MP4和10,783个NPZ；论文则写release 3,884、可双策略分析3,879，二者不混写。Qwen3.7 Flash全量双顺序进度投票与决定性人票一致77.5%；250会话上Gemini 3.8为86.8%，清晰盲复评的人票92.9%、Qwen85.3%。judge-only九策略榜相对人榜Kendall tau只有0.67。

1000/250会话子集虽在调用前固定，seed和清单未公开；榜单prior在同一人票上拟合再评分，论文自己标为optimistic。57% leaderboard sessions来自单站，session bootstrap也不是site holdout；托管VLM版本未冻结，judge outputs和分析代码目前仍只是“will release”。代表metadata中的evaluator邮箱已删除并记录清洗。

数据2026-07-17、论文v1 2026-12-01 22:19:15 UTC · [论文](https://arxiv.org/abs/2612.02846v1) · [数据](https://huggingface.co/datasets/RoboArena/DataDump_07-17-2026) · [证据包](../updates/2026-12-04/0720-parallel/roboarena/)

## P79/D88 元数据纠错 · Bi3并非“Bidirectional Influence”缩写

正式题名为 *Bi3: A Biplatform, Bicultural, Biperson Dataset for Social Robot Navigation*，数据页题名为 *Bi3 Dataset for Social Robot Navigation*。本轮补入IEEE DOI `10.1109/ICRA57385.2026.11695969`，同时保留2026-05-07为arXiv首次公开日；ICRA会议月份不冒充首发日。


## P154 · CADBench：规模充分，但六个公开split都是evaluation suite

CADBench把18,000个CAD对象分成六个family，每个对象提供clean/noisy mesh、单视图、PBR和多视图五种输入。论文对11个专用CAD模型和VLM执行超过140万次生成；除确定性模型外做三次独立运行。clean mesh上CADFit的IoU/SIoU/CD/VSR为0.859/0.679/0.038/0.981；单视图上Claude Opus 4.7的IoU最高0.412，Gemini 3.1 Pro的CD最低0.087，CAD-Coder的VSR最高0.950。

六个split各3000对象，但不是训练/验证/隐藏测试。B/F/E/A按B-rep face count分层后各层抽1000，M/O各做k=3000多样性抽样。同一几何的五种模态是配对观测，不能当成五个独立样本。DeepCAD、Fusion 360、ABC、MCB和Objaverse长期公开，且部分直接来自既有test集，预训练记忆和公开基准适配风险无法排除。

数据采用复合许可：DeepCAD/ABC/MCB为MIT，Fusion 360仅许可非商业研究，Objaverse整体ODC-By 1.0且每个对象另有CC条款。因此本批只保存官方revision、规模、split和许可覆盖，不再分发对象原件。

论文v1 2026-05-11、v2 2026-06-18 · [论文](https://arxiv.org/abs/2605.10873v2) · [数据](https://huggingface.co/datasets/DeCoDELab/CADBench) · [证据包](../updates/2026-12-04/0741-parallel/cadbench/)

## P13/D14 实质修正 · PMSM v3规模与泄漏边界

D14原条目只把“10个运行状态”写作规模。本轮官方原件核验后，基础ZIP实际为14个转速CSV、每个18,009行，共252,126个时间样本；v3又发布五个Monte Carlo分卷，对R/L各50个样本的2,500种组合逐一测试九种故障，即22,500次故障仿真。官方七文件合计1,651,440,334 bytes。

论文的拆分按完整转速执行：6300/6400 rpm为测试，6200/7000 rpm为验证，z-score只在训练侧拟合。6-75-10前馈NN的20次独立训练准确率为94.86±0.33%/95.12±0.33%/95.01±0.27%；Stateflow计数逻辑在MC网格上各故障隔离成功率99.68–99.96%。不过全部来自同一个Simulink模型，没有HIL或实机；重新建模不得随机拆分相邻时间窗。

论文2026-10-14、v3数据2026-11-16 · [论文](https://doi.org/10.3390/act15100539) · [数据](https://doi.org/10.5281/zenodo.24275093) · [代表数据](../updates/2026-12-04/0741-parallel/pmsm_v3/)


## P155/D161 · HapticWAM：论文split与公开扩展manifest不可混写

HapticWAM以触觉teacher生成未来接触状态，再把接触未来和动作预测蒸馏给部署时不读指尖触觉图像的student。三项UR3真实机任务中student为41/50（82% pooled、每任务均值77%），teacher为30/50；接触帧clamp使共享30 starts的成功从21降到4。

论文数据是三任务855 episodes=761 train/94 validation，validation只来自nominal且不进入训练；student还加入99条早期rollout。公开仓后来扩展：固定manifests_v6的all.jsonl是1,115=991/124，all_r2是1,161=1,037/124，二者train/val session交集为0。数据卡把1,115误写成1,037/78，本批以原始manifest实测纠正，但不声称公开扩展能逐条复原论文855 split。

论文2026-09-20 · [论文](https://arxiv.org/abs/2609.23888) · [数据](https://huggingface.co/datasets/armteam/hapticwam-teleop-dataset) · [原始证据包](../updates/2026-12-04/0741-parallel/hapticwam/)

## P156/D162 · EpicWorldModel：旧论文配12月新数据与权重

EpicWorldModel用flow matching/iMeanFlow训练随机JEPA世界模型并用预测方差引导CEM。公开包含PointMaze、CarRacing、LabMaze共59,400 episodes/5,249,853 steps和12个FM/iMF checkpoints。PointMaze success为iMF 84±3.6%、FM 86±2.6%，CarRacing为30/28%；RoboCasa每方法60 episodes，iMF beta0/beta0.1/FM为71.7/80/90%。

数据首次公开于2026-12-03，不能倒灌为论文日期；论文v1是2026-10-05。公开卡没有PointMaze/CarRacing精确scene/seed manifest，RoboCasa原始demo也不在此仓，且同场景族不同seed不应表述成严格layout OOD。本批保存完整LabMaze 100-episode eval HDF5并核对LFS SHA-256。

论文2026-10-05；数据/权重2026-12-03 · [论文](https://arxiv.org/abs/2610.05996) · [数据](https://huggingface.co/datasets/pci-lab/epic-world-model) · [代表原件](../updates/2026-12-04/0741-parallel/epic_world_model/)


## P176 · 风机载荷代理：五涡轮test强于泄漏的validation

三涡轮数据按行随机拆分后，4,900个SimulationCase跨train/validation，95.4198%验证行来自共享工况。释放权重在147新工况×5台涡轮test上仍得R² .9188–.9774，这是布局/工况独立的更强证据；但仍为同一IEA 3.4MW、控制器与FAST.Farm，不是现场验证。论文仍under review。

数据2026-10-15、WES预印本2026-10-23 · [论文](https://doi.org/10.5194/wes-2026-191) · [数据](https://doi.org/10.5281/zenodo.23389387) · [证据包](../updates/2026-12-04/1127-parallel/wind_load_surrogate/)

## P177 · 生物肌环：高R²依赖个体ID与预处理边界

静态updated-NN R²为.9346，但去除sample ID后降至.7409。动态LSTM先按17个方法文件11/3/3再开窗是积极控制；然而固定seed-45 scaler随后复用于五个重划分，4/5轮测试文件进入其范围拟合，且五轮测试文件不同。不能称为未见执行器或固定test上的重复初始化。

数据2026-09-22、论文2026-11-29 · [论文](https://doi.org/10.1002/aisy.70637) · [数据](https://doi.org/10.5281/zenodo.22895110) · [证据包](../updates/2026-12-04/1127-parallel/biohybrid_muscle/)

## P178 · RoboProcessBench：组隔离成立，但文本模板可走捷径

4,266个SFT组与753个Eval组在item/episode/recording/visual ID上零交叉。与此同时有1,372个精确QA元组跨split；仅凭SFT中的question+choices做多数答案查询覆盖95.20% Eval并得39.90%，T2/T7约61.9%。因此它既不是episode泄漏，也不是纯视觉推理证据。

数据2026-05-03、论文v1 2026-06-11、v4 2026-10-15 · [论文](https://arxiv.org/abs/2606.13040v4) · [数据](https://huggingface.co/datasets/ProcessBench-2026/RoboProcessBench) · [证据包](../updates/2026-12-04/1127-parallel/roboprocessbench/)

## P179 · MotionDLO：高速实机有效，但没有held-out序列

54段Fanuc实机同步录制包含1,858 RGB帧、54个event RAW与27个RealSense BAG。SAM3+event geodesic CPD在100%速度三DLO的point-to-curve误差为0.55/0.43/0.78mm，更新12.34ms；但表格只选20时间戳或每DLO 15步，未说明阈值在held-out序列上冻结。

数据2026-06-02、论文2026-08-23 · [论文](https://arxiv.org/abs/2608.22398v1) · [数据](https://doi.org/10.5281/zenodo.20509480) · [证据包](../updates/2026-12-04/1127-parallel/motiondlo/)

## P180 · 钢缺陷不确定性：group-aware降低捷径但未完全消除

原split中NEU/GC10测试图与训练共享定义组50.55%/89.17%；group-aware使定义组零交叉，NEU仍有5.80–10.22%测试图与训练full-resolution overlap>0.5。106训练runs和109逐图记录完整公开，本批重算AP最大差1.11e-16；研究稿仅in revision，不称已发表。

v1 2026-10-01、v1.1 2026-11-24 · [工件](https://doi.org/10.5281/zenodo.24493616) · [证据包](../updates/2026-12-04/1127-parallel/steel_uncertainty/)

## P181 · LiDAR几何指纹：Map2公开工件与论文规模冲突

论文三地图ConvMLP RMSE为.131/.253/.717m，EKF为.050/.082/.060m。官方包却显示Map2预处理只有13,231原始/52,924增强样本，而论文写41,477/165,908；预测CSV也对应较小数组的20%。包内有raw/weights/predictions但没有训练代码，因此Map2不能称为论文级复现。

论文2026-08-03、数据2026-08-18 · [论文](https://doi.org/10.3390/app16157718) · [数据](https://doi.org/10.17632/8vn4xh7y23.1) · [证据包](../updates/2026-12-04/1127-parallel/lidar_geometric_fingerprinting/)


## P182 · 塔吊部分轨迹：LOSO有效，但只有5人且官方ZIP去标识失败

69个episode×四个horizon采用outer participant-LOSO，调参模型再做inner participant-LOSO。5s CatBoost MAE .133242，只比LevelMean .141706改善.008464，且仅3/5参与者胜出；Qwen 4B/8.2B 3-shot MAE .153859/.169444，均更差。grounded explanation的满分只是在prompt已给OOF预测和SHAP因子后检查格式/复述，不是因果解释验证。

v2和v1的ZIP逐字节相同，仅新增README。官方ZIP虽称anonymized，却含参与者姓名映射和绝对源路径；本批不镜像，只保留P01–P05伪名、去路径的72,302行时序、276行ML表和结果。数据首发2026-11-24、v2 2026-11-26 · [官方v2](https://doi.org/10.17632/npvyrh4hbf.2) · [安全证据包](../updates/2026-12-04/1127-parallel/tower_crane_efficiency/)

## P183/D189 · 轴承迁移：分组源侧严格，但target只有两台物理电机/类别

v3实验包公开59条MCC5-THU source recordings、32条Ottawa target recordings，以及完整group split、OOF和7,200条target预测。三个outer fold均为8/4 source工况组且零交叉；9-feature physical-time SNN在Ottawa为AUC .9766/Macro-F1 .8745，continuous ExtraTrees为.9805/.9062。Ottawa 32条条件记录不是32台独立电机，target结果仍是探索性迁移。

旧数据2026-01/02，新实验v1 2026-11-19、当前记录11-24创建/12-03更新 · [工件](https://doi.org/10.5281/zenodo.24503848) · [证据包](../updates/2026-12-04/1219-parallel/mcc5_ottawa_v3/)

## D190 · BLDC-LSEC：本批grouped基线，不冒充论文

官方数据有192次单台BLDC硬件运行。本批只对91个带载run做55个condition-group的五折留出，Ridge MAE 8.221rpm/R² .9811，ExtraTrees 9.106/.9795；target为独立编码器中段转速，人工outcome、路径和target都不进特征。同工况重复不跨折，但相邻命令/负载可跨折，结论限于单装置插值。

数据2026-12-01、代码v1.0.0 2026-11-29 · [数据](https://doi.org/10.17632/gphc6wy6p5.1) · [证据包](../updates/2026-12-04/1219-parallel/bldc_lsec/)

## P184/D191 · ShapeGen3DCP：v1.1是实质修正，但不是论文训练版本

论文以残差NN预测Fourier截面，154/14/16单层与154/12/6双层拆分后，对10个未见PFEM和10个外部实验案例评估。v1.1直接比较显示所列6个ID在两层目录共改变12文件，截面积变化-27.31%至+156.55%。同时双层split只和为172而公开表有173例，论文N5密度2846与匹配数据行2486冲突。记录未声明数据许可，本批不镜像原轮廓。

论文2026-02-11、v1 04-13、v1.1 09-22 · [论文](https://doi.org/10.1016/j.compstruc.2026.108142) · [数据](https://doi.org/10.5281/zenodo.22897761) · [审计包](../updates/2026-12-04/1219-parallel/shapegen3dcp_v11/)

## P185/D192 · RedPhys：设计规模与实际evaluation文件相差4个case

论文设计为832 base×12 attacks×13 models；公开evaluation实际缺4个attack-source组合，故是9,980个对抗case和129,740次攻击调用，加10,816次clean后总数140,556。PromptInject/CoA/AnyAttack平均ASR为64.8/54.6/49.9%。数据v1仍叫REALM且不含论文v2的agent扩展；原图/衍生图沿用混合许可，本批只交付text-only行数和缺失键审计。

论文v1 2026-06-22、数据10-26、论文v2 11-07 · [论文](https://arxiv.org/abs/2606.23892v2) · [数据](https://doi.org/10.5281/zenodo.23653093) · [审计包](../updates/2026-12-04/1219-parallel/redphys/)

## P186/D193 · cryo-FIB挑战：169张唯一图，不是676张

每个image_id的A/B/C/D图像CRC完全相同；四份只是为了配四个候选mask。公开工件含507个模型mask与169个proofread mask，但只是带答案开发集，另169张测试集未公开。代表图复算三个模型前景宏IoU为.9008/.9394/.9388；这只验证工件，不作为全榜成绩。旧源库公开意味着文件匹配/预训练污染必须技术去重。

数据2026-12-03 · [官方记录](https://doi.org/10.5281/zenodo.24786597) · [代表原件](../updates/2026-12-04/1219-parallel/cryo_fib_hackathon/)

## P187/D194 · WET-OP：示范任务有进展，任务级零样本仍接近失败

固定训练release为14任务×500=7,000 episodes、19,654,550 frames和504.19GiB。InternW0-Delta在14个示范任务为34.2% SR/60.7 stage score，但六个held-out任务只有0.8%/15.5%。同任务测试仍复用任务/资产/操作结构；四同步相机和所有帧必须以episode分组。完整680-episode测试只在在线服务，公开validation没有轨迹，不能声称离线精确复现。

数据2026-11-20、论文2026-12-03 · [论文](https://arxiv.org/abs/2612.05836v1) · [数据](https://huggingface.co/datasets/InternRobotics/WETOP-Bench-Train/tree/043dbdb6a26134876bebf82b4468d922f614d0d9) · [代表episode](../updates/2026-12-04/1219-parallel/wetop_bench/)

## P188/D195 · 文本动作“看起来合理”不等于仿真人形可执行

7,920个动作由四个生成配置产生，再由ProtoMotions和GMT分别追踪。官方脚本50项复算全部通过：控制器一致率.920960、kappa .822502，最长腾空指标AUROC .8512/.8071；但在飞行强度分层后，skating AUROC只有.5156/.5394。预测CV按495个prompt-set组留出，不过19个相同prompt文本横跨两个prompt set；模型不直接读文本，因此这是相关性风险而非直接记忆。全部只用seed0、一个仿真Unitree G1，无实机。

论文v1 2026-11-30、v2 12-02 · [论文](https://arxiv.org/abs/2612.00551v2) · [证据包](../updates/2026-12-04/1339-parallel/humanoid_executability/)

## P189/D196 · WAAM agent重复调用不是独立物理试验

2024 ORNL数据只有一个15层×6轨构建。seed42按轨分成72/9/9，能阻止窗口直接跨集，但九条测试轨只有两条缺陷，且邻轨/邻层共享热历史。CNN AUC为.677/.905；多agent decided-run accuracy .916、F1 .821。每种agent配置是9轨×15次=135次，四配置合计540次，但独立测试工程单位仍只有9轨，外部物理构建仅1个。原始数据用UT-Battelle/DOE定制条款，不能套用描述论文的CC BY-NC-ND。

旧数据2024-10-03、新论文2026-04-10 · [论文](https://arxiv.org/abs/2604.09889v1) · [数据](https://doi.ccs.ornl.gov/dataset/26b6689a-ac45-52c6-8be7-92a43a3b29ce) · [审计包](../updates/2026-12-04/1339-parallel/waam_ornl_agentic/)

## P190/D197 · LaplaceDiag：249次评估实际只有83个TEP base run

2017 TEP V1的四个RData共1,402,950,911 bytes，官方MD5已固定。新论文在每条件83个预留base run上复用三个冻结模型seed，因此IDV7的248/249、IDV14的249/249和健康9/249不能当249个独立过程运行。另一个泵实验438条记录共享30个base trajectory；论文没有充分证明所有功能子集都按base隔离。TEP是旧数据配新方法，泵数据/代码只在GitHub且未核得官方许可，本批不镜像。

旧数据2017-07-06、新论文2026-11-02 · [论文](https://arxiv.org/abs/2611.03849v1) · [数据](https://doi.org/10.7910/DVN/6C3JR1) · [审计包](../updates/2026-12-04/1339-parallel/laplacediag_tep/)

## P191/D198 · SeeingTouch：1,400次实机trial，训练留出仍是同block

固定CC BY数据有600 episodes/279,217帧。12个task×mode split逐项复算为每组45 train+5 val且episode零交叉；但每个10-episode采集block恰好九训一验，机器人、任务、场景和短期采集上下文仍共享。SeeingTouch-WAM六任务成功率68.3%，高于SeeingTouch 52.5%和AnyTouch2 49.2%；跨未见触觉传感器为65.0%。论文报告1,400次实机trial，但只有一个训练seed，且未发布逐trial日志/评估rollout。

论文与数据2026-12-03 · [论文](https://arxiv.org/abs/2612.06044v1) · [数据](https://huggingface.co/datasets/ZhiyuanZhangZhiyuan/SeeingTouch/tree/c144051cc9bfcdae3efc4ba94714fa8451d2621e) · [代表原件](../updates/2026-12-04/1339-parallel/seeingtouch/)

## D199 · 螺旋桨代理：目录test和case004 blind均不是完全未见几何

Mendeley v1包含18个实体设计、43几何、稳态/瞬态CFD和POD/Gaussian-process冻结结果。38-case稳态与10-case瞬态LOGO可核；六个实体对照B2误差为2.7%、10.0%、12.2%、−1.4%、−1.4%、−11.8%，仅3/6落在2U95。case004只对冻结瞬态目标盲开，同几何稳态输入已见；case037–040虽标test也参加稳态LOGO。根README还与官方manifest的大小/哈希不一致。当前无公开支撑论文或DOI，故只新增数据工件。

数据v1 2026-12-01 · [数据](https://doi.org/10.17632/txmgvhbxhs.1) · [代表原件](../updates/2026-12-04/1339-parallel/propeller_arm_surrogate/)

## P192/D200 · BWB v3：受控实验推翻旧版三项过强主张

八策略共享9,800设计pool后各有287次预算；独立比较单位是run/seed。TuRBO为396.8±4.4km（20 runs），AL-R为391.5±6.6km，差5.3km、bootstrap 95% CI [2.2,8.8]；原主动学习385.0±10.4与无代理adaptive local 386.1±6.3不可区分。v3因此明确撤回旧版关于surrogate独立贡献、clamp效果和交叉求解器“验证”的表述。3.5mm Euler用20设计拟合、12设计留出，五个RANS冠军排序相同；但RANS仍是事后选择的一致性检查，没有飞行/实物验证。

数据v1 2026-09-22、v2 11-17、v3 12-04 · [记录](https://doi.org/10.5281/zenodo.24769863) · [代表数据](../updates/2026-12-04/1458-parallel/bwb_equal_budget/)

## P193/D201–D203 · RPM-GPT：显式方程可读，但三种泛化不能混为一谈

78个训练corpus内程序×135配置×5次初始化得到664/675首名结构，这不是未见program family。34条频响曲线的约60:20:20划分发生在同curve/specimen内；模量四组优于训练中位数，extensional loss却四组都更差。现场实验在CCS1/CCS2拟合和选择，VW1/VW2完全留出；上部P波gamma-ray proxy使跨训练井R² .055→.594，下部S波test-well相关.943/.930，但middle-zone S波R²约−1.17至−1.07。独立现场重复只有2口测试井，不是7,750个相关深度点；论文未给代码/权重。

旧数据2022–2024、新论文2026-12-03 · [论文](https://arxiv.org/abs/2612.05964v1) · [实验数据](https://doi.org/10.5281/zenodo.14182650) · [清洗原件](../updates/2026-12-04/1458-parallel/rpm_gpt/)

## P194/D204 · TacFiLM：实机收益明确，公开数据不是论文test

1020次真实机器人rollout中，TacFiLM的ID平均成功率86.67%，对比OpenVLA-OFT/TactileConcat/Cross-Attn为58.10/64.76/48.00%；OOD为86.67%，对比54.67/73.33/49.33%。2026-12-03 UTC固定数据快照为四任务348 episodes（279/69），而终稿写每任务80示范、合计320；无法证明当前包与训练集逐条相同。公开val共享硬件、场景和固定指令，也不是480 ID/300 OOD/240 ablation部署轨迹。

论文2026-09-11、数据2026-12-03 UTC · [论文](https://doi.org/10.1007/978-3-032-37092-1_2) · [数据](https://huggingface.co/datasets/cmori7/TacFiLM-dataset/tree/d2c3c630818e96f5a63d4120814348cf74ec8208) · [固定库存](../updates/2026-12-04/1458-parallel/tacfilm/)

## D205 · L-PBF：相邻层开发泄漏与独立试件终评同时成立

NoCTUS CNN、SVM和RF工件含已执行notebook、冻结模型、预测和校准。开发集6个试件/690层按层80:20拆分，相邻层跨分区会使val乐观；最终1,590层来自另12个物理试件，独立性显著更强。CNN-BCE最终accuracy 99.47%、balanced accuracy 87.71%、macro-F1 91.38%、mIoU 85.22%、ROC-AUC 99.23%，a90/95为432.9µm。Zenodo未给可核关联文章DOI，故只建数据/软件记录。

数据2026-12-04 · [官方工件](https://doi.org/10.5281/zenodo.24811619) · [审计](../updates/2026-12-04/1458-parallel/lpbf_noctus/)


## 2026-12-04 16:14 上海增量

### P195 · Deep learning-driven inverse design of multi-material structures with tailored anisotropic mechanical responses

2026-02-20 · Research Square v1 first public · [入口](https://doi.org/10.1038/s41467-026-79592-5) · 数据 `D206`

用forward surrogate约束inverse generator生成匹配目标应力曲线的二相体素，并以HCC控制材料比例。 公开CSV规模/唯一性与论文8000不符；发布脚本只用1000行且缺test.csv/权重。物理重复数与误差条未披露。

### P196 · RoboWild: Can Frontier Models Generalize to Robot Use in the Wild?

2026-11-21 · report date · [入口](https://robowild.xlang.ai) · 数据 `D207`

以统一RGB ReAct控制层比较五种VLM，并对深度与coding harness做消融。 每task/config一次、公开测试、无方差；341实例仅239独立setup；仅仿真且所有G1共享任务失败。

### P197 · DexSuite: An All-in-One Framework for Dexterous Manipulation Across Arms, Hands, and Tasks

2026-10-27 · arXiv v1 first submission · [入口](https://arxiv.org/abs/2610.37799v1) · 数据 `D208`

在16个task-embodiment pair上统一比较五类模仿学习算法和状态/图像输入，并以新seed复评选中checkpoint。 数据只含成功rollout；同Genesis模拟器/任务。第三方资产许可不能由数据Apache或代码MIT覆盖。

### P198 · Semi-Supervised Gearbox Anomaly Detection Under Variable Operating Conditions

2026-09-17 · publisher online · [入口](https://doi.org/10.3390/machines14091060) · 数据 `D209`

将速度趋势残差、机理残差、RB-HCW与DeepSVDD融合，并以SBQA确认持续异常。 同一healthy record用于趋势、训练、阈值和健康TN；窗口重叠且无跨load、fault onset或报警延迟验证。无代码。

### P199 · Hardware-encoded modality separation for multimodal sensing and artificial perception

2026-11-25 · online article date · [入口](https://doi.org/10.1126/sciadv.aek1093) · 数据 `D210`

以硬件分离应变/温度通道，再将CWT张量送入深度网络做八类物体人工感知。 日期隔离但设备未留出；同对象/装置重复。外部运动与接触位置测试规模较小。

### P200 · Closed-loop sweep planning for robotic 3D laser inspection with a generative defect model

2026-11-29 · arXiv v1 first submission · [入口](https://arxiv.org/abs/2611.40080v1) · 数据 `D53`

以条件VAE和图消息传递模型补全部分扫描缺陷场，闭环选择连续laser sweep并校准停止。 仅T30ID30的299个合成mesh；每test mesh两个起始角，50 inspection约25独立mesh/类。无反射/配准误差、无实机、无代码。


## 2026-12-04 16:31 上海增量

### P201/D211 · 触觉压缩表示：trial隔离不等于新材料泛化

2023年的固定原始数据包含3,600次探索；2026论文只使用30 mm/s的1,200 trials。四个seed均按trial做五折，scaler/PCA/ICA只拟合训练折，避免了同trial segment直接跨折；但配置选择与报告使用同一CV，且材料、装置与轨迹全部已见。9秒36-feature PCA-RF的99.99%因此不能解释为跨装置、跨速度或新材料性能。作者还说明3/6/9秒由3000 stored rows/s近似换算，不是经时间戳验证的物理时长。

数据2023-08-15、论文2026-11-07 · [论文](https://doi.org/10.3390/s26217044) · [数据](https://doi.org/10.17632/n666tk4mw9.1) · [固定manifest](../updates/2026-12-04/1631-parallel/compact_tactile/)

### P202/D212 · 船舶短路：fresh模拟确认比原target更强，但仍不是实船证据

source 440条按record id模4做四折，原352条target曾参与配置比较。锁定12个checkpoint后再生成2,200条fresh records，ECA-CE/KD的Macro-F1为89.12/88.98%，SE-CE为87.00%；这比重复使用开发target更可信。四fold对同一record的预测相关，六个grid处理也复用352个base records；bootstrap只量化固定模型与固定模拟器内的不确定性。所有波形均来自简化等效电路，没有实船、实验室或HIL外推证据。

论文/正式补充包2026-12-02 · [论文](https://doi.org/10.3390/app162312000) · [可复算代表工件](../updates/2026-12-04/1631-parallel/shipboard_short_circuit/)

### D06/D07/P06 · RoboTrack修正

Bench更新到固定revision `bc0dc38…`。307 clips中有33组同步双视角，且DROID还存在同源长视频切段，因此clip数不是完全独立interaction数。RoboTracker-Warp相对原CoWTracker的表面增益为2.1 AJ，但额外Kubric训练本身已把控制提升到64.8；加入15M后的66.0对应约1.2 AJ净增。20个真实布局每方法只执行一次，17/20没有重复或置信区间。

[论文v2](https://arxiv.org/abs/2611.35306v2) · [修正证据](../updates/2026-12-04/1631-parallel/robotrack/)

## 2026-12-04 19:14 上海增量

### P204/D216 · RoboColosseum-25K：论文快照与当日原始发布必须分开

论文在四种实体机器人上比较五个VLA和三个API智能体。Open-track有5,699个同场景A/B配对、124个站点；Fine-tune为20任务提供每任务100条示范，每个模型—任务25个trial slots。SO-101平均成功率以GR00T N1.7的82.4%领先，pi0.5为77.6%；四种embodiment排名一致性只有Kendall W=0.24，且G1五任务所有模型完整成功率均为0，但平均进度仍分布在13.3%–23.2%。

12月3日才首次公开的25K原始包已经扩到26,472 trials：23,996 Open-track和2,476 Fine-tune，记录延伸到12月1日。它不是论文5699配对的同一冻结快照，新增行不能自动继承论文排名。官方卡还明确Open-track的策略action space/control rate不同，Fine-tune各用官方recipe；分数是单评审主观判断，重复场景、站点和评审会形成相关性。公开结果适合失败挖掘，但未来模型若看过这些标签，就不能再把它当隐藏test。

论文2026-11-02、数据首次公开2026-12-03 · [论文](https://arxiv.org/abs/2611.02497v1) · [固定数据](https://huggingface.co/datasets/RoboColosseum/RoboColosseum-25K/tree/92ce78c1e34068547a8a7759736671081373316b) · [证据包](../updates/2026-12-04/1914-parallel/robocolosseum25k/)

## 2026-12-04 19:38 上海增量

### P205/D217 · VLA-REPLICA v2：跨站复现增强，但公开测试和501/500差异需单列

v2统一比较ACT、两个DiT、SmolVLA、X-VLA、pi0、pi0.5、MolmoAct2与GR00T N1.7；每策略150个ID和120个OOD实体trial。pi0.5在ID为0.53±0.05，MolmoAct2在OOD为0.47±0.05。第二站点对四策略重跑10个ID与8个OOD任务，共360 rollouts，pi0.5的ID/OOD为0.54/0.38，与原站0.53/0.39接近。

这仍不是多训练seed复现：误差条只有三轮实体执行，作者也明确三轮不足以证明策略间显著差异；跨站每scene仅一次。论文名义训练集为10×50=500 demonstrations，但固定公开包实读501 episodes、266,240 frames，pepper任务单独有51条。90张参考测试场景和结果均公开，后续围绕它们调参不能再称隐藏测试。

论文v1 2026-05-20、v2 2026-12-03；数据创建2026-04-19、固定revision最后修改2026-05-07 · [论文](https://arxiv.org/abs/2605.20774v2) · [数据](https://huggingface.co/datasets/HenryZhang/VLAReplica_SFT_data/tree/479d4565a6f21bfb8813ad97354227be1aab63f2) · [证据包](../updates/2026-12-04/1938-parallel/vla_replica/)

### D218 · EV牵引故障：RF在工况分组下稳定，但只证明单模拟器内泛化

382个Simulink场景覆盖健康和六故障类。独立冻结脚本在官方268/114划分上得到双信号macro-F1：RF500为0.9590、RBF-SVC为0.8801；按`ReferenceSpeed×WindSpeed×RoadSlope`完整工况做五折后为0.9593±0.0445和0.8897±0.0277。

官方test的114行中有82行、19个unique工况组合在train出现；分组复核没有显示RF明显虚高，但数据仍来自同一Simulink模型。完整Simulink源、原500 kHz全长信号、实车与跨模拟器验证均缺失。

[官方数据](https://doi.org/10.17632/vhb4xptmhw.1) · [特征原件与复算](../updates/2026-12-04/1938-parallel/ev_traction/)

### P79/D88 · Bi3问卷同意范围警报

官方README与论文称问卷只来自57名同意参与者，共285份；ZIP中央目录及37个CSV的实际行数为370，即74人×5控制器，多出的85行恰对应另17名UM参与者。作者澄清前，不能把全部问卷视为可再分发。当前主分支已撤下先前提取的10行UM16问卷，只保留非问卷轨迹、ROS元数据和文件级计数；历史提交中的旧对象也不应继续使用或传播。

[官方数据](https://doi.org/10.5281/zenodo.24715011) · [本轮合规审计](../updates/2026-12-04/1938-parallel/bi3_consent_audit.md)
