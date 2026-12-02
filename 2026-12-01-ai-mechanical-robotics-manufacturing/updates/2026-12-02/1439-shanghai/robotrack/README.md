# RoboTrack 实时版本校正与审计

上海日期：2026-12-02。方向：AI × 机器人。

本批不是新增项目，而是对既有 D06、D07、P06 做实质修正：RoboTrack-15M 的主分支已经从旧固定版本 `c43f9360…` 更新为 `b2d8d2417b70c4ed87e76c8d7e682e491548dbb7`，数据卡补齐单一 train 划分、可重生成但不字节相同、可见性标签噪声、许可与禁用场景；RoboTrack-Bench 固定在 `e2553502951f3844a05e11bc217843844fc3d5ed`，并明确 307 段完整基准与 265 条可重分发视频元数据之间的差额来自 42 段 Ego-Exo4D 索引。

## 实际 AI 实验

- 任务：Tracking Any Point；查询点取首次可见帧，按 TAP-Vid first 模式评价。
- 指标：AJ、位置精度 δavg、遮挡准确率 OA；逐片段计算再平均。
- RoboTracker：AllTracker（约 17M 参数）在 Kubric/RoboTrack-15M 50/50 混合上微调 10,000 步，使用最终步；AJ 62.56→63.40。
- RoboTracker-Warp：CoWTracker（约 1B 参数）同样微调；AJ 63.87→65.98。
- 实机湿实验：点跟踪引导的移液策略 17/20 成功；光流或掩码替代方法最多 8/20。

## 数据规模与覆盖

- RoboTrack-Bench：307 段、2,522 条人工核验轨迹；57% 查询点至少遮挡一次；完整来源与许可见 `benchmark_coverage.csv`、`license_matrix.csv`。
- 当前数据页可直接查看/重分发的 `metadata.jsonl` 有 265 行（DROID 167、MolmoAct2 48、EgoVerse 50），总计 57,630 帧；Ego-Exo4D 42 段只发布索引，需要从原源取回视频。
- RoboTrack-15M：300 个住宅、1,500 个回合、两相机、3,000 个视频、15M 轨迹；平均 70 帧（42–177）、624×352、15 fps。

## 清洗说明

`representative_metadata_9_rows.csv` 是从固定基准版本的 73.2 kB 官方 `metadata.jsonl` 实际解析得到的确定性代表子集：按 DROID、EgoVerse、MolmoAct2 各取首次 3 行，保留原路径、帧数和点数；未复制视频或点轨迹。完整 265 行被用于按源聚合核算，但因混合上游视频许可，本批只再分发小型代表子集和派生汇总。

## 复现与泄漏边界

训练集只有 train，没有 validation/test。自建留出必须按 house 分组，并将同一 episode 的腕视角/外视角绑定；基准中的 33 对同步 ego–exo 片段也必须成组。官方论文使用最终训练步而不是在基准上选 checkpoint。详见 `split_leakage_audit.csv`。

## 日期口径

Ai2 博客/项目于 2026-11-23 公开；arXiv v1 日期为 2026-11-25；训练集数据卡主分支于 2026-12-02 被观察到实质更新。页面相对时间只用于确定上海日期，不反推出未公开的精确 UTC 时刻。无 DOI，不以未来期号冒充发布日期。
