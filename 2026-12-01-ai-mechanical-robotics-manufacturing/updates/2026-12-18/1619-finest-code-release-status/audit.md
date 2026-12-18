# FINEST：代码/文档公开状态更新（2026-12-18）

## 判定
这是对既有候选的**实质发布状态修正**，不是新论文、不是新数据集编号。此前记录称“Dataset Coming soon，暂不纳入”。截至本次复核，作者已公开完整训练/评估代码与文档，仓库标MIT；但项目主页仍明确显示“Dataset Coming soon”，没有确认论文报告的7,500条演示轨迹已作为可下载数据包发布。因此仍不满足主清单“原始数据可访问、许可明确”的门槛。

## 一手证据与时间
- 论文：Pengwei Zhang et al., *FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*，arXiv:2612.04960 v1，首次提交2026-12-03。https://arxiv.org/abs/2612.04960
- 作者项目页：https://awilekong.github.io/FINEST-Paper/
- 现行文档入口：https://awilekong.github.io/FINEST/
- 作者代码仓库：https://github.com/Awilekong/FINEST
- 当前官方项目页明确写明“Dataset Coming soon”；代码文档已覆盖安装、Quickstart、数据/输出路径、模仿学习、评估、数据接口、测试验证。仓库标注MIT，第三方许可另列于THIRD_PARTY_NOTICES.md。
- 论文首次公开日期与代码/文档当前可用状态分开记录；未发现正式数据版本号或数据DOI。

## 数据与实验（论文报告，不等同于已公开下载）
- 10项插入任务，四类套件：5种peg-in-hole、Type-C/USB-A连接器、双脚充电器、齿轮啮合/peg-gear。
- 论文/作者主页报告7,500条成功示范轨迹、5,032,287个trajectory steps；peg-in-hole每任务1,000条，其余任务每任务500条。
- 仿真环境MuJoCo/MJLab；观测含全局与腕部RGB、末端位姿；力觉变体加入六轴腕部F/T。动作50Hz，Cartesian控制器500Hz。
- 五种策略：ACT、Diffusion Policy、π0.5、ViTacFormer、Reactive Diffusion Policy。
- 10任务宏平均成功率：直接示范10.3–15.5%；探索式示范68.1–77.7%。每任务/示范类型使用100条示范、3个训练seed、每seed 100个评估rollouts；peg-in-hole默认每侧间隙0.5mm。
- ACT在Peg-Gear消融中：direct无F/T 12.7%，direct+F/T 21.3%，exploratory无F/T 54.3%，exploratory+F/T 63.0%；组合设置尾部平均接触力下降25.5%、尾部平均接触扭矩下降48.4%。
- 真机Flexiv Rizon 4s，Triangle、Type-C、Peg-Gear各条件20次；三任务平均成功率从direct/no-F/T 16.7%到exploratory+F/T 66.7%。

## 复现与泄漏风险
- 论文报告的是按任务训练的task-specialist策略，不应解释为跨任务或跨clearance零样本泛化。
- clearance sweep中每个几何×clearance×示范类型独立训练；论文明确这不是对未见clearance的zero-shot transfer。
- 真机每任务每条件仅20次，置信区间/样本量有限。
- 官方当前文档区分论文结果与现行代码功能；应按当前代码配置复跑，不能默认论文所有数字由当前main分支直接复现。
- 论文成功轨迹是RL expert生成的保留成功episode；只使用成功示范会产生成功选择偏差，需另行评估失败恢复和部署分布。
- 目前未取得数据归档、固定数据revision、数据专属许可、episode级split manifest或数据校验和。MIT只适用于代码仓库，不自动覆盖数据、机器人资产或第三方模型。

## 处理结论
- 保留候选状态，不分配P/D编号，不把7,500条示范写成已公开可下载数据。
- 后续只有在作者实际开放演示包、给出数据许可和固定版本/manifest后，才重新评估D编号。
- 本轮未下载/提取/再分发轨迹，未计算SHA-256。
