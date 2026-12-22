# P315 audit — From Cross-Machine Collapse to a Physics-Anchored Margin

**审计日期：** 2026-12-22（上海日期）  
**论文：** Mehadi Hasan Shawon, Ebrahim Khalil, Prashant Kumar, “From Cross-Machine Collapse to a Physics-Anchored Margin: Selective Bearing Fault Diagnosis Across Machines”  
**期刊：** Vibration 9(4), 96 (2026)  
**首次正式发表：** 2026-12-18（MDPI Version of Record 页面日期）  
**DOI：** https://doi.org/10.3390/vibration9040096  
**许可：** 论文 CC BY 4.0；三个底层原始数据源各自权利条件，不能继承论文许可。

## 1. AI实验与主要结果

研究在Paderborn、CWRU与HUST三个公开轴承振动数据源上建立统一三分类任务：Healthy、Outer-race fault、Inner-race fault。统一提取27维时域/频域/包络谱特征，训练Random Forest（300棵树，seed 42）和L2 Logistic Regression；另评估未微调的本地Gemma 2 9B、Qwen2.5 7B、Mistral 7B。比较对象还包括无需训练的BPFO/BPFI缺陷频率规则及其margin选择性预测。

关键结果：
- 训练分类器同机三分类准确率均值约0.87–0.88；跨机器六个有向source→target组合的Random Forest三分类准确率均值0.464，范围0.28–0.68。
- 物理规则在外圈/内圈二分类上的跨机器均值0.775（使用论文预先固定的三谐波形式）；若使用实测而非文件名设定转速，平均为0.840。
- 结合局部缺陷峰显著度的免训练两阶段规则，三分类跨机器均值0.702，对照Random Forest 0.464。
- margin按置信排序后，三分类准确率从全覆盖0.587提升至20% coverage时0.968；这是选择性保留子集的准确率，不是全样本准确率，也不是校准概率。
- 三个未微调本地LLM跨机器准确率约0.47–0.59，低于两阶段物理规则。

## 2. 数据、版本与单位

论文未发布一个新的原始数据集，而是组合三个已有官方来源：
1. **Paderborn Bearing DataCenter**：官方页 https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download 。使用17个物理轴承（6健康、5外圈、6内圈），每个轴承20条记录；每条记录保留3或4个完整1秒窗，64 kHz。论文子集共1,355个窗口。仓库已有D242记录。
2. **CWRU Bearing Data Center**：官方页 https://engineering.case.edu/bearingdatacenter 。使用41条故障记录、4条健康基线记录；故障记录每条10窗，健康基线经48 kHz→12 kHz抗混叠抽取后形成35窗，合计445窗。
3. **HUST bearing dataset**：论文数据声明入口 https://github.com/CHAOZHAO-1/HUSTbearing-dataset 。使用50条恒速记录（10个电机设定频率），每条前10秒取10个不重叠窗口，25.6 kHz，合计500窗。

论文总计2,300个唯一1秒窗口：Paderborn 1,355、CWRU 445、HUST 500。窗口不是独立物理轴承或独立采集会话。数据源首发日期与本论文发表日期分开；本轮未将旧数据误记为2026-12-18新发布。

## 3. 留出协议与泄漏风险

- Paderborn按物理轴承分组交叉验证，17个bearing是分组单位。
- CWRU和HUST按“bearing + operating condition”分组；同一物理轴承在不同工况下仍可能跨训练/测试折。因此论文明确这两者的同机CV结果可能偏乐观，不能称为严格bearing-held-out。
- 跨机器实验按一个数据集训练、另一个数据集测试；六个有向配对共享机器、目标窗口和样本，不能把4,600次配对评分当成4,600个独立窗口。独立窗口实际为2,300，跨源配对评分会重复计数。
- 每窗不重叠；作者用完整recording/bearing做bootstrap，而不是随机重采样窗口。置信区间只反映有限测试recordings/bearings，不包括模型重训方差。
- CWRU健康记录的采样率与故障记录不同，需先降采样；论文承认这种采集设置差异可能使健康/故障更容易区分。
- HUST文件名设定转速与tachometer实测转速存在约0.9%–1.7%偏差；论文显示转速误差会显著改变缺陷频率规则结果。应复现时优先核实转速来源。

## 4. 可复现性与权利

论文补充材料提供完整LLM prompts、run配置/模型版本/推理参数、逐窗特征表及记录名/窗口索引、预处理与划分步骤；作者表示分析代码可合理请求提供，未确认公开完整训练代码。Paderborn官方页在仓库既有审计中记录为CC BY-NC 4.0（非商业、署名）；CWRU与HUST底层原始数据许可未由本轮独立核实。不得因论文CC BY 4.0而再分发底层信号。

## 5. 结论与收录边界

符合主清单：真实/公开实验数据、明确模型和跨机器评估、可核对出版方全文及补充材料。新增 **P315**；不创建新的D编号，复用既有D242（Paderborn）并在来源字段列出CWRU/HUST官方入口。未下载原始数据，未提取、清洗或镜像子集，未计算本地SHA-256。