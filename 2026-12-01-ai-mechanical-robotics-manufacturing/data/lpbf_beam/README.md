# 激光粉床熔融光束整形数据

Shuowen Zhang、Qingyuan Ma、Deyuan Ma、Mengqiu Du、Lu Wang、Xiaohan Du 发布的 *Supplementary source data for “Tailoring Process Dynamics and Microstructural Evolution in Laser Powder Bed Fusion via Beam Shaping with Controlled Asymmetry along the Scan Direction”*。V1 于 2026-11-27 发布。V2 于 2026-12-01 08:49 UTC 发布，新增轨迹与去粉区域几何工作簿，其他三个工作簿的发布方文件标识相同。整理日期为 2026-12-01。

| 数据表 | 内容与粒度 |
|---|---|
| track_geometry.csv | V2 新增的去粉区宽度、轨迹宽度、轨迹高度、熔化深度。每种量分别列出 5 个条件，共 20 行 |
| grain_size.csv | 5 种光束条件各 1 行。包含最大晶粒尺寸、平均尺寸和表内标为 ERROR 的数值 |
| process_profiles.csv | 温度、速度的平均和最大值工作表。399 条带横轴坐标的源行展开为 1,995 条条件记录，含 1,989 个数值和 6 个缺失值 |

`source_axis` 保留未命名的原始横轴，`source_row` 对应预览表行号（含首行）；发布工作表未标注物理单位。`companion_value` 保留几何表第三列，三张表表头为 ERROR，去粉区宽度表第三列未命名。作者未给出 ERROR 的统计定义。温度曲线使用 T1/T2，速度及熔化深度使用 ND1/ND2，保留其原标识。

缺失占位符 `--` 及空串在派生曲线表中归一为空单元格，未进行插值。平均速度工作表的横轴 0 记录有 5 个缺失值，仍保留；平均温度工作表的 U2 另有 1 个缺失。横轴和值均缺失的格式占位行已剔除。几何表“Denudation width”的首行是 FT 的实际数值，已保留。

`source_files.json` 记载四个工作簿的官方预览、下载地址、字节数及发布方 SHA-256。`source_tables.json` 保存全部九张工作表渲染出的原始单元格。`python clean.py` 可在本目录从这些单元格重建 CSV 和 `audit.json`。本目录以归属署名 CC BY 4.0 使用原数据并发布派生表，变更包括字段命名、宽表转长表、缺失标识统一和格式占位行剔除。

- [V2 数据集与许可](https://doi.org/10.17632/jkwm2x4k4w.2)
- [V1 数据集](https://doi.org/10.17632/jkwm2x4k4w.1)
- [V2 发布日期、作者与许可注册记录](https://api.datacite.org/dois/10.17632/jkwm2x4k4w.2)
- [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
