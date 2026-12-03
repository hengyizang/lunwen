# 机器人方向候选：MA-Bench / MAWAM

## 结论

**建议纳入主清单（强候选），但应给“评测 seed / evaluator 尚未冻结公开”的复现风险加醒目标注。**

MA-Bench 是一套多机器人协作操作数据集，配套论文给出了真实的模型训练与闭环仿真、实机评测；原始训练数据和七个任务的模型权重均可公开访问。它不是只有任务描述或合成图像的“空基准”。本交付完全以论文、作者项目页及作者在 Hugging Face 的数据和模型发布页为事实来源；GitHub 未用于发现或事实核验。

## 时间、版本与标识

| 项目 | 固定信息 |
|---|---|
| 论文 | *MAWAM: Joint Imagination for Collaborative Robot Manipulation with a Multi-Agent World Action Model* |
| arXiv | `2611.29501v1`，2026-11-22 14:16:55 UTC 首次提交；截至 2026-12-03 官方 Atom API 仍只有 v1 |
| DOI | `10.48550/arXiv.2611.29501`；抓取时 arXiv 页面标为 “DataCite pending registration”，不是期刊 DOI |
| 论文许可 | CC BY 4.0（arXiv 页面） |
| 数据集 | `EmbodiedCity/MA-Bench`，created `2026-11-24T07:24:17Z`，lastModified `2026-11-24T08:37:46Z` |
| 固定数据 revision | `998f29cb2ec39904c07f9f3e6bdc9d928ee454e4` |
| 数据许可 | MIT（数据卡；仓库内未另附独立 LICENSE 文件） |
| 模型 | `EmbodiedCity/MAWAM`，created `2026-11-23T14:25:46Z`，lastModified `2026-11-24T07:51:43Z` |
| 固定模型 revision | `4e7a73521de372adb8fca41a793c3948fb758eba` |
| 模型许可 | Apache-2.0（模型卡） |

不要把 11 月 24 日的数据更新误写成论文 v2，也不要把尚无期刊记录的 arXiv DOI写成期刊 DOI。

## 可核对的 AI 实验

- 模型：MAWAM，以 LingBot-VA 为世界动作模型骨干，加入跨 agent 的联合因果注意力、全局/角色语言条件、身份编码与 embodiment mask。
- 训练：每任务 100 对同步演示；Stage 1 与 Stage 2 各 3,000 updates；8×NVIDIA H20、全局 batch 8、bfloat16/FSDP。论文还给出 AdamW、学习率、chunk/window、去噪步数等参数。
- 仿真评测：7 个方法、7 个任务，每方法每任务 100 次闭环独立 trajectory trials，同一 action interface 和 deterministic evaluator。MAWAM 的每任务 joint SR 为 `66, 63, 95, 88, 93, 91, 83%`，平均 `82.7%`；最强基线 LingBot-VA（per-robot）平均 `52.0%`，差 `30.7` 个百分点。论文附 Wilson 95% CI。
- 实机评测：Franka + 双臂 Cobot，3 个任务，每任务每策略 20 次闭环 trials；MAWAM SR 为 `75, 50, 65%`，平均 `63.3%`，对比 per-robot LingBot-VA 的 `13.3%` 和 joint LingBot-VA 的 `0%`。每任务训练用 80 对遥操作轨迹。
- 限定：公开的 MA-Bench 是仿真训练演示；论文中的 80 对/任务实机训练数据和 20 次/任务实机测试轨迹不在该公开数据集内，不能把仿真数据规模与实机实验单位混写。

## 数据规模与本地实审

固定 revision API 报告 5,574,119,118 bytes、5,309 个文件路径。数据卡给出的逻辑规模为 7 个任务 × 100 joint episodes = **700 对同步演示**，合计 **852,514 joint control steps**。每对有两个 agent，因此原始 HDF5 为 1,400 个、实际存储 agent-steps 为 1,705,028；不能把 1,400 个 HDF5 错当成 1,400 个独立 joint episodes。

本次实际下载并逐个读取固定 revision 的全部 1,400 个 HDF5（547,578,547 bytes），结果如下：

- 700/700 joint episodes 都有完整的 agent A/B 配对；两侧 `scene_seed` 和 tick 数一致。
- 每任务 100 个训练 seed 均唯一；任务内没有 seed 重复。
- 所有 control ticks 连续、所有 action 数值有限、视频 tick 可按数据卡规则对齐。
- 6 个任务视频 tick stride=1（25 Hz）；`open_door_place_pot` stride=4（6.25 Hz）；控制始终是 25 Hz。
- 120 个数值 seed 在不同任务间复用。由于任务生成器和场景语义不同，这不等同于同一场景泄漏；任何合并分析都必须以 `(task, scene_seed)` 为键，不能只用裸 seed。
- 七任务的 joint steps 实算总和为 852,514，与数据卡完全一致；分任务结果见 `ma_bench/audit/tasks.csv`。

为合法小型再分发保留了 7 个任务各 `episode0` 的两侧原始 HDF5（14 个文件，5,441,820 bytes）及 7 个原始 instructions 文件；每个文件的固定 revision URL、bytes 和 SHA-256 见 `ma_bench/representative/source_manifest.csv`。未再分发视频和其余约 5.57 GB 原件。

## 划分、泄漏与复现风险

1. 论文明确训练使用每任务 100 对公开演示，评测使用“fresh scene configuration”，随机物体 pose/color/identity 与训练 trajectory 不同；`lift_tray_keep_objects` 还明确从训练单球换成评测堆叠木块，是可识别的场景外变化。
2. 论文/数据卡没有列出固定的评测 scene seed 清单，也没有在数据 artifact 中提供评测 rollout 或 frozen evaluator package。因此只能核对作者对 train/eval 场景分离的陈述，不能从公开数据独立证明 seed 无交集，也不能仅凭数据集复算 SR。
3. 公开训练 HDF5 的任务内 seed 不重复，但多个任务共享相同数值 seed；跨任务建模或汇总时有误配风险。
4. 七个方法按论文共享同一批演示、接口和 evaluator，比较口径较公平；但每任务只训练 100 对，评测是 100 次 Monte Carlo 闭环 trials，不是公开固定 test set。复现实验应固定并发布 evaluator commit、scene seeds、policy sampling seeds 和失败处理规则。
5. 模型发布页提供 7 个 BF16 task checkpoints（约 6.24B 参数、每个约 12.49 GB；固定模型 API 总 storage 87,418,277,352 bytes），显著降低重新训练门槛。论文提供训练/推理超参数，但精确评测仍受上述 evaluator/seed 缺口限制。

## 一手来源

- 作者项目页：<https://embodiedcity.github.io/MAWAM/>
- arXiv v1：<https://arxiv.org/abs/2611.29501v1>
- 论文 HTML 全文：<https://arxiv.org/html/2611.29501v1>
- 固定数据 revision：<https://huggingface.co/datasets/EmbodiedCity/MA-Bench/tree/998f29cb2ec39904c07f9f3e6bdc9d928ee454e4>
- 数据 API：<https://huggingface.co/api/datasets/EmbodiedCity/MA-Bench>
- 固定模型 revision：<https://huggingface.co/EmbodiedCity/MAWAM/tree/4e7a73521de372adb8fca41a793c3948fb758eba>
- 模型 API：<https://huggingface.co/api/models/EmbodiedCity/MAWAM>

## 文件说明与复核

- `ma_bench/raw/`：数据/模型 API 快照、数据卡、arXiv Atom 与 abs 页面、七个 instructions、1,400 个 HDF5 路径清单。
- `ma_bench/audit/agent_files.csv`：1,400 个文件级 SHA-256、shape、tick/action/video 检查。
- `ma_bench/audit/episodes.csv`：700 对 joint episode 的配对检查。
- `ma_bench/audit/tasks.csv`：七任务规模、seed 和一致性汇总。
- `ma_bench/audit/cross_task_seed_reuse.csv`：跨任务复用的裸 seed 值。
- `ma_bench/audit_ma_bench.py`：全量复核脚本。
- `ma_bench/materialize_representative.py`：从全量缓存构造小型原始代表子集及 manifest。
- `ma_bench/representative/`：可再分发的原始 HDF5 + instructions 子集。

全量 HDF5 复核命令：

```bash
python ma_bench/audit_ma_bench.py /path/to/fixed_revision_snapshot ma_bench/audit_recheck
```

代表子集也可直接做结构检查：

```bash
python ma_bench/audit_ma_bench.py ma_bench/representative ma_bench/audit_subset_recheck
```
