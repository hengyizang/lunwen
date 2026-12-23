# P266 / D477 — SynAM-E：金属增材制造熔池监测的模拟事件相机基准

- 审计日期：2026-12-24（Asia/Shanghai）
- 研究编号：P266
- 数据编号：D477
- 领域：AI × 智能制造 × 增材制造 × 工业视觉
- 准入：纳入（但明确标注为由真实高速视频经物理校准仿真生成的事件流，不是真实事件相机采集）
- 论文状态：arXiv预印本；Zenodo v1数据先于论文预印本公开。不得把论文日期当作数据首发日期。

## 一手标识与时间线

**论文**：Sadoun, Mohamad Yazan; Sharif, Sarah Safura; Liu, Yingtao; Siddique, Zahed; Banad, Yaser. “Event Cameras for Melt-Pool Monitoring in Additive Manufacturing: A Benchmark and a Cross-Machine Transfer Analysis.” arXiv:2610.06973 v1，首次提交2026-10-03。arXiv DOI：10.48550/arXiv.2610.06973。论文全文及补充材料引用的模型、划分、结果与局限均以该版本为准。

**数据**：SynAM-E，Zenodo DOI 10.5281/zenodo.21359607，record v1；Zenodo落地页显示Published 2026-07-14，11.1 GB总文件。页面Technical metadata另显示Created/Modified 2026-08-29；这是元数据时间字段与Published字段并存，不能把Created时间替代Published时间。原始源视频为Melt-Pool-Kinetics，DOI 10.1038/s41597-025-05597-2（这是上游视频语料，不是SynAM-E的首发日期）。

## 数据内容与规模（统计单位必须分开）

- 85个事件数据shards；
- 来自15个公开高速视频source、8个机构；
- 过滤后共3,923,454,180个事件（event records，不是帧数、样本窗口数或独立构建次数）；
- 每个shard包含events.h5与来源manifest；
- Zenodo文件：data.zip 11.1 GB；docs_provenance.zip 441.1 kB；results.zip 1.3 MB；README.md 1.8 kB；LICENSE.txt 247 B；
- 数据通过校准的v2e仿真从真实金属AM高速视频重新渲染，非实体事件相机采集；
- Zenodo标注CC BY 4.0。上游Melt-Pool-Kinetics源视频仍须遵守其自身发布条款；SynAM-E许可不能扩大上游视频权利。

Zenodo记录页列出data.zip MD5 `be00969189afe9c84aff0199480df459`、docs_provenance.zip MD5 `bf8b088f8a9fb562c954217b1cc003bf`、results.zip MD5 `8d27e17574f25b03980ac41f393ac6a7`。这些是发布页MD5，不是本地下载后独立计算的SHA-256。

## 可核验AI实验

论文提供四类baseline：
1. BEC-SVM-AM：事件计数/手工事件特征 + Nystroem近似RBF-SVM；
2. ResNet18-event：ImageNet预训练ResNet18处理event voxel tensor；
3. ViT-MPK：微调ViT-B/16；
4. ConvSNN：SpikingJelly LIF时序模型，包括SEW-ResNet18与93k参数紧凑LIF-ConvSNN。

主要证据：
- 单机source16跨recording热异常检测：event-spatial ResNet18 macro-F1 0.874，dense-frame同骨干0.863；5 seeds。该比较是同源视频的事件仿真与其帧表示，证明表示充分性，不是跨机器或真实DVS迁移。
- 跨来源/机构任务采用source-keyed及leave-one-institution-out评估；论文说明每个headline fold将整个留出机构排除在训练之外。
- 过程类型任务：训练模型0.967，camera-band lookup shortcut baseline 0.443（chance 0.50）；过程类型信号通过该信任测试。
- 材料任务：camera-band lookup 0.833，训练SVM 0.757，最佳训练模型0.799（chance 0.333）。作者明确指出材料类别与相机波段混淆，现有数据不能识别模型是否学到材料本身；不得把材料分类结果描述为可靠跨机构泛化。
- 93k参数LIF-ConvSNN在source-keyed leaderboard的macro-F1为0.879，ResNet18-event ANN参考为0.952；建模推理能耗约低15倍，F1代价0.073。能耗是基于synaptic operations/Horowitz-45nm的模型估算，不是实测芯片功耗。
- 单机源的event-rate信号恢复528.7 Hz振荡，原始帧差分确认527.3 Hz；约380倍更低的传感器读出量是按事件率通道与帧流Nyquist读出需求比较的系统估算。

## 划分、泄漏与复现风险

- 主跨机构任务使用固定source/institution-keyed folds；leave-one-institution-out确保整家机构不进入训练。复现应直接使用Zenodo manifests，不应自行随机拆事件或帧。
- 85 shards分布不均：58/85来自一个50 Hz来源（source6/UFPR）；论文使用fold macro统计而非clip-pooled平均。复现时不得忽略该不均衡。
- 材料标签与camera band在机构层面混淆：每个贡献实验室只通过一种camera band提供一种合金；作者的metadata-only lookup已证明该任务存在严重shortcut。应把该任务标为confounded，而非合格材料跨域基准。
- source11异常任务仅within-shard评估，不可与机构留出结果混为一谈。
- LPBF仅由两个机构贡献，低于论文headline任务要求的三个机构门槛；WAAM记录未纳入85-shard cohort。
- 数据为合成事件流，校准参数、v2e版本与manifest provenance应随官方包保存。真实DVS代理实验发现事件率中位比值0.94，但空间分布KS距离约0.77；论文明确仍需配对真实DVS-AM采集，不能声称sim-to-real已解决。
- 复现依赖补充材料Online Resource 1的S1–S9：datasheet、精确split、baseline实现、训练/硬件细节、物理模型和审计；主论文单独阅读不足以重建全部协议。

## 下载、清洗与再分发状态

本轮没有下载11.1 GB的data.zip，也没有提取/清洗任何事件shard；没有创建数据镜像或声称计算SHA-256。docs_provenance.zip虽仅441.1 kB，但它是文档/来源说明，不是代表性原始事件数据，因此不冒充数据子集。官方原始数据与结果工件入口保留在sources.md。数据许可为CC BY 4.0，后续如镜像须记录署名、版本、文件级SHA-256与上游源视频归属。

## 准入判断

纳入P266/D477：有实际AI模型、定量结果、公开可访问数据、稳定DOI、明确CC BY 4.0、manifest和固定跨机构评估协议。重要限制必须随条目展示：数据是仿真事件流；材料标签与camera band混淆；真实事件相机sim-to-real尚未证明。