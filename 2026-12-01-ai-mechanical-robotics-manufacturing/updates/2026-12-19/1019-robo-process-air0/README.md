# 2026-12-19 10:19 — 机器人研究增量

## P265 / D477 — Robo2Process / RoboProcessBench
- 论文：Xia et al., arXiv:2606.13040 v4（v1首次公开2026-06-11；v4 2026-10-15）；NeurIPS 2026录用。
- 数据增量：官方HF仓库于2026-12-18附近更新，包含57,892 QA rows（48,841 SFT / 9,051 Eval）、12 task families、260 tasks；仓库约206 MB（含adapter、metadata、示例和结果）。
- AI实验：16种VLM基线；Qwen2.5-VL-7B与InternVL-3-8B用LoRA微调；Eval按episode/recording/scene隔离；4×H200训练、1×H200评估。
- 许可：作者原创问答/标注/manifest/metadata为CC BY 4.0；上游GM-100、RH20T、REASSEMBLE、AIST-Bimanual仍受各自条款约束；完整原始视频/帧未再分发。
- 官方入口：https://huggingface.co/datasets/ProcessBench-2026/RoboProcessBench

## P266 / D478 — AIRoA-0 / YUBI A0 16K
- 论文：Wu et al., arXiv:2611.03815 v1（2026-11-02）；完整数据于2026-12-14发布。
- 数据：16,151小时、约10.65m subtask segments、约1.74bn timesteps、30Hz、双腕相机/双gripper pose与opening width/任务及子任务语言指令；LeRobot v3.0，五分片。
- AI实验：π0.5初始化双臂VLA；Franka未见采集地点10项任务×15 trials，A-0平均78%，最强对照27%；跨本体演示Franka/TX-G2/OpenArm/UR；预训练数据规模消融6.25%–100%呈幂律。
- 条款：AIRoA D-01 v1与Philippines Data Sharing Provisions v1 click-through；经授权可商用/非商用研究，但禁止未经书面许可再分发原始或派生数据。本仓库不镜像、不抽取。
- 官方入口：https://huggingface.co/collections/airoa-org/yubi-a0-16k

详见本目录audit.md与sources.md。未下载/镜像原始数据，未计算SHA-256。
