# PAMM：Preference-Aligned Mobile Manipulation — 增量审计

审计日期：2026-12-19（上海）

## 论文与首发时间

Xinshuai Song et al., “How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation”, arXiv:2612.02116 v1，arXiv记录明确首次提交为2026-12-01 16:04:46 UTC。DOI为10.48550/arXiv.2612.02116（arXiv-issued DOI，不是期刊DOI）。本轮的实质更新是作者于2026-12-18宣布PAMM benchmark已上线PhyAgentOS；不能把12-18误写成论文首发日期。

## 数据发布与覆盖

- 论文/项目页总量：2,684条长时程轨迹，其中2,284条RoboCasa仿真、400条Unitree G1D真实机器人示教；共11.48M控制步，平均5,026步/episode。
- 真实数据官方入口：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld 。数据卡标MIT；页面显示LeRobot v3.0、1M–10M规模区间，Viewer的categorical子集377k rows只是一个子集，不是全量1.09M帧/402 demonstrations。作者项目更新于2026-12-09称发布402 VR demonstrations、1.09M frames；本轮将此作为作者发布公告统计，不能用viewer子集行数替代。
- 仿真数据官方入口：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation 。数据卡标MIT；Viewer显示11,479,248 rows，项目页/论文统计2,284 trajectories。rows、frames、episodes是不同单位。模拟器资产另有各自条款，MIT数据许可不自动覆盖第三方资产。
- 独立实机评测数据：https://huggingface.co/datasets/pamm-project/RealRobot_G1D_Evaluation 。项目页称80次真实Unitree G1D试验，五种布局；该仓库本轮页面不能完整读取，故不将其纳入已核验的可下载主数据包。
- 数据卡当前为可变HF main页面；本轮未确认不可变commit/tag及精确文件字节数。许可按各数据卡当前声明记录，不推定项目所有外部资产均MIT。

## 实际AI实验与基准

PAMM把同一终态目标下的过程偏好分为Functional、Categorical、Greedy、Safety四类。仿真涵盖20+8个厨房布局；测试任务234项（161 seen kitchens、73 unseen kitchens）。模型/方法包括π0.5行为克隆、Flow-SDE PPO过程奖励微调、VLM引导控制harness及代码策略对照。

- 混合偏好π0.5/M经Flow-SDE PPO后，Safety Preference Compliance从8.62%提升至76.04%（+67.42个百分点）；ISR在四种偏好上为48.33%–56.50%。仿真独立子目标成功率：Functional 26.81→52.04，Categorical 24.49→52.35，Greedy 25.00→48.33，Safety 19.44→56.50。
- 同提示下，PyRUA-Lean/Astra代码策略Categorical PC为52.65%，π0.5/Astra VLA执行为5.57%，揭示高层语义理解与低层动作可控性之间的差距。
- 真实Unitree G1D：400条VR遥操作示教；另有80次真实试验，项目页展示实机结果。仿真训练与真实试验必须分开报告，不能将仿真指标当成实机成功率。

## 划分与泄漏风险

项目页报告234项测试任务，分为161 seen kitchens和73 unseen kitchens；但数据卡的LeRobot数据分割显示train，公开训练数据本身不是独立test split。复现时应以完整episode为单位，按kitchen/layout、物体组合、操作者/采集session分组；不得随机拆帧或把同一轨迹相邻控制步跨集合。作者项目页还说明4.8%异常操作帧被mask出训练loss，需保留mask语义。当前未取得完整固定episode split manifest和不可变revision，故对“unseen kitchen”外推应以作者评测协议为准，不自行推断为跨场景/跨本体泛化。

## 可复现性与本轮处理

作者项目页于2026-12-15发布仿真数据收集、π0.5 BC/推理、评测基准和Agent Harness代码；12-18 benchmark上线PhyAgentOS。项目页提供结果与协议说明。数据卡标MIT，但本轮未下载原始数据、未提取或清洗任何数据子集、未计算本地SHA-256；没有进行独立重跑。故本条记录的是作者实验结果及公开复现入口，不声称本轮已复现实验。

## 证据链接

- arXiv全文与首次提交记录：https://arxiv.org/abs/2612.02116
- 作者项目页、12-18基准上线公告、实验结果：https://hcplab-sysu.github.io/PAMM/
- 真实示教数据：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld
- 仿真示教数据：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation
- 真实评测数据：https://huggingface.co/datasets/pamm-project/RealRobot_G1D_Evaluation
- 作者代码入口：https://github.com/hcplab-sysu/PAMM


## 2026-12-20 官方数据卡实质补证：编码转换、时间戳与原始训练兼容性

本次补证不新增P/D编号，也不改变论文首发/数据发布日。它修正了此前“公开LeRobot v3.0数据可直接等同论文训练输入”的潜在误读。

### D477 — Unitree G1D真实示教

- 当前官方HF卡精确列出402 episodes、1,087,587 frame-steps、25.1 GB；四偏好episode数为Functional 100、Categorical 102、Greedy 100、Safety 100。每个时间步保留3路640×480 RGB流，因此1,087,587是时间步/行数口径，不是单张图像数；三路图像合计约3.26M帧图像，但不应与episode数相加。
- 每个episode的timestamp由frame_index / 30生成，是名义时间戳而非硬件测得的采集时钟。source_frame_index与source_episode_id保留来源关联；episode_index仅在偏好目录内唯一。
- 发布包LeRobot v3.0的AV1视频采用CRF 24、YUV420p，解码像素与原始JPEG不同；论文训练使用native JSON/JPEG及预处理NumPy索引，需适配器才能读v3.0。作者明确表示尚未评估压缩版与原训练图像的训练等价性。不能声称v3.0包逐像素复现论文训练。
- 一条Categorical episode_0046的源JSON缺少末尾闭合符；发布卡说明保留byte-preserved原件及修复副本，修复只追加闭合符、不删除记录值/帧，并提供双校验和。复现者应使用注明的repaired archive并保留来源链。
- 全402 episode均标train；没有公开episode级test split。论文中80次物理试验是独立评测记录，不是从402条示教切出的holdout。按episode、layout、operator/session分组，不能按frame拆分。

### D478 — RoboCasa Franka仿真示教

- 当前HF卡明确总计11,479,248 Parquet rows、81.2 GB；作者论文/项目页报告2,284轨迹。数据为四个偏好目录，每目录自包含LeRobot v3.0结构；viewer categorical子集3.16M rows不是总量。
- 两路224×224 RGB在20Hz；state为20维、PandaOmron action为12维。train_mask=0帧应从动作损失排除；control_source区分autopilot/human/AI/other；problem、flag_*、collide、collide_mm是帧级质量/碰撞标记。
- 原论文π训练使用LeRobot v2.1 + lossless PNG；当前公开v3.0使用AV1视频，v2.1-only loader不能直接读取，解码像素也可能与原PNG不同。复现必须说明是否使用当前AV1发布版、转换/解码后端与数据适配器，不能将其默认为原始训练字节级复现。
- 当前HF split为train；论文另报告204条原始held-out演示来自8个完全保留厨房，且234项测试任务分为161 seen-scene与73 unseen-scene。公开2,284条训练集不能替代这204条held-out演示或测试场景目录。布局/厨房分组比随机帧划分更严格。
- MIT仅适用于数据卡声明的示教数据；模拟资产按各自上游条款管理。

### 版本与下载状态

两数据卡仍是可变HF main页面，本轮没有取得不可变commit SHA/语义版本tag，也没有下载25.1GB或81.2GB包。故本补证记录的是当前页面快照统计，不宣称文件已冻结或本地SHA-256已核验。未镜像数据、未提取子集、未计算SHA-256。
