# 候选证据包：CFD 波纹通道随机森林代理数据集（Mendeley Data v7）

## 结论

**建议列入 AI × 机械主清单，但必须标成“旧数据集的新版本”，不能写成 2026-11 首次公开的新数据。** 数据集首版于 2026-05-18 公开；当前 v7 于 Mendeley 页面标为 2026-11-06 发布。v7 提供可直接访问的 CFD 原始派生表、固定划分、预测、指标和随机森林重训脚本，许可为 CC BY 4.0。关联论文在机械热流体/传热场景中完成了真实 AI 代理建模实验。

本包从官方 v7 ZIP 按字节范围提取 4.1 MB 关键文件并逐项核对 ZIP CRC；没有把本地或 GitHub 内容当作选题/事实来源。独立审计结果见 `derived/audit_summary.json`。

## 可核对身份、版本与日期

| 项目 | 核验结果 |
|---|---|
| 数据集 | *CFD-informed machine learning surrogate dataset for thermo-hydraulic prediction in partially porous wavy channels* |
| 当前版本 DOI | `10.17632/5b5n3cg32n.7` |
| 首版 | v1，Mendeley 页面：2026-05-18 |
| 当前版 | v7，Mendeley 页面：2026-11-06；DataCite created/registered：2026-11-06 19:53:57 UTC（上海时间为 2026-11-07） |
| 官方 ZIP | 608,584,992 bytes；122 个 ZIP 对象；S3 Last-Modified 2026-11-06 17:16:43 UTC；ETag `95dca1eb9c635e9bf34e0fca2d6328c4-30`（分段 ETag，不当作 MD5） |
| 许可 | Creative Commons Attribution 4.0 International |
| 论文 | *Machine learning surrogate for CFD-based prediction of heat transfer and pressure drop in partially porous wavy channels* |
| 论文 DOI | `10.1016/j.aitf.2026.100051`；*AI Thermal Fluids*，volume 8，article 100051 |
| 论文日期处理 | Crossref DOI 创建/首次注册元数据：2026-09-16；Crossref 只给 `published: 2026-12` 月粒度。2026-12 是卷期月，不据此反推首次公开日。审计时出版方 PDF 仍标 `Journal Pre-proof`。 |

v7 与 v6 同在 2026-11-06 发布；官方比较页把归档名从 `...Surrogate_v2.zip` 改为 `...Surrogate_version3.zip`，但未给逐文件变更日志。因此可以确认“v7 是实质可用的当前归档”，**不能仅凭公开元数据断言 v6→v7 的具体算法增量**。

## 数据、任务与 AI 实验

- 数据：4,608 条 CFD 派生样本，无缺失、无重复特征向量。
- 特征：`Re, Pr, Da, epsi, Hp_mm, a_mm, Lw_mm`。
- 目标：平均 Nusselt 数 `Nuavg` 与压降 `DelP_Pa`。
- 几何单位：官方“18 geometric configurations”实际为 6 个 `(a_mm, Lw_mm)` 几何组 × 3 个 `Hp_mm` 厚度；LOGO 按 6 个波幅/波长组留出，并把该组全部 3 个厚度一起留出。
- 工况单位：`Re × Pr × Da × epsi = 4^4 = 256`；计入 3 个 `Hp_mm` 后，每个几何组 768 条，6 组共 4,608 条。
- 模型：两个 `RandomForestRegressor`，各 800 棵树，`min_samples_leaf=2`，`random_state=42`，分别预测 `Nuavg` 和 `DelP_Pa`。

### 评估证据（本包从归档预测文件复算）

| 协议 | 输出 | R² | MAE | RMSE | 解释 |
|---|---:|---:|---:|---:|---|
| 固定随机 80/20 | Nuavg | 0.999143 | 0.083819 | 0.276695 | 训练 3,686、测试 922；同一完整因子网格内插值 |
| 固定随机 80/20 | DelP_Pa | 0.999991 | 0.639853 Pa | 1.997940 Pa | 全部几何组和全部 Re 水平同时出现在训练与测试 |
| 6 折 LOGO（折均值） | Nuavg | 0.978920 | 0.618031 | 1.222668 | 每折留出 1 个几何组，测试 768；每条样本恰作一次测试 |
| 6 折 LOGO（折均值） | DelP_Pa | 0.997534 | 11.261996 Pa | 18.538221 Pa | 最难 G06：R² 0.985742，RMSE 84.744 Pa |
| 4 折留一 Re（折均值） | Nuavg | **-0.409153** | 4.889792 | 5.609038 | 未见 Reynolds 水平外推失败；Re=25 折 R² -2.574230 |
| 4 折留一 Re（折均值） | DelP_Pa | **-2.907005** | 213.671943 Pa | 359.043537 Pa | Re=25 折 R² -12.767805 |

随机 80/20 的存档预测与发布指标完全一致。按归档脚本在当前环境独立重训后，`Nuavg` 指标完全一致；`DelP_Pa` 的 MAE 与 RMSE 分别只相差约 `1.03e-5` 和 `5.25e-6`，属于实现/runtime 级微差。

## 留出、泄漏与有效性审计

1. **随机划分不泄漏完全相同的特征行，但评价问题偏弱。** 训练/测试共享全部 6 个几何组、4 个 Re、4 个 Pr、4 个 Da、4 个孔隙率及 3 个厚度水平，所以近满分只证明离散全因子网格内插值，不是新几何或新工况泛化。
2. **LOGO 是按波幅/波长组阻断。** 每折训练 3,840、测试 768；测试几何组与训练几何组不交叉，且该组的 3 个厚度都在测试侧。这比随机划分更合理，但只有 6 个组，且工况网格仍相同。
3. **留一 Re 是外推压力测试。** 4 折分别完全留出 Re = 25/100/250/500，每条样本恰测试一次。负 R² 显示随机森林不能可靠外推到未见 Reynolds 水平；主清单不可只摘随机划分近满分。
4. **来源同质性。** 全部真值来自同一 CFD 生成流程；没有独立求解器、外部实验台或真实运行数据验证。因此应称 CFD surrogate benchmark，而不是已证明可部署的物理系统模型。
5. **复现覆盖不对称。** v7 的最终脚本只完整重训随机 80/20。LOGO 和留一 Re 提供固定折、逐折预测和指标，足以复核指标与折结构，但归档中没有对应的完整训练脚本；阻断验证只能“结果复算”，不能从脚本端完全重建。

## 论文—数据版本关系

出版方论文的数据可用性声明仍指向 v1 DOI `10.17632/5b5n3cg32n.1`。本包取的是 v7；v7 自述支持已发表论文且其存档指标与论文报告值相符，但不能把论文写成“使用了 2026-11 的 v7 训练”。推荐表述：**数据首版 2026-05-18；论文 DOI 元数据 2026-09-16；当前数据修订版 v7 2026-11-06。**

## 本包内容与再分发

- `raw/`：从官方 v7 ZIP 提取的长表、三类固定划分、预测、指标、数据字典、趋势检查和随机协议重训脚本；三个较大的 CSV 以无损 `.csv.gz` 保留，Pandas 可直接读取，解压后与 `derived/extracted_manifest.csv` 所记官方内容逐字节一致。
- `derived/zip_inventory.csv`：122 个 ZIP 对象的中央目录清单。
- `derived/extracted_manifest.csv`：每个提取文件的归档偏移、压缩大小与 ZIP CRC32。
- `derived/audit_summary.json`、`derived/recomputed_metrics.csv`：结构、划分与指标复核结果。
- `official_metadata/`：DataCite、Crossref 和官方归档 HTTP 头快照。
- `audit_wavy.py`：独立重训与审计脚本。
- `SHA256SUMS`：本包文件 SHA-256。

这些原作者文件依据数据集的 CC BY 4.0 许可保留归属后再分发。作者：Prince Kumar、Krishna Murari Pandey；来源 DOI：`10.17632/5b5n3cg32n.7`。本审计未改动 `raw/` 的值。

## 最小复现

```bash
python -m pip install numpy pandas scikit-learn
python audit_wavy.py
sha256sum -c SHA256SUMS
```

通过标准：脚本输出 `"status": "PASS"`；当前包已实测通过。

