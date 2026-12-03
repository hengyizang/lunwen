# Swarm‑Steward SAR v3.0：机器人方向小型可复核交付包

## 来源、版本与日期

- 固定数据记录：<https://doi.org/10.5281/zenodo.23391026>
- 概念 DOI：<https://doi.org/10.5281/zenodo.20643213>
- 马拉加大学机构记录：<https://portaldelainvestigacion.uma.es/documentos/6a3d66518dab2d35b2b1e107?lang=en>
- NAMUR 项目论文页：<https://namurproject.com/publications.html>
- Zenodo v3.0 创建/发布日期：**2026-10-15**。官方固定记录含 8 个顶层文件，共 **1,163,433,997 bytes**。

版本必须分开理解：v1（`10.5281/zenodo.20643214`）发布于 2026-06-25；v2（`10.5281/zenodo.23317897`）在 2026-10-15 实质增加 20 个单源 YOLO26 专家、125 个跨源结果和数据重建流程；v3 同日发布，文件与 v2 相同，只给落地页增加图表和一段标注视频。因此当前版本写 v3.0，但“实质更新版本”应写 v2。

配套论文 *One Operator, Many Robots: Natural-Language Command of UAV–UGV Teams for Search, Victim Detection, and Rescue* 截至本次核验仍为 SSRR 2026 accepted/in press，权威页面没有给出正式论文 DOI。不要错误绑定早期基础系统论文 DOI `10.1109/ICUAS69441.2026.11598684`。

## 本包覆盖与校验

本包不含 1,161,090,907-byte 的 `A_detector.zip` 权重总包，只保留：

1. `official_archives/B_aerialperson_mix.zip`：完整标签、划分清单和重建程序；
2. `official_archives/C_search_experiments.zip`：完整现场实验摘要；
3. `official_archives/D_release_metadata.zip`：发布元数据、许可、来源和官方校验信息；
4. `A_selected/`：从固定 A ZIP 中以 HTTP Range 提取的 **18 个**评测/复现文件。提取时验证 ZIP CRC 和未压缩尺寸；
5. `source_metadata/zenodo_23391026.json`：官方固定记录 API 快照；
6. `scripts/`：Range 提取器和只用 Python 标准库的独立审计程序。

运行：

```bash
python scripts/audit_deliverable.py
sha256sum -c SHA256SUMS
```

## 许可与再分发边界

- Zenodo 记录、标签、清单、表格、报告、图和脚本：**CC BY 4.0**。
- 检测器权重：**AGPL-3.0**；本包没有复制权重。
- SARD、HERIDAL、LADD、NOMAD 原始图片没有被 Zenodo 重新分发或重新许可；本包也不包含图片。重建仍分别受各供应方条款约束，并需要 Roboflow/Kaggle 凭据。
- 完整重建预计下载约 21 GB、生成约 15 GB；`B` 中的逐图 SHA-256 可检查供应方是否重新编码。

## 数据规模与实际 AI 实验

AerialPerson‑Mix 有 **3,985 张**航空人员图片定义：3,188 train、797 validation；标签分别包含 7,792 和 2,188 个 person boxes。五个全源 YOLO26 模型（n/s/m/l/x）和 20 个单源专家均有实际训练与评测，`specialist_sweep_metrics.csv` 共 125 行（25 个模型 × 5 个验证目标）。

独立重算 pooled-validation mAP50–95：

| 模型 | 四源训练 | 单源专家范围 |
|---|---:|---:|
| YOLO26n | 0.411862 | 0.093158–0.176021 |
| YOLO26s | 0.468592 | 0.140450–0.227646 |
| YOLO26m | 0.487434 | 0.130532–0.235578 |
| YOLO26l | 0.502236 | 0.070700–0.234501 |
| YOLO26x | 0.500143 | 0.109032–0.261700 |

实体部分有 12 个户外 SAR 案例、4 个受害者位置和 46 条逐无人机遥测摘要，覆盖 1、2、4 架 DJI Mini 4 Pro。

## Split、泄漏和解释边界

- 各来源的 `original_id` 没有跨 train/validation 重复；但 NOMAD 的 100 名 actor 中有 **88 名同时出现在两边**，不是 actor-held-out，距离层也同时出现。
- 当前 `validation` 是开发/选模集合，不是独立 test。四源模型用 `mixed_val` 选 checkpoint，单源专家用自身来源 validation 选 checkpoint，之后仍在同一验证集合上报告。
- 四源模型训练 3,188 张图；单源专家只训练 788–800 张图。性能差不能只归因于“多源更泛化”，还混入训练量差异。
- 现场 `best_candidate` 是知道参考坐标后回溯挑选的合理候选，不是操作员确认标签；发布物没有逐事件原始日志，confidence 不能由当前 CSV 重算。
- UAV 数量与高度、云台角、速度和地形共同变化，不能把结果当作机群规模的因果实验。
- 操作员确认成功率与 UGV 导航只做能力展示，没有量化评测。
