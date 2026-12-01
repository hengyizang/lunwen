# VP100 模具钢干式面铣 · 试验级数据

`vp100_milling_observations.csv` 保留 105 条实测记录和 24 个建模字段，包括切削速度、每齿进给、切深、材料去除体积（cm³）、粗糙度（µm）与力（N）。用来源组别与原试验标识合成唯一键，选取两表共有的指标并保留原始小数。96 条原始记录来自 32 个工况，每个工况重复 3 次；独立确认集含 3 个候选工况各 3 次。建模时按 `cohort` 区分开发与确认。

原作者训练高斯过程等代理模型并做折外验证，又用 NSGA-II 与 MOPSO 进行探索性多目标搜索。交叉验证按重复号分组，训练与测试可能共享工况；针对全新工艺参数的推广能力应另设按工况分组的测试。作者用额外 9 条独立记录检查已选候选。记录报告 Fx 的预测可信度优于 Rq。

| 两份源 CSV | 行数 | 发布方 MD5（已核实） |
|---|---:|---|
| [原始设计](https://zenodo.org/records/23956432/files/vp100_article_master_dataset.csv) | 96 | `8cf740034b11e32269599c4f8893585a` |
| [独立确认](https://zenodo.org/records/23956432/files/vp100_confirmatory_replicate_dataset.csv) | 9 | `4133d99482e1ef0beb5d9e6e38bdf70e` |

Danilo Oliveira 与 Jackson Paz de Souza，CC BY 4.0。数据 v1 首发于 2026-05-20；本次使用 11-04 发布的 v3。原作者提供 13 个复现脚本。已核实数据存档 DOI，未核实独立期刊论文 DOI。[Zenodo 数据和算法说明](https://doi.org/10.5281/zenodo.23956432) · [验证流程](https://zenodo.org/records/23956432/preview/README.md?include_deleted=0)
