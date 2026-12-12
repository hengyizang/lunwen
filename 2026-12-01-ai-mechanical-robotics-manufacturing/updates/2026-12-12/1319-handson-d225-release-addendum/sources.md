# HandsOn / D225 一手来源

1. arXiv论文全文（首次提交2026-10-19，v1）：https://arxiv.org/abs/2610.26765
2. 作者官方数据卡（主语料统计、session split、Newton/Wuji2增量、MIT许可、下载/读取说明）：https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
3. 官方文件/目录页面（发布目录、提交历史与文件清单）：https://huggingface.co/datasets/Cyan666/HandsOn-Datasets/tree/main
4. 作者项目发布记录与评估实现说明：https://github.com/TsinghuaC3I/HandsOn

## 证据对应

- 论文日期、任务设计、18,000轨迹、56.1小时、54,000视频统计单位：arXiv全文第1、4节。
- 训练/验证episodes与collection sessions、三路相机、52维state/action、prompt split：HF数据卡Dataset summary / Features / Files and provenance。
- 10,000条Newton+Wuji2增量、7,077,577 timesteps、50任务×200、Newton版本构成、无split：HF数据卡“Newton + Wuji Hand 2 addition (2026-11-08)”。
- MIT许可：HF数据卡License；第三方资产保留上游许可。
- 体积冲突：HF数据卡“full download approximately 111 GB”与数据集页面Total file size 304 GB；未下载核验，保留为未解决口径差异。
- 实验：论文第5节和附录；OpenWAM Core-50 29.1%，GPT-6 move_eef 26/500、3/160；论文明确模型预训练数据和计算不同，GPT接口与试验预算不同。
