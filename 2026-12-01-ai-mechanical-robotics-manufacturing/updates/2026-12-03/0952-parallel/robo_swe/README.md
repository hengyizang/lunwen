# Robo-SWE 机器人软件修复基准核验

固定数据版本 `bbc22b944fa353cdd5016d044b23b63d2af6329b` 于 2026-11-11 发布。完整清单含 236 个可执行问题修复任务，来自 28 个机器人软件仓库。领域分布为 ROS 2 任务 103 个、模拟与物理 63 个、机器人算法 32 个、机器人学习 38 个。完整复制包按发布方清单为 2,743,793,389 bytes。

每项任务包含一个真实合并 PR 的问题陈述、修复前提交、开发者补丁及测试，并要求开发者新增的 fail-to-pass 测试在修复前失败、修复后通过。论文把这些任务用于七种编码智能体设置，报告的总体解决率为 43.9%–56.5%。这一指标评估机器人软件维护，不代表实体机器人上的安全或行为正确性。

## 本轮实际核验

完整下载并解析发布方 `data/test.jsonl`、`results/complete-cycles.csv`、`results/summary.json` 和许可文件，逐文件固定 SHA-256。本目录的派生清单不重分发问题原文、补丁或第三方测试代码，只保留任务身份、仓库、日期、测试数量、补丁规模计数、审计标记和许可证标签。

- 236 个任务的身份、base commit 与 merge commit 均唯一，覆盖 28 个仓库。其中 153 个 PR 于 2026 年合并。
- 当前固定版结果表有 4,248 次完整周期评估，即每项任务 18 次。论文摘要所称 3,540 次指五个主要设置各运行三轮，固定版结果表另外收录 GLM 的一轮和 Kimi 的两轮。
- 自动公平性字段中 188 项为 `not_reviewed`，21 项为 `unfair`，14 项为 `minor_issues`，13 项为 `questionable`。这不是人工核验。论文也明确表示人工双人审核尚未开始。
- 五个仓库贡献 133/236 个任务。机器人学习领域的 38 项中，mjlab 单一仓库贡献 34 项，因此领域均值不能解释为对整个机器人软件生态的代表性估计。
- 任务带 1,075 个 fail-to-pass 和 18,638 个 pass-to-pass 测试标识。测试执行能验证补丁是否满足这些测试，不能证明修复后的真实机器人行为正确。
- 7 项任务带 MowgliNext 商业使用提示。完整发布采用组件级许可，作者自有元数据和文档为 CC BY 4.0、工具为 Apache-2.0，问题文本、补丁、测试和上游代码继续服从各仓库条款。

## 文件

- `task_index.csv`：236 项安全派生索引，不含第三方原文或补丁正文。
- `result_summary.csv`：固定版七种模型—工具设置的完整周期汇总。
- `audit.json`：规模、领域、年份、审计标记、测试数量和源文件哈希。
- `audit.py`：从固定源文件重建派生表并验证 4,248 次评估的覆盖。
- `source_manifest.csv`：下载地址、版本、字节数和 SHA-256。
- `LICENSE-source.txt`：发布方组件级许可原文。

来源：[论文](https://arxiv.org/abs/2611.16116v1) · [数据集](https://huggingface.co/datasets/vharatian/Robo-SWE) · [固定版本](https://huggingface.co/datasets/vharatian/Robo-SWE/tree/bbc22b944fa353cdd5016d044b23b63d2af6329b)

复现时将固定版 `data/test.jsonl`、`results/complete-cycles.csv`、`results/summary.json` 和 `LICENSE` 放入 `raw/`，按本目录的双下划线文件名保存，再运行 `python audit.py`。大约 2.74 GB 的全部 Harbor 任务容器包未在本目录重复上传。
