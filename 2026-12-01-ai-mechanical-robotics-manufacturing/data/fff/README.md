# 熔丝制造打印质量实验表

本目录整理 KU Leuven Research Data Repository 的 V2.0 打印实验。每行对应一次真实 ABS 打印，共 256 个打印件。数据集首发于 2026-07-16，V2.0 发布于 2026-08-17，配套论文在线发表于 2026-11-23。本目录整理于 2026-12-01。

## 使用

`fff_prints.csv` 以 `print_id` 合并工艺设计和实验结果，提供 256 行、22 列。可用风扇速度、打印速度、层高和设计长度预测三类打印质量。`failure_votes`、`transition_votes`、`success_votes` 是同一项专家评估产生的投票数。将其用作分类特征会泄漏标签。零厚度值按来源保留。

| 字段 | 含义 |
|---|---|
| print_id | 作者的打印件编号 1–256 |
| cad_file, gcode_reference, picture_reference | 源表中的 CAD 文件名、G-code 和照片引用 |
| fan_speed_pct, print_speed_mm_s, layer_height_mm | 风扇百分比、打印速度（mm/s）、层高（mm） |
| length_design_mm, length_results_mm | 设计表和结果表分别列出的标称长度（mm） |
| length_conflict | 两个标称长度不同记 1，相同记 0 |
| room_temperature, weight | 结果工作表的环境温度、重量原值 |
| thickness_1 … thickness_3, length_a … length_c | 工作表的三项厚度与三项长度测量，沿用原数值；这些结果列的表头未列单位 |
| failure_votes, transition_votes, success_votes, quality_label | 失败、过渡、成功的投票数和作者给出的类别 |

## 清洗与核验

两个来源各有 256 个唯一编号，按编号一对一连接。1,024 项跨表工艺参数比对中有 1 项冲突。第 64 号打印件在设计表中长 10 mm，在结果表中长 12.5 mm。两值均保留，且 `length_conflict=1`。涉及几何尺寸的分析可用该列复核。

256 行中没有完全重复行、空单元格或填补值。所有打印件各有 3 票。7 次出现三类各 1 票，均保留作者原判的 Transition。标签分布为 Failure 73、Transition 108、Success 75，与配套论文一致。该表不含热成像帧。

`source_design.csv` 对应发布方的 `01_Doc_DoE.csv`。按原始 CRLF 换行计 18,222 字节，MD5 为 `a18237b4ad7607c37c438e08eac68439`，与发布方记录一致。`source_results_cells.csv` 保存从 `04_Res_Overview.xlsx` 渲染页读取的 256 行、17 列单元格值，不含 Excel 格式。发布方为原始工作簿列出的 MD5 是 `ee10c7c1615be64ca9b51c8dfd0b35c7`。该 MD5 对应 XLSX 二进制文件。两张源表的编号、四项工艺参数及实验结果汇总均参与了本次核验。

用 Python 3 在本目录运行 `python clean.py`，从上述两份源表重建 `fff_prints.csv` 与 `audit.json`。

## 来源与授权

数据作者为 Robrecht Abts、Abhishek Gopakumar Nair、Quinten Danneels、Jie Zhang、Ming Wu、Mathias Verbeke、Eleonora Ferraris。原始数据集名为 *Data for thermal failure detection in Fused Filament Fabrication with Infrared thermal images.*，KU Leuven RDR，V2.0。原数据及本目录的数据派生表沿用 CC BY 4.0。本次变更包括结果表单元格导出、规范列名、字段核验、按打印件合并和增设冲突标志。

- [数据集 DOI](https://doi.org/10.48804/B0CMEN)
- [设计表原件](https://rdr.kuleuven.be/api/access/datafile/303660)
- [V2.0 结果工作簿原件](https://rdr.kuleuven.be/api/access/datafile/397421)
- [配套数据论文](https://doi.org/10.1038/s41597-026-08207-x)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
