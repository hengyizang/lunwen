# 2026-12-03 22:32（上海）四方向并行增量

本轮由多个独立智能体分别检索 AI×机械、机器人、机电一体化、智能制造和跨域数据发布，再由主智能体统一核重、版本/DOI/许可审计、划分与泄漏复核。候选发现与事实证据来自出版方全文、机构页面、Zenodo/Mendeley/DataCite/Crossref 和公开学术全文；GitHub/本地资料只在候选成立后用于核重、执行审计和交付。

## 合格增量

| ID | 方向 | 新旧关系 | 实际 AI 证据 | 关键边界 |
|---|---|---|---|---|
| D126 / P111 | 机械 | 2026-11-16固定工件 + 11-26论文；TEP/CWRU为旧数据 | 五分类器、校准、IG和四LLM；TEP XGB F1 0.9160；CWRU同录制0.9976、独立3hp 0.5151；EA@1独立重算 | LLM遵循归因不等于物理根因；CWRU主split不跨录制 |
| P112 → D55 | 机械 | 2018 OEDI旧数据 + 2026-12-01新论文 | MS-VibMambaNet主F1 0.982、LOLO 0.977±0.004 | 仅20同台架记录；比强基线只高0.003；复现清单不完整 |
| P113 | 机械 | 2016 KAt/2018齿轮旧数据 + 2026-12-03新论文 | QADST及五对照、10 paired seeds、整record留出；5%标注90.33%/37.58% | KAt公开CC BY-NC；齿轮信号仅索取；window-random高估14.99–20.52pp |
| P114 | 机械 | 旧MaFaulDa/CWRU + 2026-12-03新论文 | ResNet1D–Transformer常规/噪声/跨速/十类/未见严重度/CWRU | 常规对Only-CNN仅+0.12pp且CV不显著；数据许可未声明，只链接 |
| D127 / P115 | 机械 | 2025-11 v1、2026-04 v2 + 2026-04-28论文 | 93个真实换热站逐事件AE/ARCANA；conditional AE recall 0.60、平均提前4.0天 | 无独立event test；50:50事件比例使precision/reliability偏乐观 |
| D128 | 机电一体化 | 2026-10-29可复现实验工件；支持稿尚无正式论文DOI | 39类仿真run-disjoint；attention-concat 0.96212；UCI group-disjoint joint-CNN 0.99522 | 同一仿真器/底盘族；UCI外部任务不是车辆故障，group也不是session |
| D129 | 机电一体化 | 2014–2018记录 + 2026 IEEE论文 + 2026-11-24数据首发 | 论文有LLM/KG检索与推理比较；另以TF-IDF+LR做四划分独立烟测 | 无设备ID；随机拆分重复文本；重大故障F1从0.532降至时间留出0.409 |
| D130 / P116 | 智能制造 | 2026-08-03论文 + 08-19数据v1 + 11-11数据论文 | SMAW三类DETR/ResNet-50；五折；mAP@0.5>0.76、mAP@[.5:.95]≈0.56 | test的47个原始照片ID中46个跨train/test；critical同源泄漏 |
| D131 / P117 | 机器人 | 2026-11-26数据创建、12-01修订 + 11-30 arXiv v1 | 五个实时多模态服务、1,507会话；定位/说话人/全双工/语境任务 | 受控视听回放而非机器人运动闭环；公开evaluation-only、API漂移、分母不齐 |

核心变化：新增 **6 个数据/实验工件**（D126–D131）和 **7 篇研究**（P111–P117）；数据清单由118增至124，文献表由110增至117。

## 实际提取与校验

- `xai_llm_fault_diagnosis/`：完整2,124,745-byte Zenodo v1.0官方包；MD5与平台一致、113项CRC通过；重算1,296条LLM记录、TEP指标、CWRU跨负载五seed及旧fold窗口重叠。
- `predist/`：完整266,814,500-byte v2 ZIP在隔离目录核验MD5/SHA-256/CRC并统计93个CSV共11,930,730行；仓库保留全部小型元数据和两制造商各七天、共2,016行CC BY代表子集。
- `channel_identity_fault_diag/`：保留官方485,139-byte实测support小包、关键划分/结果和四类×一个测试cycle的24,000行CC BY代表子集；不镜像两个约2GB仿真包。
- `wind_turbine_fault_cause/`：原XLSX在隔离目录核验官方SHA-256和5,849×9结构；因89个可能是设备码或身份码的数字模式，不在公开仓库复制原件，只保留200行去自由文本/精确日期/产品/批次的结构子集。
- `smaw/`：核查18,001文件和全部原始拍摄ID；保留11个COCO标注及完整官方元数据压缩包、同源test/train代表图，不镜像1.16GB全图。
- `physiomniduplex_bench/`：固定到HF revision `fd7b058…`，保留7,837文件清单及18个任务叶目录代表JSON、README与映射CSV，不镜像38.06GB媒体。

## 日期、版本和许可处理

- PreDist 数据 v1/v2 与 Energy 论文在线日分列；2026-07-15是卷期日期，不冒充首发。
- P113/P114 的出版方均明确 `Published: 3 December 2026`，不是未来卷期反推。
- D128 的公开页 DOI 已激活；包内README仍写“reserved”是内部文档滞后。
- 原始数据许可与论文CC BY不混用：KAt为CC BY-NC 4.0；MaFaulDa/CWRU官方页未见标准再分发许可；PreDist/D128/D129为CC BY 4.0；D126包为MIT但外部原始输入沿上游条款。

## 文件导航

- `datasets_added.csv`、`papers_added.csv`：本轮新增主表行。
- `candidate_review.csv`：拒收、暂缓和核重记录。
- `xai_llm_fault_diagnosis/`：P111/D126与P112审计。
- `today_rotating_machinery_audit/`：P113/P114出版方全文审计。
- `predist/`：D127/P115版本、原始结构与代表子集审计。
- `channel_identity_fault_diag/`：D128固定实验工件。
- `wind_turbine_fault_cause/`：D129独立四划分烟测与隐私筛查。
- `smaw/`：D130/P116 COCO目录与原始拍摄ID跨分区审计。
- `physiomniduplex_bench/`：D131/P117固定修订、文件清单和代表JSON。

运行 `python integrate_batch.py` 更新核心清单、阅读笔记、BibTeX和根README；`python validate_batch.py` 做ID/DOI/关联/计数/子集/校验和检查。
