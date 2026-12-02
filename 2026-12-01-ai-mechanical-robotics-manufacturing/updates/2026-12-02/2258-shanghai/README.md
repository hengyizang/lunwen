# 2026-12-02 22:58（上海）AI × 机电一体化增量

本批新增 1 个合格数据集（D59）和 1 篇配套论文（P57）：三相感应电机在五档变频转速、两种负载与六种机械状态下的双位置三轴同步振动数据。选题、事实核验和实验审计只使用 Scientific Data 全文、Figshare 官方 DOI/API 与作者原始发布包；GitHub 仅用于交付前核重及写入。

## 实质更新

- 数据 DOI `10.6084/m9.figshare.31746343.v1` 于 2026-08-07 发布，CC BY 4.0；论文 DOI `10.1038/s41597-026-08143-w` 于 2026-09-14 发布，二者日期与许可分开记录。
- 官方条目托管 4 个文件、56,019,938 bytes；本批实下载两份原始 ZIP 与作者 README，Figshare MD5 全部一致。
- 解压并逐行审计 60 个 CSV：2,383,824 个有效六通道采样行、0 个非数值/坏行、136,668,734 个原始 CSV bytes。作者包的真实表头只有 `0,1,2,3,4,5` 六列，标签由目录与文件名表达；论文所写“七列且包含 label”不符合发布包。
- 论文称总量 1.72 GB、每文件约 38,000–39,900 行；实际托管压缩总量约 56.0 MB，两份原始 ZIP 解压 CSV 合计约 136.7 MB，且 `LOAD_5KG/10HZ/HORIZONTAL MIS 3MM.csv` 有 78,684 行，约为其他记录的两倍。
- 作者实际运行 RF、XGBoost、MLP、ResNet、DenseNet 与 CNN。RF 报告 99.79% accuracy，但其流程是在连续记录上做 100 点滚窗后随机分层 80:20，同一 10 秒源文件的相邻窗口极可能跨训练/测试；归一化和异常值处理还被描述在划分之前。该成绩标为 **critical 泄漏风险**，不当作跨转速泛化证据。
- 交付 6,000 行 CC BY 4.0 代表性清洗子集：每个源 CSV 等距抽取 100 行，不改振动值，新增来源文件、负载、速度、故障、标签、原始行号与时间。另给出完整 60 文件 SHA-256 清单和按整文件分组的 10/20/30 Hz 训练、40 Hz 验证、50 Hz 测试建议。

## 文件

- [`datasets_added.csv`](datasets_added.csv) / [`papers_added.csv`](papers_added.csv)：可并入主索引的新增记录。
- [`candidate_review.csv`](candidate_review.csv)：本轮候选及排除原因。
- [`induction_motor/README.md`](induction_motor/README.md)：数据卡、事实差异与复现实验建议。
- [`induction_motor/representative_subset_100_rows_per_file.csv`](induction_motor/representative_subset_100_rows_per_file.csv)：覆盖全部 60 个文件的 6,000 行代表性子集。
- [`induction_motor/source_file_manifest.csv`](induction_motor/source_file_manifest.csv)：60 个解压 CSV 的逐文件规模、SHA-256 与建议 split。
- [`induction_motor/recommended_cross_speed_split.csv`](induction_motor/recommended_cross_speed_split.csv)：整文件跨转速划分。
- [`induction_motor/data_quality_report.json`](induction_motor/data_quality_report.json)：实测规模、通道范围与质量统计。
- [`induction_motor/model_results.csv`](induction_motor/model_results.csv) / [`induction_motor/split_leakage_audit.csv`](induction_motor/split_leakage_audit.csv)：模型证据与泄漏审计。
- [`induction_motor/official_file_inventory.csv`](induction_motor/official_file_inventory.csv)：Figshare v1 文件清单、平台 MD5 与本批 SHA-256。
- [`induction_motor/analyze_induction_motor.js`](induction_motor/analyze_induction_motor.js)：确定性审计/抽样脚本。
- [`SHA256SUMS`](SHA256SUMS)：本批文件校验和。

## 官方入口

- 论文：https://doi.org/10.1038/s41597-026-08143-w
- 数据：https://doi.org/10.6084/m9.figshare.31746343.v1
- Figshare 官方元数据 API：https://api.figshare.com/v2/articles/31746343

