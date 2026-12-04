# HapticWAM官方证据与公开manifest审计

- 论文：<https://arxiv.org/abs/2609.23888>，首次公开`2026-09-20T21:49:50Z`。
- 训练数据：<https://huggingface.co/datasets/armteam/hapticwam-teleop-dataset>，固定`50ee4af29e437b6be5e9dbba37ecf23f468ec280`，CC BY 4.0。
- 真机轨迹：<https://huggingface.co/datasets/armteam/hapticwam-rig-episodes>，固定`3f295c0a812b9b48954ba2233d5b712016df7fd1`，CC BY 4.0。
- 逐试验证据：<https://huggingface.co/datasets/armteam/hapticwam-evidence>，固定`8effdb8764708cdc04581d5cabe9c50e5add39f1`，CC BY 4.0。

论文明确使用三任务855 episodes，拆为761 train/94 validation；validation来自nominal且从不进入训练。学生蒸馏还加入99条更早rollout，因此训练单位应按episode/session分组核重。

公开训练仓库后续扩展到1,115 episodes。固定`manifests_v6.tar`的`all.jsonl`实际为991 train/124 val；`all_r2.jsonl`为1,037 train/124 val、共1,161条。两者的train/validation session交集均为0。数据卡正文的“1,115=1,037/78”与固定manifest不一致，不能照抄；公开扩展语料也不能冒充论文855子集的逐条复原。

本目录实际下载固定revision下的manifest、归一化统计、逐试验CSV、传感器probe JSON和重画脚本；不镜像103GB训练主体或38GB真机轨迹。每个文件的来源、字节数和SHA-256见`download_inventory.csv`。
