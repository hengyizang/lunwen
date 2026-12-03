# 智能制造候选：半导体 PVD AlCu v2 虚拟量测数据

## 建议

**建议作为一个高质量遗漏补入主清单，但必须把 2025 v1、2026 论文和 2026 v2 分开。** 当前 v2 是真实 Infineon 半导体制造设备测试数据，公开了工艺聚合量、17 点膜厚/电阻/电阻率、时间戳、批次、设备及质量标记。数据许可、版本链、原始文件和实际 AI 实验均可核验。本轮还在当前 v2 上完成了不使用后量测字段的固定基线，并比较随机、按 lot 分组和时间留出。

这不是 12 月新发布：v2 的声明发布日期是 **2026-10-17**，Zenodo 技术记录于 **2026-11-07** 修改；本轮只是补收未进入 D01–D88 的高质量遗漏。

## 一手来源与版本

- 当前数据：<https://zenodo.org/records/23442538>，DOI `10.5281/zenodo.23442538`，CC BY 4.0。
- v2：Zenodo version index 1；Created `2026-10-17T21:47:09Z`，Modified `2026-11-07T11:00:44Z`，record-declared publication date `2026-10-17`。页面显示 “Version v2”，API 元数据没有单独语义 version 字段。
- 旧 v1：<https://zenodo.org/records/16881338>，DOI `10.5281/zenodo.16881338`，公开于 2025-08-15。v1 含 AlCu 和 WTi 四个 CSV。
- 论文：Mević, Laber & Krivić，*Application of Multi-Output Regression and Feature Selection Methods in Semiconductor Manufacturing*，DOI <https://doi.org/10.3233/FAIA251482>。
- 出版方页面标明 **First published online 2026-08-25**。`ECAI 2025` 是卷/会议系列标识，不能冒充精确上线日期。

v2 只包含扩展后的 AlCu 单表；页面虽称 WTi “unchanged from Version 1”，但 WTi 文件实际只存在于 v1 记录。v2 AlCu 与 v1 AlCu 的 wafer ID 不能直接关联。

## 当前 v2 原始数据审计

官方唯一文件 `apc_spc_AlCu_inputs_outputs.csv`：

- 15,316,543 bytes；官方 MD5 与本地一致：`e62fe8e15a1fa330588ef1b30765c5fa`；
- SHA-256：`32af2d4508da45b0c7235db7b6923f3e1b19729d91e3b593a0d0135eba6a74b1`；
- 文件第一行是题名，第二行才是分号分隔表头；正确读取为 **5,208 行 × 178 列**；
- 110 个数值工艺聚合特征、17 个膜厚目标、17 个电阻、17 个派生电阻率，以及均值、质量标签和元数据；
- 2,951 个 lot、16 个 equipment、6 个 machine；时间覆盖 2021-07-31 至 2025-05-31；
- `bat_id` 和 `wafer_id` 在 5,208 行中均唯一；没有完全重复行，也没有完全相同的 110 维工艺向量；
- 110 个工艺字段共有 75,316 个缺失单元，必须在训练折内插补；
- 公开值经每变量独立乘法缩放，保持相对变化但单位和跨统计量代数关系不保留。因此误差只能写为发布尺度的 arbitrary units。

后量测字段 `RAW_VALUE_r_*`、`RAW_VALUE_*`、`mean_thickness`、质量标签都不得作为膜厚预测输入。尤其 `RAW_VALUE_*` 是由膜厚和电阻构成的电阻率；把它们混入特征会造成直接标签泄漏。

## 已发表 AI 实验（旧 v1）

出版方全文可核：

- 数据：AlCu 4,848 wafer、97 特征、17 目标；WTi 1,740 wafer、108 特征、17 目标；采集于 2021–2023；
- 模型：XGB、Random Forest Regressor、Decision Tree Regressor；
- 划分：随机 80% train / 20% test；随机搜索以 negative MSE 选超参数；
- AlCu 全特征 XGB：MAE 8.39、RMSE 11.86、R² 0.71；
- WTi 全特征 XGB：MAE 0.53、RMSE 0.80、R² 0.67；
- 特征选择：ProjSe、DT、RF、XGB；AlCu 的 XGB 选特征模型 R² 0.75，WTi 为 0.68；
- 稳定性以五折比较、每种方法运行五次；AlCu ProjSe 稳定指数 0.99，WTi XGB 为 0.96。

这些数字只属于 v1。当前 v2 AlCu 增至 5,208 行和 110 个工艺字段，且 ID 不可链接，故不能把论文成绩标作 v2 复现结果。WTi 文件虽未改变，也只能从 v1 DOI 获取。

## 当前 v2 独立固定基线

`audit_pvd_v2.py` 只使用 110 个前工艺数值字段预测 17 点膜厚；插补器仅在训练侧拟合。模型为固定 ExtraTrees（200 trees，`min_samples_leaf=2`、`max_features=0.7`、seed `20261203`），没有测试集调参。

| 划分 | train/test | lot 跨分区 | equipment 跨分区 | MAE | RMSE | 平均 R² |
|---|---:|---:|---:|---:|---:|---:|
| 记录随机 80/20 | 4,166 / 1,042 | 593 | 16 | 1.2491 | 1.6697 | 0.7135 |
| 时间前80%/后20% | 4,166 / 1,042 | 0 | 13 | 1.4121 | 1.8590 | 0.6173 |
| lot 分组 80/20 | 4,156 / 1,052 | 0 | 16 | 1.2473 | 1.7030 | 0.6989 |

时间外推从随机 R² 0.7135 降至 0.6173，表明随机行拆分高估未来工艺分布上的性能。lot 分组下降较小；随机测试中 593 个 lot 同时出现在训练集。

## 划分与可复现性风险

1. 论文只写随机 80/20，未给 seed、冻结索引或按 lot/equipment/time 分组；v1 又没有当前版时间/设备元数据，无法复核真实外推。
2. 论文的随机搜索、特征选择和最终 80/20 之间没有给出完整嵌套顺序或独立模型选择测试集；不得把测试 R² 当部署泛化保证。
3. 当前 v2 的时间跨度延长到 2025，分布和列均改变；旧 AlCu 数字不可移植。
4. 同一设备在随机、lot 分组和时间拆分中仍可能跨训练/测试；本轮没有声称未见 equipment 泛化。
5. 数据是设备测试活动而非全量生产，且高频传感器轨迹、物理单位、逆缩放、精确量测坐标和阈值未公开。
6. 作者称模型正处于生产实施与进一步验证阶段；论文结果不是已完成的在线闭环生产验证。

## 本候选目录

- `zenodo_record.json`、`zenodo_v1_record.json`：官方 API 版本/许可/文件哈希快照；
- `audit_pvd_v2.py`：当前 v2 的结构、泄漏和固定基线脚本；
- `derived/audit_summary.json`：机器可读复核；
- `derived/alcu_v2_equipment_time_160.csv`：按 16 个 equipment 各取 10 个时间分散样本的 CC BY 4.0 代表子集；
- `source_manifest.csv`：原件与子集的来源、归属、规模和校验和。

完整 15.3 MB 原件不随候选交付；从官方 DOI 下载到 `raw/apc_spc_AlCu_inputs_outputs.csv` 后可直接运行审计脚本。
