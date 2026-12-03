# D38 实质复核修正：混流装配交付风险 GNN

本包不是新数据集条目，而是对已交付 D38 的实质复核升级。既有交付写明“archive bytes were not obtained / 未校验 ZIP 内部逐行预测”；本次从发布方原始下载端点实际取得完整 ZIP，核对发布方 SHA-256、ZIP CRC、内部文件清单、划分清单、逐配置指标及汇总重算。不要再新增一个数据集 ID。

## 可核对身份与时间

- 标题：*Code and instances for: Predicting delivery risk in mixed-model assembly lines with shared workers and tools: a graph neural network approach*
- 作者：Mattia Gianassi、Davide Paolini、Leonardo Leoni、Filippo De Carlo、Mario Tucci
- 发布方记录：[Mendeley Data v1](https://data.mendeley.com/datasets/cfjzswfv8j/1)
- 数据 DOI：[10.17632/cfjzswfv8j.1](https://doi.org/10.17632/cfjzswfv8j.1)
- 首次公开 / 当前版本：2026-11-17 / v1
- 发布方文件 API：`https://data.mendeley.com/public-api/datasets/cfjzswfv8j/files?folder_id=root&version=1&%24start=0&%24limit=1000`
- 原始 ZIP：82,546,277 bytes；发布方与本地实测 SHA-256 均为 `ae9b4573093994d36ceafb7ff1fbee28bca6e14aae774242adb7c355c762727c`；99 个文件；CRC 全部通过。
- 目前只核实到数据 DOI，未核实到同名论文的出版方 DOI/正式在线发表日期；不要把数据发布日期当作论文发布日期，也不要据此新增论文行。

## 实际 AI 实验

任务是在共享工人、工具和工位的按单生产混流装配车间中，对每个订单预测交付周期中位数、90 分位数及最差 10% 的平均周期。方法以排队估计为先验，用异构 GNN 连接订单、工序、工位和资源池，再做保形校准与困难配置的选择性离散事件仿真。公开结果比较 26 个方法标签，包括 ridge、分位数梯度提升、表格 MLP、确定性/排队近似、4/8/16/32 次低预算仿真和多个 GNN 变体。

规模单位必须写清：300 个基础车间家族生成 2,389 个“配置”，不是 2,389 条订单。每个配置含 30–120 个订单；三个独立仿真流分别为 96 次训练运行、128 次评估运行、最多 32 次基准/回退运行。完整合成输入约 220 MB，未随 ZIP 分发，但由 `seed: 2026` 和 `scripts/generate_dataset.py` 重建；公开 ZIP 含代码、配置、预测、逐配置指标、模型权重和统计检验。

选取公开汇总中的核心可复核数值（`pinball90` 越低越好）：

| 场景 | 测试配置 | GNN | 表格 MLP | 分位数提升 | 8 次 DES | 16 次 DES |
|---|---:|---:|---:|---:|---:|---:|
| interpolation | 476 | 0.5770 | 0.6021 | 0.5908 | 0.6142 | 0.5660 |
| structural OOD | 336 | 0.5505 | 0.5706 | 0.5613 | 0.5754 | 0.5314 |
| size OOD | 1,120 | 0.4832 | 0.4928 | 0.4906 | 0.4927 | 0.4601 |

这表明 GNN 在三场景均优于表格 MLP；但 16 次 DES 的误差仍更低，不能表述为 GNN 全面优于仿真。配对家族 bootstrap（5,000 次）及 Benjamini–Hochberg 调整保存在 `paired_*.csv`。

## 划分与泄漏审计

归档 manifest 给出：

| 场景 | train | tune | calibration | test | 机制 |
|---|---:|---:|---:|---:|---|
| interpolation | 1,433 | 240 | 240 | 476 | 随机家族级划分 |
| structural OOD | 1,508 | 248 | 253 | 336 | 训练排除 `full` 工人共享拓扑，测试为该未见拓扑家族 |
| size OOD | 952 | 157 | 160 | 1,120 | 训练车间 `n_lines <= 2`，测试 `n_lines >= 3` |

源代码按 `base_id` 整个家族划分，避免同一基础车间的八个管理动作跨 train/test；训练标签、测试评估和低预算仿真分别来自 stream 0/1/2。主要残余风险：数据是同一生成器、同一参数空间和固定根种子的合成数据；结构 OOD/规模 OOD 只覆盖预设的拓扑或线数变化，不等于真实工厂域外验证。航空工业案例受 NDA 约束，不能复现，也不能用来支持公开数据的外部有效性。

`audit_archive.py` 从原 ZIP 独立重算三个场景、26 个方法的汇总均值。共复核 49,232 个“配置-方法”指标行，与作者 `summary_metrics.csv` 的最大绝对差为 `2.67e-15`。代表性子集按每场景最小 `base_id`、该家族全部配置及六个预声明方法抽取，共 144 行；单位是“配置-方法指标行”，不是原始订单或仿真轨迹。

## 许可与复现边界

Mendeley 数据记录页面标为 MIT；作者 ZIP 内 `README` 进一步明确：代码为 MIT，`results_full/` 结果文件为 CC BY 4.0。本包保留作者 MIT 文件和归属信息；派生的结果子集应按 CC BY 4.0 署名。完整 ZIP 未放入本精简交付包；可从发布方入口取得后，用 `audit_archive.py` 重跑审计。

运行完整研究需 Python 3.10+、CPU、数小时生成合成数据；作者记录单场景 80–120 分钟，其中 GNN 训练 35–50 分钟。作者提供 28 个单元测试和约两分钟 smoke 配置。本次环境未完成 torch 安装，因此没有声称本地通过这 28 个测试；本次验证范围是原始字节、CRC、清单、结果表内部一致性与汇总重算。

## 包内容

- `official_archive_files/`：作者 README、MIT 文件、完整实验 YAML、三个 manifest、公开汇总及配对统计；均为官方 ZIP 的原样抽取。
- `derived/archive_inventory.csv`：99 个 ZIP 成员的路径、大小、CRC32 与 SHA-256。
- `derived/summary_recompute_check.csv`：逐场景汇总重算一致性。
- `derived/selected_headline_metrics.csv`：六个预声明方法的公开汇总子集。
- `derived/representative_metrics_subset.csv`：144 行合法可再分发的代表性结果子集。
- `derived/audit_summary.json`：机器可读审计摘要。
- `audit_archive.py`：从官方 ZIP 复跑上述审计的脚本。

