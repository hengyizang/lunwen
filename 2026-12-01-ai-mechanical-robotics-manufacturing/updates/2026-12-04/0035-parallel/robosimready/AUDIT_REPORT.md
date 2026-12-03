# 2026-12-04 独立复核与纠错扫描

复核时间：上海 2026-12-04。仅使用 arXiv 全文、作者项目页与官方 Hugging Face 数据页作事实证据；本地与 GitHub 仅用于候选确定后的核重，不作为事实源。

## 可纳入：RoboSimReady（arXiv:2612.00957v1）

- **正确日期**：arXiv v1 首次提交为 2026-12-01；作者项目页 BibTeX 写 `year=2027` 且 `booktitle=Under review`，这是未来引用年份，不能当作公开日期。
- **真实 AI 实验**：六种 coding agents，在 Scene/Object/Demonstration Real2Sim 三轨、MuJoCo 4.0.0 与 Isaac Sim 6.2.0、15/30/45 分钟预算下构建仿真；最高综合分 43/100。
- **公开原始数据**：官方 `RoboSimReady/benchmark`（commit `257df11a281581a0def79734d727503eeebf8a7c`，2026-11-24T22:29:10Z）共 6,429,510,411 bytes：86 个 ARKitScenes 房间、30 个 YCB 刚体、20 个 GAUGE/Deform360 形变物体、88 个 DROID episodes，以及评测机器人模型。总计 224 个公开 item。
- **公开实验产物**：官方 `RoboSimReady/agent-runs`（commit `c3aed69107adc5f9bb686bafa469a8be116fd76f`，2026-11-24T22:30:27Z）共 96,131,374,905 bytes；8,064 个独立 session = 6 agents × 224 items × 2 engines × 3 budgets。每个 agent/item/engine/budget 恰好一个 session，不能误写成重复随机试验。
- **划分与泄漏**：公开 benchmark item 的 `input/` 与 evaluator-only `groundtruth/` 分离；官方卡明确 agents 容器不能访问 ground truth。另有自采 private split 被留出且未公开。不存在传统训练/验证划分；这是构建与评测 session 设计。
- **许可**：dataset card 标为 `license: other`, `license_name: per-source`。ARKitScenes 保留其原许可；YCB 与 DROID 为 CC BY 4.0；GAUGE 为 MIT；Deform360 依其卡；机器人模型分别 Apache-2.0/BSD-2-Clause/BSD-3-Clause。agent 输出和日志仅声明“research use”，因此不要把 96 GB 产物或抽样文件当作统一宽松许可再分发；核心清单应保留官方入口及分项许可。
- **小文件校验**：官方 `runs.jsonl` 实取 8,064 行、4,225,635 bytes，SHA-256 `9c152f993131063b8e46627d58cf6518bb42ff1a36e2c34a2aa2e84b45fe3260`。因其仅有 research-use 声明，本次只记录校验和，不建议上传副本。
- **证据**：
  - https://arxiv.org/abs/2612.00957
  - https://robosimready.github.io/
  - https://huggingface.co/datasets/RoboSimReady/benchmark
  - https://huggingface.co/datasets/RoboSimReady/agent-runs

## 暂缓：EmbodiVerse（arXiv:2612.04362v1）

- **主分支实质更新**：官方 HF `main` 当前 commit `26f5ecc5ec499dcbe188c11df22d9025b9121d10`，lastModified 2026-12-03T16:36:55Z（上海 2026-12-04 00:36:55）。`E003-T302` 与 `E092-T302` 暂撤，当前 98 个 active shards；`manifest.json` 为 `version: 1.0.0-unreleased`, `tag: null`，不是 v1.0.1 正式版。
- **固定版与移动主分支必须分开**：不可把当前 98-task main 覆盖写成固定 `v1.0.0`；官方 immutable tag `v1.0.0`（commit `70ae53bf7383ac8cca4e10d8fe40fd353cc5487e`）仍为 100/100。
- **规模纠错**：当前 manifest 的 98 tasks + core 合计 118,862,170,044 bytes（110.699 GiB），而 README 顶部仍称 100 tasks/114.1 GiB，并在下载说明中写“all 100”；这些是主分支内的陈旧/不一致文本，不能作为当前 98-shard 精确规模。
- **许可阻断**：官方数据卡只有 `license: other`，当前与 v1.0.0 文件树都没有独立数据许可正文；论文 CC BY-NC-SA 4.0 仅是论文许可，不能替代数据资产许可。因此暂缓主清单与再分发。
- **实验单位/混杂**：论文 nominal EmbodiVerse-100/500 结果分别对应每模型 100/500 个 task episode；disruptions 为 12×(7 single + 3 combined)=120 task-condition pairs。报告未给每 pair 多随机种子，百分点实际上来自不同任务/条件的一次 episode，不应写作重复 trial 均值。模型使用不同 harness/effort（Codex CLI、Claude Code、Antigravity 等），模型排序是“模型+接口配置”组合表现，不能纯归因模型。
- **证据**：
  - https://arxiv.org/abs/2612.04362
  - https://huggingface.co/datasets/MirroS-Lab/EmbodiVerse

## 暂缓/排除

| 候选 | 结论 | 关键原因 |
|---|---|---|
| ActiveBench, arXiv:2612.04350v1 | 暂缓 | 有 648 flights 的真实 AI 评测，但全文结论写“will release the benchmark, all adapters, and RAUM”；当前不是已公开原始数据/代码。 |
| DexUnison, arXiv:2612.03165v1 | 暂缓 | 有 100 tasks、9,000 demos、六策略实验；作者项目页明确 `Code & Data Coming soon`，尚无可访问原始包/许可。 |
| SomaWAM, arXiv:2612.04358v1 | 暂缓 | 有 SIMPLE 六任务、每任务每随机化等级 100 trials，整体 96.7%；796 小时预训练语料来自六个旧公开集，但目标任务 demos、处理后的 relation-code 标注、模型/代码尚未在作者页给出当前可下载许可包。旧数据与新论文应分开记录。 |
| Praxis-1, arXiv:2612.04352v1 | 排除为“新数据集”候选；可作论文条目 | 公开的是 Apache-2.0 权重/代码，不是完整训练数据。base 数据来源/混合为 proprietary；SO-100/101 聚合虽称 3,956 datasets/1,260 h，但未给精确 manifest 与统一许可。102 whole-dataset validation holdout 在 fine-tune 不训练，但 mid-training 已看过其中 training episodes；作者还明确 imagined-video eval 的 rigs/tables 在 mid-training 见过，必须标成场景/数据集身份泄漏风险，不能称严格独立测试。 |
| DexScale, arXiv:2612.04162v1 | 排除为数据集候选 | 它是 live-editable continual RL framework，不是触觉/灵巧手数据集；搜索结果中同名/近名条目易串题。论文/框架可另列，但不能填成原始数据集。 |

## 交付文件

- `verified_subset/robosimready_runs.jsonl`：仅用于本轮实取校验，不建议复制进主仓库。
- `sources/`：官方页面与 arXiv HTML/纯文本快照；主仓库应引用官方 URL，不应把这些快照当事实源替代品。
