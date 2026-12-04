# 候选：MCC5-THU → Ottawa 轴承故障分类可复现实验 v3

## 收录判断

**建议作为“新实验/软件证据”收录，并与既有原始数据条目分开。** 原始数据并非 2026-11 新采集：

- MCC5-THU 固定为 Mendeley v1，DOI `10.17632/6s3dggj9mw.1`，2026-01-06 首发，CC BY 4.0；
- Ottawa 固定为 Mendeley v2，DOI `10.17632/msxs4vj48g.2`，2026-02-09 首发，CC BY 4.0；
- 新增量是 Zenodo 可复现实验发布 v3，DOI `10.5281/zenodo.24503848`。该版本 2026-11-24 创建，2026-12-03 14:10:49 UTC 更新；总称 DOI 为 `10.5281/zenodo.24370284`。v1（2026-11-19）只有 1,242,193-byte ZIP；v2（2026-11-20）受限且无公开文件；v3 公开 1,969,883-byte 实验 ZIP，并增加 2,345,088-byte 原始测量图包，因此是实质可访问性与内容更新，而非未来卷期日期。

## 实际 AI 实验

- 任务：二分类轴承故障；59 条 MCC5-THU source recordings → 32 条 Ottawa target recordings。
- 输入/时间配置：5 组固定 feature/window arms；主臂为 T0/16 features。
- 模型：physical-time SNN、memoryless SNN、RF、Extra Trees、SVM 及集成，共 11 类；4 种决策规则。
- 训练与阈值：source-only，3 外层 × 2 内层 stratified group CV；校准与阈值选择不使用 Ottawa。
- 固定复现参数：seed `20261116`；SNN seeds `11,23,37`，60 epochs，64 hidden neurons；RF/ET 各 250 trees；膜时间常数 1.0 s。

独立复算序列化预测得到：

| 设置 | Ottawa ROC-AUC | Macro-F1 | 正确记录 |
|---|---:|---:|---:|
| physical-time SNN，9 features，raw 0.5 | 0.9765625 | 0.8745098 | 28/32 |
| continuous Extra Trees，9 features，raw 0.5 | 0.98046875 | 0.9061584 | 29/32 |
| primary SNN，16 features，source-derived threshold | 0.728515625 | 0.7702564 | 25/32 |
| T2/16 continuous Extra Trees，source-derived threshold | 0.9921875 | 0.9687195 | 31/32 |

## 实验单位与泄漏边界

- `source_group_splits.csv` 有 177 行：三个外层 fold 均为 8 个训练工况组、4 个测试工况组，复算确认 train/test group overlap 为 0。
- Ottawa 的 32 条记录是 **两台物理电机/类别**（健康与故障各 16 条条件记录），不是 32 台独立电机。作者协议也明确 `target_motor_identity_independent_validation=false`。
- Ottawa 标签只用于探索性评价；7,200 条序列化 target prediction 全部标记 `target_used_for_training=False`，但不能把 225 个模型/规则组合或 32 条条件记录当作独立物理重复。
- 12 个 source groups 是工况组，不是 12 台独立电机；源侧 cluster bootstrap 也只能解释为工况组不确定性。
- 原始 MCC5-THU source 记录为 90 s、12.8 kHz（1,152,000 samples/record）；Ottawa 为 10 s、42 kHz（420,000 samples/file）。窗口内相关性不能作为新增独立试验。

## 数据覆盖、许可与再分发

- 本包合法提取了 v3 中 CC BY 4.0 的小型实验结果：四张 publication CSV、完整 source group split、source OOF scores、Ottawa record-level predictions、协议与验证 JSON；未重复分发 8.9 GB MCC5-THU 原始包或 Ottawa 全量原始记录。
- `representative_data/` 共覆盖 225 个 Ottawa 模型/arm/规则组、每组 32 条 recording-level prediction（7,200 行），以及 55 个 source model/arm 组的 OOF scores（3,245 行）。
- 原始数据入口：
  - https://doi.org/10.17632/6s3dggj9mw.1
  - https://doi.org/10.17632/msxs4vj48g.2
- 实验发布入口：https://doi.org/10.5281/zenodo.24503848

## 包内文件

- `audit_release.py`：从序列化 CSV 独立复算关键指标、分组互斥与 target-use 标记。
- `audit_report.json`：本地审计结果（PASS）。
- `official_metadata/`：Zenodo record/version API 与 DataCite 两个原始数据 DOI 快照。
- `representative_data/`：开放实验结果的原样代表性提取。
- `SHA256SUMS`：包内所有文件校验和。

运行：`python audit_release.py`。脚本直接读取本包 `representative_data/` 并重写 `audit_report.json`。

