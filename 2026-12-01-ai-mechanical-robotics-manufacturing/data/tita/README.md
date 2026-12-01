# Ti–Ta 合金铣削的粗糙度与刀具磨损

**引用与许可**　Wei Chen, Liang Li, Yangfan Li (2026), *Tool wear and surface integrity data for ultrasonic-assisted milling of Ti–Ta alloy*, Mendeley Data, V1，2026-11-13。两个 CSV 是对作者汇总表的改编，沿用 CC BY 4.0，整理日期为 2026-12-01。 [数据集](https://doi.org/10.17632/f5hxctdv2z.1) · [许可](https://creativecommons.org/licenses/by/4.0/)

| 文件 | 独立条件数 | 用途 |
|---|---:|---|
| `wear_conditions.csv` | 8 | 两种铣削方式 × 四个名义平均后刀面磨损值，比较 Ra 均值及局部表面起伏 |
| `amplitude_screening.csv` | 6 | 从常规铣削对照到不同振幅，比较 Ra 均值，保留原作者选择的条件 |

**测量含义**　CM 表示常规铣削，LUVM 表示纵向超声振动辅助铣削。Ra 是算术平均粗糙度，单位为微米。各 Ra 值对应作者注明的三次独立试验的均值。作者未报告标准差的数值，两个表的 `ra_sd_um` 均保留为空。局部峰谷高度是作者从图示区域报告的近似值；三次试验的计数仅适用于 Ra。8 行磨损表和 6 行振幅表来自不同实验环节，不能按工况名任意拼接或视为 14 次逐试验测量。样本量适于演示工况比较和检验数据处理流程，独立预测性能需要更多试验。

**清洗**　先用原发布方 SHA-256 验证 3 个源表，再按工艺、磨损状态及名义平均后刀面磨损量对齐粗糙度与局部高度；检查三字段组合的唯一性以及双向匹配后做一对一合并。振幅表按实验编号检查唯一性。统一为含单位的列名、UTF-8 编码和 LF 换行。22 条源表记录（8＋8＋6）形成 14 个条件记录（8＋6），丢弃 0 条、插补 0 个数值。逐轨迹模板中的空值未用于构造样本。

| 源文件 | 来源表/图 | Mendeley SHA-256 |
|---|---|---|
| [roughness_summary.csv](https://data.mendeley.com/public-files/datasets/f5hxctdv2z/files/de6a6ae2-19dc-4492-9cb0-239097d0fcfc/file_downloaded) | §3.3.1，图 15 | `9b648f3b4ed0f1f97cc68bb951dffa1b205053f3114981e41ceb0076e0752a64` |
| [local_surface_height_summary.csv](https://data.mendeley.com/public-files/datasets/f5hxctdv2z/files/d8d631c7-e470-4c48-a52d-d6d85e3fb5fe/file_downloaded) | §3.3.4，图 18 | `221215ea0e606420b08213a532e319a77f59bb5dbcf4f04a60a6445426ae3e45` |
| [amplitude_screening_summary.csv](https://data.mendeley.com/public-files/datasets/f5hxctdv2z/files/954897f2-71e6-4fbf-8530-be9f94d95391/file_downloaded) | §2.2，表 3 | `99866dd8226d0c1dc77c722bf9ce1bb45a3ec99930535ea1f5539767f6cafe8a` |

在此目录运行 `python clean_tita.py .` 会从官方地址下载并验证版本固定的源文件，再生成两份 CSV。已下载这三个原始 CSV 时可传入 `--source-dir 源文件夹` 离线运行。
