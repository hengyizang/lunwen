# 2026-12-04 09:54（上海）四方向并行增量

本批新增 6 个核心数据条目（D176–D181）、6 条研究记录（P170–P175），并实质修正 D01。选题与事实核验来自出版方全文、学术全文、DCASE 官方页、Zenodo/Mendeley/Hugging Face 固定记录；GitHub 和本地资料只用于发现后的核重与交付。

## 新增

- **D176/P170 HVI 复合材料（机械）**：12,002 个 15×15×15 FEM 微结构配 Nature Communications 3D-CNN 实验。实际保存 CC BY 4.0 source workbook、官方代码/权重和 242 行 split-aware 张量。审计发现仅11,159个唯一输入、146个重复组/685行跨split，且论文、脚本与 H5 的学习率、损失和 2/3 输出维度冲突，因此不声称无泄漏或精确复训。
- **D177/P171 Transonic Wing（机械）**：2,471 个耦合 CFD–FEM 案例和 3 个 OOD；保存完整 metadata 及一例 IID/一例 OOD 全六文件。10-seed AI 实验可核，但 OOD 只有定性图，结构 failure 仍有网格偏差。
- **D178/P172 PINO wall thermal（机械）**：把 2026-07 arXiv v1 与 2026-10 Zenodo v1.2.0 实质更新分开。保留 1,200/150/150 划分和原始字段代表子集；指出小样本实验使用完整训练集输出统计、N=50负结果及精确解更快。
- **D179/P173 TiROD v3（机器人）**：旧数据2024首发、v3与2026正式论文分列。保存全部 COCO 标注和 30 张 CC BY 原图；实际16,804图/17,891 boxes，并发现96.03%原始评估帧在训练帧±1邻域。
- **D180/P174 DCASE 2026 Task 2（智能制造）**：三正式数据record合计14,400个同步双通道clip；实际从官方大ZIP抽取完整WAV。最终blind结果使用10月workshop/官网，未把6月arXiv v1冒充结果论文。
- **D181/P175 铣削监测研究工件（智能制造）**：真实3把刀、3,347 cuts、54检查点；保存完整单cut三轴力和全部磨损日志。PDE方案0/5 predictive-margin gates、prefix25对树模型恶化及三刀p=1.0负结果均保留，未从内部目录名臆测期刊发表。

## 实质修正

- **D01 KV950（机电一体化）**：实际下载并保存6,472,095-byte官方ZIP，核验9个raw/40,309行/45工况、630折外预测和18指标；补入精确GPR/ExtraTrees结果、工况级split及同一电机/单run边界。外部仍为v1，包内v1.1/v1.2修补和R未在作者环境执行的缺口分列。

## 暂缓

- 合成真空扩散焊炉包虽完整可复现，但完全模拟且无正式/已接受论文，本轮不升主清单。
- DARRL、DC伺服和NMI数据本轮未找到满足门槛的配套实际AI基准；RoboPRO论文演示与公开数据身份仍不安全。

`datasets_added.csv`、`datasets_corrected.csv`、`papers_added.csv`、`candidate_review.csv` 记录本批索引变化；各目录保留来源、许可、版本、规模、split、代表原始数据和校验和。
