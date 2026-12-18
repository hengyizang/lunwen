# P274 / D485 — PAMM 2026-12-15 code-release follow-up

审计日期：2026-12-16（Asia/Shanghai）
性质：对既有 P274 / D485 的实质更新；不新分配论文或数据集编号。

## 新增的官方发布事件

作者项目主页的 News 明确记录：**2026-12-15** 发布 PAMM codebase，包含：
- RoboCasa simulation data collection；
- π₀.₅ behavior cloning and inference；
- evaluation benchmark；
- Agent Harness。

项目主页将代码、数据和排行榜分别链接到官方仓库/Hugging Face。该更新晚于既有 P274 审计（2026-12-14），因此作为本日独立批次追加，不覆盖既有批次。

## 数据发布状态复核

官方 G1-D 真机数据卡当前列出：
- 402 episodes；
- 1,087,587 robot timesteps；
- 25.07 GB（十进制）；
- 约10.1小时，名义30 Hz；
- 三路640×480 RGB视频、11维状态、10维动作、4维偏好one-hot；
- LeRobot v3.0；
- MIT License；
- 全部episodes都在 train split，**没有官方evaluation split**。

四类偏好episodes为 functional 100、categorical 102、greedy 100、safety 100。数据卡还说明所有402条源录制均保留，没有时间下采样、图像缩放或移除摄像头。AV1视频解码像素与原始JPEG不同，原始训练与当前发布格式之间的训练等价性未评估。

注意统计口径：项目总览页仍写400条真机轨迹，HF数据卡逐项列出402条；论文/项目的80次真实机器人评估又是另一统计单位。不得把400/402 demos与80 eval trials合并或互相替代。

## 实际AI实验与可复现性

项目页公开的研究实验包括：
- π₀.₅/Mix 经 Flow-SDE PPO 过程奖励适配后，Safety preference compliance 从8.62%升至76.04%（+67.42个百分点）；
- 四种偏好下独立子目标成功率达到48.33%–56.50%；
- 相同布局中终态满意度可能相同，但过程合规率显著不同，例如Categorical轨迹PC 83.54%，Greedy轨迹PC 0.04%；
- 论文比较五种通用动作模型、过程奖励RL、语言引导harness和真机策略。

复现实验必须区分：
1. RoboCasa模拟数据与真机Unitree G1-D演示；
2. 真机训练演示与独立的80次物理评估；
3. 官方train-only demonstrations与作者任务级测试集（项目页另列234个test tasks：161 seen kitchens、73 unseen kitchens）。

当前真机数据集没有官方episode级test split。若自建划分，必须按source_episode_id及布局/对象配置/操作者/偏好分组，避免同源轨迹泄漏。仿真增强轨迹应按原始request/augmentation lineage分组，不能将原始轨迹和派生轨迹分散到train/test。

## 交付与未完成事项

- 本次只补记2026-12-15代码发布和官方数据卡的明确边界；P274/D485已在既有PR #225中登记，不重复编号。
- 未下载25.07 GB真机数据或81.2 GB仿真数据；未提取/清洗代表性原始子集；未计算SHA-256。
- 当前执行容器无法解析外部网络域名，无法完成HF小文件实际下载和本地校验。因此本批只提交来源审计，不声称已镜像任何数据。
- 论文仍为arXiv:2612.02116（2026-12-01首次公开）；2026-12-15是代码发布日，不是论文新版本或数据首次采集日。
