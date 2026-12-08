# 2026-12-08 23:06 — TDL / DC01 fatigue / FORGE / FABEST follow-up audit

本批次只保存新论文与数据候选的准入审计；没有新增D/P编号，也没有把不满足“实际AI实验 + 可访问原始数据 + 明确许可 + 可复现实验”四项条件的候选写入核心CSV。

## 1. 新论文：Temporal Degradation Learning for Bearing Condition Assessment in Induction Motors Using Multimodal Measurements

- 首次出版：2026-12-02（MDPI页面显示；不是卷期编号推算）。
- DOI：10.3390/asi9120262
- 出版方全文：https://www.mdpi.com/2571-5577/9/12/262
- 论文许可：CC BY 4.0（文章许可不自动证明所有底层采集文件均可独立再分发）。
- 实验台：7.5 kW、4极、1460 rpm感应电机；6208-ZZ轴承。
- 记录规模：20条原始实验记录 = 4种轴承状态（Healthy、Damage、Inner、Outer）×5个负载（0/25/50/75/100%）；每条60,001个时间戳观测、3秒、20 kHz；10个同步通道（振动、三相电流、三相电压、扭矩、转速、负载）。
- 处理后窗口：128点、stride 64、50%重叠；名义18,720窗。窗口不是独立实验单位。
- AI：共享CNN + 分类头 + 训练期辅助latent degradation head；以频谱Shannon entropy和工况变量构造physics-inspired temporal consistency loss。
- 结果：五个随机种子（42、123、2024、3407、7777）；测试准确率87.51%、F1 87.48%；无时序一致性项的双头CNN 86.55%/86.56%，单任务CNN 85.87%/86.14%。
- 划分：先按每条原始记录做时间顺序80/10/10切分，再分别生成重叠窗口；StandardScaler仅拟合训练子集。这样避免重叠窗口的原始样本跨集合，但仍然是同一台电机、同一轴承/试验台的记录内时间切分，不是跨轴承或跨设备独立泛化。
- 关键边界：作者明确说明没有run-to-failure轨迹、没有真实磨损标签；latent state不是物理磨损测量或RUL。4类中“Damage”是人为定义的离散状态，并非渐进退化阶段。
- 数据可访问性：Data Availability写“Data are included in the article; further inquiries to corresponding author”。正文给出记录设计和指标，但未发现可直接下载的20条完整原始多通道时间序列包，也未见公开代码/固定commit。因此不满足原始数据开放与可复现性门槛，暂不入主清单。

证据：
- 出版日期、DOI、文章CC BY与摘要结果：https://www.mdpi.com/2571-5577/9/12/262
- 原始记录、通道、窗口、时间切分与归一化细节：https://www.mdpi.com/2571-5577/9/12/262#sec2
- 测试集五seed对比与消融：https://www.mdpi.com/2571-5577/9/12/262#sec4
- 数据可用性声明：https://www.mdpi.com/2571-5577/9/12/262#sec6

## 2. 新数据候选：Fatigue characterisation of DC01 low carbon steel

- Mendeley Data v1，2026-11-01发布。
- DOI：10.17632/pgm74mvtyp.1
- 官方数据页：https://data.mendeley.com/datasets/pgm74mvtyp/1
- 许可：CC BY 4.0。
- 实验规模：296项高周疲劳试验，11个实验campaign；8个阶梯法campaign共262个试件，3个应变-寿命campaign共34个试件；另有8项拉伸试验。
- 测试方法：DC01低碳钢试件、单轴电动振动台、共振正弦激励、全反向弯曲、Sine Resonance Track and Dwell；疲劳终点按追踪共振频率相对初始值下降2%确定。
- 数据字段包括载荷级、寿命、失效/跑合结果、初始频率扫描，以及加速度、应变幅和激励频率时间历史。
- 数据版本与许可明确、原始试验数据可下载；但本轮没有找到使用该精确版本数据完成并报告模型/任务/基准指标的AI论文或作者实验。因此只能作为高价值原始疲劳数据候选，不可单独作为主清单合格条目。

## 3. 复核：FORGE制造多模态基准

- 论文arXiv v1首次公开：2026-04-08；Findings of EMNLP 2026版本。
- 论文：https://aclanthology.org/2026.findings-emnlp.888/
- 作者项目页：https://ai4manufacturing.github.io/forge-web/
- 3,320评估案例、14类工件、90种型号、2D图像+3D点云；18个MLLM，三项任务：工件核验、表面缺陷检测、装配核验。
- 3B参数模型领域SFT在held-out manufacturing scenarios报告+25.6个百分点绝对提升（作者网页另以相对增益表述为90.8%，两种口径不要混写）。
- Hugging Face数据入口受访问条件限制；公开卡片许可字段尚未提供可核实的完整数据许可。论文许可不能替代图像/点云数据权利。因此仍不镜像、不进核心数据清单。

## 4. 复核：FABEST 42CrMo4+QT疲劳数据库

- Zenodo v2记录：https://zenodo.org/records/21509581
- DOI：10.5281/zenodo.21509581
- 页面显示已有更新版本提示，当前工具未能解析 /latest 重定向；不能把v2宣称为当前最新版。
- v2提供9.2MB Excel工作簿、机器可读CSV和说明；该版本页面显示CC BY 4.0。记录包含S–N数据、材料表征、制造信息、残余应力、表面粗糙度、拉伸性质及Basquin、Kohout–Věchet、LogLin回归。
- 这是优质实验疲劳数据，但该数据记录本身不等于AI实验；未核实一个对当前最新数据版本完成AI训练与独立评估的配套实验，故本轮不新增。

## 5. 既有清单去重

- Paderborn D242、P229、P230已经存在于核心数据表/文献表，本轮没有重复分配编号。
- 新的TDL论文未发现于当前papers.csv；但由于原始数据完整下载包和可复现实验代码未公开，不加入论文主表。
- DC01数据不在核心数据表，但缺少与该数据版本对应的AI实验，故只保留本审计候选。
- 本轮没有下载或重新分发原始文件，没有计算或声称SHA-256。

## 6. 本轮结论与下一步

优先追踪：
1. TDL作者是否公开20条完整原始记录、训练代码与固定split manifest；
2. DC01的296项试验是否出现配套AI寿命预测研究；
3. FABEST /latest 的语义版本、许可和文件变更；
4. FORGE对原始图像与点云的明确许可及开放下载条件。

本轮公开证据来自出版方全文、Mendeley Data与Zenodo发布页；未用既有GitHub仓库或本地文件作为研究选题或事实来源。没有实际启动独立子智能体，也没有专用Exa接口可调用。
