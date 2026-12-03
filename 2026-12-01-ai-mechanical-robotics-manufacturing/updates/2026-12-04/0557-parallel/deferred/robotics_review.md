# AI × 机器人增量检索报告（上海 2026-12-04 05:57 轮）

## 结论

- **合格新增 1 项：RCT（Robotic Contact Tactile）**。它是一个此前主清单未收录的高质量遗漏：公开原始机器人触觉数据、明确许可、可重现实验、物理单位级划分与泄漏实验证据均齐全。本轮已从作者正式项目页实际提取一条完整按压的可再分发代表子集并核验校验和。
- **实质修正 2 项：D139 SimSure-100K、D141 EgoSteer-Egocentric**。两项都是固定修订间的语义差分，不把 gzip 重打包或仓库 `usedStorage` 历史噪声算成数据增量。
- 其余近期候选均因已收录、无公开原始数据、许可缺失、人工门禁或无实际 AI 实验而不进主清单。

## 1. 合格新增：RCT

### 身份、时间与原始数据

- 论文：Jingbo He, Michael Färber, Roberto Calandra, *RCT: A Robot-Collected Touch–Vision–Language Dataset for Tactile Generalization*，arXiv:2606.31694v1，首次提交 **2026-06-30 14:05:33 UTC**。论文入口：<https://arxiv.org/abs/2606.31694v1>；全文：<https://arxiv.org/pdf/2606.31694v1>。
- DOI 核查：目前只有 arXiv/DataCite DOI **10.48550/arXiv.2606.31694**，未见出版方 DOI；作者页标注“Under review at CoRL 2026”，不得写成已录用或正式出版。
- 作者/机构正式项目页：<https://faerber-lab.github.io/RCT/>。
- 官方原始数据：<https://figshare.com/s/a5ed417ba6602ccad0f6>；作者页直接链接该入口。Figshare 当前显示单一文件 **9.23 GB**、文件 ID **65037834**（下载 URL 中的固定标识）、记录修改时间 **2026-05-28 13:57**、许可 **CC BY 4.0**。该记录没有语义版本号或数据 DOI，且 Figshare 文案为 “shared privately”；因此应将“`file_id=65037834` + 修改时间 + private-link”作为当前可复核快照，不得虚构 v1 或把论文日写成数据首发日。
- 规模：**29,279 个触觉帧、1,832 次完整机器人按压（contact sequences）、122 种工业参考材料、7 类、3 个 DIGIT 传感器**；每次按压通常 15–17 帧，压入步长 0.10 mm；另有每材料一张 2048×1536 图像、逐帧 `|f_z|`、材料描述词和 material/category/sensor/position/sequence 元数据。

### 实际 AI 实验与复现证据

- 模型：ViT-Base 触觉编码器，OpenCLIP ViT-L/14 视觉/文本编码器，跨模态 InfoNCE；batch 256、200 epochs、10-epoch warm-up、学习率 1.5e-4、weight decay 0.05、cosine schedule。
- 任务/指标：触觉→文本、触觉→视觉检索，Recall@1/Recall@5；触觉→视觉按材料多正例计分，避免同材料的多个触觉帧被误当负例。
- 外部复现实验：在 TVL 的 SSVTP+HCT 402-item 池复现 tactile→vision R@1 **82.21%**，接近原 TVL 的 81.7%。
- RCT 核心结果：同一 frame-random encoder 从帧随机池 **80.01%** 降到按 contact-sequence 留出的 **62.33%**；直接按 sequence-disjoint 训练为 **62.44%**，说明差异来自泄漏控制而非较弱模型。K=20 材料留出在 seeds 42/0/7 为 20.35/22.99/32.06%，均值 **25.13±6.14%**；类别平衡留出为 **29.79±2.93%**。同一无泄漏测试池上 Uniform5 为 **68.18%**，高于全序列 62.44%，说明减少近重复负例反而更好。
- 复现信息：论文给出模型、损失、训练超参、候选池和主指标；作者页公开六类 split（材料/类别/sequence/位置/传感器留出和 frame-random 对照）、split 生成与评估入口。

### 划分、实验单位与泄漏判断

- 独立实验单位至少是“一次机器人按压”，不是帧；跨材料泛化时应以材料为单位。
- 按帧随机切分会把同一按压中仅相差 0.10 mm 的近重复帧放进训练与测试。论文还审计公开 TVL/HCT split：**279/279** 个 HCT 测试 contact sequences 在训练集出现，原像素最近邻无需学习即可 **98.3%** 恢复 sequence。
- 主清单建议以 K=20 material-disjoint 多 seed 结果为主，不把 80.01% frame-random 结果当泛化性能；sensor-disjoint 也应单列，因为 d3 留出 tactile→text/vision R@1 仅 21.51%/13.00%。
- 一个材料 ID 的早期人工标签格式不一致导致部分模型只见 121/122 材料；作者说明当前发布元数据已修正，但历史实验覆盖与当前数据应分开注明。

### 本轮实际提取的代表子集

- 位置：`robotics_0557/rct_representative/`。
- 内容：`material_0701420` 的 position 1 / sensor 1，一张材料图、一张无接触静息帧、连续 16 张接触帧、逐帧高度/相对压入量/`|f_z|` 表、来源说明和 `SHA256SUMS`；共 20 个文件、约 575 KB。
- 校验：`sha256sum -c SHA256SUMS` 全部通过。提取脚本为 `robotics_0557/extract_rct_sample.py`。
- 清洗原则：保留完整按压，不抽散帧；作者页未给 `|f_z|` 的物理单位，因此列名是 `force_fz_author_units`，没有擅自改成 N。
- 许可/归属：作者项目页及 Figshare 均标 CC BY 4.0；代表子集 README 保留作者、论文、项目页、Figshare 和逐帧源 URL。

### 核重结果

在完成上述一手证据核验后，才对本地交付做最终核重；`RCT`、`2606.31694`、`Robotic Contact Tactile`、作者项目 URL 在主清单、论文表和既往 updates 中均无命中。**不是既有条目的改名或版本更新，可作为新增。**

## 2. 实质修正：D141 EgoSteer-Egocentric

- 官方入口：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric>。
- 旧固定修订 `2eb86b5844cba37b012a8aae34b9cdc48ad3dea8`（2026-12-04 05:32:36 上海）→ 新固定修订 `12975ff284440cbc14de54e61b3fa31f8b80da8c`（**05:58:27 上海，晚于本轮 05:57 截点**）。
- 固定树：11,334→11,587 个文件，1,892,829,388,960→1,974,487,421,006 bytes；净增 **253 个文件、81,658,032,046 bytes**，无删除。
- 语义检查：253 个新增路径全部是 `egocentric_100k/videos/.../*.mp4`；除 `.gitattributes` 外没有已有文件内容变更，所以 episode/frame 元数据仍为 **3,001,216 episodes / 974,544,367 frames**，不是新轨迹。
- 覆盖修正：视频从 2,214 增至 **2,467 / 7,812（31.58%）**；data parquet 仍为 7,810/7,812。应写“媒体覆盖增加”，不能把 +253 MP4 写成 +253 独立 episode。
- API 顶层 `usedStorage` 是仓库当前值而非历史修订值，不用于修订差分；固定树字节数才是可复核比较量。
- 证据文件：`raw/ego_added.txt`，SHA-256 `c414f7e652303f521748e33a776e6d04212679489b2cab42e8bb0ab9d3b51bd6`。

## 3. 实质修正：D139 SimSure-100K

- 官方入口：<https://huggingface.co/datasets/3dailab/SimSure-100K>。
- 旧固定修订 `a7249542ea2023905988ee7626f25f9b62b75496`（2026-12-04 05:13:32 上海）→ 新固定修订 `30ec04ed3905ce49d55141075f07061885e59c5a`（05:44:22 上海）。
- 文件路径仍为 194 个，固定树只增加 152,420 bytes；README 与八个 `visuals/*.jsonl.gz` 的 blob 变化。
- 解压后逐行按 `id` 比较：
  - `objaverse_art` 4,390→4,478，**+88**；
  - `simready` 2,052→2,077，**+25**；
  - 其余六个 visual 清单行数、ID 和行内容完全相同，变化只是 gzip 重打包；
  - 八个 visual 清单合计 77,125→**77,238，语义净增 113 个 placement**，无删除、无已有 ID 内容修改。
- README 只同步上述两行计数。`index.parquet` 没变，仍是既有 85,879 个 public object index 行；因此不得把 visual +113 直接写成“公共对象总数 +113”。当前 revision 存在 placement 清单先于主 index 更新的异步状态，应在 D139 备注中明确。
- 许可仍是 per-asset/`other`，不是统一开放许可；113 项只能作为官方清单增量，不能在未核逐资产条款时重分发模型资产。
- 证据：`raw/simdiff/semantic_summary.csv`（SHA-256 `31f84348cd31abc15b89b9e77677c09edf7159ac81c8f57069aa31dce214602f`）及两个 added-ID 清单。

## 4. 核重或暂缓候选

| 候选 | 结论 | 依据 |
|---|---|---|
| Bi3 社会导航数据 | 核重：已是 D88/P79/P80 | Zenodo v1、41.7 GB、CC BY-SA 4.0、74 人/37×5 trials/5 controllers 均已交付；不重复。官方数据：<https://doi.org/10.5281/zenodo.24715011> |
| HUMANO | 核重：已是 D25/P19 | 当前 HF revision 和 100 task ZIP 已固定交付；不重复。官方数据：<https://huggingface.co/datasets/Symbiosis-Robotics/HUMANO> |
| SafeCasa | 论文已是 P40；数据仍不合格 | 有 VLM 微调和清楚 split，但未找到可独立访问且有数据许可/版本的原始发布页。论文：<https://arxiv.org/abs/2611.38430> |
| SAGE-LabBench | 暂缓 | arXiv:2612.01851v1 有 2,000 demos/53.67 h 和多 VLA/WAM 真机评测，但未核到官方原始数据入口和数据许可。论文：<https://arxiv.org/abs/2612.01851> |
| `shayfeng/tactile_simu` | 暂缓 | 2026-12-04 05:56:56 上海时 revision，85,678 文件/约167.6 GB，但无数据卡、无许可、快速 Stage4 连续提交，不能核实验、split 或版本语义。 |
| OpenNeoData_OXT | 暂缓 | 05:56:41 revision，3,110 文件/约1.136 TB，auto-gated 且持续移动；本轮没有新的固定实验对应关系。 |
| SUDA-400K | 暂缓 | 05:59:08 revision，29,847 文件/约446.9 GB，manual gate 且未声明许可，不能满足可访问与许可门槛。 |
| Reachy Mini store/fleet telemetry | 排除 | store 是应用审核/分类元数据；fleet 只有 3 行遥测窗口、无 AI 基准、无许可，不能作为 AI×机器人实验数据。 |

## 建议给主智能体的合并动作

1. 新增 RCT 数据集与论文各一条；严格区分 Figshare 修改时间、论文 v1 日和当前核验日，版本字段用 `Figshare file 65037834 / private link a5ed…`，不要编造 v1。
2. 合并 `rct_representative/`、提取脚本和校验和；主清单以 **1,832 次按压**作为结构单位，同时保留 29,279 帧规模。
3. 把 D141 固定到 `12975ff…`，仅更新媒体覆盖；把 D139 固定到 `30ec04…`，只记 +113 placement manifest，并显式标记 index 尚未同步。
4. 若主清单政策要求“数据必须有正式 DOI 或语义版本号”，RCT 应降为“待正式 Figshare 发布”；但从可访问性、固定 file ID、许可、AI 实验、split、泄漏和复现材料看，它已经满足技术门槛。
