# SO-101 装环示教数据

来源为 ArmnetBench 的 SO-101 实机装环示教。公开单任务共有 50 个回合、11,679 帧，采样率为 20 Hz。此目录的 CSV 按原始全局帧序号、回合和回合内帧号排序；各行保留时间戳、6 个观测关节或夹爪状态以及对应的 6 个动作。仓库本次收录的行数以文件名称与根目录覆盖表为准。

本次修改为选择数值字段并把状态、动作向量分别展开为具名列，保留源索引。所选轨迹来自同一任务和机械臂，无法据此评价跨任务成功率。视频另在原数据集中。作者标记 [Apache License 2.0](LICENSE-Apache-2.0.txt)。

本次清洗保留第 0、1、2 号完整回合，各 231、216、190 帧，共 637 帧。全部 50 回合的状态/动作数据分在两个官方 Parquet 文件，共 620,481 字节。从快照顶层执行 `python fetch_sources.py D12-1 D12-2 --out downloads` 可按锁定版本下载两份原件并验证发布方 SHA-256。

发布账号为 Ville Kuosmanen。配套文献作者为 Praveen Selvaraj、Lorenzo Uttini、Ville Kuosmanen；预印本首发 2026-11-02，11-19 修订。本任务数据快照日期为 2026-06-19。[数据与字段](https://huggingface.co/datasets/villekuosmanen/armnetbench_ring_insert/tree/b90487b1031505ecae9a17b22508fb3dcff01641) · [论文](https://arxiv.org/abs/2611.03168v2)
