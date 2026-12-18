# P266 — Learning-augmented robotic automation for real-world manufacturing

审计日期：2026-12-14（Asia/Shanghai）  
状态：正式论文条目；仅关联有限范围的出版方补充源数据，不登记为完整训练数据集。

## 论文与日期核验

- Yunho Kim, Van Quan Nguyen, Taewhan Kim, Young Jin Heo, Joonho Lee.
- *Learning-augmented robotic automation for real-world manufacturing*.
- Nature Communications, DOI: https://doi.org/10.1038/s41467-026-79488-4
- 出版方标注 Published 2026-12-12；Received 2026-04-24；Accepted 2026-10-21。当前为可引用的accepted early-access版本，出版方说明之后将自动替换为Version of Record。
- arXiv:2604.22235 v1 首次提交2026-04-24，v2修订2026-11-06。不可把v1首发日期误作期刊正式在线日期。

## 实际AI实验

系统不是单一端到端VLA，而是混合架构：
- 显式任务调度器与传统预教轨迹承担结构化步骤；
- 视觉伺服控制器处理电机核心的功能性抓取/姿态标准化；
- 模仿学习控制器处理柔性电缆插入及焊接工具尖端对准；
- 神经3D安全监控器预测共享工作空间的可碰撞区域，并进行速度调度/停止。

模型和比较：
- 任务控制器以结构化图像/几何特征和相对末端执行器动作块工作，并估计任务成功概率。
- 比较提出方法、Naive IL、微调π0.5 VLA，以及传统RGB/深度/规则控制管线。
- 每个子任务150次试验；电缆插入和焊接按三个PCB孔均分，每孔50次，插入测试另使用五种电缆。
- 作者报告提出方法在三个子任务均超过99%成功率；泛化/恢复表现优于Naive IL、VLA及传统基线。
- 安全监控器训练包括130个仿真环境、每episode 8秒；真实共训练数据7分23秒，仿真/真实co-train比例1:1。PointNet encoder + tri-plane decoder；网格分辨率0.05m。
- 工厂连续运行5小时10分钟，连续生产108台电机，324次插线/焊接操作中2次插线提前终止失败，操作成功率99.4%；平均cycle time 159s，熟练操作员takt约141s。产品级QC包含拉力与电气测试。无物理围栏运行。

## 可访问源数据与许可边界

- Nature页面提供 Supplementary Data 1（XLSX），其明确范围是Figure 5的源数据：人类与机器人单周期时间测量、盲法Top-2焊点质量偏好测试的参与者级结果。
- 论文整体CC BY 4.0；补充材料随文章发布，按文章许可和第三方材料声明使用。
- 这不是控制器训练数据，也不是完整工厂遥测日志。
- 作者明确说明模型权重与训练数据未公开，原因是专用硬件适配且独立使用价值有限。
- 可复用软件模块在Neuromeka-IL以Apache-2.0发布，包含模仿学习控制器数据采集、训练、部署、DAgger迭代和FSM混合控制示例；但不能据此声称完整模型权重、训练数据或整套部署工厂配置开放。

## 复现与评估限制

- 任务子实验每子任务150 trials；真实产线长跑是单个工作站部署时段，不是多工厂、多班次或多台机器独立重复。
- 108台产品是产线连续运行结果；324次操作是插线/焊接操作计数，不应混为324台独立产品。
- 99.4%是操作级成功率（2/324失败），不是产品级99.4% pass-rate；文章摘要对QC pass rate的表述与正文操作成功率须区分。产品QC结果另行报告。
- 工厂验证针对Neuromeka Pohang单条电机生产线、单一工作站和特定产品/电缆/工装；不能外推为通用机器人安全证明。
- 未公开训练数据和模型权重，独立复现学习控制器训练尚不完整；公开代码提供软件复用路径，但部署接口当前针对Neuromeka机器人。

## 准入结论

新增论文P266。可访问的Supplementary Data 1属于真实实验源数据，但覆盖范围有限；不新增D编号、不将其登记为完整训练数据集、不镜像训练数据。下一步若需复现，应联系作者申请专用硬件训练数据/模型权重，并对照公开Apache-2.0软件模块复刻控制流程。

## 一手来源

- 出版方论文：https://www.nature.com/articles/s41467-026-79488-4
- DOI：https://doi.org/10.1038/s41467-026-79488-4
- arXiv版本记录：https://arxiv.org/abs/2604.22235
- 作者实验主页：https://lee-robotics.github.io/projects/solder/
- 作者代码：https://github.com/neuromeka-robotics/neuromeka-il
