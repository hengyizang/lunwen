# P242 / D251 — Auditing digital-twin acceleration measurements for synthetic-to-real induction-motor diagnosis

审计日期：2026-12-10（Asia/Shanghai）

## 纳入结论

新增 **P242**（2026-09-28 IOP Version of Record）和 **D251**（DT-UOIMSD，Mendeley v1，2026-05-13）。将既有真实数据 **D249 UOEMD-VAFCVS** 关联到P242；D249本身不重复创建。该研究属于AI × 机电一体化/旋转机械诊断，核心贡献是用文件级留出审计数字孪生合成测量向真实电机振动测量的迁移能力。

## 论文与日期

- Taotao Zhao, Zhijian Ji, “Auditing digital-twin acceleration measurements for synthetic-to-real induction motor fault diagnosis”
- *Measurement Science and Technology* 37, 395101 (2026)
- DOI: 10.1088/1361-6501/aea0f5
- IOP Version of Record页面标示 Published 2026-09-28；卷期页面为2026-10-02。作者主页将online日期写为2026-09-01，与出版方日期字段存在口径差异。本索引采用出版方明确的Published 2026-09-28，不把issue date或作者主页日期混为首发。
- 论文使用accepted manuscript与supplementary data；文章PDF首页说明版权/许可状态。未复制论文全文、图表或补充包。

## 原始数据

### D251：DT-UOIMSD（新建）

- 官方入口：https://data.mendeley.com/datasets/7pzg74tpn3/1
- DOI：10.17632/7pzg74tpn3.1；Version 1；发布日期2026-05-13
- CC BY 4.0
- 来源：University of Ottawa test-rig物理数字孪生生成的合成数据，不是真实电机采集。
- 128个CSV文件；8种状态（healthy、rotor unbalance、rotor misalignment、stator winding fault、voltage unbalance、bowed rotor、broken rotor bars、faulty bearings）；4个恒速（15/30/45/60 Hz）；空载/负载两档；每个工况两份synthetic replicate。
- 每文件420,000行、42,000 Hz、10秒；四列：Acc1、Acoustic电压、Acc2、Acc3。论文主迁移实验只用三个加速度通道，不使用麦克风。
- 官方数据卡没有显示压缩包精确字节数，本轮未下载，不虚构容量；文件规模较大，未提取或再分发，未计算本地SHA-256。

### D249：真实UOEMD-VAFCVS（既有条目，关联P242）

- 官方Mendeley v2 DOI 10.17632/msxs4vj48g.2；v2发布2026-02-09，v1发布2023-12-15；CC BY 4.0。
- 8台D396 Marathon三相感应电机，真实台架测量；每文件10秒、42kHz；加速度、麦克风、温度通道。
- P242只用与DT-UOIMSD共有的三个加速度通道，避免将真实域独有的麦克风/温度信息引入源域比较。

## 实际AI实验

### 特征与模型

- 每个1秒窗口、每个加速度通道计算均值、标准差、RMS、偏度、峰度、峰峰值、crest factor、主频、谱质心、五个Welch频带能量；加入log频带能量与通道间RMS/总能量比，形成63维加速度特征。
- Welch PSD：42kHz，n_perseg=4096；频带0–500、500–2000、2000–5000、5000–10000、10000–21000Hz。
- 主分类器：Logistic Regression（lbfgs、class_weight=balanced、max_iter=2000、C=1.0）；目标域LR基线C=0.1。比较nearest-centroid、CORAL、RMS匹配及文件相似度加权。另有小规模1D CNN/STFT-CNN诊断实验，但作者明确其为supporting diagnostic，不是充分调优的深网架构比较。
- 标准化/中位数填补只在允许的训练/支持数据内拟合；测试数据不参与拟合、模型选择、温度缩放或校准。

### Split与实验单位

- balanced-clean协议排除数字孪生grid anomaly（speed code 3 / load code 0），不擅自重标异常文件。
- 合成replicate 01用于训练，replicate 02用于验证；真实UOEMD独立文件用于测试。主零样本表：合成训练56 files / 1,064 one-second windows，合成验证56/1,064，真实测试56/1,064。
- few-shot在七个真实工况cell、五个随机种子上配对比较。每类从一个真实adaptation acquisition取K=1/5/10个重叠窗口；K=5不是五次独立采集，而是同一采集文件中的五个重叠窗口。所有同一原始文件的窗口固定在同一split role；预测先聚合至文件级。
- 因此独立实验单位是原始采集文件（真实设备层面还受8台电机和单一台架限制），不是重叠窗口。该设计比随机窗口拆分可靠，但不是leave-one-motor-out或跨台架泛化。

### 结果

- Zero-shot DT→real：file-level macro-F1 0.087 [0.084, 0.090]；balanced accuracy 0.179；ECE 0.738 [0.732, 0.744]。
- Source + real support weighted LR，K=5：macro-F1 0.234；balanced accuracy 0.267；ECE 0.568。35 paired runs（7 condition cells × 5 seeds）；condition-cell cluster bootstrap macro-F1 CI [0.190, 0.279]。
- 最强target-only baseline是nearest centroid，K=5 macro-F1 0.187。source+support weighted仅高0.047；condition-cell cluster-bootstrap delta CI [-0.016, 0.127]，Wilcoxon p=0.469，win rate 0.57。故不能宣称合成数据对真实校准基线具有稳定显著优势。
- 研究结论是当前DT测量零样本迁移很弱；少量真实支持可改善结果，但提升有限、依赖工况，且没有证明可替代真实采集。

## 可复现性与风险

- 出版方Data Availability声明提供processed audit tables、split manifests、figure outputs及analysis scripts作为supplementary data 1–8；原始CSV/MAT信号、窗口/STFT缓存和大型checkpoint不随补充材料再分发。
- 论文附录给出特征定义、分类器超参数、随机种子11/22/33/44/55、支持权重搜索{5,10,20}及校准流程；复现应固定数据版本与supplementary data DOI。
- D251/D249都CC BY 4.0，但这只覆盖各自数据记录，不意味着论文PDF、补充文件或模型checkpoint采用相同许可。
- 不能把一秒重叠窗口计作独立电机试验；不能把K=5支持窗口写成五次独立真实实验；不能把零样本0.087或few-shot 0.234解释为现场部署表现。
- 这是离线台架、人工故障状态与加速度通道研究，不含在线干扰、长期漂移、未控负载/转速或跨设备实证。

## 本轮处理

- 新增P242、D251；既有D249关联P242。
- 未下载/提取/再分发原始信号；未计算本地SHA-256。
- 未修改任何既有batch目录；未将GitHub内容作为科学证据。
