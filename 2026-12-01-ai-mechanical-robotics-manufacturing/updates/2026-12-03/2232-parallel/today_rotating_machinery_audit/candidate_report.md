# 2026-12-03 出版方全文查漏与复核

审计日期：2026-12-03（Asia/Shanghai）
范围：AI × 机械 / 机电一体化；仅用出版方、数据机构和原始数据发布页作为事实依据。本地工作区只在候选形成后用于 DOI/题名核重；两篇均未检出既有重复。

## 结论

| 建议 | 论文 | DOI | 首次公开日 | 数据可访问性 | 复现等级 |
|---|---|---|---|---|---|
| **纳入主清单（P-only，优先）** | Dynamic Self-Training for Rotating Machinery Fault Diagnosis with Limited Labels: Pseudo-Label Quality and Generalization to Held-Out Records | `10.3390/pr14233921` | 2026-12-03 | Paderborn 轴承原始数据公开；齿轮箱准备后信号仅作者索取 | 高（补充包含代码、划分、逐 seed 预测和伪标签记录），但齿轮数据不完全公开 |
| **纳入主清单（P-only，次优）** | Rotor Fault Diagnosis Using ResNet1D–Transformer Feature Fusion | `10.3390/machines14121445` | 2026-12-03 | MaFaulDa、CWRU 原始数据公开 | 中（协议较完整；未发现代码、权重、精确划分清单） |

两者都不是“2027 卷期预出版”或未来卷期误判：出版方均明确标记 **Published: 3 December 2026**，卷期分别为 Processes 2026, 14(23), 3921 和 Machines 2026, 14(12), 1445。

---

## P1 — Dynamic Self-Training ... Held-Out Records

### 证据入口与时间线

- 出版方全文：https://www.mdpi.com/2227-9717/14/23/3921
- DOI：https://doi.org/10.3390/pr14233921
- 补充材料入口（出版方全文直接链接）：https://www.mdpi.com/article/10.3390/pr14233921/s1
- 出版方页面记录：Received 2026-10-18；Revised 2026-11-23；Accepted 2026-11-27；**Published 2026-12-03**。
- 文章许可：CC BY（出版方页面版权栏）。

### 实际 AI 实验与证据

- 任务：少标注振动故障分类与伪标签质量审计；方法为 QADST，一维 CNN 共享编码器 + 多类 softmax 头 + `C` 个 one-vs-rest sigmoid 头；伪标签须满足“唯一二元头过阈值且与多类头一致”，每类每轮最多接纳 10 个。
- 对照：supervised CNN、Mean Teacher、FixMatch、FlexMatch、AllMatch；六种方法使用相同一维编码器和更新预算。主结果使用十个 paired seeds（101–110），固定测试分区，报告均值、样本标准差与 Holm 校正的成对符号置换检验。
- 5% 标注（每类 17 个窗）：
  - 轴承伪标签接纳精度 96.0%，覆盖初始无标签池 4.9%；QADST 在整记录留出上的准确率 90.33%。FixMatch 93.09%，监督 CNN 91.65%，故不能声称 QADST 为最优诊断器。
  - 齿轮伪标签接纳精度 93.4%，覆盖 3.9%；整 speed–load 记录留出准确率 37.58%，监督 CNN 37.67%，Mean Teacher 40.70%。高接纳精度并未带来强跨工况分类。
  - 517 个齿轮接纳标签中 512 个落在健康或最深裂纹 C3，仅 5 个落在中间裂纹 C1/C2；留出条件中 C1 recall 22.7%，C2 recall 11.5%。这是重要失败结果，应原样保留。
- 窗级随机留出与记录级留出的差值：齿轮 5% 标注时 52.57% vs 37.58%（+14.99 pp）；40% 标注时 55.25% vs 34.73%（+20.52 pp）。论文直接展示窗级随机划分如何高估跨工况性能。

### 数据、规模、单位和留出

#### Paderborn KAt 轴承数据（旧数据，配 2026 新论文）

- 官方入口：https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter
- 官方下载说明：https://mb.uni-paderborn.de/kat/forschung/bearing-datacenter/data-sets-and-download
- 数据集原始公开论文 DOI：`10.36001/phme.2016.v3i1.1577`；官方出版页：https://papers.phmsociety.org/index.php/phme/article/view/1577
- 数据版本时间：原始数据随 2016 基准论文公开；本篇论文访问日期 2026-11-26。官方页面未给语义版本号，记录为“unversioned official download, accessed 2026-11-26”，不能写成 2026 新数据。
- 官方整体规模：32 个 6203 轴承实验（26 损伤、6 健康），4 个工况，每个工况每轴承 20 段、每段 4 s；含振动、电机电流、转速、扭矩、径向载荷、温度。
- 本文使用子集：8 个状态（每状态对应同一物理 specimen），工况 N09_M07_F10 = 900 rpm、0.7 N·m、1000 N；原 64 kHz 振动通道每 5 点取 1 点得到 12.8 kHz。每 specimen 取 10 个 record，每 record 前 50 个连续且不重叠的 1024 点窗口；即每类 500 窗。
- 70:30 记录级留出：每类 record 2、5、10 为测试，其余 7 个训练；每类 350 train + 150 test windows。所有 50 个同 record 窗保持同侧。
- 许可：**CC BY-NC 4.0**，非商业学术使用允许、须署名；商业使用需联系作者。文章本身的 CC BY 不能覆盖原始数据的 BY-NC 限制。

#### 齿轮箱数据（旧实验，配 2026 新论文）

- 原实验论文：Liu et al., *Measurement Science and Technology* 29 (2018) 055103，DOI `10.1088/1361-6501/aaaca6`。
- 本文使用：健康、1/4、1/2、3/4 裂纹深度四状态；5 个转速（300–1500 rpm，步长 300）× 2 个负载（2、4 N·m）；水平驱动端加速度 5 kHz。每 speed–load–state record 取 50 个连续、无重叠的 1000 点窗，四状态总计 2000 窗。
- 记录级测试条件：300 rpm/4 N·m、900 rpm/2 N·m、1500 rpm/4 N·m；其余 7 个 speed–load 对训练。每类 350 train + 150 test windows。
- **关键缺口**：Data Availability 明确说准备后的 gearbox signals 仅可向通讯作者索取；不是公开原始下载。因此本条只能以公开 KAt 轴承数据支撑“可访问原始数据”，齿轮结果须标为 `raw data on request`，不可声称端到端公开复现。

### 泄漏、实验单位与外推边界

- 记录先留出再切窗；论文还对 float32 信号行做哈希，确认训练/测试窗口不同。不存在同 record 跨集合的直接窗重叠泄漏。
- 论文另做 window-random 对照，明确同 record 的窗会跨集合；该结果仅用于展示泄漏/相关性效应，不能作为泛化主结果。
- **轴承实验单位风险**：每个状态只有一个 specimen，训练与测试虽是不同 recording，但同一 specimen 同一工况；故模型可能学习 specimen-specific pattern，不能解释为跨轴承/跨设备泛化。
- **齿轮实验单位风险**：留出的是同一 rig 的 speed–load 组合，且每个测试 speed 在另一 load 上见过；同一传感器安装贯穿训练测试。可称同机跨组合，不可称跨机泛化。
- 训练分区的均值/标准差统一标准化所有窗，未使用测试统计，做法合理。

### 可复现性

- 出版方明确声明 Supplementary File S1 含：训练代码、预处理与划分说明、每 seed 预测、二元混淆计数、接纳窗索引与标签、运行时间、表格复现脚本。
- 软件/硬件：PyTorch 2.6.0、CUDA 12.4、RTX 4090；QADST 轴承 1.17 ± 0.08 s，齿轮 1.12 s；模型参数约 61.6k/60.8k（训练）并在推理移除辅助头。
- 浏览器中补充下载入口被客户端阻止，故本审计未重新下载/执行补充包，也未生成其内容校验和；必须写成“出版方声明有补充包，尚未在本轮执行复现”。

### 纳入措辞建议

> 2026-12-03 新论文，旧 KAt/齿轮数据。其贡献不是在两个数据集上全面 SOTA，而是把伪标签接纳精度、覆盖、按严重度分布与记录级泛化同时审计，并公开逐 seed 复现材料。KAt 原始数据公开且 CC BY-NC 4.0；齿轮准备后信号仅作者索取，故齿轮部分为部分可复现。

---

## P2 — Rotor Fault Diagnosis Using ResNet1D–Transformer Feature Fusion

### 证据入口与时间线

- 出版方全文：https://www.mdpi.com/2075-1702/14/12/1445
- DOI：https://doi.org/10.3390/machines14121445
- 出版方页面明确 **Published 2026-12-03**；Machines 2026, 14(12), 1445。文章 28 页、CC BY。
- 这只是新论文；所用 MaFaulDa 与 CWRU 均为旧公开数据，必须与论文首次公开日分开标注。

### 实际 AI 实验与证据

- 模型：ResNet1D 局部分支 + K/V 压缩 Transformer 全局分支 + FiLM 式门控残差融合 + 共享双路径分类器；3.3664 M 参数。
- 常规四类 MaFaulDa：99.34 ± 0.05%；Only-CNN 99.22%，绝对增益仅 0.12 pp，且全模型 10.77 ms/window、Only-CNN 7.00 ms/window（RTX 3050 Ti、FP32、batch=1）。
- clean-train/noisy-test：15 dB 76.72 ± 1.67%，10 dB 63.86 ± 8.82%；Only-CNN 对应 71.03%、58.75%，direct-add 73.07%、55.80%。匹配噪声训练/测试的 98.34%、95.93%不能与真正分布移位混称鲁棒性。
- 记录级五折 CV：96.26 ± 0.42%，macro-F1 96.24 ± 0.43%；相对 Only-CNN 仅 +0.140 pp，95% CI [−0.401, 0.650]，`p=0.6231`，未显著。
- 跨速：train `[15,25] ∪ [35,45]` Hz，test `(25,35)` Hz，mean accuracy 89.12 ± 1.30%；Unbalance recall 60.06%，约 38.39% 误判 Normal。
- 十类 MaFaulDa：99.24 ± 0.21%；CWRU：83.44 ± 8.65%；未见严重度：77.78 ± 1.48%，macro-F1 65.85 ± 1.78%。这些较弱结果应保留，不能只报 99% 常规准确率。

### 数据、规模、版本和许可

#### MaFaulDa（旧数据）

- 官方入口：https://www02.smt.ufrj.br/~offshore/mfs/page_01.html
- 官方规模：1951 条多变量时间序列、6 大状态；每条 5 s × 50 kHz = 250,000 行，8 列（转速计、6 个加速度通道、麦克风）；整库约 13.0 GB。分项：Normal 49、imbalance 333、horizontal misalignment 197、vertical misalignment 301、underhang bearing 558、overhang bearing 513。
- 本文常规四类使用第二列（underhang axial accelerometer），normal / 6 g imbalance / 0.50 mm horizontal / 0.51 mm vertical；文件先分 70/10/20（seed 42），再在各集合内独立 Z-score 并用 1024 点窗、stride 512（50% overlap）。每类 7305 窗；test 每类 1461 窗。
- 版本：官方页面未给语义版本；论文标记访问 2026-10-14。记录为“unversioned official download, accessed 2026-10-14”。
- 许可：官方数据页公开下载，但页面未见标准数据许可或明确再分发条款。**许可字段应写 `not stated on official data page`；不得因文章 CC BY 而把原始数据标成 CC BY，亦不应再分发子集。**

#### CWRU Bearing Data Center（旧数据）

- 官方入口：https://engineering.case.edu/bearingdatacenter/welcome
- 官方下载说明：https://engineering.case.edu/bearingdatacenter/download-data-file
- 官方说明：正常/故障轴承，Matlab 文件；drive-end 有 12 kHz 和 48 kHz 数据，fan-end 为 12 kHz；故障直径 0.007–0.040 inch，负载 0–3 hp。
- 本文 protocol：正常 48 kHz 信号重采样到 12 kHz；文件级 26 train / 4 validation / 10 test；1024 点、stride 512，得到 6153 / 829 / 2364 窗；同一文件不跨集合。
- 版本/许可：官方入口未给语义版本，数据页面也未见标准再分发许可。字段写 `unversioned; licence not stated on official page`，不再分发。

### 泄漏与实验单位

- 论文明确先按原始 acquisition record 分 train/val/test，再规范化和切窗；同 record 的重叠窗不跨集合，避免最常见的窗级直接泄漏。
- 但每个文件用自身完整信号的均值/标准差做 Z-score。对于离线整记录分类可接受；若目标是流式/早期预警，则测试 record 的全段统计包含“未来样本”，需要单独标为部署时序泄漏风险。
- 50% overlap 仍使**集合内部**窗强相关；窗口级样本数不是独立实验单位。主实验单位应记为 acquisition record，CV 也按 record。
- 跨速只是同一实验台内速度域留出；不能外推为跨机或现场部署。
- CWRU 的高方差（83.44 ± 8.65%）说明对 seed/文件分区敏感；没有公开具体文件清单时难以精确复核。

### 可复现性边界

- 论文提供 PyTorch `1.12.0+cu113`、AdamW、batch 256、最多 50 epochs、LR/weight decay、warmup、EMA、早停、seeds 43–47，以及主要模型尺寸和训练协议。
- 比较方法并非统一优化器，MSCNN-LSTM 还省略原方法注意力模块；作者已明确不是严格受控同优化器比较。
- 出版方 Data Availability 只链接 MaFaulDa 和 CWRU；页面未发现代码仓库、权重、精确 record/file 列表或可执行划分 manifest。故只能评为“协议级可复现”，不能称 exact reproduction package。

### 纳入措辞建议

> 2026-12-03 新论文，旧 MaFaulDa/CWRU 数据。论文的实质增量是把常规、clean→noise、跨速、记录级 CV、十类、第二数据集和未见严重度放在同一模型下评估；常规任务对 Only-CNN 的提升很小且不显著，跨域结果明显较低。数据公开可下载，但两个官方数据页均未见标准再分发许可；不随交付复制原始数据。

---

## 再分发与提取决定

本轮**未复制任何原始数据或代表性子集**：

1. KAt 数据是 CC BY-NC 4.0，虽允许非商业学术使用，但本轮仅做出版方审计，未必要复制；若未来提取，应保留 BY-NC、作者/机构和官方链接，并记录所选 `.mat` 文件清单与校验和。
2. 齿轮箱准备后信号仅作者索取，不能公开再分发。
3. MaFaulDa 与 CWRU 官方数据页未见标准再分发许可，故只保留官方入口。
4. 两篇文章正文为 CC BY，但文章许可不能覆盖第三方原始数据。

## 主索引字段建议

- `first_public_date`: `2026-12-03`
- `issue_assignment`: `Processes 14(23):3921` / `Machines 14(12):1445`
- `data_age`: `old public dataset + new 2026 paper`
- `unit_of_split`: `acquisition record`（P1 bearing 同 specimen；P1 gear 同 rig speed–load；P2 acquisition file/record）
- `redistribution`: `no`（本轮）
- `licence`: P1 article `CC BY`; KAt data `CC BY-NC 4.0`; gearbox signal `on request`; P2 article `CC BY`; MaFaulDa/CWRU data `not stated on official page`
- `leakage_note`: P1 window-random 仅反例；bearing 同 specimen 风险。P2 filewise Z-score 使用整份测试记录统计，离线可接受、流式需谨慎；内部 50% overlap 不代表独立样本。
