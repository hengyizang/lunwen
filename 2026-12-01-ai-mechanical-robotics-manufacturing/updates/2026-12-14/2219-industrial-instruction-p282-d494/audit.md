# P282 / D494 — Industrial-Instruction

审计日期：2026-12-14（Asia/Shanghai）
状态：正式登记，但仅限非商业用途；实验结论需按合成标签基准解释。

## P282 — 论文

Bakhtiari, Parsa; Bashiri, Hassan; Khalilipour, Alireza; Nasiripour, Masoud; Challenger, Moharram. “Industrial-Instruction: A source-grounded question answering dataset from industrial technical reports for training and evaluating large language models.” Data in Brief, DOI: [10.1016/j.dib.2026.113445](https://doi.org/10.1016/j.dib.2026.113445). 出版记录日期：2026-12-04。

同一研究的先行预印本为 *Industrial-Instruction: An End-to-End Framework for Building Instruction-Tuning and Benchmark Datasets from Industrial Technical Reports*, arXiv:2608.22817 v1，首次公开2026-08-24。不能把12月期刊发表日期误写成数据首次公开日期。

## D494 — 数据

- 数据集：Industrial-Instruction Dataset
- HF：<https://huggingface.co/datasets/Parssky/industrial-instruction-dataset>
- HF DOI：10.57967/hf/10098
- 核验revision：7eadea0（数据集引用记录）
- 页面总行数：39,809 QA rows
- 两个配置：
  - `pana_qa_claude_v1`: 25,252 train + 1,000 test = 26,252 rows
  - `pana_qa_v1`: 12,557 train + 1,000 test = 13,557 rows
- 上游文档语料：906份Panasonic公开技术文档，合计7,525页；这是源文档数/页数，不是QA条数。
- 页面许可：CC BY-NC 4.0。仅非商业用途；不得据此推定所有源PDF可重新分发。源文档须分别遵守其原始条款。
- 格式：Parquet；页面总文件量约1.15GB。
- 数据任务：工业技术文档多项选择问答、检索证据整合、RAG与指令微调。

## 实际AI实验

论文先对906份技术文档进行版面感知抽取、建立语义检索索引，再按五种查询—文档关系生成QA：无关检索、单文档支持、多文档支持、单文档答案、多文档答案。生成器分别为Qwen3-30B-A3B-Instruct与Claude-Opus-4.6。下游以小于10B参数的开源模型微调；作者报告Qwen3-4B微调后，Qwen生成数据对应测试集的Set-Match Accuracy由28.5%升至42.0%，F1由46.6%升至63.5%；Claude生成数据对应的Set-Match Accuracy由40.9%升至56.4%。MMLU上Claude数据微调模型基本保持原有表现，Qwen数据微调有小幅可测遗忘。两个生成器各自在自己的held-out split上评估，不能当作严格的生成器间受控对比。

## 关键质量与泄漏风险

1. train/test按QA样本拆分的公开描述没有证明按源文档ID隔离。同一技术手册/型号/产品规格可能跨训练与测试，故不能将结果解释为未见文档泛化。
2. 问题、选项和答案由生成模型合成；论文摘要/公开描述未显示对所有答案做人工事实核验或逐条蕴含验证。尤其“irrelevant retrieval”情景本身测试模型在检索证据不足时的行为，不能把合成答案标签直接视为真实工业事实。
3. 两个数据配置的测试集均为1,000条，但各自在自身生成器版本内评估；不是交叉生成器测试。
4. 公开索引/摘要的样本总量表述存在口径差异：论文摘要称每套约13.6k，HF分配置合计39,809；以HF当前配置/行数为本记录规模口径。
5. 没有按独立工厂、设备、维护事件或真实故障工单进行实验。定位是工业文档RAG/QA，而非物理制造设备诊断模型。

## 可复现性

作者公开了生成流水线、数据集及Qwen3-4B微调模型入口；HF记录提供配置和split。建议复现实验固定HF revision、记录具体模型commit/tokenizer、检索索引版本、prompt与检索top-k，并追加document-disjoint test及人工核验样本。当前没有执行本地下载、解包、子集再分发或SHA-256计算；本次只登记官方入口和元数据。

## 准入判断

正式纳入AI × 智能制造/工业知识工程。它满足可访问数据、明确数据版本/DOI/许可和可核查AI微调实验；但应标注为“合成工业QA/RAG基准”，不作为机械设备传感器原始时序数据，也不宣称经过全面人工事实核验。
