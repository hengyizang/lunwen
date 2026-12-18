# HandsOn / D225 实质更新审计（2026-12-14 01:19，上海时间）

## 结论
这是既有论文 P211 / 数据集 D225 的实质数据发布增量，不是新论文，也不新建 D 编号。论文仍为 Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*, arXiv:2610.26765 v1，首次公开 2026-10-19，DOI 10.48550/arXiv.2610.26765。

## 本次新增的官方数据组件（2026-12-12）
1. **PhysX/Wuji1 privileged-state supplement**：覆盖原论文18,000个episode及6,053,555帧，新增逐帧物体位姿、articulation状态、机器人关节、速度和有效性mask，并提供RGB-D重建/抽帧说明。它是原18k语料的状态增强，不是额外18k条轨迹，也不改变原始LeRobot文件与split。
2. **Newton + ROKAE AR5 + Sharpa Wave W02**：10,000条raw SolverSteel轨迹、5,439,036 timesteps、30Hz；Core-50每任务选200条，按记录时长最短选择，同长按episode ID。官方列出400个分片，总下载量298.67GB。该新增raw轨迹没有train/validation split，不能沿用PhysX/Wuji1的session split，也不能把10k条当作已分配训练/测试的LeRobot示范。
3. 既有 **Newton + Wuji Hand 2**（2026-11-08）仍单独计数：10,000条raw轨迹、7,077,577 timesteps@30Hz，50任务各200条；9,800 Newton v1、200 Newton v2。不得与W02 10k或论文18k相加后混称同一数据版本。

## 原论文AI实验（不因数据更新而改变）
- 66项人工验证任务：Core-50（有示范、训练/执行评估）与Transfer-16（无目标任务示范的泛化评估）。
- 五种机械臂、六种灵巧手、约200种刚性/关节/可变形资产。
- 18,000条精选仿真示范，约56.1小时，6,053,555帧，三路同步RGB。
- 八个多任务checkpoint比较：OpenWAM Core-50 task-macro success 29.1%（1,453/5,000）；FastWAM 26.4%；π0.5 24.9%；DM0.5 21.4%；LingBot-VLA 19.7%；HY-Embodied 18.9%；Motus 18.1%；Spatial Forcing 12.4%。各训练checkpoint每Core任务100 episodes。
- Transfer-16中OpenWAM任务宏平均成功率0.4%，ordered progress 12.9%；说明新资产/关系/技能组合仍很难。
- GPT-6 move_eef未在HandsOn微调，Core-50为26/500=5.2%，Transfer-16为3/160=1.9%；每任务10次，接口、输入和调用预算不同，不应与训练模型视为完全同预算对照。
- 12月12日页面增列GPT-6.3 Astra zero-shot move_eef 110/660=16.7%（100-call预算/试验）；这是后续外部评测，不替代原论文模型结果，也不是训练策略同协议排名。

## 划分、泄漏与解释边界
- 原始PhysX/Wuji1：train 15,178 episodes / 895 collection sessions；validation 2,822 / 155 sessions。split按collection session隔离；归一化统计仅用train。验证集不是对上游原始source recordings全新未见的保证。
- 训练/验证必须保持完整session和source identity隔离；不可逐帧或窗口随机拆分。
- W02与Wuji2 raw Newton additions没有官方train/validation split。任何研究者自行划分应至少按完整trajectory/source identity、task和生成批次分组，并报告任务内采样策略；按最短时长筛选导致样本不是随机代表性分布。
- W02的5,439,036是时间步，不是episode数；10,000是轨迹数；400是分片数；298.67GB是发布包体积。不可混用。
- 仿真轨迹和privileged simulator state不能证明真实机器人安全或真实世界泛化。真机rollout为定性/有限范围证据。

## 许可与复现
- Hugging Face数据卡标注MIT，涵盖该数据包与reader；须保留版权和许可声明。第三方模型、机器人、场景/资产仍遵循其各自许可证，不能把上游组件一概再许可为MIT。
- 主语料公开LeRobot v2.1格式；schema包含52维measured state及52维absolute world-palm command，右侧优先再左侧；三路RGB。reader、split definitions、normalization、source manifest、per-episode checksums、FILE_MANIFEST SHA-256均由发布方提供。
- privileged supplement含逐帧state及有效性mask；W02 raw Zarr/轨迹需按官方说明渲染，不能将raw trajectory误说成已预渲染视频。
- 本轮未下载298.67GB W02，也未下载privileged-state supplement；未提取/清洗子集，未在本地计算SHA-256。发布方清单存在不等于本轮本地哈希验证。故不上传原始数据副本。
- 原始数据下载和实验复现需遵循HF数据卡给出的shard/renderer/reader说明；环境包含Isaac Sim 5.1/Isaac Lab约束，Newton后端另有独立环境要求。

## 本轮编号与登记
- 既有P211 / D225，仅新增本次更新审计批次；不创建重复P/D编号。
- 日期按上海时间：2026-12-14。
