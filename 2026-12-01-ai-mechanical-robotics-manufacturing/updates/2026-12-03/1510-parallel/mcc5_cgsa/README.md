# MCC5-THU Motor + CGSA：纳入建议

## 决定

**建议有条件纳入 AI × 机电一体化主清单。** 这是 2026 年公开的真实三相异步电机多工况数据，2026-08-21 的 CGSA 预印本在该数据上报告了完整的在线测试时自适应实验、九种方法对比和十次随机试验。它不是 12 月新首发，而是本轮补到的高质量遗漏。

## 数据版本、规模与许可

- 论文实验所引用的数据记录：Mendeley Data `10.17632/6s3dggj9mw.1`，v1，2026-01-06 首次公开，CC BY 4.0。
- 当前 Mendeley 版本：`10.17632/6s3dggj9mw.2`，v2，2026-09-01 发布，CC BY 4.0。CGSA 预印本早于 v2 且引用 Data in Brief/v1；本包未审计 v2 归档内容，论文成绩不得移植到 v2。
- 数据论文：Data in Brief `10.1016/j.dib.2026.112583`，online 2026-02-13；卷 65 / 2026-04 是卷期信息，不冒充首次公开日。
- Mendeley v1 对象约 8.9 GB；数据论文记载 282 条物理台架运行，每条 90 秒，12.8 kHz，2.2 kW 三相异步电机，记录振动、电流、扭矩和键相信号；覆盖 24 类电气、机械和机电复合故障。
- 作者 Hugging Face 镜像不是 Mendeley v1 的逐字节同一包，必须分开记录。固定 revision `897bc5d2504980418249f98e733bfd7f61056186`，页面显示两个 ZIP 合计 12.7 GB、MIT；本轮只对其中 `Motor_speed_circulation.zip`（6,202,740,516 bytes）做 HTTP Range 审计。不能把 HF 的 MIT 自动移植给 Mendeley 的 CC BY 4.0 对象，也不能把 HF 12.7 GB 当成 Mendeley 8.9 GB。

## 实际 AI 实验

论文 `arXiv:2608.21302v1`（Jiaming Liu、Zeyi Liu、Hongshuo Zhao、Pengyu Han、Xiao He；2026-08-21 17:04:01 UTC）提出 Condition-Guided Selective Adaptation：

- 离线：三层 MLP 特征提取器、故障分类器、双分支四层 MLP 连续工况判别器，训练 200 epochs。
- 在线：冻结源模型指导学生模型；batch 256，Adam `5e-4`，FIFO queue 50，残差阈值 0.05、伪标签置信度 0.9。
- 对比：SupCon、Tent-Full、AdaContrast、CoTTA、DPLOT、SURGEON、OAFD、Tri-Training。
- Motor 总平均准确率：CGSA `0.907 ± 0.036`，次优 Tri-Training `0.861 ± 0.021`；电压不平衡三阶段平均 `0.865 ± 0.044`，静态偏心 `0.936 ± 0.032`，轴承滚珠故障 `0.919 ± 0.033`。
- 十次独立随机试验；论文称所有方法使用相同数据分区，初始随机种子 10；硬件为 RTX 5090 与 25 vCPU。

## 划分、实验单位与泄漏审计

- 论文把六通道信号先在**原始数据层**划为互斥 offline train / online test，再分别做 1024 点窗、步长 16，因此重叠窗不会直接跨这两个集合。
- 但论文没有公开逐文件 split manifest、源代码或模型权重，不能独立确认哪些 90 秒运行进入离线/在线集合，也不能逐值重算 0.907。
- 步长 16 意味着相邻窗重叠 `1008/1024 = 98.4375%`；虽然不跨原始集合，在线样本的统计有效单位仍更接近连续运行/工况段，而不是独立窗口。均值±标准差来自算法随机试验，不是十台电机或十次独立物理采集。
- 在线流对每个目标故障按 C1/C2/C3 顺序测试；C1/C2 是未见扭矩，C3 回到训练分布。它支持同一台架的工况迁移，不能解释为跨电机、跨机构或现场泛化。
- 模型在测试流上自适应；这属于预先定义的 OTTA 协议，不是静态盲测。阈值、batch、queue 等超参数又在同两数据集上做敏感性研究，缺少独立确认集。
- HF viewer 因所有 CSV 被错误当作有首行表头而发生 schema cast error；发布 CSV 实际无表头。本轮代表子集保持原始 headerless 形式，避免伪造列名。抽取的首 200 行每行实测为 9 列：第一列从 0 开始且相邻差严格为 `1/12800` 秒，故为时间列；其余八列对应论文所称八个同步信号通道。HF 卡片写“8 columns”是把八个信号通道与实际 CSV 总列数混写。

## 本批实际交付

- `speed_zip_inventory.csv`：固定作者镜像的完整 ZIP 中央目录；277 项，其中 138 个可用 CSV、138 个 AppleDouble `._` 元数据项和一个目录项。
- `bearing_ball_H_20Nm_1000rpm_first200_headerless.csv`：从 `bearing_ball_H_speed_circulation_20Nm_1000rpm_250707143259.csv` 原样抽取前 200 行，9 列、20,604 bytes；不添加表头。
- `range_audit_summary.json`：覆盖范围、成员规模、CRC32、子集大小与 SHA-256。
- `extract_range_subset.py`：HTTP Range 可重复提取脚本；不下载 6.2 GB 整包。

完整 Mendeley/HF 大包均保留官方入口，不镜像。本代表子集来自作者固定 HF 镜像而不是 Mendeley 8.9 GB 对象，归属和许可按 HF 固定 revision 的 MIT 声明；引用研究时仍应同时引用 Mendeley 数据 DOI 和 Data in Brief 文章。
