# P310 / D509 — SWIFTIES 多任务上肢肌肉疲劳估计审计

- 审计日期：2026-12-22 05:19（Asia/Shanghai）
- 方向：AI × 机械 / 生物力学 / 可穿戴传感器 / 人体运动疲劳
- 收录：纳入主清单；不复制大型原始数据
- 新研究：2026-12-21 首次在线发表
- 旧数据：SWIFTIES v5，2024年公开、2025年4月更新；不得把数据发布日期写成2026年。

## P310 — 论文与实验

Xu Zhang, Dong Xu, Han Xu, Yibin Li et al., “A temporal-physiologically constrained hierarchical ensemble model for multi-task upper-limb muscle fatigue estimation,” *Scientific Reports* (2026), DOI: [10.1038/s41598-026-85115-5](https://doi.org/10.1038/s41598-026-85115-5).

出版方页面标注 Published 21 December 2026，当前页面说明为提前分享的已接受论文版本，后续会自动替换为最终Version of Record。Received 2026-08-30，Accepted 2026-12-18。论文许可：CC BY-NC-ND 4.0；数据许可独立处理。

### 任务与传感器
- 任务：连续估计Borg RPE主观疲劳分值（6–20），覆盖四种动态循环任务：肩屈伸/肘屈伸，各有25%与45% MVC负荷。
- SWIFTIES原始库含32名健康成人；研究只纳入30名记录完整者。
- IMU 100 Hz；sEMG 1,000 Hz；五处IMU（手、前臂、上臂、肩、躯干）；五块肌肉sEMG（前三角肌、斜方肌下降部、肱二头肌长头、肱三头肌长头、背阔肌）。
- RPE采样：25% MVC每15秒，45% MVC每10秒；以运动周期中点向前最近邻对齐标签。

### 模型与实际评估
- 每运动周期提取15维生理/运动学/动力学特征；6个连续周期组成90维输入窗口。
- Random Forest软阶段分类器识别Borg阶段L1/L2/L3；三个阶段专属XGBoost回归器与全局XGBoost fallback按分类置信度软融合。
- 输出后处理包括单调ratchet、动态增量上限和前三周期启动抑制。
- 预处理/实现环境：MATLAB 2024b；Python 3.12；scikit-learn与XGBoost。
- 外层严格leave-one-subject-out（LOSO）：30折，每折1名完整受试者测试、其余29名训练；四种任务均保留。
- FullModel pooled sample-level MAE=1.8034、R²=0.6047；论文比较的同数据既有单全局回归为MAE=2.48、R²=0.40，报告MAE降低约27%。
- 消融：仅运动学/动力学特征MAE=2.260、R²=.383；仅sEMG特征MAE=1.862、R²=.577；FullModel为1.803/.605。CumulativeWork单独MAE=2.620、R²=.2225。
- 统计比较以30个subject-level LOSO fold值做双侧配对t检验（df=29）。

## D509 — 原始数据（与新论文分开记录）

O'Sullivan, P. (2024), *SWIFTIES (Subject and Wearables data for Investigation of Fatiguing Tasks In Extension/flexion of Shoulder/elbow)*, Zenodo DOI [10.5281/zenodo.15172815](https://doi.org/10.5281/zenodo.15172815).

- 当前官方版本：v5。
- Zenodo页面Published 2024-09-17；页面Updated 2025-04。
- 官方总文件规模约23.6 GB（主要为Sensor_Data.zip）；另有README、说明、传感器/电极布置图、SensorDataSummary.xlsx及Subject_Data.zip。
- 32名参与者（17男、15女），每人完成8项肩/肘、静态/动态、25%/45% MVC任务。
- 原始模态：IMU、EMG、motion capture、pressure insole；包含人口学/人体测量、MVC、负荷、耐力时间及RPE。
- 许可：CC BY 4.0。允许署名条件下分享与改编；遵守原始记录中的隐私/伦理限制。
- 本论文使用动态四任务及30名完整记录，不等于整个32人×8任务数据均进入模型。

## 数据泄漏与外部有效性
- LOSO以完整受试者为测试单位，优于随机周期/窗口拆分；禁止把同一受试者的周期窗口随机分散到train/test。
- 每个held-out受试者仍需其初始RPE≤9阶段数据做个体基线校准；因此这是跨受试者评估+受试者内初始校准，不是完全无校准的zero-shot。
- 6周期窗口只用当前与历史周期，作者明确按因果方式构造；RPE按最近一次观测向前赋值，标签在时间上是阶梯状且非连续测量。
- 论文明确指出所有结果来自同一SWIFTIES采集协议；没有跨设备、跨机构、临床患者或新动作/新负荷外部验证。
- 数据集32人、论文30人之间差异由完整记录筛选解释；复现应按原始受试者ID复核排除名单，不应把30折误写成32折。

## 可复现性与交付边界
- 论文提供详细滤波频带、IMU处理、周期切分、15特征定义、窗口长度、模型结构、规则阈值及LOSO方案，足以按论文重建主要流程。
- 未发现独立公开的作者训练代码或固定模型权重；MATLAB/Python版本已给出，但软件包精确版本、随机种子与全部运行脚本尚未核实。因此标记为“文献级可重建，非一键复现”。
- 原始数据23.6GB，本轮未下载、未提取、未清洗、未镜像，未计算SHA-256；不声称已核验压缩包完整性。
- 不把主观RPE估计视为临床诊断或医疗器械性能证明。

## 收录决定
纳入P310与D509：论文为2026-12-21新发表的可核验AI实验，原始数据有稳定Zenodo DOI、明确版本、规模和CC BY 4.0许可，模型/评估协议公开描述充分。保留代码未公开、30/32受试者差异、单数据集外部效度等限制。
