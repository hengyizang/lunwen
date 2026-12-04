# DexSuite 数据与基准审计

官方文档给出4,700个成功episode、20 Hz、16个task–embodiment pair：700 human teleoperation、1,200 scripted expert、2,800 machine-generated successful rollouts。`hf_catalog_snapshot.json`固定了2026-12-04可见的DexSuite组织38个仓库及各自SHA；其中官方基准文档列出的34个数据仓库构成4,700条发布，另外4个组织仓库不擅自计入主规模。

## AI实验

BC-G、BC-GMM、BC-T、Diffusion Policy、ACT，状态/图像共六列。先按训练期50-episode rollout选checkpoint，再以3个新seed×50 episodes复评。state-Diffusion：Reach夹爪100±0%、Allegro 97±1%；Stack 16±2%/9±5%；Rack Mug 82±2%；Toast Bread所有baseline为0。作者指出ACT训练期最优比新seed复评平均乐观7个百分点。

## 数据与许可边界

- 官方数据子仓库卡为Apache-2.0，框架代码MIT；机器人、手、物体资产保留上游许可，PartNet-Mobility资产含非商业研究/教育约束，不能把整套资产写成MIT。
- 2,800条machine-generated只保留成功rollout，存在成功选择偏差。
- 新seed只检验同一Genesis模拟器/同任务定义的rollout随机性，不证明跨仿真器或真机泛化。
- 代表性`reach_franka_robotiq`固定SHA `9b89fac…`，官方meta实际为51 episodes/2,536 frames，而论文/文档汇总写每人类pair 50；应保留这一1条差异。
