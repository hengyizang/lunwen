# 一手来源与核验记录：PAMM

1. arXiv记录（论文v1首发日期、作者、摘要、DOI）：https://arxiv.org/abs/2612.02116
2. 作者项目主页（数据量、轨迹组成、测试任务、偏好指标、实验结果、发布日志）：https://hcplab-sysu.github.io/PAMM/
3. 真实Unitree G1D示教数据卡（MIT、LeRobot v3.0、viewer字段）：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld
4. RoboCasa仿真数据卡（MIT、LeRobot、viewer字段）：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation
5. 真实机器人评测数据卡：https://huggingface.co/datasets/pamm-project/RealRobot_G1D_Evaluation
6. 作者项目组织及代码入口：https://github.com/hcplab-sysu/PAMM

核验要点：arXiv v1首发2026-12-01；真实示教数据发布公告2026-12-09；代码于2026-12-15发布；基准于2026-12-18上线。以上是不同事件，不可合并成一个发布日期。数据卡的MIT字段不代表第三方模拟资产自动获得MIT许可。真实数据Viewer 377k rows是categorical子集，仿真数据Viewer 11,479,248 rows是Parquet行计数；均不应混同episode数或作者报告帧数。

本轮未调用专用Exa接口、未启动独立子智能体、未下载数据或计算SHA-256；以上是对作者项目页、arXiv及官方数据卡的交叉核查，不声称独立复现。


7. 真实示教数据卡的原始JSON/JPEG来源映射、JSON修复说明、三路RGB规格、名义时间戳、AV1 CRF24/YUV420p编码及训练等价性未评估声明：https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld（当前页面L239–272、L295–301）。
8. 仿真数据卡的LeRobot v3.0目录、AV1相对v2.1/PNG的兼容差异、train_mask/control_source/质量标记、MIT边界与81.2GB/11,479,248 rows：https://huggingface.co/datasets/pamm-project/pamm-franka-simulation（当前页面L221–267、L279–285）。
9. 作者项目页发布日志确认2026-12-18 benchmark上线PhyAgentOS，12-15代码发布、12-09真实数据发布、12-08仿真数据发布：https://hcplab-sysu.github.io/PAMM/。

2026-12-20补证未下载任何数据包、未计算本地哈希、未复跑模型；统计均为当前官方页面报告值。