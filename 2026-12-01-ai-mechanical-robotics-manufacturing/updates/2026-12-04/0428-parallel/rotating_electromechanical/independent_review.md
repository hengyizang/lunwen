# AI × 机电一体化增量检索报告（上海日期 2026-12-04）

## 结论

本轮建议纳入 **1 组“旧数据 + 新 AI 论文 + 可复现实验包”**。这是历史高质量漏收，不是 2026-12-04 02:45 之后刚发布的记录：原数据首发于 2025-09-04，AI 论文正式发布日期为 2026-11-02，作者复现实验包 v3.0 发布于 2026-10-02。

该组之所以构成真实增量：仓库此前两次只审过数据描述论文，并因“没有实际 AI 基准”暂缓；本轮发现的下游 IEEE Access 论文提供 1,500 个训练—评估单元、明确模型、分组留出协议、指标、逐单元结果和冻结 split，填补了此前缺口。经公开证据确认后再本地核重，主仓库未出现论文 DOI `10.1109/ACCESS.2026.3749177`、标题或 Zenodo 复现 DOI。

## 建议主清单条目

### Sensor-Modality Robustness Under Speed Shift: An Evaluation of the Rotating Electromechanical System Benchmark

- 方向：AI × 机电一体化；旋转机电系统多传感器故障诊断、域偏移与数据泄漏审计。
- 论文：Safa Alsafari, Ayman Yafoz, *IEEE Access*, vol. 14, pp. 169357–169374；正式发布日期 2026-11-02；DOI [`10.1109/ACCESS.2026.3749177`](https://doi.org/10.1109/ACCESS.2026.3749177)；[IEEE Xplore](https://ieeexplore.ieee.org/document/11769921/)；论文 VoR 为 CC BY 4.0（Crossref license URL 指向 CC BY 4.0）。
- 原始数据：*Rotating electromechanical system dataset for condition monitoring*，CORA.RDR DOI [`10.34810/DATA2500`](https://doi.org/10.34810/DATA2500)，数据 CC BY 4.0；数据描述论文 DOI [`10.1038/s41597-026-07224-0`](https://doi.org/10.1038/s41597-026-07224-0)，实际在线发表 2026-04-15（不要把卷期或未来期号当发布日期）。
- 作者复现实验包：Zenodo [`10.5281/zenodo.23105650`](https://doi.org/10.5281/zenodo.23105650)，concept DOI [`10.5281/zenodo.21744981`](https://doi.org/10.5281/zenodo.21744981)，v3.0，2026-10-02，CC BY 4.0。

#### 实际 AI 实验

- 任务：9 类状态/故障诊断；4 个轴速设定（5/15/50/60 Hz）；稳态与瞬态两种工况；传感器为三相定子电流、三轴振动、6 路 RTD 温度（瞬态无 RTD）。
- 模型：5 个经典传感器特征族（电流、振动、温度、电流+振动、电流+振动+温度）配 LightGBM；另用 WDCNN 与 1-D ResNet 两类已发表深度架构作比较。经典模型每个单元 20 次随机超参搜索；主网格为 5 seeds。
- 规模：1,500 个训练—评估单元，其中 465 个经典主网格、400 个深度主网格、635 个消融/控制单元。每个单元都有配置、最优超参、macro-F1、accuracy、逐类 F1、混淆矩阵、计算信息。
- 主指标：macro-F1。已知速度的分组瞬态 P1 中，电流+振动 0.981、振动 0.973，差值约 0.0083；按最终采用的“held-out environment 为推断单位、seed 在 fold 内平均”的 TOST，等价界限 ±0.02，`p=0.049782`，仅略低于 0.05。
- 稳态跨速 P2S：温度 0.603，振动 0.105，电流+振动 0.174，电流+振动+温度 0.465；作者修订控制中的电流+温度为 0.512，仍低于温度单模态。WDCNN/ResNet、阶次归一化、显式速度协变量均未修复振动跨速崩塌。
- 随机稳态 segment split（PSR）把各模态推高到 0.996–0.999；这不是可泛化结果，而是同一次采集被切片后同时进入训练与测试的泄漏/装配会话混淆示范。

#### 数据版本、规模和时间必须分开标注

CORA Dataverse 官方 API 返回的版本时间线：

| 版本 | 发布时间（UTC） | 文件数 | Dataverse 文件字节总和 | 与论文关系 |
|---|---:|---:|---:|---|
| 1.0 | 2025-09-04 09:11:47 | 1,878 | 39,042,122,520 | 数据首次公开 |
| 2.0 | 2026-07-17 08:34:36 | 1,878 | 39,042,122,822 | 作者复现实验包明确记录所用版本 |
| 2.1 | 2026-07-20 12:10:02 | 1,878 | 39,042,122,822 | 文件数/字节与 2.0 相同，属后续小版本 |
| 3.0 | 2026-11-02 12:36:49 | 2,109 | 48,632,069,777（archival） | 当前最新版；论文结果不能自动外推到它 |

v3.0 的 `originalFileSize` 合计为 52,101,225,887 bytes，archival `.tab` 等合计为 48,632,069,777 bytes。v3 没有版本说明；API 显示它大量重新摄取/组织 tabular 文件，因此**不能仅凭文件数与体积增加推断新增了实验测量**。主条目应把“论文实验使用 v2.0”和“当前官方入口是 v3.0”同时写清，重现论文时固定访问 v2.0，而不是默认 latest。

数据实验单位也需避免混淆：描述论文称 36 个 condition×speed 实验单元；每个单元含 1 次稳态采集和 5 次瞬态重复，按实际 acquisition/repetition 计为 216 个采集实例。原论文/数据描述的 1,878 files 指 v1/v2，不是当前 v3 的 2,109 files。

#### 留出划分与泄漏审计

- 冻结 segment 定义共 25,380 个：`stat5` 16,200、`stat10` 8,100、`trans5` 1,080；9 类和 4 个速度均衡。
- P1：瞬态 leave-one-repetition-out，5 folds；每 fold 测试 216 个 5 s segment。
- P2S：稳态 leave-one-speed-out，4 folds；每 fold 测试 2,025 个 10 s segment。
- P2T：瞬态 leave-one-speed-out，4 folds；每 fold 测试 270 个 5 s segment。
- P3：稳态→瞬态及瞬态→稳态两个方向。
- P1R/PSR：随机五折，只用于量化泄漏/混淆差距，不应作为 headline benchmark。
- 预处理/特征提取按 segment 确定性进行；调参内层 holdout 只从训练 fold 形成。不过稳态每个 condition×speed 只有一个 acquisition，任何随机 segment split 都会把同一 acquisition 的近邻片段分到训练/测试；应以速度、重复或工况作为 group。
- 最终论文把 held-out environment（fold）而不是 segment 或 seed 作为统计推断单位，seed 先在 fold 内平均；跨速只有 4 个独立 environment，效能有限。这个推断单位是在主实验之后通过 amendment A(f) 修正的，应保留为透明限制。

#### 可复现性与需要保留的限制

- 复现包含 1,500 个逐单元 JSON、冻结 splits/segments、数据卡、统计表、图、无输出 notebook、完整环境导出和 SHA-256 manifest；分析 notebook 可以不重训而重建表图。
- 作者估计经典部分约 30 CPU-hours，深度部分约 3.4 NVIDIA T4 GPU-hours。深度结果 seed 可控但 cuDNN 与混合精度未固定，**不是 bit-reproducible**；一次独立重跑的汇总差异在 0.011 macro-F1 内。
- 原始数据未随 Zenodo 复现包再分发，需要单独从 CORA 获取。论文复现应使用 v2.0；当前 v3.0 尚无对应重新训练验证。
- “pre-registered”措辞需要降格：Zenodo 官方说明明确承认档案首次创建于 2026-08-01，而主实验在 2026-07-17 至 07-31 已完成，且没有独立时间戳，因此原计划并不能由存档自身证明先于主实验；A(h)–A(k) 等后来 amendment 才有先存档后执行的时间证据。
- 6 个 RTD 的物理位置未记录；温度跨速优势主要来自探头间对比，但不能据此识别具体物理机制。
- 同步起始是假设：温度特征偏移 300 s 时 macro-F1 从 0.603 降至 0.546，超过预设容忍度；部署时不能把同步热过程视作无关因素。
- 数据描述与记录本身存在持续时间/通道/文件缺失等差异，复现包记录了 F1–F7 修正；主清单不应只转录描述论文的概括数字。

## 已实际提取和校验的小型开放材料

目录：`/workspace/scratch/eb8d67226e26/mechatronics_0428/artifacts/`

1. `rotmach-release-v3.zip`
   - 来源：Zenodo record 23105650，作者 Alsafari / Yafoz，CC BY 4.0。
   - 大小：2,373,988 bytes。
   - 官方 MD5：`cb2dc6bbba93706a99cd7c69b92d1238`。
   - 本地 SHA-256：`45a036a0013f11bc2ae094ea10ef0d6b4747831ce1d91c265cf6629fab7af1ef`。
   - 解压后按包内 `MANIFEST.sha256` 校验 1,552/1,552 文件通过。

2. `repro_result_summary.csv`
   - 从复现包 1,500 个状态为 `ok` 的逐单元 JSON 清洗生成；每行一个训练—评估单元，保留方法、协议、fold、seed、train/test 数、macro-F1、accuracy、inner F1、计算耗时和原相对路径；未伪造原始测量。
   - 大小：350,365 bytes，1,500 数据行。
   - SHA-256：`207075b7c7e95fe459939ef7020b0cb62281d338d74d5212908d803e343390d2`。
   - 作为对 CC BY 4.0 复现包的修改/派生，应随归属、源 DOI、许可证和“已扁平化/删去逐类 F1 与混淆矩阵”的变更说明一起交付。

3. `CORA_DATA2500_v3_Readme.txt`
   - 来源：CORA Dataverse v3.0 官方 datafile id 536547，CC BY 4.0。
   - 大小：273,841 bytes。
   - 官方 MD5 与本地一致：`814c9b24a2a26450dfb64abff519d466`。
   - SHA-256：`25bfb9c4871d408ebebd692e066efbd5c91c55c69022e555570cc9e699b669ef`。

## 一手证据入口

- [IEEE Xplore 正式论文](https://ieeexplore.ieee.org/document/11769921/)
- [Crossref DOI 元数据](https://api.crossref.org/works/10.1109/ACCESS.2026.3749177)
- [Zenodo v3.0 复现包](https://zenodo.org/records/23105650)
- [Zenodo 官方 API 元数据](https://zenodo.org/api/records/23105650)
- [CORA Dataverse 数据页](https://dataverse.csuc.cat/dataset.xhtml?persistentId=doi%3A10.34810%2FDATA2500)
- [CORA 当前版本官方 API](https://dataverse.csuc.cat/api/datasets/:persistentId/?persistentId=doi:10.34810/DATA2500)
- [CORA 全版本历史 API](https://dataverse.csuc.cat/api/datasets/:persistentId/versions?persistentId=doi:10.34810/DATA2500)
- [Scientific Data 数据描述论文](https://www.nature.com/articles/s41597-026-07224-0)

## 暂缓候选

- CSTR pilot dataset，Zenodo `10.5281/zenodo.22753597`：公开且小，但未找到实际 AI 模型/基准实验，暂缓。
- Ultrasonic motor sensorless DRL，Zenodo `10.5281/zenodo.20145747` / 论文 `10.1016/j.sna.2026.118114`：有 DRL 论文与处理后数据，但官方记录明确排除原始实验数据、训练日志和权重，主清单的原始数据与可复现门槛不足。
- PMSM fault dataset，Zenodo `10.5281/zenodo.22744390`：受限访问，暂缓。
- Brushed DC servo dataset，Mendeley `10.17632/g28trvywnx.11`（后续已有 v12）：数据开放，但配套 Data in Brief 主要描述数据，未核到合格 AI 基准。
- Hydraulic actuator prognostics dataset，论文 `10.36001/ijphm.2026.v17i1.4337`：有按 actuator/fault 留出失败的有价值结果，但数据/代码官方入口仅指向 GitHub，不符合本轮“GitHub 不作选题或事实源”的证据要求。
- GD-HDD harmonic-drive dataset，论文 `10.1109/TMECH.2026.3699839`：公开入口主要落到 GitHub/Baidu，许可证和可长期核验的数据版本不足，暂缓。

## 本地核重结果

只在上述公开证据闭环后执行本地核重。已有两条记录曾暂缓 Scientific Data 数据描述论文：

- `updates/2026-12-02/2258-shanghai/candidate_review.csv`
- `updates/2026-12-03/0646-shanghai/candidate_review.csv`

未发现 IEEE 新论文 DOI、正式标题或 Zenodo 复现 DOI。建议将本轮作为“此前暂缓项因新 AI 实证论文而升级纳入”，并在核心索引中保留 v2.0 实验版本与 v3.0 当前入口的差别。
