# Bayesian GMM 启动电流故障诊断：候选审计

## 1. 身份、日期与官方入口

- 论文：K. Jarzyna, M. Rad, P. Piątek, J. Baranowski, *Bayesian Gaussian Mixture Model Classifier for Fault Detection in Induction Motors Using Start-Up Current Analysis*, **Energies 19(5), 1328**。
- 出版方首次公开日期：**2026-03-06**；DOI：[10.3390/en19051328](https://doi.org/10.3390/en19051328)；[MDPI 全文](https://www.mdpi.com/1996-1073/19/5/1328)。论文为 CC BY。
- 数据：*Induction motor fault detection dataset - Startup currents for mains powered motors*；特定版本 DOI：[10.5281/zenodo.17048028](https://doi.org/10.5281/zenodo.17048028)。
- 数据首次公开/创建/最后修改：**2025-09-03**；落地页显示版本 **v1**（API 的 `metadata.version` 为空，故同时保留记录号 17048028 与特定版本 DOI）；许可 **CC BY 4.0**。这是“旧数据（2025-09）+ 新论文（2026-03）”，日期不可合并。
- 官方单文件 `induction motor data.zip`：**11,286,452 bytes**，Zenodo MD5 `f5d813b322f30cda9a0f7ff51b056411`；本地复核一致，SHA-256 `bee43489518ab351b4b6eb3a5b4921f653c1f45ac050304e8a6c6c137ada38fd`。

## 2. 数据实物与规模

四台相同感应电机分别对应健康、1 根断条、2 根断条、端环损伤；即**每一类别只有一台物理电机**。电机两两轴耦合以增加惯量，在不同供电电压下采集启动电流。论文给出的采集链为 MCC USB-1608FS-Plus（16 bit）、LEM LA 55-P 电流传感器；采样率论文记 1150 Hz，归档 `opis.txt` 给出更精确的 **1150.748 Hz**。

完整归档含：

|类别|原始 `.dat`/转换后 raw CSV 数|转换后信号点数|单次点数范围|
|---|---:|---:|---:|
|健康|10|18,963|912–4,550|
|1 根断条|10|25,923|1,318–4,685|
|2 根断条|10|23,077|807–4,811|
|端环损伤|13|34,958|1,005–4,317|
|合计|**43**|**102,921**|—|

43 个原始 `.dat` 共 2,858,978 bytes；每行是时间与采集卡电流读数。归档还包含 43 个转换后的 raw CSV、滤波后的时域 CSV、0–50 Hz 频域表、滤波器文件、图和预处理 notebook。

代表性子集从官方转换后 raw CSV 中每类选 `*_raw_0.csv` 一条，去掉横向 CSV 的列号行，转为 `class, source_csv, sample_index, current_adc, time_s` 长表，共 **18,074 个样本行**。没有重采样、滤波或数值改写；本批以 `subset/representative_startup_currents_long.csv.gz` 无损压缩交付。11,286,452-byte 官方 ZIP 已完整核验，但为保持紧凑未重复镜像。

## 3. 实际 AI/统计学习实验

- 任务：健康/损伤二分类；健康/1 断条/2 断条三分类；端环损伤只用于未建模故障的定性异常示例。
- 表征：去除 50 Hz 主频的 6 阶 SOS notch，FFT 后使用 0–50 Hz；以 10 个 B-spline 系数表示每条频谱。
- 模型：层次贝叶斯 B-spline 生成模型 + 半监督 Bayesian Gaussian mixture classifier；HMC/Stan，4 条链，每链 1,000 个 warm-up 后样本，预测约平均 4,000 个 posterior draws。
- 论文用于建模的真实频谱是 **25 条：健康 6、1 断条 9、2 断条 10**。每类每次选 1 条真实标注频谱，并生成 7 条 posterior-predictive 频谱；另加入 1 条真实频谱和 21 条随机类别合成频谱作为无标签正则数据；其余真实频谱留出。
- 重复：训练/测试采样独立重复 **100 次**。基线为相同 spline coefficients、相同重采样方案下的 logistic regression（二分类）和 soft-max regression（三分类）。
- 论文 Table 1 的判据是：先对 100 次测试中每个样本的类别概率取均值，再以 `>=0.5` 判断。按表格逐样本复核，Bayesian GMM 二分类和三分类均为 25/25；logistic 二分类为 22/25，soft-max 三分类为 20/25。**这不是逐次测试准确率、macro-F1 或独立外部测试准确率**，不得写成普通“100% 泛化准确率”。
- 三分类故障样本的 GMM posterior-probability 标准差常达 0.31–0.44，说明虽然均值阈值全部正确，单次分割/后验的不确定性很大。

## 4. 留出、实验单位与泄漏审计

实验单位应记为**一次启动采集**，而不是频谱 bin、posterior draw 或合成曲线。

风险等级：**高**。

1. **试件/标签混杂**：每类仅一台物理电机。随机留出只能在同一物理试件内泛化；模型可能识别电机个体、供电电压或采集特征，而不是可迁移的故障机理。没有 leave-one-motor-out 的可能性。
2. **论文 25 条与归档 43 条无法对齐**：公开归档有健康 10、1 断条 10、2 断条 10、端环 13；论文未给出健康 6 条和故障 9/10 条的确切文件名清单。
3. **posterior predictive 的拟合边界不够明确**：全文没有足够细节证明生成合成训练频谱的 B-spline posterior 在每个 split 内只用训练记录拟合。如果先用全部类别频谱拟合再生成，测试信息会进入训练增强。公开包没有分类器/Stan 代码可排除该风险。
4. **模型选择未嵌套**：`K=10` 是按 predictive accuracy 和 repeated-run 稳定性选择，但没有独立嵌套验证描述。
5. **异常检测只有定性示例**：端环类别没有预注册阈值、AUROC、误报率或独立重复统计，不能作为已验证异常检测 benchmark。

## 5. 复现审计

可复现部分：原始 `.dat`、转换后 raw CSV、滤波器系数、预处理 notebook、频域派生表、传感器/采样率、模型公式、HMC draws、重复次数与基线均公开。

缺口：没有 Bayesian classifier/Stan 模型和 100 次 split 的可执行代码，没有随机种子、25 条论文子集文件映射、依赖版本锁定或逐 split 指标。故标为**有限复现**，不应描述为端到端复现。

## 6. 合并建议

若主索引允许“有重大泄漏风险但材料完整”的条目，可作为机电一体化新增，必须同时显示：

- 2025-09-03 数据与 2026-03-06 论文分开日期；
- 43 条公开启动记录 vs 论文实际 25 条；
- 100 次同试件随机留出，而非跨电机验证；
- Table 1 的聚合均值阈值结果，不写成普通 accuracy；
- 分类器代码/种子/论文子集映射未公开。

若主清单要求端到端可执行复现或跨试件泛化，则降为“候选/风险案例”。
