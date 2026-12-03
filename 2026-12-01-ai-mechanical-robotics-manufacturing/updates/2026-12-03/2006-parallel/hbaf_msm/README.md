# MSM 铣削异常数据 × HBAF 实验候选审计包

## 主清单建议

- **建议收录为“旧数据 + 新 AI 论文”增量**，不要把 2026 年论文日期误写成数据首次公开日期。
- 数据：**Multi-Sensor and MTConnect (MSM) metal milling anomaly dataset**，DOI `10.34740/kaggle/ds/8392825`。
- 新论文：**Bayesian Monitoring of Milling Processes: Experiment-Disjoint Evaluation and Cross-Machine Diagnostics**，DOI `10.3390/a19110915`，出版方页面给出的在线日期为 **2026-10-24**；卷期 `Algorithms 2026, 19(11), 915` 与在线日期一致，不是未来期号误作发布日期。
- 主规模建议同时记录两个不混用的单位：
  1. **完整 MSM 数据集**：3 台 CNC、总记录时长 **8 h 12 min 23 s**，其中切削时长 **4 h 44 min 38 s**；Kaggle v2 下载分发包 `14,203,163,495 bytes`，API 展开的总字节字段为 `40,412,136,430 bytes`。
  2. **论文实际建模子集**：2 台 CNC、56 个实验、**2,512 条有标注 cutting paths**；其中源机 `imi_vmx30ui` 927 条/19 实验，第二台机 `imi_vm20i` 1,585 条/37 实验。
- 许可：Kaggle 官方数据卡和 Scientific Data 数据描述均标明 **CC BY 4.0**。

## 数据版本与时间

- **v1 精确首次公开日：官方现行 API/数据卡未声明，不能猜测。** DOI 元数据只给出年份 `2025`。数据卡缩略图 URL 带有 `2025-10-02` 的生成时间戳，但它不是正式的发布日期字段，因此本包不把它当作 v1 首次公开日。
- **v2：2026-03-13T20:01:40.34Z**。Kaggle 官方 API 的版本说明称，只把 `imi_vm30i` 的设备名拼写更正为 `imi_vmx30ui`，**原始传感数据未改变**。
- 数据描述论文 `10.1038/s41597-026-07255-7`：PubMed/出版方记录为 **2026-04-24**。
- 新 AI 实验论文 `10.3390/a19110915`：出版方页面为 **2026-10-24**。

## 可核对的 AI 实验

任务为 cutting-path 级二分类：原始 `Abnormal` 与 `Tool defect` 合并为 `InterventionRequired=1`，`Normal=0`。每条 cutting path 是建模观测；实验和机器是聚类/独立性单位，原始时间行不是独立训练样本。

论文比较 18 类独立模型家族与 HBAF/融合对照，包括 elastic-net、随机森林、Extra Trees、梯度提升、XGBoost、LightGBM、CatBoost、Gaussian/Quantile NB、TAN/DBN、Tabular ResNet、TabM、FT-Transformer、Causal TCN、InceptionTime 与 PatchTST-style。HBAF 使用校准后的 TabM 和 GaussianNB 专家。

固定分配（本包从 56 个原始 `label.csv` 重新核算一致）：

| 分配 | paths | 实验 | 阳性 paths | 实际角色 |
|---|---:|---:|---:|---|
| training | 563 | 11 | 127 | 嵌套开发与最终拟合 |
| historical validation | 192 | 3 | 64 | 本次 HBAF 拟合未使用 |
| frozen internal | 172 | 5 | 32 | 冻结内部评估 |
| second machine | 1,585 | 37 | 412 | 历史看过的跨机描述性评估 |

开发评估为 5 次重复 × 3 个实验不相交外层折；内部元学习/调参使用组不相交折。清洗、Top-64 互信息选择、插补、编码和缩放均在训练边界内拟合。开发 HBAF 为 MCC `0.6383`、PR-AUC `0.8552`、Brier `0.0773`；冻结内部为 MCC `0.4587`、PR-AUC `0.5820`；跨机为 MCC `0.1040`、PR-AUC `0.2809`。跨机 XGBoost 为 MCC `0.4068`、PR-AUC `0.8138`，论文明确不主张 HBAF 普遍优越。

## 泄漏与复现风险

1. **实验级泄漏已控制**：一个实验只属于一个固定分配；本包的 `audit.py` 再次验证了这一点。
2. **第二台机器不是全新确认集**：作者明确称该域历史上已被检查，因此只能作为描述性跨机评估。
3. **不是严格 source-only domain generalization**：共有通道/模式匹配使用了两台机器的结构元数据，尽管结果依赖转换只在训练数据上拟合。
4. **当前公开代码与最终论文存在对齐缺口**：作者仓库当前主分支明确只主张 563 条训练语料上的开发结果，不声称当前 Internal/External 性能；论文最终冻结表无法只靠当前已提交输出逐项重建。
5. **软件许可证未声明**：作者仓库 README 明确只把 CC BY 4.0 归于捆绑的源数据，不给其他仓库内容分配软件许可证。因此本包不转发作者代码/笔记本，只保留官方入口并附上独立编写的审计脚本。
6. **模型输入范围**：论文仅使用 MTConnect、标签、XML 与可用过程上下文；未使用完整数据集的高频音频、视频和独立传感模态。

## 本包内容

- `source_subset/`：在 CC BY 4.0 下再分发的 56 个 `label.csv` 全集、两台机器 XML、源 `dataset_summary.xlsx`，以及 3 个未经修改的代表性 MTConnect CSV（覆盖正常、异常和刀具缺陷条件）。完整 14.2 GB 下载包保留官方入口。
- `cleaned/path_labels.csv`：把全部 2,512 条 cutting paths 统一成路径级表，并增加固定 split 与二元目标。
- `audit_report.json`：计数、标签、split 和代表传感文件核验结果。
- `SOURCE_FILE_MANIFEST.csv`：原件角色、大小、许可和 SHA-256。
- `SHA256SUMS`：包内文件的最终校验和。
- `audit.py`：可重新生成清洗表、审计报告、清单和校验和。

运行：

```bash
python audit.py
```

## 归属

原始数据作者：Eunseob Kim, Yuseop Sim, Adrian Shuai Li, Mir Imtiaz Mostafiz, Zachary Van Meter, Martin Byung-Guk Jun, Elisa Bertino, Ali Shakouri。原始数据与本包转发的源文件按 CC BY 4.0 使用，必须保留作者、标题、Kaggle DOI 和数据描述 DOI 的归属信息。
