# HandsOn 灵巧操作基准与 GigaWorld-Policy-0.6 新实验审计

审计日期：2026-12-07（上海时间）

## 结论
新增 D225 HandsOn；新增 P211 HandsOn 基准论文；新增 P212 GigaWorld-Policy-0.6 后续实验论文。研究证据来自 arXiv 全文与 Hugging Face 官方数据卡；未以 GitHub 作为选题或实验事实来源。GitHub 只用于核重和交付。

## D225：HandsOn
- 论文首次公开：2026-10-19，arXiv:2610.26765v1，DOI 10.48550/arXiv.2610.26765。
- 原始数据发布：主 PhysX/Wuji1 18,000轨迹；Newton/Wuji2 增量于2026-11-08发布10,000条原始轨迹。
- 主数据：18,000条模拟灵巧操作episode，6,053,555个时间步，30Hz，约56.1小时，54,000路视频（每episode三视角，不能当作54,000条独立轨迹）；15,178 train来自895 collection sessions，2,822 validation来自155 sessions。
- 平台：ROKAE AR5-5_08双臂与Wuji Hand 1；五种机械臂、六种灵巧手、约200个刚体/关节/可变形资产构成可组合仿真平台。
- 任务：Core-50为50个有示范训练任务；Transfer-16为16个评估专用任务，无目标任务训练示范。
- 数据格式：LeRobot v2.1；52维state/action，三路同步RGB；训练归一化统计只用train split；按collection session隔离train/validation。
- 许可：数据卡标MIT；第三方源资产仍各自沿用上游许可，不能将MIT理解为所有内嵌资产的统一许可。
- 完整下载约111GB；HF页面另显示存储统计304GB，二者口径不同，不混为下载包字节数。
- Newton/Wuji2单独增量：10,000条原始Zarr轨迹、7,077,577 timesteps，30Hz；每Core task选最短200条；9,800 Newton v1、200 Newton v2（task 09）；该增量无官方train/validation划分，不能并入18,000 LeRobot主语料并声称统一split。

## P211：HandsOn 原始基准实验
- OpenWAM：Core-50 task-macro success 29.1%，每任务100 episodes；其余训练checkpoint FastWAM 26.4%、π0.5 24.9%、DM0.5 21.4%、LingBot-VLA 19.7%、HY-Embodied 18.9%、Motus 18.1%、Spatial Forcing 12.4%。
- GPT-6 move_eef：Core-50 26/500=5.2%；Transfer-16 3/160=1.9%；共660试验，每任务10次，未用HandsOn示范微调。其接口、调用预算和输入条件不同于训练策略，不可简单视为同条件模型排名。
- Transfer-16是目标任务留出，但预训练外部语料是否含相关资产/概念不可能由该基准完全排除。
- Core-50精密配合与工具使用仍然极难：论文报告精密配合任务平均成功仅2.2%，工具操作2.9%。

## P212：GigaWorld-Policy-0.6 对 HandsOn 的后续实验
- 论文首次公开：2026-11-30，arXiv:2611.40739v1。
- 在HandsOn Core-50每任务100 episodes、合计5,000 episodes上报告30.6% task-macro success，13个任务达到至少50%成功率；对照HandsOn原论文OpenWAM 29.1%，提升1.5个百分点。需注意论文使用了自己的训练与post-training流程，非仅推理端同条件替换。
- 同论文Bench2Dex：26个task-embodiment settings，每设置200 episodes，共5,200；报告SR 51.37%、LSCR 70.91%，高于论文列出的Phoenix-MWA 45.60% SR。
- 真机四任务（Tabletop Organization、Card Dealing、Fruit Juice Preparation、Egg Picking），每方法每任务20 trials；GigaWorld平均Progress Score 87.5%、完整任务成功率65.0%，相对OpenWAM提升分别5.6和6.3个百分点。
- 模型采用World-Action Transformer、94维统一动作布局、action chunk H=32、同步视频/动作时间stride；以7,830.8h EgoSuite人类第一视角数据、346.4h多源真实机器人数据及76.91h仿真数据预训练，再做目标任务后训练。上述预训练来源不是一个统一可下载的新数据集，本条只将HandsOn作为公开可核验评测基准，不把混合语料误报为新公开数据集。
- 论文称在HandsOn排名第一；应以其明确表格数字30.6%对比原论文29.1%，不把第三方社区排行榜的“overall”不同口径分数混入。

## 复现与泄漏风险
1. 主18k语料train/validation按collection session隔离，normalization只拟合train；官方也提供source_manifest、episode checksums、FILE_MANIFEST与独立reader。
2. 32条训练paraphrases与8条unseen paraphrases按goal分别维护；language split与episode split是两种独立维度。
3. Transfer-16不提供目标任务训练示范，是较强任务迁移评估；仍不能证明模型外部预训练未见过同类物体。
4. 10k Newton/Wuji2 raw addition没有train/validation split，且按最短轨迹筛选，存在时长选择偏差。
5. 所有数据均为仿真采集/重渲染语料；论文展示的真机rollout不能把仿真数据变成真机数据，也不构成安全认证。
6. 未复制数据：主包约111GB且无需镜像；Newton/Wuji2原始Zarr体积和逐文件许可/第三方资产权利未逐项审计。保留官方入口。

## 官方入口
- 论文：https://arxiv.org/abs/2610.26765
- 官方数据卡：https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
- GigaWorld论文：https://arxiv.org/abs/2611.40739
- 作者项目页：https://llltttwww.github.io/HandsOn-website/
