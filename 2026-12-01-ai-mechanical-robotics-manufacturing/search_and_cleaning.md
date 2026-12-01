# 检索与清洗记录

**检索截止**　2026-12-01，上海时间。范围涵盖 AI 与机械设计、数值仿真、机器人操作、机电故障诊断和制造过程监测的交叉研究。该目录为带日期的精选快照，数据库收录和 DOI 注册可能有延迟。

## 检索来源与关键词

使用 Exa 网页检索、学术全文检索和独立网页检索。先查 11 月下旬和 12 月 1 日，再沿作者在论文、数据卡和数据库元数据中给出的关联追溯配套资源。原文和元数据入口包括 arXiv、期刊官网、Crossref、Mendeley Data、Zenodo、KU Leuven RDR、东北大学以及作者在 Hugging Face 的官方数据页。研究条目均取自本次在线检索。

| 方向 | 检索词组合示例 |
|---|---|
| 机械 | `CAD reconstruction`, `topology optimization`, `CFD surrogate`, `benchmark`, `November 2026` |
| 机器人 | `robot manipulation dataset`, `real robot`, `failure trajectories`, `November 30 2026` |
| 机电一体化 | `bearing`, `gearbox`, `motor drive`, `machine learning`, `vibration dataset`, `December 1 2026` |
| 智能制造 | `industrial inspection`, `FFF failure detection`, `machining`, `powder bed fusion`, `active learning`, `2026 dataset` |

## 如何理解“最新”

论文首版、期刊上线、修订、数据版本发布与平台快照日期采用独立字段。月份级日期保持原精度。新论文使用已存在的基准时，标记为“复用”。较早论文因有新数据版本，或为本次实测样本的原始研究而收录。只有来源明确的论文与数据关系才填入双方 ID；留空表示尚未核实。数据卡写有生成或采集日期时，不据此推断公开日。去重时优先采用 DOI、arXiv 主编号和数据发布方标识；同一数据集的版本和同一预印本的修订各保留一条。RoboTrack 的仿真训练集和真实评测集分别保留。

## 表格与引用

CSV 使用 UTF-8；数值与计量单位、观测与仿真、真实物性与模型估计分别标注。空单元格保留未知或不适用的原意；各数据目录的说明记录具体口径。每篇论文有期刊或预印本入口、中文研究要点和适用限制，且有 BibTeX；全文使用原站提供的 PDF 或期刊入口。原论文与原数据的许可独立，引用时请按各发布方的署名要求处理。

## 数据包覆盖

`datasets.csv` 的 `count` 和 `unit_zh` 描述发布方资源或注明的归档统计，`included_directory` 表示本仓库已有可用数据表。目录中还包含直接下载链接和每项数据的来源。大体积视频、网格张量及受申请条款限制的数据保留在发布方。逐表清洗规则、已知差异、行数和重建方法见各目录；根目录的 `SHA256SUMS` 可核对快照中的文件。
