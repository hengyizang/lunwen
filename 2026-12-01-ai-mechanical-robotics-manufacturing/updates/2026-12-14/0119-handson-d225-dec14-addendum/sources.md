# HandsOn / D225 一手来源（2026-12-14 01:19）

1. 原始论文：Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*, arXiv:2610.26765 v1，首次公开2026-10-19。https://arxiv.org/abs/2610.26765
2. 作者维护的数据发布页与版本/许可/新增组件说明：Hugging Face dataset card。https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
3. 数据文件与revision浏览：Hugging Face main tree。https://huggingface.co/datasets/Cyan666/HandsOn-Datasets/tree/main
4. 数据卡明示：2026-12-12新增PhysX/Wuji1 privileged states（18,000 episodes、6,053,555 frames）；新增Newton + Sharpa Wave W02（10,000 raw trajectories、5,439,036 steps@30Hz、400 shards、298.67GB）；原18k split、camera、state/action schema、MIT许可及第三方资产例外。
5. 论文实验结果与限制：arXiv HTML全文第5节及附录，特别是Core-50模型表、Transfer-16、不同方法评估预算说明。https://arxiv.org/html/2610.26765
6. 12月12日后续GPT-6.3结果由作者数据页/基准维护页标示；不将其误记为论文首次发表或训练策略主表结果。数据页见第2项。

## 来源层级与限制
- 论文事实以arXiv作者稿为依据；新增数据版本、下载分片、许可证及split事实以作者维护的Hugging Face数据卡/文件页为依据。
- GitHub仅作为交付、既往编号核重和文件写入渠道，不作为本审计的事实或许可来源。
- Exa专用检索结果本轮未取得；检索以学术全文与作者数据发布页为主。
- 本轮未启动独立子智能体；未完成本地下载、解压、数据清洗或SHA-256实测。
