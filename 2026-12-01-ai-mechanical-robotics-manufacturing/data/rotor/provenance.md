# 裂纹转子寿命试验 R2 特征数据

Imdad Ullah Khan（西南交通大学）发布的 *Accelerated-life cracked-rotor feature dataset for MF-GRU remaining useful life evaluation* 包含五根转子的试验特征。本目录收录其中 R2（shaft 20）这一完整测试记录。它对应论文中的 cracked rotor 4。原始数据集第 1 版发布于 2026-09-24，使用的第 2 版发布于 2026-10-14。[数据集与许可](https://data.mendeley.com/datasets/76vvhmstdt/2) · [配套论文](https://doi.org/10.1016/j.measurement.2024.115433)

**数据含义。** 每行对应 1 秒测量信号的特征，每 15 个连续行构成一个 15 秒采集窗口。R2 共计 3,810 行、254 个窗口，记录时长为 63.5 分钟。每行的 36 个数值来自两个方向的位移和一个方向的加速度，每种信号提取 12 个特征。作者未确认这些特征在文件中的具体列序，因此保留通用列名。特征由作者根据振动测量提取，原始波形需另行获取。用 R2 作独立测试时，应将整根转子的记录保留在同一划分。

**处理与校验。** 核对 Mendeley 提供的原文件 SHA-256，按原序解析 3,810 行，逐项检查 137,160 个特征均为有限数值。保留所有数值的原始文本精度与顺序，新增从 1 开始的 `source_row`，加入 `feature_01` 至 `feature_36` 表头，输出 UTF-8 与 LF 换行的 CSV。未执行插补、滤波或重采样。将清洗结果逐行对照原 CSV，全部 137,160 项一致。[官方文件与校验值](https://data.mendeley.com/public-api/datasets/76vvhmstdt/files?version=2&folder_id=root)

| 内容 | SHA-256 |
| --- | --- |
| 原文件 R2_axis20.csv | `ea254c7eec17eaf0dd3b55b051bfd87d40dc12b9afd5a82714db3fba27751bcc` |
| 清洗后的 CSV（解压后） | `c5ecc4b903d4d4d90d9c734fc52883585a2cb0df093861169c0a6b90564aa3fb` |
| 本次生成的 gzip 文件 | `ea815779a4d07c83ba745102e6e1b4208cbbdc3cf37f67721e8b18d57cf64655` |

**许可与引用。** 数据许可为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。数据署名为 Imdad Ullah Khan，Mendeley Data，v2，DOI 10.17632/76vvhmstdt.2。使用时请同时引用 Khan 等在 *Measurement* 发表的研究 *Remaining useful life prediction for a cracked rotor system via moving feature fusion based deep learning approach*，DOI 10.1016/j.measurement.2024.115433。本目录独立添加列名、行序号并重新编码文件。作者记录中部分训练转子的时长与论文有出入，所取 R2 测试记录与论文报告的时长相近。[作者的原始说明](https://data.mendeley.com/public-files/datasets/76vvhmstdt/files/971dcac5-9950-4bed-b6a7-60b42e8ab915/file_downloaded)

用 Python 3 运行 `python rebuild_rotor.py` 可以从官方文件重建压缩 CSV。使用本地原文件时可执行 `python rebuild_rotor.py --source R2_axis20.csv`。解压后的 CSV 校验值可跨压缩库版本核对。
