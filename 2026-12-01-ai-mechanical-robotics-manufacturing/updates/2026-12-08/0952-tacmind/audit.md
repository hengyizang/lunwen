# TacMind-Bench / TacMind-0 审计（2026-12-08 上海时间）

## 准入结论
新增 D236 / P223。TacMind-Bench 是公开可访问、带明确 MIT 数据仓库许可的触觉机器人仿真基准；论文在基准上完成多策略实测，并在真实机械臂完成六项物理子任务。项目页/论文版本与数据仓快照分别记录。

## 数据与版本
- 官方数据仓库：https://huggingface.co/datasets/JiaxinShi/TacMind-Bench
- 数据仓库README当前可见提交：2178cf8（只代表README文件提交，不宣称整个数据树不可变版本）；项目新闻记录 2026-12-01 更新论文与leaderboard，2026-11-24修复采集、训练、评估及部分仿真穿插问题。
- 仓库许可字段：MIT。第三方仿真资产、Isaac Sim、CuRobo及外部预训练数据仍遵循各自上游许可，不因仓库MIT而自动转授权。
- 数据包结构：Standard 28个评估任务、Extra 100个示教任务、287个对象资产、11类接触行为；两种触觉具身配置（GelSight Mini、Daimon）。每个Standard任务提供100条专家示教。论文另称Tac-LeWM预训练混合语料超过300万帧/40小时，来自真实与仿真、多传感器来源，不能把这300万帧全部归因于TacMind-Bench。
- 数据采集/仿真：Isaac Sim 5.1；演示为8维绝对关节动作（7 DoF关节角+连续夹爪指令）。项目README提供HDF5 collection manifest/shards下载与LeRobot转换、训练、评测流程。
- 论文：arXiv:2611.00455 v1于2026-10-30提交，v2于2026-11-27修订；HF README于2026-12-01记录leaderboard更新。不得把README更新日写成论文首发日。
- DOI：10.48550/arXiv.2611.00455。

## 实际AI实验
- Tac-LeWM：流式触觉潜状态、动作条件未来触觉embedding预测、causal KV cache、Canonical Tactile Rotary (CTR)。
- TacMind-0：Gemma 3多模态编码 + π0.5风格flow-matching动作专家；预测触觉反射与flow reversal细化动作。
- 28 Standard任务，统一每任务100条InD示教；8张A100训练。对照ACT、OpenPI0.5、OpenDM、N0-VTLA。
- 作者报告InD平均成功率34.1%，12类扰动OOD平均20.2%；OpenPI0.5为22.5/17.7%，OpenDM为27.7/18.1%，N0-VTLA为11.8/8.2%，ACT为19.1/5.6%。
- 消融：触觉流式条件将InD平均从27.7%提高至31.3%；预测反射进一步提高至34.1%，OOD从18.7%提高至20.2%。
- 真实机器人：RealMan-ISF机械臂 + Daimon DM-Tac W触觉传感器；USB插入、电源插头插入、小/大齿轮装配、重/轻瓶辨别六项任务。每任务50条遥操作示教；每方法每任务20次真实试验。TacMind-0平均成功率77.5%，N0-VTLA 60.0%，OpenPI0.5 19.2%。

## 划分、单位与泄漏风险
- InD训练示教每Standard任务100条；评估rollout与OOD扰动配置被排除于训练。12个扰动涵盖光照4种、相机视角6种、物体尺度2种。
- 论文没有给出足以确认全局object-disjoint的固定manifest；287个对象资产跨任务复用可能导致同源对象外观/几何信息泄漏。跨任务泛化研究应按object asset ID分组，另报告同对象扰动鲁棒性与新对象留出。
- 真实实验每任务20次测试，虽每方法有多个checkpoint用validation rollout选择，但每个物理任务样本量仍小；不能视作跨机器人群体泛化。
- 3M+帧/40h是多源预训练语料规模，不等于TacMind benchmark本体的公开示教规模。
- 代码/复现依赖明确：Ubuntu 22.04、CUDA 12.8、Isaac Sim 5.1.0、Isaac Lab 2.3.2、PyTorch 2.10.0、LeRobot 0.4.4；论文给出8×A100、batch 64、40,000 steps用于真实实验策略训练。项目说明要求固定同一repo revision、held-out seeds与perturbation条件。
- 本轮未下载HDF5 shard或大型仿真资产；没有生成或声称已核验原始数据SHA-256。官方入口保留。

## 本轮交付
- D236 / P223
- 仅新增文献、数据索引和审计说明；不镜像原始资产。
