# D66：RoboInF-4K v1.0.0 公开评测输入、manifest 与清洗审计

## 来源与版本

- 数据：<https://huggingface.co/datasets/JGuo666/RoboInF-4K>
- 项目：<https://sjtu-deepvisionlab.github.io/RoboInF/>
- 论文：<https://arxiv.org/abs/2611.30555v1>
- 首次公开：2026-11-23；本批快照：2026-12-03。
- 基准版本：v1.0.0；数据 revision：`1893df2369cd9316f4ef56928252ae309d90471d`。
- 许可：RoboInF-4K RGB 与标注为 CC BY 4.0；第三方 RoboTwin 2.0 资产为 MIT。归属与第三方声明保存在 `raw/`。

## 本批文件覆盖

`raw/` 保留官方字节：

- `evaluation` 的验证/测试 case 与 scene 四个 JSONL，共 1,722 个唯一 case ID；
- `manifests/train.jsonl` 与 `manifests/val.jsonl`，共 3,381 条公开专家示范索引；
- 官方 `README.md`、`LICENSE`、`CITATION.cff`、`THIRD_PARTY_NOTICES.md`、`statistics.json` 与全发布 `SHA256SUMS`。

未复制约 54.5 GB 的相机、轨迹、接触和分割分片；这些文件由官方数据页继续提供。`raw/SHA256SUMS` 可用于核对完整官方分片，本批 `SHA256SUMS` 则只覆盖本目录实际归档的文件。

## 清洗输出

- `cleaned/evaluation_cases_joined.csv`：把 case 与 scene 连接；验证 861 行、test clear 861 行、test random 861 行，共 2,583 行。每行有显式 domain、case、task、scene、seed、instruction 与随机外观字段。
- `cleaned/demonstration_manifest_summary.csv`：按 split/task 汇总示范数、场景单位、同步采样、transition、时长及任务成功标志。
- `cleaned/scene_branch_counts.csv`：验证/测试每个 `task+scene_id` 的指令分支数，便于按场景聚类统计。
- `cleaned/audit.json`：源文件大小/SHA-256、计数、场景交集、指令文本交集及独立单位说明。

运行：

```bash
python clean_and_audit.py --source raw --out cleaned_rebuilt
```

脚本拒绝非 2,520/861 的训练/验证 manifest、非 861/115 的 case/scene 表，验证 case 必须引用存在的 scene，并检查测试随机外观配置。

## 划分与泄漏结论

| 检查 | 实测 |
|---|---:|
| train / val / test 的 `task+scene_id` | 336 / 115 / 115 |
| train–val 场景交集 | 0 |
| train–test 场景交集 | 0 |
| val–test 场景交集 | 0 |
| train–val / train–test / val–test 指令文本交集 | 71 / 71 / 71 |

因此精确初始场景泄漏得到控制，但语言模板并未留出。兄弟分支共享一个场景，clear/random 共享相同 case 与场景；论文以八任务等权平均而不是把 861 行简单池化是合理的。若计算置信区间，至少应按 `task+scene_id` 聚类或 bootstrap，而不是把所有分支视为独立样本。

测试只发布场景配置和自然语言指令，不发布专家轨迹、参考动作、逐案判断或隐藏 checker。公开验证集可调试，正式测试比较仍依赖作者的物理判定流程；仅复现相同 seed 不保证相同完整初始状态。

## 规模口径

“4K”指训练、验证和 clear test 合计 4,242 个原始案例；公开标签示范实际是 3,381 条。`test_random` 是同一 861 个测试案例的外观配对条件，不应再算成独立示范。全量 955,781 个同步时点、3,823,124 张图像也不等于同数目的独立机器人试验。

