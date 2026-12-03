# 2026-12-03 23:42（上海）四方向并行增量

本批只以论文全文、出版方/作者项目页、机构数据仓库及其固定版本为事实证据；既有仓库内容只用于核重。纳入 **D132–D135、P118–P122**，并对既有 **D29/P23 LangFabric** 做一项实质纠错。核心索引合并后为 **128 个数据集、122 条研究记录**。

| 方向 | 交付 | 关键实验与边界 |
| --- | --- | --- |
| AI × 机械 | P118 轴承寿命预测 | XJTU-SY/PHM按实体轴承留出，CWRU按记录文件；无代码/固定split，旧原始档案许可不外推 |
| AI × 机电一体化 | D132/P119 断条跨负载诊断 | 先分recording再切窗；插值0.82，但高负载到低负载仅0.22–0.40 |
| AI × 机器人 | D133/P120 APRO | 480个公开仿真评价项；所有config只有结构性`train`，无hidden holdout，R3不是六模型完整矩阵 |
| AI × 机器人 | D134/P121 Neso-18K | 18,249条成功轨迹；Neso-27B/4B为70.6/71.6%，但只有train且成功样本选择偏差明显 |
| AI × 机器人 | D135/P122 Phone+ToF | session holdout、2732项数值校验；同场景同设备，联合位姿使用留出边，属transductive evaluation |
| AI × 智能制造 | D29/P23 LangFabric纠错 | 完整v2包逐条审计发现论文D1–D12映射会错545/590；必须解析TXT语义 |

## 原始数据与代表性覆盖

- `apro/raw/R1-1.parquet.part000`–`part002`：固定HF修订中的完整R1-1 config按字节无损分卷，重组后50项、17,287,374 bytes；另解出1项及双视图。重组文件SHA-256 `9e467a748ea79f3943c74e81ca3f4df9513aa5cce943474840f3db1e3e6f2184`。
- `neso18k/neso18k_first_trajectory_raw.parquet`：官方首分片首条逻辑轨迹，4,312,456 bytes，66个图像引用、70个turn；与源行逐字段round-trip相等。SHA-256 `415670fd4cef110699176bd7b5f26e669163da4f80be6cba2fcf243d3c790623`。完整191分片45.228GB只保留官方入口。
- `langfabric_correction/LangFabric_representative_subset.zip`：覆盖12种缺陷语义与16种正常纹理的68个原文件，4.3MB。SHA-256 `f259a78fe8ed78681ad6e4bb47d940fced5fe0505ab178212be022d15c5af4c3`。完整1.10GB包已按Figshare MD5核验，未重复上传。
- `phone_tof/mva_numeric_reproduction.zip.part000`–`part004`：35.3MB官方数值复现包按字节无损分卷；另保留许可/API/README、训练与评估代码、表格与session/realignment协议代表性子集。9.342GB三采集包留在Zenodo。重组后`verify_tables.py`通过2732项检查，但无checkpoints，故不声称完整模型复跑。
- D132原始电机信号需IEEE DataPort登录，未用非官方镜像替代；P118所用三个旧轴承档案的再分发许可未核清，均只保存证据表和官方入口。

## 重要复现/泄漏提示

- APRO是公开答案/scene的纯模拟器评测，evidence-step是同一item的配对条件，不是额外独立样本。
- Neso-18K若随机逐轨迹拆分，会让同scene/task/initial-state近邻跨集合；且全部为成功rollout，不能用其估计原策略成功率。
- Phone+ToF的1957/1347是同一空间、同一设备的session留出；3304帧联合位姿精化含held-out loop/ICP边。
- LangFabric连续生产数据没有roll/session标识，纹理与缺陷类别支持不对称；类别极不平衡时不能只看accuracy。

`datasets_added.csv`、`papers_added.csv`与`corrections.csv`给出可机器核对的增量；`candidate_review.csv`保留纳入、暂缓、排除和去重结论。运行 `python validate_batch.py` 可直接重验分卷、索引、关键校验和与数值包；`python reassemble_artifacts.py` 可在本地恢复两个原始文件。
