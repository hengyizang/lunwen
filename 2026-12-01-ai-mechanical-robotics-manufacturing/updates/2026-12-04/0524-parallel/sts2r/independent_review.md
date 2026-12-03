# 独立增量审计：STS2R 鞋面机器人加工边界点云数据集

审计日期：2026-12-04（上海）

## 结论

**建议纳入主清单，方向归入 AI × 机器人 / AI × 智能制造。** STS2R 是一个尚未在当前仓库出现的、闭环程度很高的增量：论文在真实机器人加工场景下给出明确的点云二分类任务、3 个深度学习基线、严格的 group-wise synthetic train/validation 划分和完全隔离的 real-world test；Zenodo v2 则公开了完整原始点云、逐样本元数据、许可、校验和与生成资产溯源。

最终核重：在 `/workspace/scratch/eb8d67226e26/repo` 中检索 `STS2R|22076622|08268-y|shoe upper point cloud|synthetic-to-real shoe`，**0 命中**。此核重仅在完成一手来源审计后执行，未用 GitHub 或本地资料发现候选或建立事实。

## 一手来源与版本时间线

| 对象 | 可核对入口 | 时间 / 版本 | 审计判断 |
|---|---|---|---|
| 出版方论文页 | [Scientific Data](https://www.nature.com/articles/s41597-026-08268-y) | Received 2026-04-23；Accepted 2026-09-03；**Published 2026-10-01** | DOI `10.1038/s41597-026-08268-y`。出版方页面明确给出首次公开日；PDF 仍带 `Article in Press`/占位页码，因此不把未来卷期或正式分页误作发布日期。 |
| 出版方全文 PDF | [publisher PDF](https://www.nature.com/articles/s41597-026-08268-y_reference.pdf) | 2026-10-01 对应的 early-access 版本 | 方法、划分、表 3 基线、Data/Code availability 的主要事实来源。 |
| 数据 v2（论文指向的精确版本） | [Zenodo record 22076622](https://zenodo.org/records/22076622) | **v2.0.0，Published 2026-08-25**；创建时间 2026-08-24T23:47:39Z | DOI `10.5281/zenodo.22076622`；open access；`cc-by-4.0`。 |
| 数据 concept DOI | [Zenodo concept record](https://zenodo.org/records/19528227) | 跨版本 | `10.5281/zenodo.19528227`；主清单应同时保存精确版本 DOI，不能只保存 concept DOI。 |
| 数据 v1 | [Zenodo record 19528228](https://zenodo.org/records/19528228) | **2026-04-12，v1** | 旧版本，12.7 GB；不应用其文件哈希或规模代替 v2。 |
| v2 机器可读元数据 | [Zenodo API](https://zenodo.org/api/records/22076622) | 当前精确记录 | 用于复核版本、许可、文件字节数、MD5 与下载入口。 |

必须分开标明：数据先于论文公开。数据 v1 是 2026-04-12，实质更新后的 v2 是 2026-08-25；新论文是 2026-10-01，并在 Data availability 中精确引用 v2 DOI。论文实验应与 **v2** 绑定，而不是无版本的“STS2R”或 v1。

## 数据闭环

- 数据对象：鞋面机器人粗化/涂胶轨迹相关的 processing-boundary 点云分割。
- 直接可用样本：1,000 个合成点云 + 67 个真实扫描，共 1,067 个 ASCII 文本文件。
- 合成来源：60 个 canonical virtual source templates，嵌套在 10 个 design groups；每个 design group 生成 100 个增强点云。
- 真实来源：3 个物理鞋面原型，分别 26、24、17 次扫描；结构光扫描器 nominal accuracy 0.05 mm。
- 每点 8 列：`X Y Z R G B Label1 Label2`；坐标单位为 mm；`Label1` 是加工边界二分类标签；真实扫描的 `Label2=-1`，合成样本的 `Label2` 为 panel identifier。
- v2 原始上传共 **5,383,686,170 bytes**；其中 `synthetic_data.zip` 4,270,652,377 bytes，`real_test_data.zip` 361,071,009 bytes，另有 60 个 canonical templates、1,126 个生成资产、元数据和许可文件。
- 对 `STS2R_metadata.csv` 的实际复核：1,067 行；合成分支 **197,224,650 points**（正类 3,249,530，1.6476%），真实分支 **17,556,845 points**（正类 180,687，1.0292%），合计 **214,781,495 points**。
- 元数据逐文件记录 subset、source type、point count、positive count/ratio、panel-ID 可用性和 annotation type。真实标签为 semi-automatic annotation + manual refinement，67 个扫描全部经第二审阅者复核；另对每个真实原型各抽 7 个、合计 21 个双标样本做一致性验证，overall IoU 0.937、F1 0.968。

## 实际 AI 实验闭环

任务是 XYZRGB 点云的逐点二分类加工边界分割，论文表 3 给出可核对的真实模型实验：

| 模型 | Synthetic validation IoU | Real-world test IoU |
|---|---:|---:|
| PointMLP | 92.86% | 29.62% |
| PointNet++ | 94.30% | 15.90% |
| PointNet | 67.95% | 26.73% |

协议与可复现信息：

- 1,000 个合成样本按 **design group** 分割：10 组中的 8 组训练、2 组验证，即 800/200；同一 design group 的所有 source templates 和增强样本不得跨 split。
- 67 个真实扫描只用于最终 synthetic-to-real test；不用于训练、checkpoint selection、early stopping、candidate threshold calibration 或超参数选择。
- 输入 XYZRGB；每样本采样 4,096 个候选点；batch size 8；Adam，初始学习率 `5e-4`；cosine annealing；最多 100 epochs；连续 15 次验证无改进即 early stop。
- checkpoint 只按 synthetic validation IoU 选择，再一次性用于 real test。
- 所有模型共享固定的 local color contrast (LCC) candidate generation；其 threshold 只用 synthetic boundary points 校准，target candidate recall 0.97。预测映射回原始完整点云，IoU 在原始点云空间计算。
- 出版方全文明确声明公开代码包含数据读取、LCC、训练、原始点空间评估和合成生成脚本；代码入口为作者仓库，但本审计没有用该 GitHub 建立数据规模、划分或结果事实。

## 实验单位与泄漏审计

- **原子数据单位**：一个点云文件；真实分支中对应一次物理扫描。
- **合成 split 单位**：design group，而不是文件或点；group-wise 8/2 避免同一设计模板的增强后代跨 train/validation。
- **真实独立来源单位**：physical prototype，只有 3 个；67 个扫描嵌套于 3 个原型。论文把整个真实分支作为独立 domain test 是合理的，但后续研究不得把 67 次扫描视为 67 个完全独立鞋型。
- **已控制的泄漏**：同组增强样本不跨 train/validation；所有真实扫描完全退出训练、调参、early stop 和 LCC threshold calibration。
- **仍需标注的风险 1**：论文文字给出 8/2 group-wise protocol，但论文/`STS2R_metadata.csv` 未直接列出哪 2 个 design groups 被 hold out；逐字节复现实验仍需调用论文指向的代码配置。因此主清单宜写“划分原则和数量明确；精确 group IDs 由配套配置固定”。
- **仍需标注的风险 2**：真实 test 只有 3 个 physical prototypes；若对 67 个 scan bootstrap 或随机再切分，会产生 prototype-level pseudo-replication。建议报告 prototype-stratified 或 leave-one-prototype-out 补充结果。
- **仍需标注的风险 3**：正类约 1%–1.65%，且 LCC 是 RGB 对比度驱动的候选生成。应同时报告 recall/F1/PR-AUC 或 per-prototype 指标，不能只看全点 IoU。

## 许可与可再分发边界

- Zenodo 元数据和 `LICENSES/STS2R-DATASET-LICENSE.txt` 明确：作者创建的 point clouds、annotations、metadata、canonical virtual source templates 和原始文档为 **CC BY 4.0**。
- `generation_assets.zip` 中 1,126 个第三方图片**不被数据集 CC BY 4.0 覆盖替代**，仍服从各自的 CC0、CC BY、MIT、Apache 等原许可；逐文件来源、许可 URL、归属和 SHA-256 在 `STS2R_asset_provenance.csv`。因此交付代表性点云和元数据安全，但不应把完整第三方资产包统一标成 CC BY 4.0 再分发。
- 论文正文自身也是 CC BY 4.0；软件许可以作者代码仓库另行声明为准，不能从数据许可外推。

## 已实际提取并验证的代表性原始数据

目录：`/workspace/scratch/eb8d67226e26/audit_0524/raw/`

本审计未下载 361 MB 的完整真实压缩包，而是对 Zenodo 官方 `real_test_data.zip` 使用 HTTP byte range，读取 ZIP central directory 后精确提取首个完整成员 `real_test_data/prototype_A/100.txt`。ZIP 成员 CRC32 `0640399f` 验证通过；解压后 14,353,972 bytes、281,939 行，与 `STS2R_metadata.csv` 的 `point_count=281939`、`positive_point_count=1897` 完全一致。

| 文件 | 内容 | SHA-256 |
|---|---|---|
| `real_test_prototype_A_100.txt` | 原始完整真实点云；281,939 points；1,897 boundary points；仅 CRLF 保持源字节 | `6c58e32996b761a4970bbf582c141d79c5031994c72f687ca279e5429194e1a7` |
| `real_test_prototype_A_100_even4096.txt` | 从完整文件按全程等距索引提取的 4,096-point 代表性子集；校验 8 列、Label1∈{0,1}、Label2=-1，并统一 LF；24 个正类点 | `55023727e766e8ff6f0be4711a0a8b77a75071510d69c6a8e31dc391c45a80b1` |
| `STS2R_metadata.csv` | 官方逐样本元数据，183,949 bytes | `d077eec8641a31dcbf5478251c64c54a6d23dbde7923dcd1144590a7d8ecd1be`（与官方 manifest 一致） |
| `README.md` | 官方数据说明，2,065 bytes | `19be84c9c19d601e4dd900d1ed40215523f4477e38aa437231ad3b29272ffcf3`（与官方 manifest 一致） |
| `STS2R-DATASET-LICENSE.txt` | 从官方 `LICENSES.zip` 原样提取的数据许可 notice | `8b9d1f02ee4c2de5d315d80cc2878ce9d01f3d925c05eeb032f1f1f558561e92` |
| `release_manifest.json` | 官方 v2 规模与 SHA-256 清单 | `15cbecc5d4f76fad8e69fa320e11750fbb772f0c3404aa0ec651787739504008` |

原始归属：Xiang Mo、Song Zheng、Yeqi Guan、Zhezhuang Xu、Ping Huang；数据标题 *STS2R: A Synthetic-to-Real Shoe Upper Point Cloud Dataset*；精确版本 DOI `10.5281/zenodo.22076622`；许可 CC BY 4.0。代表性子集属于格式/规模上的机械提取，不是论文 benchmark split，不能用其结果代替 67-scan real test。

## 推荐主清单字段（可直接合并）

- 数据集：STS2R v2.0.0；数据 DOI `10.5281/zenodo.22076622`；concept DOI `10.5281/zenodo.19528227`。
- 数据首次/更新：v1 2026-04-12；v2 2026-08-25（实质更新）。
- 论文：Mo et al., *A multimodal synthetic 3D point cloud dataset of shoe uppers for robotic processing boundary segmentation*, Scientific Data，publisher-published 2026-10-01，DOI `10.1038/s41597-026-08268-y`；暂不填未来卷期/页码。
- 规模：1,000 synthetic + 67 real scans；214,781,495 points；60 canonical templates；10 synthetic design groups；3 physical real prototypes；v2 upload 5,383,686,170 bytes。
- 任务/模型：pointwise processing-boundary segmentation；PointMLP / PointNet++ / PointNet；synthetic validation + held-out real-world synthetic-to-real test。
- split：800/200 synthetic，按 10 design groups 做 8/2 group-wise；67 real scans entirely test-only。
- 许可：作者点云/标注/元数据/模板 CC BY 4.0；第三方生成资产保留各自许可。
- 复现：论文链接的公开生成、训练和评估代码；保存精确 v2 DOI、官方 manifest SHA-256、group-wise split 约束和 3-prototype pseudo-replication 警告。

