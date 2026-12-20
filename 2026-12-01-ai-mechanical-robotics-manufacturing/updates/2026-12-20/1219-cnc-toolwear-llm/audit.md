# P267 — LLM-coupled interpretable tool-wear monitoring

审计日期：2026-12-20（Asia/Shanghai）。准入：论文纳入；两套旧数据单独登记；不镜像原始数据。

## 论文身份
- Yuntong Chen, Yingqi Li, Qiwen Shen, Guobin Zhao, Xitian Tian, Lijiang Huang.
- arXiv:2611.34270 v1，首次公开2026-11-25。
- DOI 10.48550/arXiv.2611.34270（仅arXiv DOI；本轮未发现期刊Version of Record DOI）。
- 论文：https://arxiv.org/abs/2611.34270
- 全文PDF：https://borowiecki.dev/pdf/2611.34270

## 实际AI实验
### PHM2010磨损分类
- C1、C4、C6三把刀，每把315 passes，共945个带VB标签的pass；Röders Tech RFM760，三轴振动50 kHz；每个pass取稳定切削段50,000点。
- 每轴9时域、3频域、16小波包时频特征，共84维；PCA-Loading选择top-k；双层GRU、N=7序列、IPSO-SA优化；对比1D-CNN、LSTM、Bi-LSTM、Transformer、PatchTST。
- IPSO-SA-GRU macro-F1 98.38% ±1.39（5 seeds）；架构对比GRU 98.29% ±0.62。
- 关键反证：leave-one-tool-out（每折两把刀训练、一把刀测试）按VB阈值的macro-F1只有55.91%；七通道56.73%。改用pass-index阶段标签、七通道时为92.00%，但不再是实测VB泛化。

### LLM证据解释与人工盲评
- LLM只接收确定性计算的预测类别、置信度、特征消融归因、时间趋势、独立分类器分歧和预先确定的action code；不读取原始振动或模型权重。
- 552条PHM2010证据记录：DeepSeek V4 Flash完整忠实550/552；Claude Sonnet 4.6为543/552；Qwen3.8-Max为551/552。此为报告对结构化证据的忠实性，不是分类准确率。
- 盲评从552条中按类别抽100条，3名10年以上CNC工程师随机顺序评审，隐藏方法标签和真实磨损类别。五分量表：LLM相对增强规则模板，actionability 4.03 vs 3.82、overall 4.10 vs 3.67、clarity 4.16 vs 3.77、decision confidence 3.92 vs 3.58；Holm校正p<0.001。增强模板已恢复LLM相对基础模板改进的59–77%。
- NASA Ames 146条用于另一套RF诊断器的LLM证据解释验证，不是PHM2010 GRU模型的跨域分类成绩。DeepSeek完整忠实146/146。

## 数据日期、版本与许可
- D478 PHM Society 2010 Challenge：六条刀具记录C1–C6；官方页面称C1/C4/C6为训练、C2/C3/C5为测试；每个压缩记录约800MB。挑战页未明确独立再分发许可证，仅保留官方入口。
- D479 NASA Ames/UC Berkeley Milling：旧数据，原始167 runs、16 cases；本文使用146条有VB标签记录，21条缺VB。六通道AC/DC spindle current、table/spindle vibration、table/spindle AE，250Hz。NASA目录列U.S. Government Works，但源数据由UC Berkeley BEST Lab提供；镜像前需复核原始README/权利说明。
- 论文首发2026-11-25；两套数据均为旧数据，日期不得混同。

## 泄漏与泛化风险
- 主分类先构造N=7重叠序列，再按pass随机80/20划分；相邻窗口可能共享6/7个pass，且来自同一条刀具退化轨迹。作者明确说表3–5测量的是同刀具轨迹内识别；98.38%不代表独立刀具/生产批次泛化。
- 更可信的跨刀具结果是VB阈值leave-one-tool-out 55.91%。
- NASA五折out-of-fold RF证据没有公开完整case/run ID split manifest；不能视为独立工厂泛化。
- 人工盲评仅3名工程师、100份报告；不是生产线前瞻部署或真实工具更换A/B试验。
- VB阈值是数据集内相对等级，不是ISO刀具寿命阈值。

## 复现与处理边界
- 论文提供PHM Society与NASA官方数据入口；本轮未找到完整训练代码、固定split manifest或模型权重。
- PHM数据许可未明确；NASA目录标U.S. Government Works，但仍需核对上游来源说明。
- 本轮未下载、提取、清洗或再分发原始数据；未计算SHA-256。
- 建议按完整刀具/完整run做外层leave-one-tool-out，训练内再按trajectory分组调参；严禁将重叠序列随机拆入train/test。NASA按case/run分组。
