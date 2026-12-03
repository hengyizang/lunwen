# D68：纵向车削多传感器数据、清洗表与预测性质量基线

## 来源与覆盖

- 数据：<https://doi.org/10.25835/9xffqwnc>
- 数据论文：<https://doi.org/10.1016/j.dib.2026.113325>
- 数据创建/更新：2026-06-01；论文首次在线：2026-10-09。
- 数据许可：CC BY 3.0；官方数据页API与许可法律文本保存在 `raw/`。

官方单文件 `Database.h5` 为1,029,955,508 bytes。本批完整下载、解析并校验原件，但不把1.03 GB全包重复上传；`raw/package.json`保留当前官方资源入口、大小和版本时间，`cleaned/audit.json`固定本地SHA-256。

## 已交付文件

- `cleaned/cut_features.csv.gz`：453次切削的工艺属性、目标与162项信号统计特征；
- `cleaned/hdf5_signal_inventory.csv.gz`：全部8,154个HDF5信号数据集的shape、采样率、分段、来源属性和极值；
- `cleaned/representative_signal_subset.csv`：三种材料各选最早measurement ID的一次切削，每路信号从稳定段等距保留64个原始值，共3,456行；
- `cleaned/schema_discrepancies.csv`：论文表名与HDF5键名、来源属性差异；
- `baseline/model_results.csv`、`fold_results.csv`、`predictions.csv.gz`：汇总、逐折和逐样本结果；
- `baseline/model_features.csv`：全部模型输入列及角色。

## 复现

从官方入口下载 `Database.h5` 后：

```bash
python -m pip install -r requirements.txt
python clean_and_benchmark.py --source Database.h5 --out rebuilt
```

脚本会拒绝根样本ID、18路信号键、切削总数、75件推断测试分布或稳定段范围异常。输出会重算1.03 GB源文件SHA-256。

## 切分解释

- `intended_random_parameter_holdout`：根据论文“75个随机参数点、每材料25个”和原件中恰好75个唯一参数三元组推断；不是作者发布的显式manifest。
- `random_cut_5fold`：同一材料实体和采集系列跨折，仅作插值基线。
- `chronological_within_material_70_30`：每材料按cut名称时间排序，前70%训练、后30%测试；仍共享实体，且参数组合并非时间均衡设计。
- `leave_one_material_out`：每次完整留出K0025、K0026或K0027；同时改变材料、硬度和实体，是当前最严格但只有三折的域移测试。

模型不使用材料名、sample ID、cut名称、measurement ID、Ra/Rz、切后直径、直径误差或刀具误差。信号特征只从论文给定的稳定切削分段内部计算。

