# 候选增量：机器人主动学习发现全天然塑料替代材料

## 收录建议

建议作为 **AI × 智能制造 / 机器人材料实验** 的新数据条目候选，但日期和论文关系必须拆开写：真实机器人—机器学习实验最初发表于 2024 年；2026 年 11 月 16 日的 Nature Protocols 论文给出可执行工作流，Zenodo 记录则创建于 2026 年 6 月 23 日、元数据出版日为 2026 年 11 月 16 日，并于 11 月 24 日更新。不能把 2024 年实验误称为 2026 年首次完成的新实验。

候选达到主清单的实际 AI 实验门槛：OT-2 液体处理机器人先制备 286 个四组分纳米复合膜，以 SVM 分类器定义可行设计空间；随后经过 14 轮主动学习制备 135 个样本，用五折训练的 ANN 预测光学、阻燃和机械属性并完成逆向材料设计。原论文报告 SVM 建议的 A 级配方成功率超过 94%，ANN 最终多属性 MRE 约 17%；无数据增强时 MRE 超过 55%。

## 固定身份、日期、许可与规模

| 项目 | 核验值 |
|---|---|
| 2026 protocol DOI | `10.1038/s41596-026-01449-4`；Version of record 2026-11-16 |
| 原始 AI 实验论文 | `10.1038/s41565-024-01635-z`；2024-03-18 |
| 数据/复现记录 | `10.5281/zenodo.20807885` |
| Zenodo 时间 | created 2026-06-23 16:17:49 UTC；metadata publication date 2026-11-16；updated 2026-11-24 16:41:17 UTC |
| 版本 | 固定 record 20807885；元数据无显式 version 字符串 |
| 许可 | CC BY 4.0 |
| 官方文件 | `Dataset.xlsx`，50,180 bytes；MD5 `01e6668f7076129fe7bf13ab79482267`；SHA-256 `12d0114b983d4e524d30845124e9231b25e004e1eda863bc90e95c2bec010890` |
| 当前工作簿 | 6 sheets、637 个带 Sample ID 的表行；其中 632 行有完整组成，不能把跨 sheet 行数直接当作 632 次独立机器人实验 |

## 工作簿实际覆盖

| Sheet | 带 ID 行 | 完整组成 | 唯一组成 | 说明 |
|---|---:|---:|---:|---|
| Design_Space_Train | 286 | 286 | 286 | 四等级 SVM 训练库；A/B/C/D = 132/36/46/72 |
| Design_Space_Test | 35 | 35 | 35 | 与设计空间训练组成零精确重叠；A/B/D = 20/6/9 |
| Active_Learning_Train | 163 | 163 | 154 | 9 个重复组成行；行数与论文所称 135 个主动学习实样不一致，未提供 loop/provenance 列解释增量 |
| Active_Learning_Test | 15 | 15 | 15 | 15/15 组成均在 train 中出现，不能作为组成级留出 |
| DS_Model_Expansion | 90 | 90 | 90 | 加入 chitosan 的五组分可行域扩展 |
| AL_Model_Expansion | 48 | 43 | 43 | ID 44–48 只有编号，其余字段为空 |

所有 sheet 已无损转换为 `derived/*.csv`；原始 XLSX、Zenodo API、Crossref 与 PubMed 元数据均保留在 `raw/`。

## 关键泄漏与数据错误

论文文字把测试点称为没有输入模型的测试数据，但当前 Zenodo 工作簿不能按其 sheet 名直接复现这一边界：

1. `Active_Learning_Test` 的 15 个组成全部在 `Active_Learning_Train` 中精确出现。
2. 15/15 测试行的全部属性值都可由同组成训练行恢复：断裂应变从百分数除以 100 并四舍五入到两位；其中 14 行还交换了 TIR/TUV 两列，1 行保持原顺序。
3. 这不是轻微的近邻问题，而是训练—测试行级派生关系；若按当前两个 sheet 直接训练和评分，会发生完全的标签泄漏。
4. `Active_Learning_Train` 有 163 行而论文/2026 protocol 摘要报告 135 个主动学习制备样本；发布包没有 loop、批次、试件或“哪些行进入论文训练”的冻结清单。
5. 同一组成的重复膜可能是有意义的物理重复，但工作簿没有 specimen/batch 标识；统计单位只能保守写为表行/组成，不能把每行视为独立材料设计。

`derived/active_test_overlap.csv` 给出逐测试行对应的训练行与列转换；`derived/audit_summary.json` 为机器可读结论。主清单应同时保留论文报告成绩与“当前公开 workbook 的 active-learning split 污染”这一限制。

## 复现边界

- 设计空间 train/test 组成互斥，且原论文给出了 SVM 的实体制备验证，因此可核查 SVM 阶段的数据与实验规模。
- ANN 阶段论文报告五折交叉验证和独立测试点，但当前 workbook 的命名 train/test 不满足该声明；需要作者提供修正版划分或原论文时点的冻结 manifest 才能无泄漏重跑最终 MRE。
- 2026 protocol 声称模型训练数据和 Python 代码均归档在该 Zenodo DOI；固定记录目前只有一个 `Dataset.xlsx`，没有代码文件，也没有环境、种子、权重或超参数快照。记录仅在元数据中给出一个可变 repository URL。
- 数据增强在实样周围生成约 1:1000 的虚拟点。虚拟点只应进入训练折，不能跨折由同一实样派生后分散，否则五折结果会共享同一物理母样；公开工作簿没有虚拟点或其 parent ID，无法审计这一点。

## 验证

```bash
python scripts/audit_workbook.py
sha256sum -c SHA256SUMS
```

审计脚本实测通过，固定结论为：6 sheets、637 个 ID 行；设计空间组成交集为 0；active-learning test 的 15/15 行均与 train 有精确组成和派生标签对应。
