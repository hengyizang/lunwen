# AI × 机电一体化增量复核（2026-12-03 上海日期）

## A. 有实质增量：风机中文运维故障记录新公开

- 数据：*Fault Cause Analysis for Wind Turbine-CN-v1.0*，Mendeley Data，DOI `10.17632/m2rjpctxt3.1`，v1，首次公开 `2026-11-24T19:52:10.807Z`，CC BY 4.0。
- 关联研究：Hu, Wen & Dai，*A Knowledge-Augmented Multistage Reasoning Approach for Wind Turbine Fault Cause Analysis*，DOI `10.1109/TII.2026.3658534`。Crossref 记录创建于 2026-02-06；2026 年 5 月是卷期日期，不能写成首次公开日。
- 实际 AI 任务：LLM 知识抽取、语义嵌入＋拓扑逻辑漏斗式子图检索、五类链式故障因果结构推理、智能体多轮根因分析；摘要确认在知识抽取、多事件子图检索和响应生成上进行对照实验。
- 原始数据：单个 `Fault records-v1.xlsx`，887,899 bytes，5,849 行事件×9 字段；本地 SHA-256 与官方一致：`eddcda7da23addbd5f49aed0a3a857a82bf4ba80b8d169118250415fe625cd69`。记录实际发生于 2014-12-29 至 2018-04-30，必须标为“旧记录、2026-11-24 新发布”。
- 审计：53 条整行精确重复；故障类型为 5,164 非重大、675 重大、9 空、1 运行；无官方 train/validation/test 划分，无风机/场站 ID。随机行拆分会让同一故障现象、邻近时间及同批次跨集合，存在明显泄漏风险，宜做文本去重分组与时间留出。
- 再分发：4,864 行含批次/序列号；自动模式在全表命中 90 个中国手机号样式和 1 个身份证样式（很可能含设备编码，但不能自动排除个人信息）。原件虽为 CC BY 4.0，主仓库应只保留官方入口和去标识结构子集，完整 XLSX 需人工敏感性复核。
- 纳入结论：**纳入“实质更新/新数据发布”，但不要宣称论文数值已独立复现。** 论文公开全文不可访问，具体模型版本、提示词、拆分、逐项指标仍不可核；应显式写明这一限制。

一手入口：

- Mendeley 数据页：<https://data.mendeley.com/datasets/m2rjpctxt3/1>
- IEEE DOI：<https://doi.org/10.1109/TII.2026.3658534>
- 重庆大学作者成果页：<https://www.msre.cqu.edu.cn/szdw/jslb/wph.htm>

本地审计物：

- `raw/Fault_records-v1.xlsx`：官方原件，仅供审计，不建议直接再分发。
- `derived/audit.json`：规模、缺失、唯一值、重复、敏感模式与校验和。
- `derived/Fault_records-v1_privacy_reduced_subset100.csv`：去除精确时间和批次/序列号的确定性 100 行样本；仍含自由文本，只用于内部复核，不建议公开仓库直接提交。
- `audit_wind_dataset.py`：可复现审计脚本。

## B. 新候选但本轮不进主清单：ScienceDB 泄漏感知伺服机械包

- 官方包：*Code and data for “Leakage-Aware Evaluation and Real-Time Feasibility of Machine Learning for Condition Monitoring of Servo-Driven Machinery”*，DOI `10.57760/sciencedb.012os`，v1，2026-09-16，CC BY 4.0，10.12 MB，MD5 `92cb7e54d66c7ab4a1e0e980022d4179`。
- 官方页明确列出 23 维特征、五种拆分协议（随机片段、随机片段交叉验证、记录分组、留一负载、留一故障尺寸）、重叠窗泄漏量化、严格在训练折内调参、三种深网容量扫描、跨域迁移、时延与配对显著性检验；模拟伺服电流数据为 120 个独立随机运行、4 个条件，元数据保留每次随机种子和参数。
- 拒收原因：关联稿件仍标为 `under review`，没有公开论文 DOI/全文；本轮未从官方接口成功取得压缩包，因而未独立核对模型名称、结果表、环境锁定与文件级校验和。可列候选队列，待稿件公开或官方文件直链稳定后再升主清单。
- 官方入口：<https://www.scidb.cn/en/detail?dataSetId=6081bbe0c9344a95bb5f46800a37d6c5>

## C. 其余结论

- *Digital Twin-Based Multi-Sensor Fusion...*，DOI `10.3390/s26227161`：真实 AI 实验充分（七分类器、RF 98.9%、LOFO 98.04±0.48 等），但数据声明为“向通讯作者申请”，不满足公开原始数据，拒收。
- *Simulation Dataset for Battery Current-Based Fault Diagnosis...*，Mendeley DOI `10.17632/vhb4xptmhw.1`：382 仿真场景、固定 268/114 拆分、CC BY 4.0，但发布脚本只复现特征，分类器训练/评估明确不在包内，且完整 Simulink 与全长信号省略；无可核 AI 实验闭环，拒收。
- *SUSU-IMMF*（论文 DOI `10.3390/machines14111381`，数据 DOI `10.5281/zenodo.23046466`）：合格但已在核心清单 `D110/P97`，不重复。
- *GD-HDD*（DOI `10.1109/TMECH.2026.3699839`）：出版方摘要说明 12 工况/复合故障，但数据仍只有 GitHub 入口；既往候选已拒收，本轮无实质变化。
