# Paddy Data · 双臂电缆分拣实验

这张表覆盖 Paddy Data 发布的双臂电缆分拣样本中的全部 25 次真实机器人实验，每行对应一次试验。两台 UFACTORY xArm7 由一名操作者遥控，覆盖三次采集会话及两种场景布置。25 次试验共对应 27,953 个同步时间点、72 条子任务区间标注，其中 22 次成功、3 次失败。表内含实际指令延迟、右腕力/力矩有效率、动作区间及原始失败备注。逐帧状态、动作、力和图像可从发布者获取。

## 来源与时间

提供者兼署名主体为 Paddy Data。发布者记录的采集日为 2026-11-13（其标注使用 UTC−5）。本版使用 2026-11-17 的快照 `2263b2e4db2b74162ceb0e188d4faaee1677e325`，核验日期为 2026-12-01。本条以发布者的数据说明和 25 份实验记录为来源。

- [数据卡](https://huggingface.co/datasets/PaddyDataCollection/cable_sorting_sample)
- [固定版本的逐次实验记录目录](https://huggingface.co/datasets/PaddyDataCollection/cable_sorting_sample/tree/2263b2e4db2b74162ceb0e188d4faaee1677e325/meta/paddy/episodes)
- [数据集版本及发布者元数据](https://huggingface.co/api/datasets/PaddyDataCollection/cable_sorting_sample?expand=lastModified&expand=sha)

## 字段与清洗

从每份发布者 JSON 取 `link` 中的全局试验号和 UUID、`metadata` 中的结果、场景和原始操作员备注，以及 `conversion` 中的标注和统计。保留原始计量单位与每条记录的相对来源路径，按 `episode_index` 排序。每个区间的起止行和结果来自发布者的子任务标注。`failed_subtasks` 中 0、1、2 依次表示抓取、交接和放置。失手记录保留原文，成功记录中没有备注时单元格为空。左右指令延迟以毫秒计量，右腕力/力矩有效率是该次试验中有效采样占比。

核验全局编号 0 至 24 连续、UUID 唯一、每个子任务区间都在试验帧数以内、帧率均为 30 Hz、力/力矩有效率在 0 至 1 之间，并与发布方的总帧数、3 个失败编号及 22/3 的结果分布比对。试验 3、14、18 各自失败在抓取、交接、放置。此样本来自一名操作者完成的单项任务，22/25 适用于描述这批试验。输出 SHA-256 为 `dd64f5a1efca562a3d5c276b4e8894e235fea706a12db82d6828923249862164`。

## 复现与署名

使用 Python 3 标准库，在本目录运行 `python rebuild_paddy.py`。该脚本只读取固定快照中公开的 25 份 JSON。已有完整源文件时可运行 `python rebuild_paddy.py --source-root 数据集目录`，该目录下应有 `meta/paddy/episodes/`。

原始数据由 Paddy Data 按 Creative Commons Attribution 4.0 International 发布。本版选择和整合原始字段、展开单位、汇总失败子任务并重新排序，保留原始结果和备注。[CC BY 4.0 完整条款](https://creativecommons.org/licenses/by/4.0/)
