# AI × 机电一体化增量检索报告（上海 2026-12-04 02:45 批）

## 结论

**可纳入 1 项实质新增：C-PHAST 论文 + 2026-12-03 首次公开的可下载 Spot 数值遥测、固定划分、预测结果与冻结检查点。** 既往本地记录只在 arXiv 抓取 XML 中出现标题，未形成主清单条目，也未记录随后公开的 Hugging Face 数据包；因此这不是重复交付。

本轮另核过 WARP（arXiv:2612.03394）、低成本四足执行器延迟（arXiv:2612.01882）、Bounded Reflexes（arXiv:2612.00981）及 Neural Energy Pumping-Damping（arXiv:2612.03669）。前三者没有当前可下载的原始实验数据；NEPD 只有论文指向的代码仓库，未找到带版本、许可与原始实验包的数据发布页，均暂缓。上海 2026-12-04 01:45 后未发现满足全部门槛的新机电一体化条目；C-PHAST 是截止前遗漏的高质量数据发布增量。

## 主清单候选：C-PHAST

- **论文**：Shubham Bhardwaj, Chandrajit Bajaj, *C-PHAST: Compositional Port-Hamiltonian World Models for Structured Dynamics Transfer*，arXiv:2612.03677v1；首次提交/当前版本时间 `2026-12-02T11:49:47Z`。当前未分配 DOI，不能把未来期刊/会议信息当作发布日期。
- **论文全文**：https://arxiv.org/html/2612.03677v1
- **作者项目页**：https://shubham-bhardwaj.com/cphast/
- **机构/作者数据页**：https://huggingface.co/datasets/cvc-lab/c-phast-artifacts
- **固定数据版本**：HF commit `95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f`；公开历史显示 2026-12-03 首次提交（06:05）并于 06:32 完成该批上传，页面未声明时区，故只把日期作为可核对发布时间。
- **许可**：数据页明确 `Apache-2.0`。数据包是隐私审计后的数值遥测与检查点，明确排除摄像图像、视频、音频和旁观者影像。
- **规模与单位**：`914 MB`（清单精确合计 `913,337,842 bytes`），`1,461` 个文件；6 条 Boston Dynamics Spot 记录的 Parquet 数值遥测；冻结的 82-candidate 基准；5 个 leave-one-bag-out folds × 2 seeds × 5 个模型的检查点和 held-out 预测。
- **实际 AI 实验**：C-PHAST 为可训练的组合式 port-Hamiltonian 世界模型。实机 Spot 统一比较使用相同 22-D 输入，对 82 个重叠的 20 秒 held-out 行走片段和 4,152 个能耗选择比较进行评估。论文报告 C-PHAST 的功率 RMSE `10.96 W`、20 秒功误差 `64.5 J`、`90.47%` 选择落在实测最优能耗 1% 内；模型仅 `35,461` 参数，对比 RWM `1,378,056` 与 DreamerV3 RSSM `6,726,180` 参数。另有 ANYmal-D→Go2 零样本迁移，以及 20 个 Go2 推扰恢复情景中的在线动作选择（平均存活 121.80 steps，对比 nominal 114.65）。
- **固定划分/实验单位**：每个 held-out recording 的动力学训练最多使用另外 5 条记录各 120 s；电气标定排除目标记录。数据包同时发布 `splits.json`、82-candidate 输入、冻结读出、预测与检查点。论文将 seed range 与置信区间明确区分，并把 fit/recording/scenario 分别作为相应实验单位。
- **泄漏与解释风险**：论文主动说明 82 个候选在时间上重叠，4,152 个菜单比较彼此依赖，**不能当作 4,152 次独立硬件试验**；候选菜单还复用同一候选。Spot 输入中的 body-wrench reconstruction 使用预测区间内的已记录运动，且 arm motion 是记录值，所以该部分是 held-out、input-conditioned retrospective replay，而非 command-only 闭环规划。划分采用 leave-one-recording-out，可降低同一记录切片泄漏，但相同机器人/场地仍限制跨设备泛化。Go2 selector 的 development seeds 58–59 与 held-out seeds 60–64 分离，论文称 held-out outcome 未用于拟合。
- **复现覆盖**：HF 包提供原始数值遥测、冻结划分、评估输入、NNLS 电气读出、5 模型×5 folds×2 seeds 检查点、held-out 预测和逐文件 SHA-256 清单；论文附录给出训练轮数、学习率、8-step unroll、时间步、重置频率及评估定义。项目页提供代码入口，但本报告未把 GitHub 内容用作事实证据。

## 代表性合法工件

工件位于 `artifacts/`，均来自上述固定 HF commit：

1. `SHA256_MANIFEST.json`：官方 1,461 文件清单；本地 SHA-256 `1da6eb602070bb7f37028fa6b7bdeeefb8d4256428d78c97df3b26a29b7ccaa7`。
2. `splits.json`：官方固定 fit/dev 时间窗；SHA-256 `0319e912a1e6e27b106a58a859d2a032ba2f8545704b9186057fc020624e8512`，与官方清单一致。
3. `battery_states_16_46_36.parquet`：一条实机记录的原始电池遥测，`2,232 rows × 15 columns`，`44,602 bytes`；SHA-256 `1414f96b32114b350a4af8a00967ca7678708055350551c8484b0955de3d8f6d`，与官方清单一致。
4. `battery_states_16_46_36_sample50.csv`：从上述 Parquet 首尾等距抽取 50 行，保留时间、相对秒数、电池数、平均荷电率、总电流、平均电压、最短估计续航和状态；移除设备 identifier；SHA-256 `ea41114c5babf679b69183e4fc99eff839c390865a0e5255009eca370df8de18`。

## 主要证据定位

- 数据页许可、6 条记录、82-candidate 固定基准、5 folds × 2 seeds × 5 模型、1,461 文件与 914 MB：<https://huggingface.co/datasets/cvc-lab/c-phast-artifacts>
- 数据版本历史：<https://huggingface.co/datasets/cvc-lab/c-phast-artifacts/commits/main>
- 固定版本：<https://huggingface.co/datasets/cvc-lab/c-phast-artifacts/commit/95c7a51a2304bf5f20ae97a99b54dd7022bb4c8f>
- 论文实验总览与电网规模：<https://arxiv.org/html/2612.03677v1#S4>
- Spot 实验与局限：<https://arxiv.org/html/2612.03677v1#S4.SS6>
- Spot 训练、划分、重叠候选及泄漏解释：<https://arxiv.org/html/2612.03677v1#A14.SS5>

## 暂缓条目

| 候选 | 可核对 AI 实验 | 暂缓原因 |
|---|---|---|
| WARP, arXiv:2612.03394 | 物理结构残差学习 + ESKF；仿真与实机外力矩估计 | 论文仅承诺未来发布 datasets/evaluation code，当前无原始包 |
| Diagnosing Actuator Latency…, arXiv:2612.01882 | 二阶观测器，480 台架阶跃、36 跑道试验 | 未找到官方原始日志/数据许可/固定划分下载 |
| Bounded Reflexes Below the Policy, arXiv:2612.00981 | 16 关节手的仿真策略/反射层比较 | 无官方数据或代码发布；第三阶段只设计未实现 |
| Neural Energy Pumping-Damping, arXiv:2612.03669 | 宽度 32 网络；cart-pole、感应电机、Pendubot；Floquet 验证 | 没有独立数据发布页及原始实验包版本/许可；仅论文指向代码仓库不足本项目数据门槛 |
