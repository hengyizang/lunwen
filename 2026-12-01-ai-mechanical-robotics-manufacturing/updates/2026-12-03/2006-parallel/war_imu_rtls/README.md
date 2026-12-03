# Multimodal IMU–RTLS manufacturing WAR：原件与可复现性审计

候选数据：**Multimodal Worker Activity Recognition Datasets for Manufacturing: RTLS and IMU**，固定 Zenodo 记录 `23266446`，数据 DOI `10.5281/zenodo.23266446`。配套论文为 Sbaragli 与 Nardello，*Sensors* 2026，DOI `10.3390/s26206665`。

## 为什么满足主清单门槛

- **实际 AI 实验**：Gross WAR 在真实 RTLS 数据上比较 Industrial DBscan、LSTM、RF，aggregate micro-F1 为 87%、86%、82%；Fine WAR 比较 Transformer、ResNet、SqueezeNet，macro-F1 为 82.0%、84.3%、85.2%。
- **原始数据可访问**：Zenodo 固定记录含一个 `WAR_Dataset.zip`，82,946,920 bytes；平台 MD5 与完整下载一致。压缩包展开为 27 个文件、249,789,861 bytes。
- **时间、版本和许可可核对**：数据记录 publication date 为 2026-10-09，record created 为同日，record updated 2026-10-20；没有显式 version；许可 CC BY 4.0。论文在 2026-10-21 上线。
- **可复现实验信息**：论文给出模型、窗口、分区原则与主要结果，原件含特征、标签和数据说明；但精确 split manifest 和部分传感器字段存在实质缺口，见下文。

## 独立复核结果

| 项目 | 论文或归档声明 | 实际原件 |
|---|---|---|
| Gross WAR 规模 | 814,065 RTLS samples | `input_gross.csv` 与 `label.csv` 均为 814,065 行；8 类计数已重算 |
| Gross 精确划分 | `GrossSplit.xlsx` 的 `Split` sheet 给出 day/setup/operator/subset | 该 sheet 在 XLSX XML/openpyxl 层面为 **0 个非空单元格**；只能从正文和说明文件恢复部分规则，不能恢复完整精确划分 |
| Fine WAR 规模 | 超过 100 万 samples、50 个完整装配、3 workers | 公开 CSV 共 1,215,951 行；`range.xlsx` 只有 **49** 个完整装配区间。Day 4 / operator 2 为 4 次，其余 day/operator 为 5 次 |
| Fine 传感器 | 两个 IMU + RFID smart glove | 公开 fine CSV 只有 timestamp、delta、单组 AccX/Y/Z、Qi/Qj/Qk、label；未见第二 IMU 或 RFID/tag/RSSI 列。主清单将“实验系统配置”与“公开文件覆盖”分开 |
| Basic operation 划分 | 重复片段随机 70/15/15，保持类别分布且不重叠 | 只给原则，未给 repetition manifest 或随机 seed；不能精确重建论文 test set |
| 字段质量 | 13 个 basic-operation CSV 应使用统一 label | `phil_recording5.csv` 的最后一列误命名为 `Var9`，值恒为 4；代表子集保留原字段名证据并映射为统一 `Label` |

## 留出与泄漏边界

- Gross LSTM/RF 目标比例为 70/15/15，原则上按 recording-day × setup 成组；Day 2/Setup 5 和 Day 2/Setup 8 再按 operator 分开。同一 operator 在同一组合内不跨集合，且论文称先分区后提特征。这比逐行随机拆分稳健。
- 但官方精确 `Split` sheet 为空，说明文件只举出 test 含 Day2/Setup8、Day2/Setup7、Day1/Setup2，无法核对每个 setup/operator 的真实归属，也无法重算比例。
- Fine 完整装配以 Day 1–3 / Day 4 / Day 5 对应 train/validation/test；这是按 recording day 留出，但操作者 1/2 同时出现在各集合，评估的是跨日而非未见操作者泛化。
- 第三位操作者的 isolated basic operations 经随机 repetition 划分，但没有发布 repetition 边界清单和 seed；精确 test 不可复现。论文只报告单次 seed，没有多 seed 均值或标准差。
- Transformer 使用 30 个提取特征，而 CNN 使用原始窗口，因此三者结果同时混合了模型与输入表示差异，不是纯架构对照。

## 文件说明

- `raw/zenodo_record.json`：Zenodo 固定记录 API 响应。
- `derived/archive_inventory.csv`：27 个归档成员的大小和 CRC32。
- `derived/audit_summary.json`：规模、标签计数、校验和、缺失字段与 split 缺口。
- `derived/gross_dimension_sheet.csv`：Gross workbook 的 Dimension sheet 派生表。
- `derived/fine_complete_assembly_ranges.csv`：49 个完整装配边界。
- `representative_subset/`：按类或按源文件等距抽取的小型 CC BY 4.0 代表子集，不是论文划分，也不能用于重算论文分数。
- `audit_war.py`：从完整官方 ZIP 重建上述表格并验证 MD5/CRC。

完整 82.9 MB ZIP 因主仓库避免重复镜像而不随交付；从固定 Zenodo 记录下载后运行 `python audit_war.py` 即可重建。需要 `pandas` 与 `openpyxl`。

