# 22MnB5 热冲压硬度数据：新发布包的重复与验证审计

## 结论

这是 2026-12-02 首次公开的 CC BY 4.0 小型数据包，主题属于 AI × 智能制造中的热冲压质量预测。发布页明确宣称使用嵌套五折交叉验证的 XGBoost 回归，因此存在可核对的 AI 任务；但当前 v1 文件与页面描述存在重大不一致，只适合在主清单中作为“带实质修正的新条目”，不能直接采用页面声称的样本数或把随机行划分成绩解释为物理外推。

## 官方记录与实际文件

- 官方题名：*Experimental and OFAT-Augmented Dataset for Vickers Hardness Prediction in Hot-Stamped 22MnB5 Steel*
- DOI：`10.17632/76gyw5fkrt.1`；Mendeley Data v1，发布于 2026-12-02 11:57:56 UTC。
- 许可：CC BY 4.0；机构为 Universidade Federal do Rio Grande do Sul。
- 页面声称：23 条初始实验记录，扩增集 93 条、89 个唯一参数组合，并包含 Python 代码与嵌套五折 XGBoost 超参数。
- 实际 v1 只有一个 12,212-byte `database.xlsx`。工作簿只有一张表、88 行数据和 5 个有效列；没有代码、超参数、来源论文标识、原始/扩增标签或固定划分。

## 重复与泄漏

88 行中只有 40 个唯一完整行/唯一四维输入。第 1–44 行与第 45–88 行逐行完全相同；第一半内部还重复了中心工况。因此任意普通随机行五折会把大量完全相同的工艺参数和硬度同时放入训练与测试。

本轮用固定 seed 42 对 ExtraTrees 与 1-NN 运行三种协议：普通随机行五折、按完整四维参数成组的五折、40 条唯一行上的随机五折。结果写入 `model_results.csv`，逐行预测写入 `predictions.csv`。这些是本轮独立基线，不冒充作者 XGBoost 结果。

ExtraTrees 在普通随机行五折上的 MAE 为 6.310 HV、R² 为 0.8560，其中 78/88 个测试行在训练折中存在完全相同的四维参数。按参数向量成组后精确重合降为 0，MAE 上升到 44.481 HV、R² 降为 0.3528；只保留 40 条唯一行再做五折时，MAE 为 48.737 HV、R² 为 0.2891。

最低限度应按完整参数向量分组；更可信的外推还应按来源论文/物理试验批次留出，但 v1 没有提供来源标签，无法执行。由于全部数据来自文献汇编和未标注的 OFAT 曲线拟合，40 个唯一行也不能解释为 40 次独立新实验。

## 文件

- `raw/.../database.xlsx`：未改写的官方 v1 工作簿。
- `files.json`：Mendeley 公共文件 API 返回的文件大小、时间、下载地址与平台 SHA-256。
- `official_snapshot.json`：从官方页面固定的版本、日期、许可和描述字段。
- `all_rows.csv`、`unique_rows.csv`、`duplicate_groups.csv`：提取与去重结果。
- `audit.py`、`audit.json`、`model_results.csv`、`predictions.csv`：可复核审计与独立模型实验。
- `SHA256SUMS`：交付文件校验和。

官方入口：https://data.mendeley.com/datasets/76gyw5fkrt/1

