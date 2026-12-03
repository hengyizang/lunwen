# RIFT candidate audit — AI × 机器人

## 决定

**建议有条件纳入。** RIFT 是 2026-12-01 作者正式发布、2026-12-02 增补两种模型榜单结果的单图交互式机器人世界重建基准。它满足“公开原始入口 + 实际 AI 实验 + 可复核任务与指标”的主清单门槛，但并不是一个统一许可、完整自包含的数据包：66/100 个 ScanNet++ v2 任务的照片及扫描派生参考不在 Hugging Face 重分发，使用者须申请上游数据并在本地生成。

## 时间、版本和标识

- 论文：`arXiv:2611.41314v1` 首次提交于 2026-11-30 14:45:25 UTC；当前为 `v2`，修订于 2026-12-01 16:59:09 UTC。arXiv 页面已给出通用 DOI `10.48550/arXiv.2611.41314`，但没有独立出版方 DOI。
- 作者项目页新闻把论文、代码和 RIFT100 正式发布均记为 2026-12-01；不能把 arXiv UTC 提交日和作者公告日合并。
- Hugging Face 官方文件页显示数据集 v1.0 当前只有一个提交，固定 revision `53a0e94d8b596a47aff8cff34549af4fc41c0a0a`；作者项目页把正式数据发布记为 2026-12-01，当前提交/榜单状态于 2026-12-02 核验。仓库预创建时间不冒充正式数据发布日期。
- 2026-12-02 的实质更新：作者项目页明确宣布把 GPT-6.2 Astra 和 Qwen3.8-Flash-Next 加入榜单。当前数据卡榜单因此有 8 个 coding agents 和 4 个单图 3D baseline；论文主表（本包逐项审计自 v1，当前论文已为 v2）只有 6 个 agents 和 4 个 baseline。

## 原始数据与规模

- RIFT100：100 个单图任务，来自 88 个真实激光扫描房间、10 个室内类别；Household30 + Workplace70。
- 参考：908 个定向 3D boxes、703 个 articulated parts，其中 323 个 parts 进入评分。
- 任务来源：ARKitScenes 30；ScanNet++ v2 66；MuSHRoom 4。
- Hugging Face 数据卡显示当前总文件大小约 173 MB，仅一个发布 split（名为 `train`，但它实际上是评测任务集合，不应解释为训练集）。平台 viewer 因各任务 JSON schema 不一致而报 `CastError`，因此不能依赖 viewer 行数作为任务数。
- 34 个 ARKitScenes + MuSHRoom 任务包含照片、注释与参考；66 个 ScanNet++ v2 任务只发布生成参数/注释，照片和 scan-derived references 必须从获准的官方 ScanNet++ v2 原件本地生成。

## 实际 AI 实验

论文在 MuJoCo、Isaac Sim、SAPIEN 三个引擎上以 RIFT100 全集比较 6 个 frontier coding agents（Claude Opus 5.5、GPT-6 Astra、Kimi K3.1 Pro、DeepSeek-V4.1-Flash-1017、GLM 5.3 Flash、MiniMax M3.1-Flash）和 4 个单图 3D 方法（SAM 3D Objects、SAM 3D Objects + Particulate、MIDI、URDFormer）。每个 agent-task run 有统一 240 分钟 active-time 预算，冻结 scene 后在新离线容器 clean rebuild；主要指标为 Code-Rebuilt Score。

- 论文主表三引擎 RIFT100 平均：Claude Opus 5.5 `52.81`（由 56.62/51.10/50.72），GPT-6 Astra `39.57`，最佳专用 baseline SAM 3D Objects `10.52`。
- 当前 2026-12-02 榜单：GPT-6.2 Astra `60.26`、Claude Opus 5.5 `52.81`、GPT-6 Astra `39.57`、Qwen3.8-Flash-Next `19.41`；新增模型结果属于榜单更新，不冒充论文主表结果。
- 323 个 scored parts 还接受仿真 Franka Panda handle-grasp/open 测试；blind human study 在 10 个 MuJoCo tasks、60 submissions 上收集 300 个比较。
- 真机外部验证：两台真实 cabinet 场景、3 个 contact tasks；每个策略/任务 10 次真机试验。未微调 `pi_0.5` 为 0/30，agent-reconstructed 训练为 5/30（16.7%），human-refined 为 9/30（30.0%）。每个仿真训练场景由脚本收集 300 条有效轨迹，10,000-step checkpoints 在仿真中用每任务 100 seeds 评估。

## 划分、实验单位与泄漏风险

1. RIFT100 是公开评测集而非 train/validation/test 学习划分；Ablation30 是从同一 RIFT100 每类抽 3 个任务，不是独立确认集。
2. 100 个任务只来自 88 个房间；任务并非 100 个独立物理场景。统计不确定性若把 task 当独立样本会忽略 room-level clustering。
3. 主表每个 model-task-simulator cell 没有报告重复运行或置信区间；模型采样/agent stochasticity 没有由独立 seeds 量化。
4. 论文明确指出 native-harness 主表把模型与 Claude Code/Codex/DSH/ZCode 等 harness 混杂；Ablation30 的共享 Claude Code 和 mini-SWE-agent 对照只覆盖 30 个任务。
5. ARKitScenes、ScanNet++ 和 MuSHRoom 都是既有公开/受控数据；论文没有给 foundation models 对这些场景的预训练污染审计。隐藏 reference 能防止运行时直接取答案，但不能证明模型未在训练时见过源图像或场景。
6. 当前数据卡已经公开 hidden reference 结构及 evaluator 资源。论文的原始运行在隔离容器、无 ground-truth 挂载下完成；发布后的新提交必须防止通过公开 evaluator/reference 调参，不能与原始 blind evaluation 无条件等同。
7. 真机只有两个 cabinet 场景、每策略 30 trials，且 human-refined 方案显式使用多维校准；16.7%/30.0% 不支持跨环境、跨机器人或无人工校准的广泛泛化。

## 许可与交付边界

数据没有统一开放许可，Hugging Face 标为 `rift-source-terms`：ARKitScenes 照片及派生材料仅限非商业研究；MuSHRoom 为 CC BY 4.0；ScanNet++ v2 不重分发并遵循其 Terms of Use；部分 RIFT 注释继承 SceneFun3D/Articulate3D 的 CC BY 4.0 归属要求。当前候选包因此只保留官方入口、版本、覆盖和审计结果，**不复制任何照片、scan-derived references 或 annotations**。

## 核心建议措辞

RIFT100 是 100 个单图交互世界重建任务（88 个真实扫描房间、10 类、3 模拟器），当前约 173 MB 的官方数据页只完整包含 34 个 ARKitScenes/MuSHRoom 任务，另 66 个 ScanNet++ 任务需按上游条款本地生成。论文比较 6 个 coding agents 和 4 个 3D baseline，当前榜单另于 2026-12-02 加入 GPT-6.2 Astra 与 Qwen3.8-Flash-Next。严格 clean-rebuild 榜单最高 60.26；真机 3 任务各 10 次仅达到 5/30 与 9/30。无训练划分、100 tasks 只来自 88 rooms、主表 harness 混杂且无重复 seeds/CI，不能把 leaderboard 当成未见房间或无污染泛化证据。
