# TacClaw-Infinity / Daimon-Infinity — D231 / P217

审计日期：2026-12-07（Asia/Shanghai）

## 收录决定

- D231：收录公开的 TacClaw-Infinity / Daimon-Infinity 视觉—触觉—语言—动作示教数据入口。
- P217：收录配套论文 arXiv:2610.20320 v1。
- 这是本主清单此前未登记的独立数据/论文条目；核对现有 datasets.csv 与 papers.csv 未发现 TacClaw、Daimon-Infinity 或 2610.20320。
- 数据集与论文首发日期分开：Hugging Face 数据卡记载 Daimon-Infinity 于 2026-04-15 发布；论文于 2026-10-14 首次提交 arXiv。数据版本未提供语义化版本号，本轮只记录平台当前快照日期，不臆造版本号。

## 数据规模与边界

- 作者论文所述完整项目规模：10,000+ 小时、1,000,000+ episodes、1,000+ task types、1,000,000,000+ frames、200+ devices、20+ organizations、50+ locations。
- 公开数据卡明确称当前开放首批约 1,000 小时；同一数据卡统计段称约 1,209 小时。故主清单以“首批约1,000小时；数据卡统计约1,209小时”描述当前公开规模，不把论文完整项目规模误写成已全部开放。
- 数据为多模态 Parquet、MP4/MOV、音频与元数据；包含视觉、触觉（deformation/shear/depth）、位姿/状态、动作和语言标签。数据卡给出 30 FPS 对齐建议、uint16 触觉解码要求，并要求将占位值 9930 掩码。
- 数据许可：CC BY-NC-SA 4.0。仅非商业使用并须相同方式共享；不把它当作可无条件商用数据。
- 官方入口公开可访问，但本轮未下载大规模数据或重分发任何数据文件。官方卡提供单episode样例入口；本轮未实际提取样例，因此不声称已生成子集或校验和。

## 实际 AI 实验核验

论文使用两类策略：π₀.₅ 与 StarVLA；每个任务各使用 1,600 个训练 episodes，训练五个 epoch，检查 epoch 3/4/5 checkpoint；π₀.₅ 使用8张A100，StarVLA使用4张A100，batch size 64。三个双臂长时程任务为 cup stacking、bottle sorting、vase wiping；跨 Tianji、RealMan、DM-Sparky 三种机器人形态部署，不收集目标机器人专属示教。每任务报告50次评估试验。

- π₀.₅ 加触觉输入的三形态平均成功率 74.0%，不加触觉 50.0%。
- StarVLA 加触觉平均 72.7%，不加触觉 46.0%。
- 触觉增益主要出现在 bottle sorting 和 vase wiping。
- 接触阶段分割实验：137条人工标注示教，15条双臂示教留作测试；按双臂拆为30条 per-arm test sequences。提出方法 F1@25=63.9±0.7、Edit=67.3±2.0、Acc=70.4±0.9、contact F1@25=54.3±0.6，比较 MS-TCN++、FACT、LTContext、无触觉 ASFormer。

## 划分、泄漏和复现风险

- 论文给出接触分割的 held-out sequence 数量，但大规模公开示教集的统一 train/validation/test manifest 与 episode-level 固定 split 未能在公开数据卡中核实。
- 机器人策略实验每任务 1,600 个训练 episode；50 trials/task 是真机评估次数。不要把它们误解为大规模数据集整体固定的官方 train/test split。
- 复现必须按完整 episode、任务/场景、采集地点/操作者分组；禁止帧级随机拆分，避免同一连续演示、同一对象或同一场景泄漏。
- 机器人跨形态评估的任务与机器人列表已公开，但数据采集地点/操作者与真机评估场景的严格独立关系仍需进一步确认。
- 公开语义描述约83%人工抽样通过；其余描述仍可能存在动作/物体标注错误。
- 空间mask覆盖率98.5%只表示标注窗口内生成mask的帧覆盖，不等同于mask准确率。
- π₀.₅/StarVLA训练使用公开默认超参数，最佳checkpoint从epoch 3/4/5中选取；需要进一步固定训练代码commit、权重版本和全部随机种子才能严格复现。
- 论文没有独立出版 DOI；引用 arXiv:2610.20320 v1，不把 arXiv DOI 当作期刊 DOI。

## 数据处理

未下载原始大包，未提取样例，未清洗或再分发子集；无校验和可报告。官方数据卡许可允许非商业且相同方式共享，但这不自动授权第三方上游素材（如数据内外部资产）的超出许可再分发。当前只保留官方入口。

## 证据

见同目录 sources.md。
