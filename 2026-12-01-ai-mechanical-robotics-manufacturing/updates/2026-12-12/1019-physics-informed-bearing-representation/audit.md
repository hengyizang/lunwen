# P262 审计记录 — 2026-12-12 10:19（Asia/Shanghai）

## 结论
新增论文 P262；不新增数据集编号。研究符合“有实际AI实验+可访问官方原始数据入口”的论文收录门槛，但不是全数据可再分发资源。不得把论文CC BY 4.0误当作所有上游信号文件的许可。

## 论文身份与时间
- Weiwei Zhang, Can Yang, “Effectiveness of Physics-Informed Representations and Sample Relation Modeling in Few-Label Machinery Fault Diagnosis”
- Sensors 2026, 26(23), 7643
- DOI: 10.3390/s26237643
- 出版方页面首次在线日期：2026-12-03
- 官方全文：https://www.mdpi.com/1424-8220/26/23/7643
- 补充材料：https://www.mdpi.com/article/10.3390/s26237643/s1
- 文章许可：CC BY 4.0（仅论文内容）。

## AI实验核验
- 表征：4阶零相位Butterworth带通→Hilbert包络→包络谱→按轴转速转成order→插值到0–20阶、256 bins并L2归一化。
- 分类器：固定1D residual network + global average pooling + linear softmax；PU三分类（健康/外圈/内圈），CWRU固定二分类，MFPT三分类。
- 半监督：EMA teacher对弱增强样本生成高置信伪标签，监督强增强；候选跨样本关系仅在可靠性条件通过后启用。
- PU：每split 12训练轴承（每类4只标注+无标签bearing）、5验证、5测试；每类标注预算按“bearing”计，不是窗口数。先按机械实例划分，再做65,536-sample非重叠窗口。
- PU主要表征实验：时域Macro-F1 0.5241±0.1662；envelope-order 0.7693±0.1886；差值+0.2453；25 runs/representation。
- 冻结checkpoint PU回顾性holdout：+0.2418 Macro-F1，21胜、4平、0负；应标为回顾性within-study holdout check，不是独立外部验证。
- CWRU：15 runs，+0.2990；MFPT：15 runs，-0.0523。两者为全标签边界实验，不等同于PU少标签设置。
- 候选关系没有额外增益；shuffled relations使PU Macro-F1下降0.1086；unseen-machine relation prediction ROC-AUC 0.6577。
- JNU四个跨速度转移、SEU双向复合条件转移报告balanced accuracy，属于外部表示评估，不是同一PU少标签协议。

## 数据、时间、规模、许可
- Paderborn University (PU)：作者数据声明链接官方DataCenter。官方页面许可CC BY-NC 4.0；可下载但仅非商业再利用，需署名。论文实验使用32个6203轴承资源中的按实例分组子集；论文主实验每split的物理bearing单位已列明。
- CWRU：官方Bearing Data Center下载页可访问；本轮未确认一个明确、独立的CC再分发许可，保留官方入口，不镜像。
- MFPT：论文声明原始入口为https://www.mfpt.org/fault-data-sets/，当前重定向至MFPT Society信息页；可访问性与具体文件许可需进一步核验。
- JNU/SEU：论文声明列出GitHub镜像，本轮按用户要求不将GitHub作为选题/事实证据来源，不据此认定许可或镜像数据。
- 因多源许可不统一，不建立单一数据集编号，不打包再分发。

## 数据泄漏与复现风险
- 正面：PU按bearing instance先划分再切窗；非重叠65,536样本窗；标准化/频带/超参数/停止条件仅训练与验证确定；测试checkpoint在选择后只评估一次。
- 限制：PU各split可共享运行工况，因此不能称为condition-held-out；CWRU/MFPT仅原始记录互斥，缺少独立bearing ID时不能称为跨物理bearing泛化。
- 频带选择筛选过多个频段与窗口长度；作者补充材料披露筛选过程。固定5–10kHz跨CWRU/MFPT的表现不代表通用最优。
- 作者公开补充材料，但未见完整训练代码与固定split manifest；本轮未实际下载数据或运行模型。
- 本轮未提取、清洗、镜像原始文件；未计算SHA-256。

## 收录决定
P262进入论文主索引；D索引不变。P247（LLM规则验证轴承诊断）已存在且已记录Zenodo v1.3，不重复新增。Mendeley DC servo motor Dataset v9虽CC BY 4.0、2026-09-06发布，但目前没有绑定该版本的已验证AI训练/测试论文，暂不新增D编号。TouchAtlas仍未核实独立数据许可与ModelScope固定版本，继续保留候选。


## 补充核验：DC Servo Motor 数据版本更正（2026-12-12 10:19）
此前候选筛选曾看到v9页面，但进一步检索确认最新页面为 **v13**：DOI 10.17632/g28trvywnx.13，发布日期2026-10-12，CC BY 4.0。官方记录描述3PI12.06、四种传感器模态、8种条件、98个condition×speed operating points；每个点各传感器依次采集，并非同步，也不是独立重复。总计385个measurement files；质量目录提供SHA-256校验和与读取脚本。一个current文件不完整、7个低速spot测量文件缺失。官方页面：https://data.mendeley.com/datasets/g28trvywnx/13 。尽管数据可访问且CC BY 4.0，本轮仍未找到已绑定v13的实际AI训练/测试论文与评估指标，因此不新增D编号，不将Data Descriptor或用途建议冒充AI实验；未下载、未清洗、未重新计算哈希。
