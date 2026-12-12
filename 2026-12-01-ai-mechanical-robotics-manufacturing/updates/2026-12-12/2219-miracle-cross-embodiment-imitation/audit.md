# MIRACLE 跨本体基准候选审计（未正式收录）

检索日期：2026-12-12（上海）  
论文首发：2026-12-10，arXiv:2612.16936 v1  
标识：10.48550/arXiv.2612.16936（arXiv/DataCite DOI，不是期刊DOI）

## 收录判断
正式收录P266论文和D478基准/演示资源。论文有可核对的算法实验、明确跨本体任务和真实Franka试验；作者官方MIRACLE仓库公开基准任务、每任务24条actionless demonstrations、评分规则和物理arena文件；仓库显示MIT许可。算法及实验复现代码另在作者Alfa-d仓库，亦标MIT。

## 数据与单位
- 官方benchmark仓库：https://github.com/Alonso94/MIRACLE
- companion实验仓库：https://github.com/Alonso94/Alfa-d
- 论文：https://arxiv.org/abs/2612.16936
- 每任务24条无动作演示，单位为actionless demonstration episode，不是帧或有动作机器人轨迹。
- 论文使用MoveToRegion、FixColour、MoveToCorner三项核心任务；MakeLine为long-horizon stress condition。
- 核心本体：discrete mobile pusher、continuous differential-drive、Panda arm；pointmass为Franka校准仿真代理。
- 代码仓库还列出其他可用任务/robot descriptions；不能将其与论文核心评估分母混用。

## 实际AI实验
- Reward-free：LABCO（inverse-model action labelling）、GAIFO（adversarial state-transition matching）、SMODICE（state-occupancy matching）。
- Reward-using references：PPO、LAPO；必须与reward-free方法分开解释。
- 模拟主实验5 seeds；Student-t 95% intervals；每评估点10 episodes、每run 50个均匀评估点。
- nine core pair aggregate：PPO Demo AUC 0.699±0.051、final 0.793±0.102；GAIFO 0.565±0.069、0.701±0.133；LABCO 0.169±0.048、0.178±0.076；SMODICE 0.329±0.101、0.244±0.151。
- 反例：MoveToRegion/Panda的reward-free方法均≤0.08；GAIFO在FixColour/Panda达0.87，但在MoveToRegion/Panda仅0.02。
- 36个task-embodiment cell pair的算法排序Spearman平均0.41（bootstrap 95% CI 0.31–0.57）。
- MIRACLE-Real总计600次物理试验；MoveToRegion 300次全部到达。FixColour的仿真满分checkpoint在真机仅0.00–0.70；reset/action replay将差异指向未受控物体朝向和接触响应。

## 留出与泄漏风险
1. 每个任务24条示范是任务级固定监督池；同一示范衍生的状态片段/帧不能随机拆成独立train/test。
2. 训练使用Demo reset distribution；TestJitter按λ={0.25,0.5,1,1.5,2}逐级测试同一策略，不等于任务或物体类别留出。
3. 跨本体是同一任务示范共享到不同控制接口，不代表跨机械臂品牌/真实工厂迁移。
4. 仿真训练→Franka零样本部署是sim-to-real检查，但物理任务仅覆盖MoveToRegion与FixColour。
5. 真机试验含多个checkpoint/条件，保留各条件分母；600次trial不是600个独立任务或训练轨迹。
6. PPO/LAPO观察任务奖励，不能与LABCO/GAIFO/SMODICE混为同一监督条件。

## 许可、版本和复现
- MIRACLE仓库显示MIT License；Alfa-d companion仓库亦显示MIT License。
- GitHub main未见不可变release tag；本轮记录2026-12-12观察快照，建议后续固定commit SHA。
- MuJoCo Menagerie等第三方机器人模型资产须按各自上游许可核验，不能将主仓库MIT自动扩张到所有依赖。
- Alfa-d README提供算法、配置、seed 0/10/20/30/40、评估预算、job matrix、run metadata和结果生成脚本。
- 本轮容器git clone失败：运行环境无法解析github.com；未实际提取demo子集、未计算SHA-256、未上传原始数据副本。

## 高价值候选与准入边界

### SHEAR（2026-12-10）
论文：https://arxiv.org/abs/2612.16675；项目：https://jdi-5701.github.io/SHEAR/；代码：https://github.com/JDi-5701/SHEAR。30条haptic-knob示范（10分钟采集）微调仿真预训练peg-in-hole策略，成功率较SpaceMouse示范+25%，demonstration stalling降89%、policy stalling降40%。代码/硬件Apache-2.0，但30条示范未作为可下载原始数据发布；不进主清单、不新增D编号。RA-L accepted December 2026 / ICRA 2027 presentation，不能把会议年份写作首发年份。

### FINEST（2026-12-03）——重要状态纠正
项目：https://awilekong.github.io/FINEST-Paper/；代码：https://github.com/Awilekong/FINEST。作者页明确写“Dataset Coming soon”；页面展示7,500条成功轨迹、5,032,287 steps和策略实验，不等于轨迹文件已开放下载。代码MIT，提供MuJoCo/MJLab任务、RL expert和采集工具；当前代码可重新生成数据，但不应称原始数据集已公开。五策略探索式示范宏平均68.1–77.7%，直接示范10.3–15.5%；每任务100 demos、3 seeds、每seed 100 eval rollouts。撤回此前任何“完整FINEST数据集已可下载”的表述；不新增D编号。

### RoboMetriX（2026-12-05）
https://arxiv.org/abs/2612.08560。20个数值约束操作任务、9个VLM、3,600 trajectories；论文称benchmark/framework将开源，本轮未找到可下载任务资产/数据包和明确许可，暂不收录。

### SLA-TriMix（2026-12-09）
https://arxiv.org/abs/2612.14281。565条真实示范作参考，生成9,000条合成轨迹（10任务×900），π0.5 + OmniVGGT spatial feature distillation，RoboSynChallenge真机决赛106/200=53%。未核实公开数据包、固定版本和许可；不新增数据编号。

### Sisyphus（2026-12-07）
https://arxiv.org/abs/2612.10240。真实机器人对象复位基准：五个block scenes、两种fixture extraction、TTR 1.29 vs strongest baseline 2.95、unseen everyday objects first-pass 80%；本轮未确认可公开下载原始日志/许可，列候选。

### 7,000条机械传动振动数据
Scientific Data论文：https://www.nature.com/articles/s41597-026-07435-5；DOI 10.1038/s41597-026-07435-5。7,000条齿轮/V带/滚子链振动信号，含无监督模型/autoencoder实验；数据许可及固定可下载版本待核。

## 执行记录
- 正式新增论文/数据集编号：0。D477铣削数据由同一交付PR保留；MIRACLE只作为候选审计。
- 原始数据下载：尝试官方GitHub clone，DNS失败。
- 子集提取、清洗、SHA-256：未执行。
- 本批经独立分支/PR交付，不直接写主分支。
