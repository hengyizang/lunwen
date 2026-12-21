# 2026-12-21 23:19 — ArmnetBench失败轨迹审计

本批记录ArmnetBench v0.1的“Rollout then Recycle”真机失败轨迹资源。该数据符合实际机器人策略评估、原始数据可访问、Apache-2.0数据卡和规模可核对要求。由于主分支与多个待合并PR的P/D编号存在并发占用，本批暂列候选、不分配编号；待编号队列合并后再正式登记。

- [完整审计](audit.md)
- [一手来源](sources.md)

核心结论：3,718个真实SO-101 episode（600示教+3,118策略rollouts），12个任务，7种策略；rollouts中73.4%为失败。非常适合失败识别与奖励建模，但没有官方split，且成功/次优与失败轨迹的截断方式造成明显长度/终止标志泄漏。必须按episode分组，RoboMeter三相机导出也要按episode去重后划分。
