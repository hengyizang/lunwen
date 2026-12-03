# 2026-12-04 05:57 四方向并行增量

本批由机械、机器人、机电一体化、智能制造、官方数据页扫描和独立审计六路并行完成，再由主智能体合并、核重和复核。候选只从学术全文、出版方、作者或机构数据页发现；GitHub 和既有本地材料仅用于已交付标识核重与写入。

## 交付结果

- 新增 **2 个数据条目 / 2 篇研究**：D156/P150 RCT、D157/P151 InspecSafe‑V1。
- RCT 包含29,279个触觉帧、1,832次完整机器人按压、122种材料、7类与3个DIGIT；作者项目页和Figshare共享入口标明CC BY 4.0。本批实际提取一个完整16帧按压及静息帧、材料图和逐帧元数据。
- RCT的同一encoder从frame-random 80.01%降到sequence-disjoint 62.33%；K=20材料留出三seed为25.13±6.14%。独立单位是press/material，不是帧。
- InspecSafe‑V1 v1.0.1固定41台巡检机器人、2,239个点位、5,013个实例、234类及24,086,182,314 bytes；CC BY 4.0。本批以Range提取完整异常样本并清除JSON内冗余Base64，原件与派生件分别留存。
- InspecSafe的15个VLM在1,250张测试RGB帧上做四级安全分类与描述；Doubao accuracy 0.8128，Qwen3‑VL‑235B‑thinking SemSim 0.6575。但train/test未证明inspection-point、robot或site互斥，标为中高泄漏风险。
- AdditiveLLM2虽有真实三阶段LoRA实验，但因训练语料`license=other`、benchmark上游权利不统一、Peregrine任务未公开及固定评测清单缺失，经独立审计暂缓；已抽取表格不上传。
- 修正D139：固定`30ec04ed…`，相对上一版只增加113条visual placement，object/index不变。
- 修正D141：固定批次截点`38a7319f…`，相对上一版增加308个RGB MP4；`egocentric_100k`视频覆盖升至2,522/7,812，episode/frame总数不变。移动head此后继续推进，不追写本批。

核心索引现为 **150 个数据集、151 条研究记录**。

## 关键审计边界

1. RCT的Figshare仍是可访问shared-link，尚无正式数据DOI或语义版本；固定标识是共享URL、文件ID 65037834与平台修改时间，不虚构v1。
2. RCT的frame-random高分受到同一press近重复泄漏；部署相关证据优先看material-/sensor-/sequence-disjoint结果。
3. InspecSafe的3,763/1,250只有frame数量，无validation和公开point-level split manifest；5,013帧不能解释为5,013次独立现场试验。
4. InspecSafe闭源API alias、推理日期/seed和BGE‑M3权重digest未冻结；开放模型可重跑，闭源结果只能近似复现。
5. SimSure的113条新增是placement，EgoSteer的308个新增是媒体文件；两者都没有增加语义对象、episode或frame计数。

## 文件导航

- `datasets_added.csv` / `papers_added.csv`：D156–D157 / P150–P151。
- `rct/`：来源与固定口径、可重复提取脚本、完整按压代表子集及逐文件SHA‑256。
- `inspecsafe/`：Zenodo/HF固定元数据、原始异常样本、清洗标注、归属与校验和。
- `corrections/`：D139/D141的固定revision、实际新增路径/ID和语义不变证据。
- `deferred/`：四方向报告、官方发布页扫描、AdditiveLLM2许可审计和独立复核。
- `candidate_review.csv` / `corrections.csv`：最终纳入、暂缓和修正判定。

全批及项目根目录SHA‑256见`SHA256SUMS`；`validate_batch.py`检查ID、样本、固定revision、修正差分和核心计数。
