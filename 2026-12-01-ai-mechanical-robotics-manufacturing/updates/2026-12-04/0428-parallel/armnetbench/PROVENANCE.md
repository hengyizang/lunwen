# ArmnetBench v0.1 审计样本：来源与变换记录

审计时间：2026-12-04（Asia/Shanghai）  
审计目标：只以论文全文、作者/机构正式数据发布页为事实依据；GitHub 与本地既有资料只在事实核实后用于核重。

## 固定来源

- 数据说明论文：Selvaraj, Uttini, Kuosmanen, *Rollout then Recycle: 3,718 Labelled Real-Robot Episodes from Benchmarking 7 Policies on 12 Tasks*，arXiv:2611.03168v2，2026-11-19，DOI <https://doi.org/10.48550/arXiv.2611.03168>；全文 <https://arxiv.org/html/2611.03168v2>。
- 基准论文：Kuosmanen et al., *ArmnetBench v0.1*，arXiv:2607.24481v1，2026-07-27，DOI <https://doi.org/10.48550/arXiv.2607.24481>；全文 <https://arxiv.org/html/2607.24481v1>。
- RoboMeter 正式数据页：<https://huggingface.co/datasets/armnet/armnetbench_v01_robometer>，固定标签 `v1.0` = `a5030e049922bd89417b8aa79672c3e89e0bed6d`。
- LeRobot 单臂正式数据页：<https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_so101>，固定标签 `v1.0` = `2e5e89aee0e7f081078d9d6ab3b279fc4b83ea84`。
- LeRobot 双臂正式数据页：<https://huggingface.co/datasets/armnet/armnetbench_v01_lerobot_bimanual_so101>，固定标签 `v1.0` = `830dc23ae99b8c0ce0f3eb306298728165e55f9e`。

三数据仓数据卡均声明 Apache-2.0。论文页面与数据页是事实源；本目录不是选题来源。

## 实际提取的原始元数据

从 RoboMeter `v1.0` 标签直接下载两个 Parquet 清单。它们只含视频路径、任务、来源、质量标签等元数据，不含视频本体；视频仍由正式数据页提供。

| 子集 | 固定下载入口 | 字节数 | SHA-256 | 相机行 | 唯一 episode |
|---|---|---:|---|---:|---:|
| 单臂 `so101` | <https://huggingface.co/datasets/armnet/armnetbench_v01_robometer/resolve/v1.0/so101/train-00000-of-00001.parquet> | 11,706,583 | `0c249334caef8506ee4d15b5ea4d7b52ecc6afa7662010eadeff5d88d0dfc320` | 7,497 | 2,499 |
| 双臂 `bimanual_so101` | <https://huggingface.co/datasets/armnet/armnetbench_v01_robometer/resolve/v1.0/bimanual_so101/train-00000-of-00001.parquet> | 5,714,574 | `e147be28c0b6a06ffe54ff3f4bbe37135f749c545cbb26516d4702da3c0fd6b0` | 3,657 | 1,219 |

合计 11,154 相机行、3,718 个唯一 episode；每个 episode 恰有三个相机行。因此任何训练/验证/测试划分都必须按 `episode_id` 分组，绝不能随机按行划分。

## 清洗与代表性子集

`artifacts/armnetbench_v1_episode_sample.csv` 的生成规则：

1. 读取上述两个固定版本 Parquet；
2. 从 `id` 去掉最后的相机后缀，得到逻辑 episode ID；
3. 对每个可用的 `embodiment × task × quality_label` 组合，按稳定输入顺序保留一个逻辑 episode；
4. 每个 episode 仅保留一个代表相机，去掉重复相机行；
5. 删除 384 维 `lang_vector`，保留归属、任务、标签、相机和正式视频相对路径；
6. 不下载、不改写视频，不宣称该 28 行样本可重建正式 leaderboard。

产物校验：

- `artifacts/armnetbench_v1_episode_sample.csv`：28 数据行，7,722 字节，SHA-256 `f93153864c3e830bac304c54683985ea4c2f7c7bada221eca2f49036286cad5e`。
- `artifacts/armnetbench_v1_stats.json`：SHA-256 `68c5bfe32a9ec4c9174f35f624ce72adc4ef9e91187a1b7cd29f35b39d3db488`。
- `artifacts/official_metadata_snapshot.json`：记录正式 API 返回的创建时间、最近修改、存储量、许可、当前提交和标签提交；SHA-256 `eb5cfd567415959946838d3d928e4156fa88ca8e8b688c2d00286f4899274670`。

## 覆盖边界

- 本地只保留两个可再分发的 Apache-2.0 元数据 Parquet 和 28 行清洗样本；没有复制约 110.85 GB 的 LeRobot 视频/状态/action 数据，也没有复制 RoboMeter 的约 6.81 GB 视频集合。
- `v1.0` 标签提交已固定，但正式页未明确给出标签创建日；不可把仓库 `lastModified` 或论文日期当作标签创建日期。可核对时间应分别记录为：RoboMeter 仓库创建 2026-06-28；LeRobot 两仓创建 2026-07-03；基准论文 v1 公开 2026-07-27；数据说明论文 v1 公开 2026-11-02、v2 公开 2026-11-19；当前三仓最近修改 2026-09-30。
