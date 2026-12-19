# 一手来源与核验记录：PAMM

1. arXiv记录（论文v1首发日期、作者、摘要、DOI）：https://arxiv.org/abs/2612.02116
2. 作者项目主页（数据量、轨迹组成、测试任务、偏好指标、实验结果、发布日志）：https://hcplab-sysu.github.io/PAMM/
3. 真实Unitree G1D示教数据卡（MIT、LeRobot v3.0、viewer字段）：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld
4. RoboCasa仿真数据卡（MIT、LeRobot、viewer字段）：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation
5. 真实机器人评测数据卡：https://huggingface.co/datasets/pamm-project/RealRobot_G1D_Evaluation
6. 作者项目组织及代码入口：https://github.com/hcplab-sysu/PAMM

核验要点：arXiv v1首发2026-12-01；真实示教数据发布公告2026-12-09；代码于2026-12-15发布；基准于2026-12-18上线。以上是不同事件，不可合并成一个发布日期。数据卡的MIT字段不代表第三方模拟资产自动获得MIT许可。真实数据Viewer 377k rows是categorical子集，仿真数据Viewer 11,479,248 rows是Parquet行计数；均不应混同episode数或作者报告帧数。

本轮未调用专用Exa接口、未启动独立子智能体、未下载数据或计算SHA-256；以上是对作者项目页、arXiv及官方数据卡的交叉核查，不声称独立复现。
