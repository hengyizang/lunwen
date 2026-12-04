# 2026-12-04 08:13（上海）四方向并行增量

本批新增6个核心数据/研究工件（D163–D168）和6条研究记录（P157–P162），并实质修正D141、D161、P155、P156。检索选题只依据出版方、作者/机构发布页、学术全文和数据平台；GitHub及既有本地文件只用于核重、交付和写入验证。

## 新增

- **D163/P157 GeoPINONet（机械）**：正式CMAME论文与CC BY Zenodo数据闭环。完整保存并解出483,346-byte官方结果包；验证单位是未见几何，物理单位恢复所需geometry-specific scale未隐藏。
- **D164/P158 CONFORM-MV（智能制造）**：Springer正式论文、固定Zenodo v2和Real-IAD原始入口齐全。实际下载15.9MB归档，保留关键官方文件及audiojack全部763个测试物理样本的五视角分数。
- **D165/P159 SMART-Data（机器人）**：固定2.03TB数据revision与9.69GB模型revision；百万合成轨迹、两套仿真基准和3平台真机实验闭环。仅保存官方metadata/manifest，避免复制许可链未逐资产说明的大体量媒体。
- **D166/P160 液压单传感器损失研究工件（机电）**：完整保存4.0MB CC BY档案、冻结split和验证结果。P160明确标为research artifact而非期刊论文；robust k8开发优势未在294-cycle reserved test复现。
- **D167/P161 HandUMI（机器人）**：固定raw/PiPER数据和ACT/pi0.5权重四个revision；562条机器人无关示范训练的ACT/π0.5在PiPER真机分别12/20和7/20。episode holdout可共享session及单任务人工判定限制单列。
- **D168/P162 DLR Turbofan Sensor-FDI-Bench（机电）**：旧v1.1数据配2026-10新论文附录实验；按engine严格隔离，实际保存28个单故障族各一条完整test-engine轨迹。主检出率仅36.9%，83.3%误差去除只对应已报警active rows。

## 修正

- D141固定到`6aeffbc…`：12,767 files、2,358,221,346,693 logical tree bytes、3,647个目标MP4；episode/frame语义数不变。
- D161主规模只保留论文855与官方MANIFEST_OF_RECORD指定的1,115；1,161降为未声明替代视图。
- P155/P156均仅有arXiv v1，清空伪重复revision date；P155补充系统仍使用tactile-assisted controller/guards。

## 实验单位与泄漏边界

| 条目 | 主评估单位 | 划分/重复 | 关键风险 |
|---|---|---|---|
| GeoPINONet | geometry × canonical load FEM solution | 64 train / 12 interpolation / 4 near-boundary per family | 同拓扑族；物理尺度非零样本 |
| CONFORM-MV | physical sample（5 views together） | seed 42 headline；100 resplits 1000–1099 | exchangeability、category drift、calibration contamination |
| SMART | trajectory；真机trial | 仅train预训练；12 tasks×15 trials/policy | 每任务500条合成示范，非unseen-task zero-shot |
| Hydraulic artifact | working cycle | 1604/307/294；四标签tuple不跨split | 单台架，tuple不是设备/批次，计算mask非实体失效 |
| HandUMI | episode；真实robot rollout | 90/10 episode split seed42；20 trials/model | holdout可同session；单任务、初态不配对、人工成功判定 |
| Turbofan FDI | engine trajectory | DS02 140 train/30 val；DS03 84 test engines | 同合成器seen-family；clean truth禁止作输入；重构仅已报警active rows |

## 文件

- `datasets_added.csv` / `papers_added.csv`：六项新增。
- `datasets_corrected.csv` / `papers_corrected.csv`：四项核心修正快照。
- 各子目录：固定平台元数据、原始/代表性工件、清洗表、来源说明和文件库存。
- `candidate_review.csv`：未达许可、公开数据或AI实验门槛的候选及原因。
- `validate_batch.py`：ID、计数、校验和、固定revision和关键实验单位断言。
