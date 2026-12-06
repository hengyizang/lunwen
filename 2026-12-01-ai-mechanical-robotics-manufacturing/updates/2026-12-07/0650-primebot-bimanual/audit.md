# PrimeBot Household Bimanual Manipulation — D222 / P208

审计日期：2026-12-07（Asia/Shanghai）

## 官方来源与版本边界
- 数据发布方：PrimeBot Research Institute / Swancor Advanced Materials；官方数据页：https://huggingface.co/datasets/challenge-2026/challenge_data
- 论文：Xu et al., *Scaling Bimanual Household Manipulation from 1,500 hours of Demonstrations to On-Policy Corrections*, arXiv:2609.03591v1，首次提交 2026-09-03：https://arxiv.org/abs/2609.03591v1
- 数据卡license字段：CC BY-SA 4.0。官方更新日志：2026-08-06公开500+小时真实机器人数据；UMI批次分别于2026-08-10（5h）、2026-09-08（100h）、2026-09-23（100h）公开。
- 论文总训练语料约1,500小时：531.7小时真实机器人teleoperation（32,518 trajectories、57.4M frames）+约1,000小时UMI。不能把论文语料总量当作当前HF页面可见/可下载的同一冻结版本；官方UMI说明页当前可逐批核实的发布合计约205小时。
- 真实遥操作LeRobot V2.1；UMI数据LeRobot V3.0。HF viewer自动转换的约97.6k rows只是当前预览split行数，不代表轨迹数、原始帧数或总时长。

## AI实验
- XR-2，5B参数VLA；论文报告使用合并示教数据训练，并做衣物折叠专家数据规模与DAgger纠正实验。
- 专家数据：30h成功率34%，120h 84%，160h 82%。
- DAgger：从58%基线经三轮至74%、82%、93%。
- 真机执行环境：NVIDIA RTX 4090推理，约10Hz异步策略推理、30Hz控制命令，底层全身控制器1000Hz。
- 官方挑战验证接口：对validation observation.state加随机噪声，action字段置零；模型预测25维控制action，在线按MSE/MAE相关评分；四项任务为开洗衣机门、关门、衣物放入洗衣机、折衣。

## 划分与泄漏/统计风险
- 官方训练数据分为四个互不重叠collection batches；挑战validation为独立命名文件。验证集state加噪且action置零，避免直接读取目标动作。
- 论文的规模/DAgger曲线不是可直接等同于官方挑战排行榜的结果；不要将两种评估混用。
- 必须按episode和采集batch分组，禁止随机帧级切分；相邻视频帧和同一episode动作高度相关。
- 论文没有充分给出每个成功率点的独立真机rollout数、训练seed、置信区间；也未清晰证明DAgger预算分配、模型选择与最终报告使用完全独立的evaluation/test集合。因此84%与82%、DAgger相邻轮次的点差不能宣称统计显著。
- 真实平台/硬件、家庭任务分布相对集中，不能推断跨机器人本体或工业工厂泛化。

## 许可与再分发决定
- HF数据卡显示CC BY-SA 4.0，但数据由PrimeBot及Crobotia等合作方共同提供。对各UMI批次上游素材的权利链尚未逐文件独立核实。
- 本轮不复制原始视频、轨迹或派生子集到GitHub；仅登记官方入口、格式、规模、模型实验、划分与限制。使用或再分发前需核对每个批次的README/协议并遵守署名及相同方式共享条件。

## 可复现入口
- 官方数据页提供LeRobot加载依赖（lerobot==0.3.3、torch==2.7.0、numpy==1.26.4等）、字段说明、机器人URDF、推理接口与validation说明。
- 论文和官方数据卡分别提供模型训练/评估描述；若复现实验，须固定数据batch、episode列表、场景/物料条件、推理频率与独立rollout数，并补报95%区间。
