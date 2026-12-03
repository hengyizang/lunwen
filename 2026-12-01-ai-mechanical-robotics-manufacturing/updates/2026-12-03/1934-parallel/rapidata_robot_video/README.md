# Rapidata 机器人操作视频世界模型人评基准：候选证据包

## 结论

**建议作为数据集型主清单增量纳入**（AI × 机器人；不是论文型条目）。数据集 DOI 为
[`10.57967/hf/11862`](https://doi.org/10.57967/hf/11862)，Hugging Face 仓库首次提交时间为
2026-11-25 12:29 UTC，当前核验更新为 2026-11-27 22:55 UTC。固定核验修订：
`2c6d3752ad0c87fe6a92bafa7203078d908eba3f`。

它满足“数据与实际 AI 实验直接关联”：23 个视频/世界模型在相同的 126 个机器人任务输入上生成视频，
31,487 个同任务模型对由人类做盲式并排比较，形成 1,441,905 票，并用 Bradley–Terry/Elo 排名。
这不是纯数据说明或无评估的素材库。

## 数据与实验

| 项目 | 经官方固定版本核对的事实 |
|---|---|
| 任务 | 给定 Fourier GR1 头戴相机首帧和自然语言指令，生成机器人执行任务的视频 |
| 输入 | 126 个：50 object、47 behavior、29 environment；图像 1280×800 |
| 模型 | 23：15 个通用视频模型、2 个 Physical-AI 世界模型、6 个机器人专用模型 |
| 比较记录 | 31,487 行；每行是同一输入上的两个模型视频 |
| 人评 | 1,441,905 票：instruction following 919,402；physics alignment 522,503 |
| 问题 | “Which robot completes the task?”（显示指令）；“Which video contains more glitches?”（不显示指令，票投给较差视频） |
| 评估 | 人票按 `userScore` 加权；Bradley–Terry/Elo；卡片给出 95% CI |
| 截止 2026-11-25 的前三 | MiniMax H3 Max 1437±11；MiniMax H3 1399±14；Kling VIDEO 4.0 1395±11 |
| 原始可访问性 | 公开 Parquet、任务首帧、生成视频、逐票记录；固定树清单共 92 项 |
| 固定树逻辑大小 | 44,976,734,170 bytes；其中 `data/` 44,955,152,786 bytes，`previews/` 21,473,021 bytes |

官方平台 API 的 `usedStorage=89,973,946,646` 是存储指标，不能替代上述固定树逻辑字节数；两者口径不同。

## 版本、论文与旧数据边界

- 这次 2026 数据发布及 23 模型人评基准没有相应的新论文；应以 DOI 数据集和官方 live benchmark 作为实验依据，`paper_id` 留空。
- 126 个输入来自 2025 年的 DreamGen / `PhysicalAI-Robotics-GR00T-Eval`（论文 arXiv:2505.12705）。旧论文只用于说明输入来源，不能写成它完成了 2026 年的新评测。
- benchmark.ai 索引把 Robot Manipulation v1 标为 2026-11-11 上线；可复核的数据仓库首次提交是 2026-11-25。两种日期应分别保留，不互相替代。

## 划分、实验单位与泄漏风险

此数据没有 train/validation/test 划分；它是一个固定、公开提示集上的排行榜。

- 独立任务单位最多是 126 个输入，不是 31,487 行，也不是 1,441,905 票。多行共享同一任务和同一模型输出，逐票/逐行随机切分会发生严重群组泄漏。
- 逐票记录没有公开稳定的 annotator ID；同一标注者可能贡献多票，不能假定票相互独立。
- 每个模型/任务看似只有一个公开视频；未冻结生成 seed、完整参数及闭源供应商精确模型快照，无法严格重生成。
- FLUX 3 Video 仅 123/126、HiDream O1 Video 116/126、GR00T-Dreams GR1 122/126、LingBot-Video 125/126；缺视频的配对被排除，存在非随机缺失/选择偏倚。
- 提示与排行榜均公开，后续模型可针对测试集调优；live leaderboard 的时间漂移也要求引用固定日期/修订。
- “overall”如何合并两个榜单的精确权重没有在卡片中充分冻结。
- 这是生成视频的人类感知评估，不是机器人策略的真实闭环控制成功率；不能把 Elo 解读为真机任务成功率。

## 许可与隐私边界

- 起始帧和指令：NVIDIA DreamGen / GR00T-Eval，CC BY 4.0。
- 人类标注：Rapidata，CC BY 4.0。
- 生成视频：受各模型提供商各自条款约束；因此整个约 45 GB 集合**不是统一 CC BY 4.0**，本包不再分发视频。
- 逐票记录包含国家、语言、性别、年龄段、职业、时间戳和 `userScore`。本包仅把 first-rows 公共接口返回的 13 行在内存中聚合，并删除这些个体级字段；不保存或再分发原逐票 payload。

## 可复现审计与实质修正

运行：

```bash
python scripts/audit_rapidata.py
```

脚本从公开 first-rows API 获取数据，只输出隐私最小化的 13 行聚合子集和审计摘要。核验执行时，13 行含 instruction 494 票、physics 374 票；源响应为 201,840 bytes。摘要记录单次 HTTP 字节流及键排序 JSON 的 SHA-256，二者都只是动态接口的执行轨迹，不应当作固定修订标识。连续复跑得到的隐私最小化 CSV 内容一致；实际再分发文件的稳定校验值见 `SHA256SUMS`。

官方卡片称 `weighted_results_*` 是“vote sum, not probability”；但固定 payload 的 26 组加权值均在 `1e-6` 内和为 1。故本版本中它们实际表现为**已归一化加权份额**。下游代码仍应先检查两侧之和再解释，不能盲从文案或假定未来版本不变。

## 包内容

- `raw/README_2c6d375.md`：固定修订的数据卡。
- `raw/hf_api.json`：平台数据集元数据快照。
- `raw/hf_tree_2c6d375.json`：固定修订全树清单，可复核逻辑字节数和文件覆盖。
- `derived/official_rankings_2026-11-25.csv`：卡片中的 23 模型三榜 Elo/CI。
- `derived/first_rows_privacy_minimized.csv`：13 行隐私最小化聚合预览。
- `derived/audit_summary.json`：抽取与字段语义审计结果。
- `dataset_candidate.csv`：拟议主清单记录。
- `SOURCES.md`、`ATTRIBUTION.md`、`SHA256SUMS`：来源、归属和校验清单。
