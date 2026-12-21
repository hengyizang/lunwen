# ArmnetBench v0.1 / Rollout then Recycle — 审计

审计日期：2026-12-21（Asia/Shanghai）  
方向：AI × 机器人（真机操作、失败学习、奖励模型）  
状态：合格数据候选；主索引暂不分配 P/D 编号，避免与当前尚未合并 PR 中的编号冲突。

## 论文与时间线

- Praveen Selvaraj, Lorenzo Uttini, Ville Kuosmanen, “Rollout then Recycle: 3,718 Labelled Real-Robot Episodes from Benchmarking 7 Policies on 12 Tasks”.
- arXiv:2611.03168 v1，首次提交 2026-11-02 14:08 UTC；arXiv DOI: 10.48550/arXiv.2611.03168（预印本 DOI，不是期刊 DOI）。
- 论文说明数据来自 ArmnetBench v0.1；原始评测基准论文为 arXiv:2607.24481。不能把11月数据说明论文日期当作底层采集/首次发布日。
- Hugging Face数据卡当前发布为 LeRobot v3.0，标签 v1.0 / main；单臂与双臂仓库提交历史显示 2026-09-30 修正检查点链接，README早期上传为2026-07-09。当前 v1.0 是最终化数据卡声明版本；HF main 是可变引用，复现应 pin v1.0/tag 或实际 commit。

## 原始数据、规模和许可

官方集合：<https://huggingface.co/collections/armnet/armnetbench-v01>

- 单臂 SO-101：2,499 episodes、1,127,881 frames，约15.7小时，8任务；三路RGB视频（front/top/wrist）、20 fps、6维状态/动作；HF卡页面显示60.6 GB。
- 双臂 SO-101：1,219 episodes、743,964 frames，约10.3小时，4任务；三路RGB视频（left_wrist/right_wrist/top）、20 fps、12维状态/动作。
- 合计：3,718 episodes、约26小时；600条人工遥操作示教 + 3,118条策略rollouts。策略rollouts标签为724成功、106次次优、2,288失败（失败占73.4%）。
- 7种策略：ACT、Diffusion Policy、SmolVLA、π0、π0.5、GR00T N1.7、MolmoAct 2；每个任务有50条成功示教作为训练/微调参考。
- 三个细胞：两个单臂、一个双臂；每个episode含三视角、关节状态与动作。LeRobot v3.0单臂/双臂拆分；RoboMeter导出为同一批episode的另一种格式，不得把两个格式加总。
- 两个 LeRobot 数据卡均标 Apache-2.0；RoboMeter数据卡也标 Apache-2.0。许可依据为各官方数据仓库卡片，而非论文许可。第三方模型权重和源示教数据仍应遵循各自上游条款。

## 可核验AI实验

论文记录7种真实机器人策略在12个任务上的实际评估rollouts；每任务每策略目标30次，部分方法因额外session达到29–60次。每任务使用同一批50条遥操作示教训练/微调，并在同一机器人cell执行。

| 策略 | Rollouts | 成功 | 次优 | 失败 |
|---|---:|---:|---:|---:|
| π0.5 | 359 | 171 | 14 | 174 |
| π0 | 359 | 126 | 19 | 214 |
| GR00T N1.7 | 360 | 106 | 13 | 241 |
| Diffusion Policy | 360 | 96 | 11 | 253 |
| ACT | 480 | 70 | 14 | 396 |
| MolmoAct 2 | 720 | 92 | 15 | 613 |
| SmolVLA | 480 | 63 | 20 | 397 |

此数据说明的核心贡献是保留成功、次优和失败真机轨迹，适合失败识别、轨迹质量/奖励建模、混合质量离线学习与世界模型研究；不是一篇提出统一新策略并在独立测试集上证明SOTA的算法论文。

## 划分、泄漏与复现风险

1. **没有官方 train/validation/test split。** 必须按完整 episode 划分，不能随机拆帧或窗口；RoboMeter一条episode按三相机复制为三行，必须按episode ID分组后再切分。
2. **标签长度泄漏：** 成功和次优轨迹在完成时截断；失败轨迹由操作者停止。因此轨迹长度、尾部静止状态和 next.done 可直接泄漏结果标签。训练分类器/奖励模型时需做长度匹配、统一裁剪，并报告去除长度/终止标志后的性能。
3. **标签主观且单人标注：** 所有结果由一名操作者判断；次优仅106条（3.4%），且只出现在四个任务，标签实质上接近二分类，不能声称有均衡的连续进度监督。
4. **环境混杂：** 三个cell同处一室、每个任务固定一个cell，环境光照固定；物体初始位置未记录，部分物体随时间磨损。跨任务划分可能同时改变cell/对象/场景，不是纯任务泛化。
5. **相机伪线索：** 电缆/滴眼液cell的front相机错位，双臂right-wrist画面轻微模糊；除MolmoAct 2外，这些相机问题影响其余策略。模型可能识别策略/采集时段而不是动作质量。
6. **基准复原不完整：** 论文说明元数据未标出核心2,518条评测rollouts；只能通过 policy_repo_id 识别额外MolmoAct 2 session，不能完全复原原始leaderboard。全量3,118条rollouts与核心benchmark结果口径不能混用。
7. **停止语义：** 失败的 next.done 是操作者停止录制，不代表环境自然终止；次优轨迹也会被截断。离线RL使用时不能直接把 done 当作MDP终止。
8. **统计单位：** episode才是独立评估单位；frames、camera clips、RoboMeter rows均非独立试验数。策略间同任务共享50条示教与cell，统计比较应按任务/episode层面建模，避免把帧数当样本量。

## 数据处理与镜像状态

本轮没有下载大型原始数据，也没有创建再分发副本；未进行清洗、未计算本地 SHA-256。Apache-2.0允许在遵守许可证和署名条件下再分发，但本轮未发现值得镜像的小型独立样本文件；优先保留官方仓库入口。若后续提取子集，应保留原始episode ID、policy_type、success_class、任务和cell元数据，并随包记录上游revision与哈希。

## 收录判断

符合“实际AI/机器人实验 + 可访问原始数据 + 规模/版本/许可可核对”准入要求。作为机器人真机失败轨迹/奖励建模数据集收录价值高。当前只在本批候选索引记录，不分配 P/D 编号：主分支已有 P265，而多条尚未合并PR已占用后续P/D编号；需待编号队列合并后再登记，避免重复编号。
