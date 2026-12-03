# RoboDyna 动态双臂操作

在相同的 3,500 条专家示教上微调三种策略后，允许环境在模型推理时继续演化，π0.5 的总体成功率从 19% 降至 16%，X-VLA 从 11% 升至 12%，FastWAM 从 6% 降至 5%。论文表 II 的总体数值只含训练出现过的 70 种任务配置，各使用 10 个留出种子。三模型和两种协议共享情境，分析同步与异步差异时应配对。以上为作者测量并按原精度转录。[论文表 II 及评估协议](https://arxiv.org/html/2611.26969v1)

| 范围 | 任务 | 配置 | 单位与数量 |
|---|---:|---:|---|
| 当前发布的全部专家示教 | 35 | 81 | 4,050 个成功回合，1,374,883 帧 |
| 论文用于微调的专家示教 | 30 | 70 | 3,500 个成功回合 |
| 论文的闭环评估 | 30 | 90 | 每种模型、每种协议 900 个回合；三个模型、两种协议合计 5,400 次执行 |
| 组合泛化子集 | 20 | 20 | 200 个任务配置与种子的组合，复用同一任务的两种训练变化 |

固定版的 HDF5 和 LeRobot 封装是同一批轨迹。三视角、多个格式、多个帧都属于原回合。保留的全部轨迹均已通过专家成功检查，因此无法用这批成功样本估算生成过程的原始成功率。复现论文时，使用 [81 行范围清单](experiment_scope.csv) 中标为 True 的配置，并在仿真器中生成留出评估。识别回合至少保留任务、条件和回合编号；仿真真值字段可能直接编码任务进展或是否命中，不宜作为只用视觉和本体感知的策略输入。[作者数据卡及许可](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2)

## 实际样本核验

通过发布方原始 JSONL 文本，抽取 hit_target/opt1 全部 50 个回合的三个字段并导出 [CSV](hit_target_opt1_episodes.csv)。回合编号从 4000 到 4049，无重复，50 条成功，长度 95–206 帧，中位数 138.5 帧，总和 7,224 帧，与该配置 info.json 的 total_frames 一致。平均 144.48 帧，按整帧四舍五入是 144 帧，数据卡概述写作 145 帧，相差 0.52 帧。本批提供该配置全部 50 个回合的 Parquet 原件，并将回合 4000 单独导出为可阅读的逐帧 CSV。154 GB 全集和模型重训未在本轮执行。[原始回合元数据](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/raw/a68f1ba8bed77aa20a1a34fe9f5361b1ad3b1bcc/lerobot/hit_target/opt1/meta/episodes.jsonl) · [独立汇总字段](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/blob/main/lerobot/hit_target/opt1/meta/info.json)

## 时间、许可与文件

当前可见的最早数据提交日期为 2026-08-18，同日可见首批 HDF5 上传。公开访问权限首次开启的确切日期未披露。2026-08-25 修订了语言指令，11-19 的固定提交仅更新数据卡，11-20 为论文 arXiv v1 日期。数据发布方标注 Apache-2.0，单独 3D 资源各有声明。本目录的样本元数据归属 RoboDyna 团队，CSV 为对原 JSONL 的字段选择与格式转换。研究记录归属 Zhiyuan Li、Rui Heng Yang、Xuan Zhao、Amir Rasouli。[首批上传记录](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/commits/main?p=5) · [固定版](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/commit/a68f1ba8bed77aa20a1a34fe9f5361b1ad3b1bcc) · [原论文](https://arxiv.org/abs/2611.26969v1) · [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)

[六行指标](paper_table_II.csv)保留了每种策略的推理延时与两种协议的成功率、进度分。目录中的 SHA256SUMS 校验派生文件。固定版上游元数据位于 raw_meta/。未对整套 154 GB 数据逐文件计算 SHA-256。

## 单回合动作与状态

回合 4000 的[完整原件](episode_00004000.parquet)为 20,442 字节。本地计算 SHA-256 为 `38b8b4ef3ad2808523103e85000c3d29aa34ea88bd4e5912b2d1e209dd99f305`，与发布方指针一致。Apache-2.0，归属 RoboDyna 团队；原件按原字节保存。[发布方文件](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/blob/main/lerobot/hit_target/opt1/data/task-0004/episode_00004000.parquet)

[逐帧轨迹 CSV](episode_4000_trajectory.csv)提供帧标识、时间戳及全部 28 个状态/动作分量。95 帧从 0 到 94，时间 0–5.640 秒。该回合的 1,330 对同帧 `observation.state` 与 `action` 分量全部精确相等，因此直接复制当前状态可在这份文件取得同帧动作预测的零误差。该观察只覆盖 hit_target/opt1 的一个成功回合。其他条件、跨时刻预测、闭环仿真策略的表现须单独测试。

两个字段均为 float32、长为 14，每臂六个关节和一个夹爪。发布方字段表未标明逐轴名称或单位，CSV 保留原数组索引与数值。Parquet 另有 `observation.endpose`、`observation.task_state`、`timestamp`、`frame_index`、`episode_index`、`index`、`task_index`。[28 行通道统计](episode_4000_channel_stats.csv)来自作者的 [episodes_stats.jsonl](https://huggingface.co/datasets/RoboDyna/robodyna-benchmark-v2/raw/main/lerobot/hit_target/opt1/meta/episodes_stats.jsonl)，逐一对照了 Parquet 重新计算的 112 个最小值、最大值、均值和总体标准差，均相符（绝对容差 1e-12）。

复跑方法为安装 Python 的 duckdb 包（本轮 2.0.1）并运行 `python extract_episode.py`。脚本核验原件哈希、帧号、字段维度和统计误差，重新生成 95 行 CSV 并打印同帧状态与动作相等的数量。


## 完整配置的逐帧复查

固定版 hit_target/opt1 的 50 个示教回合共 7,224 帧。逐文件验证上游 SHA-256 后，按相同行和 14 维轴序比较，7,224/7,224 帧的 observation.state 与 action 完全一致，逐标量相等 101,136/101,136 对。 若将同帧状态直接作为输入、同帧动作作为监督标签，直接复制状态即可在已核验的 7,224 帧取得零误差。闭环仿真成功率、其他任务配置和其他数据格式须分别核验。 [逐回合结果、50 个原件与复算脚本](opt1_audit/) · [上游元数据校验清单](raw_meta/source_manifest.csv)
