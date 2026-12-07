# D232 / P218 — T-Rex tactile-reactive dexterous manipulation

审计日期：2026-12-08（Asia/Shanghai）

## 结论
正式新增 D232 / P218。T-Rex 有作者项目页、论文全文和可直接访问的 Hugging Face 原始数据卡；公开数据许可为 MIT，配套代码仓库也标 MIT。不是只依据 GitHub 发现：选题和事实来自 arXiv、CoRL/作者项目页及 Hugging Face 数据卡；GitHub 只作为交付后续参考，不作研究证据。

## 数据身份与规模
- 论文：*T-Rex: Tactile-Reactive Dexterous Manipulation*，arXiv:2606.17055 v1，首次提交 2026-06-15；作者实验室项目页标记 CoRL 2026（2026年11月）。
- 数据：Hugging Face `zekaiwang/trex_dataset`；LeRobotDataset v3.0；数据卡记录 5,464 episodes、5,473,459 frames、约50小时（30 fps）、5,370条语言标注轨迹、22种 motor primitives、207个物体；总文件体积约1.53 TB。
- 公开数据页描述50 open-source hours；论文摘要所称100-hour tactile-rich dataset是项目/采集规模口径，不能把100小时说成公开可下载规模。
- 2026-10触觉数据修订：tactile_force 单帧 blackout 用前值填补，并按每个传感器首15个干净静止帧中位数归零；deformation视频同样填补间隙并无损重编码；RGB与raw tactile视频保持逐帧不变。
- 模态：3路RGB；10路raw fingertip tactile视频；10路deformation tactile视频；10指各6轴wrench；58维state/action；30Hz同步。数据以Parquet与视频分文件存储。
- 许可：数据集卡声明 MIT License，版权标注 © 2026 The Regents of the University of California。此处不将数据之外的第三方资产授权扩大解释。
- 官方入口：https://huggingface.co/datasets/zekaiwang/trex_dataset
- 作者项目页：https://tactile-rex.github.io/
- 论文：https://arxiv.org/abs/2606.17055

## 可核验 AI 实验
提出 variable-rate Mixture-of-Transformers（MoT）与 temporal tactile VQ-VAE encoder，面向高频触觉序列和既有VLA策略。
12项真实世界双手灵巧操作任务，覆盖力敏接触、可变形物体和双手协调。每任务每策略16次评估rollouts。T-Rex平均成功率65%；最强基线EgoScale为35%，提高30个百分点。对比还包括ViTacFormer、RDP、Tactile-VLA、π0.5与π0.5+tactile。单项结果见作者项目页。
论文摘要另称比最强基线平均高30%以上；以作者项目页逐任务表中16 rollouts的宏平均为准，不把16次rollout误称为独立训练seed。

## 可复现性与风险
- LeRobotDataset v3.0；30fps；HF卡给出字段形状、时间同步、tactile视频无损编码/解码说明、元数据结构和按episode流式下载方法。
- 官方卡没有核实到固定train/validation/test manifest或跨对象/primitive的标准留出划分。建议以完整episode为最小分割单元；若研究泛化，应另按object、motor primitive、场景/背景留出。不可随机拆帧或相邻窗口。
- 触觉raw/deformation视频是灰度无损H.264（yuvj420p full range），需提取Y/luma平面，不能使用有损转码或错误limited-range转换；tactile_force已在2026-10更新，复现实验应固定该快照。
- 公开数据体量约1.53TB，本轮未下载全量、未镜像或生成数据校验和；官方支持按episode流式取样。由于数据规模巨大，不制作未经逐文件核对的代表性子集。
- 数据首发日期：论文v1于2026-06-15；HF数据卡未独立明确首次上传日。版本字段按LeRobotDataset v3.0记录；2026-10触觉修订另列，不伪造语义版本号。
- arXiv DOI：10.48550/arXiv.2606.17055；未核实独立期刊DOI。项目页列CoRL 2026。

## 去重与交付
本轮先读取远端 datasets.csv / papers.csv / README.md：原有224条数据记录、217条论文记录；未发现T-Rex，故分配D232/P218。TacVerse已存在D48/P45，本轮仅复核，不重复收录。
未下载数据，不上传原始数据副本。只提交审计、来源记录和索引行。
