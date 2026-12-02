# AI × 机械、机器人、机电一体化与智能制造

**核心清单含 42 个数据集，文献表含 46 条研究记录。** 本目录从上海时间 2026 年 12 月 1 日开始维护。每个核心数据集都列出具体模型、在数据上执行的任务与评测证据。论文首发、修订、数据版本和平台快照使用独立列。

[数据集主清单](datasets.csv) · [12 月 2 日 12:56 增量](updates/2026-12-02/1256-shanghai/) · [12 月 2 日 06:44 增量](updates/2026-12-02/0644-shanghai/) · [12 月 2 日 06:17 增量](updates/2026-12-02/0617-shanghai/) · [12 月 2 日 04:44 增量](updates/2026-12-02/0444-shanghai/) · [12 月 2 日 04:24 增量](updates/2026-12-02/0424-shanghai/) · [12 月 2 日 02:46 增量](updates/2026-12-02/0246-shanghai/) · [12 月 2 日 02:28 增量](updates/2026-12-02/0228-shanghai/) · [12 月 2 日 01:13 增量](updates/2026-12-02/0113-shanghai/) · [12 月 2 日数据、清洗表与 AI 验证](updates/2026-12-02/benchmarks/) · [12 月 1 日增量与 AI 实验](updates/2026-12-01/ai-evidence/) · [文献表](papers/papers.csv) · [中文阅读笔记](papers/reading_notes_zh.md) · [BibTeX](papers/references.bib)

| 方向 | 核心数据集 | 示例及所测问题 |
|---|---:|---|
| AI × 机械 | 8 | [复合梁侧扭屈曲](updates/2026-12-02/0424-shanghai/composite_beam/) 以 10,000 个合成梁比较五类代理模型并用 10 根实体梁外部核验；[Ground-Wing](updates/2026-12-01/ai-evidence/ground_wing/) 检验流场神经代理模型。 |
| AI × 机器人 | 14 | [Mini Wheelbot v2](updates/2026-12-02/0617-shanghai/mini_wheelbot/) 以约 1,300 万真实状态转移评测多步动力学与 IMU 分类，并明确轨迹级泄漏边界；[WorldOlympiad 2.0](updates/2026-12-02/0246-shanghai/worldolympiad/) 以 1,100 个参考案例评测具身世界模型。 |
| AI × 机电一体化 | 7 | [TacVerse](updates/2026-12-02/0644-shanghai/tacverse/) 以 106,800 张七传感器真实触觉图像检验零样本设备域移与少样本适配；[PULSE](updates/2026-12-02/0228-shanghai/pulse/) 以主体级五折评测五模态时序学习。 |
| AI × 智能制造 | 13 | [PVIS-10K](updates/2026-12-02/1256-shanghai/pvis10k/) 以 22 个真实光伏站和站点隔离划分评测监督实例分割与零样本 SAM 3；[工业拉丝机](updates/2026-12-02/0444-shanghai/wire_drawing/) 对比随机、时间清除与跨片段留出。 |

**如何使用。** 在主清单筛选 `domain_zh`，按 `data_origin_zh` 区分实测与仿真。最后四列说明模型、实验证据、证据类型与出处。`included_directory` 指向已归档表格；对只收录索引或论文评测结果的条目，完整图像、视频和信号从发布方获取。公开访问条件和许可逐项列出。数据及文章沿用各自的引用要求。

**如何判断新旧。** 12 月 1 日的 KV950 台架数据同时公开了预测与验证流程。11 月 30 日有 HUMANO、EoL3D 等新论文。LangFabric 的论文 11 月发表，数据 v2 则在 4 月公开。模型或实验与所列版本的关系见 `tested_protocol_or_result_zh`。PULSE 数据 v1.0/v1.1 分别发布于 2026-05/10，配套论文于 2026-11-29 首发，三者没有混作同一日期。WorldOlympiad 2.0 的论文首发日为 2026-11-30；数据按 2026-12-02 核验时的完整提交固定，未把网页“5 days ago”反推成精确发布日期。D45 官方页在 2026-12-02 标为 v1 首发，而单个文件在 12 月 1 日上传，两种时间没有混写；Holosoma-Tracker 只列论文，因为其五源组合语料没有统一数据版本与许可。D46 数据实际发布于 2026-07-24，本轮因完成原始数据重跑和泄漏审计才补入，没有把本次发现日误写成数据发布日期。D47 的论文于 2026-01-16 首发，Zenodo v2 当前记录的 Created/Modified 为 2026-01-19；本轮仅是补收高质量遗漏，不把 12 月发现日或页面的年份级 “Published 2026” 冒充首次发布日期。D48 预印本 2026-06-24 首发、期刊 2026-09-25 上线；数据仓未标版本与发布日期，故只记录 2026-12-02 平台快照，不把期刊日当成数据发布日期。D49 数据页标示 v1.0.0 于 2026-11-02 发布，而技术元数据 Created/Modified 为 11-04/11-05；三者分别记录。配套论文 11-10 首发，不把论文日当成数据日。

第一次筛选中的 6 个条目保留出处和复核原因，其中包括公开版 AIRoA MoMa 5k、变速齿轮箱、圆柱滚子轴承、Ti–Ta 铣削、Paddy 理线和激光光束整形。另有新候选 UMFDD，作者关联的 AI 论文可查，公开版本的实际测试划分待核实。[待验证清单](updates/2026-12-01/ai-evidence/review.csv) · [第一次筛选的 22 条原始记录](archive/2026-12-01-first-pass-datasets.csv)

[初次检索与数据清洗方法](search_and_cleaning.md) · [出版方原件下载清单](verified_downloads.csv) · [全目录文件 SHA-256](SHA256SUMS)

