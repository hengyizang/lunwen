# AI × 智能制造并行深挖（上海 2026-12-04 00:35）

## 结论

本轮 **0 个直接纳入**。检出两条 2026-12-03 新/实质更新的官方归档，但均存在会破坏主清单硬门槛的证据矛盾；另有三篇 2026-12-01/02 首发的实际 AI 实验论文，但代码未公开或关键复现参数不全，均暂缓。GitHub/本地仅在完成公开证据核查后用于核重；未修改主仓库。

## 暂缓

### 1. TESISBOT 多智能体 Text-to-SQL（强增量，但许可与评估有效性不足）

- 官方归档：<https://zenodo.org/records/24765770>；版本 DOI `10.5281/zenodo.24765770`；v1.0.1；2026-12-03；初版 DOI `10.5281/zenodo.24705801`。
- AI/任务：n8n 领域多智能体与单智能体基线；工作流锁定 `gemini-2.5-flash-preview-09-2025`；对模拟制造线 SQL 历史库做自然语言检索、指标计算、语义改写、含糊/受限请求处理。
- 数据/实验单位：SQL 快照 2,635 条记录；29 个自然语言请求，每种架构各执行一次，共 58 次交互。作者标签：多智能体 27“是”/1“部分”/1“否”，单智能体 22/5/2；平均延迟约 9.86/9.92 s（本地从原始工作簿重算）。
- 复现：4.63 MB ZIP 含 SQL Server `.bak`、PLC/TIA/Factory I/O、Node-RED、十个 n8n 工作流、提示词、原始工作簿；Zenodo MD5 `85e0671559aeff57c5714826189dfa4d`，实测 SHA-256 `db4b3cfe8e2592f7920011d4402d39caae1c3881d535fef043d894c7993655b6`。
- 暂缓原因：Zenodo 元数据标 `CC BY 4.0`，但归档 README 明写“未分配开源/开放数据许可”，再分发权不清；正确/错误为实验者自标、无统一独立 rubric；无训练/验证/测试划分；提示词版本无法逐运行追溯，且提示词包含与评估同型示例，泄漏/过拟合风险高；无独立语义准确率，论文全文尚未找到公共出版页。

### 2. 2,200 张云杉吉他音板多模态分级数据（数据工程优秀，但发布包自相矛盾且无可核论文实验）

- 官方归档：<https://zenodo.org/records/24704488>；DOI `10.5281/zenodo.24704488`；v1.0.0；元数据 publication_date 2026-12-01、Zenodo created 2026-12-03；元数据许可 `CC BY 4.0`。
- 规模/划分：2,200 块音板，11 个完整标签类×200；五种材料；固定五折外层，每折 1,320 train / 440 validation / 440 test，所有板各一次进入 pooled outer test；另含内层筛选、fold scaler、模型锁和 SHA-256。
- 暂缓原因：官方记录描述“完整相机图像 + crop”，归档 README 却称“crop-only、完整图未包含”；记录有 DOI/CC BY，归档 README 仍称“本地发布候选、尚无 DOI/许可”；未发现公开论文全文或可核结果表，归档也说明模型权重不在配置中。故不能确认公开包覆盖、许可与实际 AI 指标。
- 本地只下载开放的小型元数据包审计：`metadata_and_properties.zip` 1.84 MB，SHA-256 `dfdf1e9b29f9f7b2bb505d0f7bf93d99dd20a70a2883b241641b4c0427807d5c`；未下载约 6.6 GB 图像归档，未再分发。

### 3. PRESS-AD（论文实验合格，代码/重复性不足）

- 全文：<https://arxiv.org/abs/2612.03160v1>（submitted 2026-12-02 UTC；无 DOI；论文许可 CC BY-NC-ND 4.0）。
- 模型/任务：DINOv2-G with registers，672×672，7 层 patch 特征；PCA 残差 + whitening + Q/V LoRA（rank 8，scale 16，10 AdamW epochs）；MVTec-AD 15 类、VisA 12 类；五种 `(normal, anomaly)` shot 配置 `(1,4)/(2,4)/(4,1)/(4,2)/(4,4)`。
- split/单位：每类另留 4 张带 mask 异常图做模型选择；支持、验证、测试图像不重叠；异常支持与验证均从测试前剔除；实验单位为图像/像素，按类别非加权平均。
- 结果：4+4 shot 时 MVTec image/pixel AUROC 99.18/99.33，VisA 98.53/99.75。
- 暂缓原因：全文明确“代码录用后公开”；未报告随机 seed/重复次数、具体支持图身份；单次 few-shot 抽样会低估方差。数据旧：MVTec-AD（CC BY-NC-SA 4.0）与 VisA（CC BY 4.0）应与新论文分开标日期。

### 4. SF-DST（NeurIPS 2026 接收，但复现缺口）

- 全文：<https://arxiv.org/abs/2612.01552v1>（submitted 2026-12-01 UTC；arXiv comment: Accepted by NeurIPS 2026；无 DOI；CC BY 4.0）。
- 模型/任务：InternVL3-8B，512×512，频域 K=128，A-LoRA rank 16，学习率 1e-4，在线 CutPaste 1:1；MVTec-AD（5,354 图/15 类）、VisA（12 类）、MMAD（8,366 图/38 品类/244 缺陷/39,672 MCQ）。
- 结果：无监督 IAD，MVTec I/P-AUROC 98.3/97.5，VisA 93.7/98.4；核心适配对比三 seed，A-LoRA I-AUROC `98.2±0.2`；其余 benchmark 表是单次运行。
- 暂缓原因：无官方代码/权重入口；未给数值 batch size、epoch/停止规则、optimizer 与 seed ID；few-shot 1/2/4-shot 的具体抽样身份/重复策略未交代。论文列明 MVTec/VisA/MMAD 与模型资产许可，但不足以复算主结果。

### 5. SelectIAD / Renormaly v2

- SelectIAD：<https://arxiv.org/abs/2612.03071v1>，2026-12-02 UTC；实际工业异常检测模型选择实验，声称较最佳 agent baseline 平均相对增益 32.4%，但摘要/全文均写代码“录用后公开”，暂缓。
- Renormaly v2：<https://arxiv.org/abs/2608.29112v2>，首发 2026-08-29、v2 更新 2026-12-02；公开全文有 AeBAD-S/RobustAD 等域移实验与三 seed 分析，但未找到官方代码链接和清晰 v2 变更说明，且不是近期首次公开，暂缓增量。

## 排除

- AutoModelX：<https://arxiv.org/abs/2612.03221v1>。有 150 轮工业搜索和线上 A/B 数字，但制造无关（广告/推荐）且工业数据、任务契约、原始日志不可访问，排除。
- WAAM predictive-reactive digital twin：<https://arxiv.org/abs/2612.04040v1>。有 12 件/3 几何实验与排产/热模型评估，但方法是有限元降阶 + 集合划分 + 队列调度，不是 AI/ML 实验，排除。
- RTL-to-GDS 可复现性归档：<https://zenodo.org/records/24771993>，DOI `10.5281/zenodo.24771993`。1,920 run、CC BY 4.0/MIT、证据完整，但任务是 EDA 流程稳健性，不是 AI 实验，排除。
- “In Situ Anomaly Detection in Additive Manufacturing Using Multi-Scale Normalizing Flows”数据：<https://data.mendeley.com/datasets/hfjpr65wjm/1>，DOI `10.17632/hfjpr65wjm.1`，v1，2026-11-16，1,023 MB，CC BY 4.0。未找到公开论文全文/可核完整实验，且已在既往批次暂缓记录中，非新增。

## 审计文件

- `candidate_review.csv`：机器可读决策表。
- `tesisbot_audit/`：TESISBOT 官方归档、解包审计与工作簿 CSV（仅本轮独立目录）。
- `soundboard_audit/`：音板官方元数据、字典、校验和与小型 metadata ZIP（未下载大图）。
