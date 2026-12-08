# TacMind-Bench 来源与证据

1. arXiv论文 v2（全文、日期、模型、基准、结果、附录真实机器人实验）
   https://arxiv.org/html/2611.00455v2
   https://arxiv.org/abs/2611.00455
   - v1首次提交：2026-10-30；v2：2026-11-27。
   - 28 Standard + 100 Extra、287 assets、11 contact behaviors、12 perturbations。
   - Table 2：ACT/OpenPI0.5/OpenDM/N0-VTLA/TacMind-0各InD/OOD成功率。
   - Appendix E：RealMan-ISF + DM-Tac W，六任务、每任务50示教、每方法每任务20次真实试验，平均77.5/60.0/19.2%。

2. 作者维护的官方项目/Hugging Face数据卡
   https://huggingface.co/datasets/JiaxinShi/TacMind-Bench
   - README提交可见2178cf8；新闻记录2026-12-01更新论文和leaderboard，2026-11-24修复采集/训练/评估与仿真问题。
   - License字段MIT；28 Standard + 100 Extra、287 object assets、两种触觉传感器配置。
   - HDF5 shards、collection.json、LeRobot转换和训练评估指引。
   - 不把README单文件commit误写为整个数据集的不可变版本。

3. 作者项目页/leaderboard
   https://tacmind-bench.github.io/
   https://tacmind-bench.github.io/leaderboard
   - 作为官方评测入口；本轮主结果以论文v2正文Table 2与Appendix E为准。

许可边界：MIT只按数据仓库实际许可字段记录。第三方仿真资产及外部预训练语料按上游许可，不作整包再分发授权推定。
