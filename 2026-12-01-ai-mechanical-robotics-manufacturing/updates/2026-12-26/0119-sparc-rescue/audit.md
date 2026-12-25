# SPARC：RoboCup Standard Platform for Autonomous Rescue Competition — 候选审计

审计时间：2026-12-26 01:19（Asia/Shanghai）  
状态：候选，不进入正式主清单；不分配 P/D 编号。  
研究方向：AI × 机器人（移动机器人、灾害救援、定位、建图与自主导航）。

## 1. 论文与日期

Yuezhong Wang, Bichi Zhang, Zhongli Yin, Pingcong Li, Raimund Edlinger, Sören Schwertfeger, “SPARC: RoboCup Standard Platform for Autonomous Rescue Competition with Initial Datasets, Software, and Simulation Environments,” arXiv:2611.15443 v1，首次提交 2026-11-11；论文评论标注 IEEE SSRR 2026。当前核验未找到独立期刊 DOI；arXiv DOI 10.48550/arXiv.2611.15443 是预印本 DOI，不应冒充出版方 DOI。

## 2. 实际机器人AI/自主系统实验

系统在 Unitree A2/A2-W 轮足/四足平台上部署：
- SuperOdom：IMU主导的紧耦合 LiDAR/视觉惯性里程计；
- SuperLoc：利用先验地图进行全局定位与漂移校正；
- RB-TRG：由高程图构建地形风险图，采用 A* 搜索代价路径；
- 低层由平台运动接口闭环跟踪速度/路径命令。

物理赛场评估：
- 平坦配置：预赛自主导航试验报告 100% 成功，平均往返约 3 分钟；
- 倾斜配置：除 Rotating Ramps 外的倾斜赛道，10 次自主导航试验完成 7 次，成功率 70%，往返约 4–5 分钟。
- 这是集成式自主导航栈的真实竞赛实验，不是端到端深度学习训练实验。没有提供各组件消融、统一对照基线或多随机种子；10次倾斜试验的样本量很小。故只作为机器人自主系统候选，不应把成绩解释成某个AI模型的单独贡献。

## 3. 原始数据与覆盖范围

论文表 III 列出三类原始记录：
1. ICRA 2026 Legged Robot Challenge（Unitree A2 Pro）run #1：6条赛道、392秒、90米、12.5 GB；
2. ICRA 2026 LRC run #2：3条赛道、429秒、50米、13.7 GB；
3. RoboCup Rescue 2026（Unitree A2-W）：5条赛道、614秒、100米、21.2 GB。
另有 LRC 平坦/倾斜场地彩色点云，分别约0.07/0.2 GB。

数据为 ROS 2 bags，包含前/后 LiDAR 点云、LiDAR IMU、Microstrain IMU、机器人 lowstate、运动状态及 joint states；LRC记录保留时间戳和平台坐标系。作者说明未做额外离线标定或外部同步，复现者需尊重原始时间与坐标框架。

## 4. 发布入口、版本与许可

- LRC 数据与两份场地点云：Zenodo DOI 10.5281/zenodo.23002951。NLM Dataset Catalog 将其列为 2026年9月 Zenodo 记录，权利为 CC BY 4.0；当前未能从 Zenodo 记录页独立核实精确版本号、逐文件 manifest 与哈希，因此此处只记录 v1/记录级许可待进一步核对，不镜像。
- RoboCup Rescue 2026 A2-W 数据：IEEE DataPort DOI 10.21227/e01k-mf43，论文报告约21.2 GB；本轮未能访问 DataPort 记录页，数据许可、文件清单、精确发布日及版本均未确认。不得将 LRC 的 CC BY 4.0 延伸到这套数据。
- 软件仓库不是数据许可证据；代码许可证与ROS bag数据权利必须分开。

## 5. 评估单位与泄漏/复现风险

- 论文的物理评估单位是完整竞赛run/赛道，不是点云帧或LiDAR扫描帧。训练/测试split并未作为监督学习数据集协议给出。
- 若后续训练学习式定位/地形分类/可通行性模型，必须按完整run、赛道配置、采集日期/平台分组；同一run的连续扫描不得随机分到train/test。
- LRC A2 Pro与RoboCup A2-W虽传感器接口相近，但底盘/轮腿配置不同；不能把二者数据简单合并后声称跨本体泛化。
- RoboCup数据许可未知；不再分发、不提取、不计算本地SHA-256。

## 6. 准入结论

候选价值：高。它提供了真实灾害救援赛道、轮足平台和多模态ROS2传感器记录，并有实际自主导航栈的物理竞赛结果。

暂不进入正式主清单的原因：
1. 核心实验是集成导航系统，不是可分离的学习模型训练/测试基准；
2. 仅10次倾斜赛道试验且缺少消融/对照；
3. 第二套A2-W原始数据的许可证与版本未核实；
4. Zenodo记录的文件级版本、manifest及哈希尚未独立核验。

后续若 DataPort 许可、Zenodo文件版本及导航基线复现实验得到确认，再考虑正式 P/D 编号。