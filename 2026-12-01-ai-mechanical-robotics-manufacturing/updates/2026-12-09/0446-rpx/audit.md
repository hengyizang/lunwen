# RPX（Robot Perception X）数据集与论文审计

审计日期：2026-12-09（Asia/Shanghai）
新增编号：D246 / P234
结论：满足主清单准入；真实机器人场景采集数据、可下载原始数据、明确CC BY 4.0许可，且有论文中49个预训练模型的系统评测。

## 论文与版本
- Jishnu Jaykumar P, Itay Kadosh, Narendhiran Vijayakumar, Srinanditha Kamath, Sai Haneesh Allu, Govind Tyagi Rangappa, Animesh Maheshwari, Jikai Wang, Yu Xiang.
- *Same Scene, Different Story: Evaluating Robot Perception Across Scene Phases in the Wild*
- arXiv:2611.38184 v1，首次公开2026-11-27；项目页标记Under Review，非正式期刊论文。
- 数据官方入口：https://huggingface.co/datasets/IRVLUTD/RPX
- 项目/作者页：https://irvlutd.github.io/RPX/
- 论文：https://arxiv.org/abs/2611.38184

## 数据范围、单位与许可
- 100个真实场景：50室内、50室外，采自20个地点。
- 每场景外部视角三个阶段：Clutter、Interaction、Clean；另有100段Interaction第一人称视频。
- 70个独立物体360°扫描。
- 133,121帧：多物体场景75,000帧（100×3×250）、ego 23,121帧、单物体35,000帧（70×500）。
- 传感器：Intel RealSense D435 RGB-D 640×480、T265鱼眼立体/6-DoF位姿；Interaction另有头戴GoPro。
- 另有VQA question bank 4,529,322 single-image records和749,083 two-image records；这是问答记录数，不是独立场景或帧数。可运行固定评测子集31,500条问题。
- HF数据卡：CC BY 4.0；工具包代码MIT。数据卡显示5,281,984行、238GB；行数是多个Parquet表的总行数，不能称为图像帧数。
- 官方提供分层Parquet、manifest、task/tier评测manifest及SHA-256清单；工具包可按任务下载指定split，无需下载整库。当前项目页建议使用工具包固定revision，复现实验应记录实际commit SHA。

## 实际AI实验
论文评测49个预训练模型、65个zero-shot evaluations，覆盖六项任务：
1. 单帧深度估计；
2. 视频深度估计；
3. 物体跟踪；
4. 相对相机位姿；
5. 常规VQA/目标定位；
6. In-context VQA/跨图像属性与空间定位。

代表模型包括Metric3D V2、VGGT、SAM 2 Long、GSAM2、DA3、Qwen3-VL 8B、Florence 2等。主要指标含AbsRel、RMSE、SILog、δ1、HOTA、MOTA、IDSW、位姿AUC、Acc@0.5及GIoU。作者提出phase robustness Φ与worst-phase quality J_min。

关键发现：
- 65项评测中没有一项同时达到J_min≥0.75及Φ≥0.86。
- 深度与跟踪模型在场景阶段变化中出现显著效应（p<0.001）。
- Interaction阶段近距离视频深度误差比Clutter高约2–4倍；跟踪身份切换增加约5–11倍。
- Qwen3-VL 8B的in-context VQA格式框输出率100%，但IoU≥0.5的目标命中率仅21.5%。

## 划分、泄漏与复现
- 100个场景按Easy 33、Medium 33、Hard 34分层；每个场景的三个阶段始终在同一tier，避免同一场景跨tier泄漏。
- 作者发布scene_splits.json及各任务/tier的精确manifest，评测集由固定seed构建。
- 评测样本有scene-phase关联；不可随机打散frame或VQA行再自行划分，否则同场景/同物体/相邻阶段会泄漏。
- 70个物体跨视角、场景和单物体catalog保持global identity；若研究跨物体泛化，应额外按global_object_id留出。
- 论文主要是零样本模型评测，不是机器人动作策略训练数据；没有动作/策略标签，不能宣称它能直接训练 manipulation policy。
- 复现需固定HF dataset commit、manifest、模型权重/版本、prompt、输入模态、task metrics及工具包版本。工具包示例支持Python 3.10–3.12。

## 数据处理与再分发
本轮未下载238GB全库，也未提取/镜像原始图像。理由：数据体量大，现有公开小样本preview尚未做字节级核验；无需为登记数据集而重复分发完整原始数据。原始数据入口与CC BY 4.0归属要求保留在索引中。没有声称本轮计算过SHA-256。

## 同轮候选但不纳入
- FINEST（arXiv:2612.04960，2026-12-03首发）：项目页当前报告7,500条成功轨迹、5,032,287 trajectory steps，ACT、Diffusion Policy、π0.5、ViTacFormer、RDP五种策略实测，真机Flexiv Rizon 4s三任务成功率16.7%→66.7%。但项目页明确Dataset Coming soon；当前不能取得正式原始示范数据包/数据许可，故不纳入主清单。项目页：https://awilekong.github.io/FINEST-Paper/
- RoboMetriX（arXiv:2612.08560，2026-12-05首发）：20个度量约束操作任务、9个VLM、3,600条轨迹；论文明确benchmark将来开源，尚无当前可下载数据/许可，故不纳入。
- UMFDD v2（DOI 10.17632/3bz24t6tf4.2，2026-11-23发布）已在主清单D28；配套P22已登记。本轮不重复新增。原聚合源许可需逐源核验，CC BY 4.0不能自动覆盖第三方原始信号的再分发权。

## 一手来源
- 作者项目页：https://irvlutd.github.io/RPX/
- HF数据卡/许可/规模/splits：https://huggingface.co/datasets/IRVLUTD/RPX
- arXiv v1全文：https://arxiv.org/abs/2611.38184
- 项目页标注数据和工具包公开、论文under review；不将其写成已正式出版论文。
