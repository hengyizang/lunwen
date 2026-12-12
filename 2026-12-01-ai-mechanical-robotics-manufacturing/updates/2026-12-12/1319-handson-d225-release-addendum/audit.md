# HandsOn / D225 官方发布增量审计

审计日期：2026-12-12 13:19（Asia/Shanghai）

## 结论

更新既有 P211 / D225，不新增论文或数据集编号。论文首次公开日仍是 2026-10-19；实质变化是作者官方数据卡在 2026-11-08发布Newton + Wuji Hand 2的10,000条原始轨迹增量，并补充了更清楚的主语料划分、统计单位、许可和复现说明。

## 论文身份与实验

- 论文：Tianwei Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*。
- arXiv: [2610.26765](https://arxiv.org/abs/2610.26765)，v1，首次提交2026-10-19；DOI: 10.48550/arXiv.2610.26765。
- 任务：Core-50 50项示范支持训练与闭环执行；Transfer-16 16项无目标任务示范的资产/关系迁移、技能组合与可变形物体任务。
- 模型：5 VLA（π0.5、DM0.5、LingBot-VLA、HY-Embodied、Spatial Forcing），3 WAM（OpenWAM、FastWAM、Motus），单任务Diffusion Policy，以及GPT-6 move_eef提示式控制。
- 主要结果：OpenWAM Core-50 task-macro success 29.1%，每个训练checkpoint每任务100 episodes；GPT-6 move_eef Core-50 26/500=5.2%、Transfer-16 3/160=1.9%，每任务10次。两类评估接口、预算与训练条件不同，不能作为严格同条件模型排名。
- 工程相关诊断：precision-fit任务组平均2.2%；tool-on-object任务组2.9%。这比单一总体分数更能定位装配与工具操作瓶颈。

## 原始数据与版本边界

官方入口：[Hugging Face数据卡](https://huggingface.co/datasets/Cyan666/HandsOn-Datasets)。卡片标注MIT；数据与reader代码按MIT发布，第三方源资产仍保留其各自许可，不能将MIT扩展到所有资产来源。

### 主语料：PhysX / Wuji1

- 18,000 curated trajectories；6,053,555 timesteps@30Hz；约56.1小时。
- 15,178 train episodes / 895 collection sessions；2,822 validation / 155 sessions。
- 54,000 videos是每episode三路同步视角，不是54,000条独立episode。
- 52维state与52维action；三路RGB，前视854×480、左右腕视角848×480。
- session级train/validation隔离；normalization只在train拟合。prompt split与episode split分离，官方卡提供32个训练改写和8个未见改写/active prompt。

### 后续增量：Newton + Wuji Hand 2

- 发布公告日期：2026-11-08。
- 10,000 complete raw trajectories；7,077,577 timesteps@30Hz；50个Core任务每任务200条。
- 每任务按记录时长最短选择200条，episode ID用于同长排序；9,800条Newton v1，task09另含200条Newton v2。
- 源Zarr archives，需配套回放资产和三视角rendering方法生成视频。
- 无train/validation split；不能称为已预渲染的10,000条LeRobot episodes；也不能当成原论文18,000条PhysX/Wuji1 corpus的一部分。

## 许可、体积与复现限制

- 官方HF卡：MIT。需保留版权和许可证通知；第三方资产另按NOTICE/上游许可证处理。
- HF数据卡写“full download approximately 111 GB”，同一数据集页面总文件体积显示304 GB，两个口径不一致；本轮不猜测哪个为净下载量。
- 论文主语料split可按session隔离；Newton/Wuji2增量没有官方split。建议研究者按原始source trajectory、采集session、任务/目标对象分组划分，派生renderings继承源轨迹split；禁止随机逐帧拆分。
- 论文全部正式实验使用ROKAE AR5-08 + 第一代Wuji Hand + PhysX。平台支持其他机械臂/手和Newton并不表示论文结果已在这些embodiment/backend上验证。
- 10,000条增量为Newton/Wuji2原始轨迹，不能把它的数量和原论文18,000条主语料相加后当成统一实验训练规模，也不能将其视为论文OpenWAM 29.1%结果的训练数据。

## 本轮处理

- 已核对论文全文、作者发布页与HF数据卡/文件页。
- 未下载数据文件；未提取或清洗任何子集；未计算本地SHA-256。
- 因此不声称有本地原始文件、可再分发子集或校验和。
