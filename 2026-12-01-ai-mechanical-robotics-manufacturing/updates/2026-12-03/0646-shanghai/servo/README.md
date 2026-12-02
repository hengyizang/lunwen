# D67：直流伺服电机 v13 原始点测、清洗表与分组基线

## 来源

- 最新数据：<https://doi.org/10.17632/g28trvywnx.13>
- 数据论文：<https://doi.org/10.1016/j.dib.2026.113451>
- 数据首次公开：2026-06-18；v13 发布：2026-10-12；论文首次在线可见：2026-11-19。
- 许可：CC BY 4.0；官方 `LICENSE.txt` 原样保留。

数据论文明确引用 v12。官方版本 API 显示随后还有 v13；逐文件核对表明 v13 与 v12 的本批98个文件中，97个文件 ID/大小/SHA-256相同，唯一变化是根 README 被替换，内容只把引用 DOI 从带版本号改为概念 DOI。实验数据和基线结果因此不变。

Data in Brief 记录的卷期/`published-print` 字段包含 2026-08，但 DOI 记录创建与出版页的 available-online 日期是 2026-11-19。本批将首次在线日期与卷期编排月份分开，避免把期号反推为公开日。

## 本批覆盖

`raw/` 包含：

- v13 `README.md`、`metadata.csv`、`LICENSE.txt`；
- 最新数据记录、版本链、文件夹、quality 与八个点测目录的官方 API JSON；
- 官方完整质量报告、逐文件校验和和 QC 脚本；
- `spot_xls_v13.zip`：全部 91 份官方点测 XLS，解压后保持 `spot_xls/<condition-short>/` 结构；
- Data in Brief DOI 的 CSL 元数据快照。

官方 v13 的 385 个测量文件总计 8,254,802,598 bytes。本批没有上传 98 份各约80 MB的电流 BIN、98份WAV或98份M4A，而是保留官方入口；上传的98个官方小文件未压缩总计852,777 bytes，全部平台SHA-256与本地一致。

## 清洗输出

- `cleaned/official_file_inventory.csv`：98个实下载文件的ID、创建时间、URL、大小、平台/本地SHA-256；
- `cleaned/spot_measurements_long.csv`：91份XLS中的2,588条原始点测，分开保存物理量与原始单位；
- `cleaned/operating_point_features.csv`：91个独立工况点、18项统计特征；
- `cleaned/audit.json`：规模、工况分布、转速覆盖、校验和及独立实验单位；
- `baseline/model_results.csv`、`fold_results.csv`、`predictions.csv`：汇总、逐折和逐样本结果。

复现：

```bash
cd servo
unzip raw/spot_xls_v13.zip -d raw
python clean_and_benchmark.py --source raw --out rebuilt
```

需要 Python、NumPy、pandas、xlrd 与 scikit-learn。脚本会拒绝非91份XLS、文件大小/SHA-256不一致、metadata路径不一致、三种物理量不足两次读数或非有限值。

## AI 实验设计

目标是四分类：normal、loose foundation、suboptimal speed control、suboptimal current control。不反转和反转变体归入同一目标类别，但 `reversal` 不进入特征。模型固定为：

- Logistic Regression：标准化，class-weight balanced；
- RBF-SVM：C=1、gamma=scale、class-weight balanced；
- Random Forest：500 trees、min leaf=2、balanced；
- ExtraTrees：500 trees、min leaf=2、balanced。

三个协议都生成完整 out-of-fold 预测。随机分层5折会把同一condition×reversal采集系列混入训练和测试；留一转速组控制转速身份；留一会话把一个完整condition×reversal系列留出，最接近当前数据能做到的采集域移测试。

留一会话时，同一个目标类别仍通过其配对反转/不反转系列出现在训练集，因此不是留一故障类型；但会话级RBF-SVM Macro-F1只有0.1913，说明当前点测难以跨系列稳定复用。任何更高的切窗随机分数都不能替代这一结果。

## 不能外推的范围

全部数据来自一台无负载电机、一个实验室、2026-06-01至06-25的一轮采集。每个传感器/工况只录一次且模态不时间同步；没有跨电机、跨日期复测、跨负载或现场验证。98个工况点也不是98台设备。点测基线只覆盖91个工况点，不能代表8.25 GB波形中全部信息。

