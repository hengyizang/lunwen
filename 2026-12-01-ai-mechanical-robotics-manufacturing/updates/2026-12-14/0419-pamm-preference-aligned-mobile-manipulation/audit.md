# P274 / D485 — PAMM: Preference-Aligned Mobile Manipulation

审计日期：2026-12-14（Asia/Shanghai）
准入决定：正式主清单；新论文 P274，配套同一benchmark发布的模拟/真机数据集合并记为 D485。该编号在主README及当前开放PR编号核重后选用；本批不沿用其他待合并PR中的冲突编号。

## 论文身份与时间
- Xinshuai Song et al., “How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation”
- arXiv:2612.02116 v1，首次提交：2026-12-01 16:04:46 UTC。
- arXiv DOI：10.48550/arXiv.2612.02116（arXiv-issued DOI，不是期刊DOI）。
- 研究方向：移动操作、长时序任务规划、过程偏好对齐、机器人学习与强化学习。
- 论文与数据页面均指向同一项目；本批按论文首次公开日期记录，HF数据页的近期发布/更新状态单独记录，不把数据更新日期写成论文首发日。

## 数据 D485：官方入口、版本、许可和规模
1. Franka/RoboCasa模拟演示：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation
   - LeRobot v3.0；HF数据卡总计 2,284 episodes（491 original + 1,793 augmented），11,479,248 frames，81.2 GB。
   - 四种偏好：functional 501 episodes / 2,791,773 frames；categorical 569 / 3,157,979；greedy 603 / 2,723,171；safety 611 / 2,806,325。分项按数据卡表格记载，具体各类original/augmented计数以数据卡为准。
   - 20 Hz；Franka Panda arm + Omron mobile base；每episode含scene/wrist RGB、20维状态、12维动作、偏好和质量/碰撞标记。
   - 数据卡明确MIT。仿真资产另按各自条款，不随数据集MIT声明自动转授权。
2. Unitree G1-D真机演示：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld
   - LeRobot v3.0；402 episodes、1,087,587 robot timesteps、25.07 GB（十进制），约10.1小时@名义30Hz。
   - 四类偏好：functional 100、categorical 102、greedy 100、safety 100；三路640×480 RGB、11维状态、10维动作、4维偏好one-hot。
   - 数据卡MIT；保留native source annotations、source_episode_id及校验关联信息。
   - **重要限制：所有402 episodes都在train split，官方未提供evaluation split。** 不能把此集合当作独立测试集。
3. 项目总览页：https://hcplab-sysu.github.io/PAMM/
   - 项目页概述写2,684 trajectories（2,284 sim + 400 real）；当前HF真机数据卡实际写402 real episodes。两种口径不一致，本审计保留数据卡可逐项核对的402，不将总数强行合并为2,684或2,686。可能涉及项目评测rollout与最终发布示范的口径差异，作者需澄清。
   - 当前HF主分支/卡片可变；本轮未固定不可变commit SHA，复现实验应先冻结HF revision及文件manifest。

## 实际AI实验与结果
论文比较五种generalist action models、模仿学习、process-reward RL与语言控制harness。项目页披露：
- Flow-SDE PPO以过程偏好奖励微调π0.5/Mix后，Safety preference compliance (PC) 从8.62%升至76.04%；独立子目标成功率（ISR）在四种偏好上达到48.3%–56.5%。
- 论文/项目页示例：同一布局Categorical轨迹与Greedy轨迹的terminal preference satisfaction均100%，但过程合规PC分别83.54%与0.04%，说明只看终态成功率会漏掉执行过程偏好。
- 80次实体Unitree G1D试验（项目页概述）与402条真机示范不是同一统计单位；不能将80次评估混称为402次成功试验。
- 项目页称盲评VLM与解析PC指标在同布局比较中一致率87.4%–97.4%。这是指标一致性，不是机器人任务成功率。

## 划分、泄漏和复现审计
- 模拟集：2,284 successful episodes，20个RoboCasa kitchens；其中1,793是对原始示范重新执行的augmentation，不是图像变换。必须按原始request_id / scene_augmentation.original_request_id分组，避免原始轨迹与其扰动派生轨迹跨train/test。
- 真机集：402条全在train，无公开test split。若用于研究，应按source_episode_id、布局/对象配置、操作者和偏好分组建立自定义留出，并在报告中声明这是研究者划分，不是官方基准划分。
- episode_index只在各偏好目录内唯一，跨偏好join须使用官方request_id/source ID；不能仅按episode_index合并。
- 原始真机训练使用native JSON/JPEG；当前LeRobot v3.0视频为AV1压缩，官方说明解码像素与原始JPEG不同，原论文训练等价性未评估。需要复现原结果应取得/使用作者原训练格式或明确压缩差异。
- 项目页评估含161 seen kitchens、73 unseen kitchens，共234 test tasks；另有20+8模拟厨房布局。需按论文表格和评估任务清单核对具体test case，不把demo train split误作任务test split。
- 项目页80次实体评估跨5个布局；每任务/偏好重复次数与置信区间需以论文表格为准，避免仅凭项目概述宣称统计显著。

## 本轮执行边界
- 已核对arXiv v1时间戳、作者项目页、HF两个官方数据卡的规模、结构、MIT许可及train-only声明。
- 未下载81.2GB或25.07GB数据；未抽取子集、清洗、镜像或计算本地SHA-256。
- 本轮未实际启动独立子智能体；不将并行任务描述为已执行。
- 数据卡MIT仅覆盖作者发布的数据内容；仿真资产第三方条款需分别遵守。
