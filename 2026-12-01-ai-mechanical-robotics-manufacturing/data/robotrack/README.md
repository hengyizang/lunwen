# RoboTrack-Bench · Ego-Exo4D 双视角标注表

本目录提供作者公布的 Ego-Exo4D 片段清单的完整清洗版，共 42 条视角记录，组成 21 对同步的第一人称和第三人称片段。清单记录真实视频的人物操作片段、摄像头和帧范围。整套 RoboTrack-Bench 含 307 个片段和 2,522 条人工跟踪轨迹。这里提取的是其中一个来源的时间窗口，像素轨迹另见作者的 `point_tracks.npz`，视频按 Ego-Exo4D 的单独条款获取。

## 来源与时间

Vincent Shao、Max Argus、Winson Han、Eli VanderBilt、Carissa Schoenick、Ali Farhadi、Ranjay Krishna、Zhongzheng Ren、Jae Sung Park，*RoboTrack: Point Tracking for Real-World Robotic Manipulation*。Ai2 发布说明日期为 2026-11-23，arXiv v1 日期为 2026-11-25，本次采用的发布者快照日期为 2026-11-30（UTC），核验日期为 2026-12-01。

- [论文](https://arxiv.org/abs/2611.35306)
- [Ai2 发布说明](https://huggingface.co/blog/allenai/robotrack)
- [数据卡与许可](https://huggingface.co/datasets/allenai/RoboTrack-Bench#license)
- [固定版本的原始 CSV](https://huggingface.co/datasets/allenai/RoboTrack-Bench/raw/e2553502951f3844a05e11bc217843844fc3d5ed/egoexo4d_clips.csv)
- [原始视频项目 Ego-Exo4D](https://ego-exo4d-data.org/)

## 字段与清洗

保留全部 11 个发布字段，含源片段、原始 take 名与 UUID、视角、视频相对路径、起始帧、结束帧（右端开区间）、帧数、宽、高和帧率。新增 `pair_id` 以配对两个摄像头，新增 `duration_seconds` 等于帧数除以帧率。按配对编号和视角排序，输出 UTF-8 CSV。每一对中的两个视角代表同一段活动，统计独立动作时应按 `pair_id` 计数。

核对 42 个唯一片段、21 个同步配对、每对相同的原始 take UUID 和帧区间、起止帧差与帧数。核对原始文件 8,146 字节与发布者的 Git blob 校验值 `6f539a742cff72f855ee6c1e3f8caee06b224180`。输出 SHA-256 为 `b9d313c10cf7ef1f65d078071bb23340d2f72bf86921acc9e25c2f0b3184ae71`。

## 复现与署名

使用 Python 3 标准库，在本目录运行 `python rebuild_robotrack.py` 可从固定版本重新生成同名表。已下载原始 CSV 时使用 `python rebuild_robotrack.py --source egoexo4d_clips.csv`。

标注来源为 Ai2 的 RoboTrack-Bench，源视频来自 Ego-Exo4D。发布者明确将此 CSV 标为 Open Data Commons Attribution License 1.0（ODC-By）。本版增加配对 ID 与片段时长并规范化顺序和编码，保留上游数据署名。[ODC-By 1.0 完整条款](https://opendatacommons.org/licenses/by/1-0/)
