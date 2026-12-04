# 复现包说明 — 设计期传感器配置的保留测试复现

**论文：** *Design-Time Sensor Configuration for Single-Sensor Loss in Hydraulic Fault Diagnosis: A Reproducible Held-Out Evaluation*
**目标期刊：** *Advances in Mechanical Engineering*（SAGE），Original Research Article
**数据：** UCI 机器学习库 *Condition Monitoring of Hydraulic Systems*（id 447），DOI **10.24432/C5CW21**，CC BY 4.0。

本包为自包含、相对路径的复现包，可复现主稿报告的冻结点估计，并包含完整的事后全通道插补与目录价格分析。它是公开基准的**二次分析**，未做任何新物理实验。单通道缺失是对某通道六个特征块的**计算屏蔽**，不是物理损坏。

---

## 1. 目录结构

- `data/`：原始归档与原始文件哈希、下载地址；`data/interim/physical_cycle_features.npz`（2,205 周期 × 84 特征 + 标签）及特征清单。
- `config/`：`partition_v1.json`（零基训练/验证/保留索引）、`frozen_config.json`（冻结分类器、协议与内部划分）。
- `frozen/`：**原始冻结产物（只读证据）**——final_evaluation、provenance、test_predictions、逐周期预测 CSV、bootstrap、控制替换、对账，及 7 份结构化记录。
- `scripts/`：本包可运行的验证脚本——`reproduce_frozen.py`（复现冻结保留测试分数）、`verify_cost.py`（复算目录价格）。
- `imputation/`：自包含的事后全通道插补（代码、方案、数据、输入、输出、验证）。
- `cost_evidence/`：目录价格情景（计算文件、说明、来源检索、3 份存档 HTML）。
- `figures/`：10 张最终稿图（`Figure_01…Figure_10`，编号与主稿一致）；`archive/`：作为证据逐字节保留的原始项目脚本与文档（已移除 `_tmp_read*` 临时文件），内含 `README.md` 说明这些归档脚本在本包内不可直接运行的原因及与可运行入口的对应关系。

76,601,704 字节的原始 UCI 归档不随包提供。`physical_cycle_features.npz` 是已核验的派生文件，两个独立入口各有一份字节完全相同的缓存：

- `data/interim/physical_cycle_features.npz` 由 `scripts/reproduce_frozen.py` 读取；
- `imputation/data/physical_cycle_features.npz` 由 `imputation/supplementary_imputation.py` 读取。

要从源重建**插补**缓存，删除 `imputation/data/physical_cycle_features.npz` 与 `imputation/data/feature_manifest.json`，再运行 `python imputation/supplementary_imputation.py`。脚本只解析自己的 `imputation/data/` 目录（不是根目录 `data/interim/`）：若存在 `imputation/data/uci447.zip` 则复用，否则下载，并按下列 SHA-256 核验归档、按 `inputs/source_manifest.json` 核验各原始通道/profile 文件，再重写缓存与清单。删除根目录 `data/interim/` 文件不会触发该重建、也不影响插补脚本。根目录 `data/interim/` 缓存由 `archive/original_scripts/` 内保留的原始归档脚本单独重建。原始归档 SHA-256：
`24128aad2ee45eea7e6b63ebbd9992cdf25d0483a2cebefbfc13bc69079af1f2`

## 2. 环境

实测于 **Windows 11（10.0.26200）、AMD64、Python 3.13.16**，依赖版本固定于 `requirements.txt`。核心复现仅需 numpy/scipy/scikit-learn/joblib/threadpoolctl；matplotlib 用于绘图，python-docx/PyMuPDF 用于文档/PDF 工具。

```
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

## 3. 复现冻结保留测试

```
python scripts/reproduce_frozen.py
```

先对 1,911 个开发周期做确定性分组内部划分（种子 20261026、验证比例 0.18、按四标签元组分组），重推贪心正常/鲁棒传感器集，再在全部 1,911 周期上**逐情景重训模型**，对 294 个保留周期一次性评分（正常与每种单通道丢失），并与 `frozen/final_evaluation.json` 逐项比对。

**已验证（2026-10-31）：** 7 个配置全部与冻结记录一致，`max_abs_diff = 0.0`（容差 1e-12），`all_match = true`。确认性结论为**负面/窄贡献**：J_component 下 robust k8（0.7818）不高于 normal k8（0.8001），Full 14 最高（0.8115）；J_system 下最高点估计是 normal k8（0.8267）。开发期嵌套 CV 优势未在保留测试复现。

## 4. 事后全通道插补

`imputation/` 内为自包含分析，明确标注**事后、探索性**（见 analysis_plan，非预注册，不改变冻结比较）。三种插补器仅用其他已装通道、在开发数据上无标签拟合：训练特征**均值**、**Ridge**（alpha 1、标准化）、**Extra Trees**（120 树、min leaf 2、max_features 1.0、种子 20261030）。原分区、冻结子集与 RF 参数不变；2,000 次成对聚簇 bootstrap（种子 20261030）。

**验证：**
- `python imputation/validate_results.py`：向量化 bootstrap 对比显式重采样，72 项比较，`maximum_absolute_difference = 0.0`，通过。
- `python imputation/supplementary_imputation.py` 已在隔离副本端到端运行（39.6 秒），基线检查与原始冻结分数差为 0.0（1e-12 内）；包内 `outputs/` 为原始运行，未被覆盖。两次运行的 summary.csv 完全一致。

区间含零**不**证明等效；结果不支持"待机模型普遍优于全通道插补"的说法。

## 5. 目录价格情景

```
python scripts/verify_cost.py
```

价格为 2026-10-30 访问的**公开供应商/厂商目录价**，未联系供货商、无报价/发票/到货价；产品为类别代理、非原台架器件识别。复算总价（USD，不含共同 EPS1，其价格未知且抵消）：normal k8 8015.83、robust k8 6340.26、full14 11594.32，与记录一致；成对差价一致；记录明确为目录价而非报价。税/运费/关税/折扣/安装/校准均排除；价格未用于选配置。

## 6. 关键区分与限制

- **冻结点估计**（一次性保留测试）与 **bootstrap 均值**（事后重采样）是不同量，不得混用。
- 同一 294 周期测试集已用于原始评估与事后分析，事后结果为探索性、非独立确认证据。
- 贪心搜索为启发式（候选评估复杂度 O(k|S_all|)），不称全局最优。
- 2,205 个工作周期不等于 2,205 台机器；单台架结果不证明跨机器迁移、未知故障识别、渐变退化验证或寿命可靠度。
- 虚拟量（CE/CP/SE）不当作独立低成本传感器；传感器数量不当作货币成本；诊断准确率不是寿命可靠度。

## 7. 验证状态

| 项目 | 状态 | 方式 |
|---|---|---|
| 冻结保留测试分数 | **已验证** | reproduce_frozen.py，完全一致 0.0 |
| 插补 bootstrap 计算 | **已验证** | validate_results.py，完全一致 0.0 |
| 插补端到端运行 | **已验证** | 隔离副本，基线 1e-12 一致 |
| 目录价格计算 | **已验证** | verify_cost.py，完全一致 |
| 主稿图 | **作为已验证产物随包提供** | `figures/Figure_01…Figure_10` 编号与主稿一致，本包内不由归档脚本重生成 |
| 归档绘图/分析脚本 | **本包内不可运行** | 见 `archive/README.md`，其假设原始项目目录（`reports/final/...`、`reports/local/...`），且 `ROOT=parents[1]` 解析到 `archive/` |
| 从 UCI 重新下载与特征重建 | 本包未执行 | 需联网，已写明哈希门禁 |
| 跨机器/物理部署 | 不适用 | 超出研究范围 |

**范围边界（不得夸大）：** 可运行入口复现冻结点估计、全通道插补分析与目录价格计算。最终稿图作为已验证产物随包提供，而非通过归档脚本重生成；归档脚本是证据记录，不是可运行路径。不承诺在本包内通过执行归档脚本来复现每一个数值和每一张图。
