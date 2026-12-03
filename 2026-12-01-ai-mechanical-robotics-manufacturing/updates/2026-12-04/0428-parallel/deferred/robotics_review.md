# AI × 机器人增量检索复核（上海 2026-12-04 04:28 轮）

## 结论

- **建议主控评估纳入 1 个历史漏收候选：OpenNeoData / N₀-Foundation。** 它具备可访问的官方原始数据入口、明确但受限的使用条款、公开模型权重、实际 AI 训练与真实/仿真机器人评测；本地核心清单未命中 `OpenNeoData`、`N0-Foundation` 或 `2608.29601`。
- **本轮 02:45 上海时间之后没有发现合格的新机器人数据发布。** EmbodiVerse 当前 SHA 与主控 02:45 审计相同；EgoCo、AnyH、DexScale 均没有形成“版本化原始数据 + 数据许可 + 实验复现材料”闭环，继续暂缓。
- **不复制任何 OpenNeoData 原始样本。** Hugging Face 访问表单要求“仅非商业研究、不得再分发”；这比卡片声明的 CC BY-NC-SA 4.0 更窄，交付中只能保存官方入口与公开元数据，不能镜像原始数据。

## A. 建议评估纳入：OpenNeoData / N₀-Foundation（历史漏收）

### 1. 官方数据与版本

| 项 | 核验结果 |
|---|---|
| 官方数据页 | <https://huggingface.co/datasets/NeoteAIEmbodied/OpenNeoData> |
| 官方项目页 | <https://research.neoteai.com/n0-foundation/> |
| 论文 | <https://arxiv.org/abs/2608.29601>；arXiv DOI `10.48550/arXiv.2608.29601` |
| 时间链 | HF API `createdAt=2026-07-15T03:23:48Z`；项目页标注 2026-07-25；论文 v1 2026-08-30、v2 2026-09-20。不能用论文 v2 日期冒充数据首次公开日期。 |
| 当前固定身份 | 没有语义版本 tag；只能冻结当前提交 `sha=cd440d2b9bba9fed7bf30c4040c22ee14ca52aa0`，`lastModified=2026-11-23T10:10:49Z`。主清单版本栏应写该 commit，而不是自造 `v1.0`。 |
| 当前公开规模 | 卡片：200k+ trajectories、5,000+ hours、257 task types、6 embodiment families、LeRobot v3.0、总文件显示 9.07 TB；API：`usedStorage=9,405,839,942,069` bytes，26,096 个 sibling（24,922 MP4、1,158 Parquet、14 JSON、1 README、1 `.gitattributes`） |
| 访问 | `gated=manual`；须登录并提交姓名、出生日期、国家、单位、职位和用途 |
| 数据许可/附加条件 | 卡片与 README 声明 CC BY-NC-SA 4.0；访问表单另要求仅非商业研究、不得再分发、引用论文。实际使用须同时遵守更窄的 gate 条件，不能把 CC 卡片标签理解成可自由镜像。 |

公开子集与论文全量语料必须分开：官方项目页的 **NeoData 全量**为 30,000+ h、1.4M episodes、3.3B timesteps、8B RGB、10B tactile、450+ tasks；真正可申请下载的 **OpenNeoData** 只有 5,000+ h、200k+ trajectories、257 task types。不得把全量语料规模写到公开数据条目。

README 列出 7 个目录组 `aloha/arx5/arx5_single/flexiv/ur/umi/umi_single`，但官方统计为 6 个 embodiment families；`single`/双臂目录是同一平台或采集族的配置分组，不能据目录数改写为 7 embodiments。

### 2. 可核 AI 实验

一手项目页给出以下实际模型实验：

- NeoForce：共享 ViT-B 视觉—触觉主干，DINOv2 初始化；官方模型页发布 100,000-step 训练状态（156.14M 参数）与触觉转换权重，MIT 许可，明确称“Trained on OpenNeoData”。模型页：<https://huggingface.co/NeoteAI/NeoForce>。
- 论文训练协议：20,000 条真实机器人与 N₀-TacUMI 示范、30 tasks，2,500 held-out episodes；4 帧同步块，8×A100，100,000 steps，学习率 `2e-5`。但只称 episode-held-out，未证明 task/operator/scene/source-disjoint。
- 力场重建消融：reconstruction `MAE/RMSE/mIoU = 0.070/0.095/0.968`；加入 latent prediction 后 `0.066/0.089/0.966`。
- NeoReal：10 个真实接触任务，固定 π0.5 主干，只改变触觉接入。无触觉 `26.5% success / 38.1 progressive`；图像拼接 `27.5/41.4`；tactile action-expert `30.0/44.3`；NeoForce conditioning `32.5/47.5`。论文说明每任务 20 个随机化 rollout，故表中每任务成功率以 5% 为粒度。
- NeoSim：12 个仿真任务；π0.5 平均成功率 45.8%，LingBot-VA 32.1%。

### 3. split、实验单位与泄漏边界

- NeoForce 的 20,000/2,500 只证明 episode 级留出；论文未给出 task、操作员、场景、物体或采集设备的分组清单。应记录为**同分布 episode holdout**，不能声称跨任务或跨操作者泛化。
- NeoReal 的实验单位是 rollout（10 tasks × 20）；没有多训练 seed 或置信区间。任务间均值不能替代独立训练重复。
- NeoSim 的 12-task 均值也不是未见任务测试；应保留逐任务结果。
- OpenNeoData 是全量 NeoData 的公开子集，而项目页同时报告全量语料。任何“训练使用公开子集”的主张只用于 NeoForce 官方模型页明确陈述的实验，不能外推到项目中所有策略。

### 4. 可复现性与再分发处置

- 数据按 LeRobot v3.0 存储；约 500 MB 聚合 Parquet/MP4，单 episode 不跨文件，`meta/episodes` 映射文件与时间偏移；可按 embodiment 子目录下载。
- 模型权重与配置公开，NeoForce 主权重 1.25 GB，转换模型 49 MB；模型页声明 MIT。
- 因 gate 明示“不得再分发”，本轮**不下载/不提取/不清洗原始数据**，也不生成代表样本。若主控纳入，应只保存公开 API/README 元数据快照及固定 SHA，不保存 gated 文件。

## B. 暂缓：EmbodiVerse（arXiv:2612.04362）

- 主控已经确认本轮 SHA 与 02:45 审计值相同，因此不是 02:45 后增量。
- 固定 `v1.0.0` 是 100-task release；当前 `main` 只有 98 active shards，`E003-T302` 与 `E092-T302` 暂撤。当前 main 不是新的稳定 100-task 版本。
- 数据页仍为 `license: other`，没有独立的数据许可正文。论文的 CC BY-NC-SA 4.0 只覆盖论文，不能自动赋予任务资产同一许可。
- 因“当前 manifest 精确 98、旧 tag 精确 100、数据权利不闭环”三项仍同时存在，继续暂缓，不新增主清单项。

官方入口：<https://arxiv.org/abs/2612.04362>；数据页：<https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse>。

## C. 暂缓：EgoCo（arXiv:2612.04361）

### 已核实验

- 2,000 条训练路线、10 个 multi-room layouts；500 条验证路线仍来自同一布局集合。student 在 500 路线成功率 89.8%，成功路线 path ratio 0.99。
- 高层 planner 独立消融：80 条 Two-Room 路线，full 100%，open-loop replay 27.5%，goal-only 0%。
- KinCo-RL 独立消融：200 个 flat-ground goal poses，full 83.0%，direct-action RL 2.5%。这不是完整路线实验，不能与 89.8% 合并。
- 补充材料有 7 个未见布局，但采用允许短暂碰墙的不同协议，成功率 36%–94%，不能直接与主表 89.8% 比较。
- 两台 Unitree G1 的实机演示没有报告完整 trial 数与成功率。

### 暂缓理由

作者项目页 <https://chloeqxq.github.io/egoco/> 当前只显示 `Paper soon / Video soon / Code soon`，HTML 无 dataset/download/license/checkpoint/raw-data 链接。没有可访问的 2,000 routes、500 validation routes、实机日志、冻结 split 或权重包，也没有数据许可。论文许可为 arXiv non-exclusive，不能当作数据许可。

泄漏边界：主 500-route 验证复用训练的 10 个布局，不是 unseen-layout；补充的未见布局另有宽松碰撞判据。

## D. 暂缓：AnyH（arXiv:2612.04360）

### 已核实验

- 三个 policy backbone：A2A、Consistency Policy、π0.5；仿真与 Franka 实机。
- 单次 flow-map 生成比十步 flow sampling 快 11–12×；注入推理延迟下实机完成 59/60 trials；还测试了训练菜单外的中间整数 horizon。

### 暂缓理由

作者项目页 <https://enderfga.cn/AnyH> 当前只链接论文与代码；页面文本中 `dataset/download/license/checkpoint/raw data/release` 均为 0 次命中。没有版本化仿真 rollout、Franka trial log、训练数据、冻结 split 或独立数据许可。arXiv 的 CC BY 4.0 是论文许可，代码的 Apache-2.0 也不能覆盖未发布的数据。

## E. 暂缓：DexScale（arXiv:2612.04162；本轮新框架论文）

- 论文有真实 RL 系统实验：live reward edit 生效约 24–28 s，对照重启 160–423 s；最难 curriculum level 报告 2.97× 加速且约三分之一 GPU-hours；cross-renderer 评估按 512 episodes。
- 但官方项目页 <https://dex-scale-framework.github.io/> 明示 `GitHub Code Coming soon`，仅链接论文；页面没有 dataset、raw data、release 或 license 文本，也没有经验缓冲区、训练运行、checkpoint/lineage manifest 可下载。
- 因此当前只有论文实验，不满足原始数据与许可要求。论文 CC BY-NC-ND 4.0 不能充当代码/数据许可，继续暂缓。

## F. 去重与新鲜度说明

- 公共来源检索先于本地核重；本地只用于确定是否已交付。
- `EgoCo` 已在 2026-12-04 00:35 候选复核中暂缓；LocoMan、Bi³ 等也已有交付或暂缓记录，不重复。
- OpenNeoData/N₀-Foundation/2608.29601 在当前核心清单与既往 updates 中未发现有效条目，因此是本轮唯一可能的实质增量，但属于历史漏收，不是 02:45 后新发布。

