# 2026-12-19 08:19 — HumanoidDojo 与 HandsOn 数据更新审计

## P267 / D477 — HumanoidDojo v1.0

### 论文与日期
- Guo et al., *HumanoidDojo: A Comprehensive Humanoid Loco-Manipulation Benchmark for Whole-Body Coordination and Long-Horizon Tasks*.
- arXiv:2612.11989v1；首次提交 2026-12-07 19:43 UTC。arXiv DOI 10.48550/arXiv.2612.11989 为 arXiv-issued DOI，页面当时标注 pending registration；不记为期刊 DOI。
- 官方代码/场景 v1.0 于 2026-12-07 发布。Hugging Face 数据集页面观察日期 2026-12-19；页面称 v1.0，不能把数据页面的“Published 10 days ago”作为精确时间戳。

### 数据
- 官方轨迹数据：https://huggingface.co/datasets/HumanoidLab/HumanoidDojo
- v1.0；Apache-2.0。
- 2,800 条专家示范轨迹、56 tasks、164 verifiable stages、6 environments；HF viewer 显示 6,327,228 rows、约 22.3 GB。rows 是平台转换后的行数，不能替代 episode 数。
- 组成：Main 40 tasks/2,000 demos；Dex 4/200；Tac 8/400；Real 4/200。场景另有独立资源 https://huggingface.co/datasets/HumanoidLab/HumanoidDojo-Scenes，约 5.02 GB，标注 apache-2.0-with-third-party-assets；原始场景/脚本 Apache-2.0，但第三方资产保留各自许可，少量历史资产明确限非商业科学复现。不得将 scene bundle 的复合许可简化为整个轨迹数据集许可。
- 原始记录包含 RGB、robot states、SONIC motion tokens；Dex 还含 Wuji 20-DoF hand states/actions；Tac 增加从仿真接触几何生成的 TacMaps（Dex3-1 双手 66维；Wuji 双手 24×32 map）。
- 官方 v1.0 数据页提供完整下载与manifest/SHA-256验证CLI。此轮未下载22.3GB轨迹或5.02GB场景包，未镜像、未计算本地SHA-256。

### 可核验 AI 实验
- Policies：π0.5、Fast-WAM、GR00T N1.7、Ψ0、XR-1、Xiaomi-Robotics-1；另有GPT-6-Astra agentic baseline。
- 每个 evaluation setting 分别联合微调 40,000 steps；batch 128（Xiaomi-Robotics-1 batch 64）；SONIC low-level controller。
- 每个任务 20 episodes；Main 共40任务，报告SR及stage-weighted progress score。Main平均SR：Xiaomi-Robotics-1 30.8%、Fast-WAM 27.0%、π0.5 21.5%、XR-1 18.5%、Ψ0 12.0%、GR00T N1.7 1.9%、GPT-6-Astra 4.8%。
- 难度均值SR由BLM 28.9%降至ELM 18.4%、CLM 3.6%。Dex平均SR：XR-1 31.3%、π0.5 27.5%、Fast-WAM 22.5%。Tactile ablation并非一致增益：Dex3-1平均8.1→9.6%，Wuji平均17.9→11.9%。
- Real：Unitree G1 + ZED Mini，4项实体任务；每任务20 episodes。π0.5/XR-1/Xiaomi-Robotics-1平均20%，Ψ0 10%，GR00T N1.7 0%。论文明确真实任务没有一一对应的仿真任务，因此不是匹配任务的sim-to-real transfer证明。

### 划分、泄漏与复现边界
- HF数据卡当前仅展示 train split；论文按任务使用约50 demonstrations/task，并在相同任务上随机初态评估20 episodes。不要称为 held-out task test。
- 对新研究应以完整 episode/session 为最小单位；不能随机拆分视频帧。跨任务/跨环境泛化必须另行构造任务级留出。
- 论文给出40k steps、batch、模型族、控制器与20 episodes/task，但外部依赖/权重和硬件版本仍需逐模型固定；scene assets 与代码版本需按manifest/commit固定。
- 结论应是：公开、可复现的长程人形机器人 loco-manipulation benchmark，含真实机器人任务，但真实任务评估不等同于仿真—真机匹配迁移。

## P268 / D478 — HandsOn 2026-12-12 数据实质更新

### 论文与版本
- Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*, arXiv:2610.26765v1，首次提交 2026-10-19；arXiv DOI 10.48550/arXiv.2610.26765。
- 原始 PhysX/Wuji1 paper corpus 18,000 curated trajectories；本次新增不是新论文，而是作者于 2026-12-12 发布的三个数据补充/状态资源。
- 论文原基准：66 tasks；Core-50用于有示范的训练与执行评估；Transfer-16无目标任务示范，用于asset/relation transfer、skill composition、deformable manipulation。
- 论文基线：八个训练checkpoint最佳 multi-task policy Core-50 success 29.1%；GPT-6 move_eef zero-shot在660 trials中Core-50 5.2%、Transfer-16 1.9%。不得把后续GPT-6.3的16.7%与训练策略29.1%当成同协议比较。

### 2026-12-12 更新内容
- PhysX/Wuji1 privileged-state supplement：覆盖18,000 paper episodes、6,053,555 frames，增加object poses、articulation states、robot joints、velocities、validity masks；原始LeRobot split与数据不变。
- Newton + Sharpa Wave W02：10,000 raw SolverSteel trajectories，5,439,036 steps，30 Hz；每个Core task选择最短200条，episode ID打破并列。无train/validation split。官方卡称下载400个分片约298.67 GB。
- Newton + Wuji Hand 2：10,000 raw trajectories，7,077,577 timesteps，30 Hz；每Core task 200条；包含9,800 Newton v1及200 Newton v2 episode（task 09），保留生成标记；无train/validation split。
- 原始PhysX paper corpus：18,000 episodes、6,053,555 steps、30 Hz；15,178 train / 2,822 validation；三路同步RGB（front 854×480、两腕相机848×480）；数据集页显示约111 GB。
- 官方数据卡与dataset release标注 MIT；需保留版权/许可。第三方来源资产仍按各自上游许可，不得因dataset MIT而重新许可所有资产。训练数据包和渲染器/资产包的权利范围应分开。

### 实际AI实验与评估
- 论文评估diffusion、VLA、world-action与prompted VLM方法；八个训练checkpoint中最佳Core-50 success 29.1%。GPT-6 move_eef zero-shot：Core-50 5.2%、Transfer-16 1.9%，共660 trials（不同suite/模型试验配置应依论文表格解释）。
- 2026-12-12作者项目更新：GPT-6.3 Astra move_eef zero-shot 110/660=16.7%，每trial 100-call budget；这是一项后续模型/协议记录，不等于原论文模型基线。
- 2026-12-12还发布了Newton/Wuji2与Newton/Sharpa Wave W02跨本体轨迹以及三视角重放/验证材料；应视为数据补充，不把10k raw trajectories误写成已预处理LeRobot episode或有固定split。

### 划分、泄漏与复现边界
- PhysX原始paper corpus split在trajectory/session层级：15,178/2,822；re-rendered derivatives继承其split，训练归一化仅由train split拟合。
- Newton/Wuji2与Newton/Sharpa两批10k raw trajectories目前无train/validation split。研究者应按完整episode、task、source generation/backend及object/scene identity分组，禁止随机帧拆分。
- 18,000 paper episodes、54,000 camera videos、6,053,555 timesteps是不同计数单位；三相机不应把轨迹数乘三。
- 论文真机rollouts仅为少量定性展示，不是统计性实机成功率。新增Newton数据是仿真轨迹，不能将其称为真机采集。
- 本轮未下载大规模原始数据、未镜像、未计算SHA-256。

## 本轮排除/候选
- FusADFaultClassifier（IOP, published 2026-12-04, DOI 10.1088/2631-8695/aec7a2）：CWRU public data + in-house 10-class data; 但in-house dataset明确第三方所有、不可公开再分发，仅可合理请求，且论文版权/TDM条款保留。模型在−5dB AWGN下CWRU 91.06±0.86%、in-house 93.31±0.28%，Jetson Orin NX TensorRT FP16 2.206ms clean/2.566ms noisy。因缺公开完整实验数据及可复现split细节，不纳入D编号。
- HuGEM（arXiv:2612.05026v1, 2026-12-03）：33,365 humanoid demonstrations，四类任务；论文称将公开但当前未核实可下载完整原始数据、版本和许可，不登记。
- CurrentDojo（arXiv:2612.19531v1, 2026-12-12）：18 real-robot tasks/four platforms/>1,000 scored trials；目前未核实开放数据包、固定数据版本与许可，暂不登记。
