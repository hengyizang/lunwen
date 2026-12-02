# D59 / P57：变速感应电机同步振动数据

## 数据与时间

- 数据：Figshare v1，DOI `10.6084/m9.figshare.31746343.v1`，发布/创建于 2026-08-07，CC BY 4.0。
- 论文：Scientific Data，DOI `10.1038/s41597-026-08143-w`，收到 2026-03-23、接受 2026-08-12、发布 2026-09-14；当前页面为可引用的已接受 Article in Press。
- 实验：0.8 kW 三相感应电机、Siemens S7-1500 PLC、INVT GD20 VFD；两只 ADXL355 分别位于轴承座和电机框架，六轴在同一 250 μs 中断周期内顺序采样，标称 4 kHz。
- 条件：10/20/30/40/50 Hz；5 kg 与空载；正常、松动、水平错位 3/5 mm、垂直错位 3/5 mm，共 60 个源 CSV。

## 官方包实测

Figshare API 当前 v1 共 4 个文件、56,019,938 bytes。本批实下载 `LOAD_5KG.zip`、`NO LOAD.zip` 与 `README.txt`，MD5 与平台一致；未下载仅含图形的 `FFT_Visualization.zip`。两份原始 ZIP 解出 60 个 CSV，共 136,668,734 bytes、2,383,824 个有效数据行，所有数据行均恰为六个有限数值。

发布包与论文存在需要保留的差异：

1. 所有 CSV 表头均为 `0,1,2,3,4,5`，只有六个振动通道，没有论文表 8 所写的第七个 `label` 列。标签实际由负载目录、速度目录和故障文件名给出。
2. 论文反复写 1.72 GB；Figshare v1 的四文件总量是 56,019,938 bytes，两份原始 ZIP 解压 CSV 是 136,668,734 bytes。
3. 论文写每文件约 38,000–39,900 样本；实测最少 36,663、最多 78,684。`LOAD_5KG/10HZ/HORIZONTAL MIS 3MM.csv` 的 78,684 行约为标称 10 秒/4 kHz 的两倍。
4. `NO LOAD/20HZ/HORIZONTAL MISAGLIGMENT 3MM.csv` 的文件名含作者原始拼写错误 `MISAGLIGMENT`；清洗表只在新增的结构化故障字段中规范为 `horizontal_misalignment_3mm`，保留原始路径。

## 实际 AI 实验

特征模型以 100 点滚窗对六通道提取 42 项时域、频域、传感器汇总/差分特征。12 类同时编码负载和故障。论文报告：RF 99.79%、XGBoost 96.73%、MLP 92.96% accuracy。原始片段模型输入为 200×6，ResNet、DenseNet、CNN accuracy 分别为 96.32%、95.53%、93.66%。模型配置和指标见 `model_results.csv`。

## 划分与泄漏

论文明确先组合所有速度/负载，进行 IQR 异常值剔除、StandardScaler 归一化和 100 点滚窗，再以 `random_state=42` 做随机分层 80:20。连续同一源文件中的相邻窗口高度重叠/相关，极可能同时出现在训练和测试中；在全数据上拟合 IQR/Scaler 还会引入测试分布信息。论文虽然称数据支持 cross-speed generalization，但没有报告留一速度或留一负载结果。

因此：

- 99.79% 等指标只能视为同一批连续记录内的随机窗口识别，不能证明跨转速、跨负载、跨设备或跨实验重复的泛化。
- 本批提供 `recommended_cross_speed_split.csv`：10/20/30 Hz 整文件训练，40 Hz 整文件验证，50 Hz 整文件测试。所有预处理器必须仅在训练文件拟合。
- 数据没有重复电机/重复故障装配 ID，不能构造真正的跨设备或跨独立实验留出；这是数据本身的上限。

## 代表性子集

`representative_subset_100_rows_per_file.csv` 从每个源 CSV 按确定性等距索引取 100 行，共 6,000 行；未插值、未改振动值。新增：

- `source_path`、`load`、`speed_hz`、`fault`、`label`；
- `original_row` 和按 4 kHz 计算的 `sample_time_s`；
- 将匿名 `0..5` 依作者 README 映射为 `x1_g,y1_g,z1_g,x2_g,y2_g,z2_g`。

该子集适合结构/加载/可视化测试，不应用于声称完整基准性能。完整训练应从官方 DOI 获取两份原始 ZIP，并以 `source_file_manifest.csv` 的 SHA-256 核验。

## 许可与归属

代表性子集与作者 README 源自 Tuan Le 的 Figshare 数据集，按 CC BY 4.0 重分发；详情见 `ATTRIBUTION.md`。论文自身为 CC BY-NC-ND 4.0，未在本批重分发全文或图表。

