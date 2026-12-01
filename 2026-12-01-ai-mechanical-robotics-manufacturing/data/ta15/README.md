# TA15 激光粉床熔融与主动学习

发布方于 2026-11-27 在 Mendeley Data 公开 V1。整理日期为 2026-12-01。三个 CSV 对应原工作簿的三个工作表，分别保留不同性质的记录。

| 文件 | 源工作表 | 行数 | 可用于 |
|---|---|---:|---|
| observed_literature.csv | Original | 92 | 以来源文献中的抗拉强度、延伸率为目标，建立工艺—性能回归模型 |
| unlabeled_parameter_space.csv | Unabledata | 4,912 | 枚举候选工艺组合，评估选择策略；无抗拉强度、延伸率列 |
| recommended_lab.csv | Recommended | 4 | 查看作者列出的推荐工况、实验室标识和相应的强度/延伸率 |

`uts_mpa` 为极限抗拉强度（MPa），`elongation_pct` 为延伸率（%），`laser_power_w` 为功率（W），`scan_speed_mm_s` 为速度（mm/s）。`s_mm`、`h_mm` 保留原表的几何参数符号与单位。`temperature_k`、`time_h` 使用工作簿列出的 K、h。

92 条文献记录对应 25 个来源字符串和 88 个独立工艺组合。相同工艺设置的记录予以保留。三张表均无整行重复和来源单元格缺失。Original 中 10 行的 DOI 栏实际存放了 CNKI 文章网址，这些行保留原链接，派生的 DOI 栏留空。另有 1 行 DOI URL 尾部的句点仅在规范化栏中去除。`our lab_1` 至 `our lab_3` 的六个参数可在提供的候选空间中精确找到，`our lab_0` 的 290 W 工况未匹配；保留全部四行。

数据来源为发布方 `Supplementary Data.xlsx` 的完整三张工作表。初次整理读取 Mendeley 官方文件预览中的单元格并规范字段，无删行、填补或目标值推断。工作簿的登记大小为 280,097 字节；`audit.json` 提供发布方的原始 XLSX SHA-256 和当前表的复核结果。

运行 `python clean.py` 可重新核验三个 CSV。持有发布方的 V1 原件时，安装 openpyxl 后运行 `python clean.py "Supplementary Data.xlsx"`，会先检查原件 SHA-256，再从三张工作表重建并核验 CSV。

## 来源与许可

数据作者按注册页署名为 余昌洪 余。原标题为 *Uncertainty-Aware Active Learning Enables Multi-Objective Process Optimization of High-Performance LPBF TA15 Alloy*，Mendeley Data，V1。原数据及本目录数据派生表沿用 CC BY 4.0。更改包括工作表拆分、表头清洗、规范化 DOI、机器可读 CSV 转换与质检。

- [数据集及许可说明](https://doi.org/10.17632/wp2pw8btt4.1)
- [原始工作簿](https://data.mendeley.com/public-files/datasets/wp2pw8btt4/files/347f42c9-1629-4a65-a44f-d00133455c96/file_downloaded)
- [工作簿预览](https://data.mendeley.com/public-files/datasets/wp2pw8btt4/files/347f42c9-1629-4a65-a44f-d00133455c96/file_viewed)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
