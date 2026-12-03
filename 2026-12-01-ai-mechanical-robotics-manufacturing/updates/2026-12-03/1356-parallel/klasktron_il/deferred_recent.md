# 同轮最新机器人候选的排除/延后记录

以下条目均来自论文全文或作者/机构页；未因 GitHub 热度选题。

## SAGE-LabBench — 延后

- arXiv `2612.01851v1`，2026-12-01；10 个真实湿实验室任务、2 个机器人 embodiment、2,000 demonstrations、53.67 h、5,796,766 frames。
- 四个模型（pi0.5、GR00T-N1.7、InternVLA-A1.5、LingBot-VA）按每任务/策略 40 次真实闭环试验评估；全量训练数据用于联合训练。
- 论文未给出可访问原始演示下载入口或数据许可证，正文也没有正式 split；因此不满足当前主清单“可访问原始数据 + 许可”门槛。
- 论文：https://arxiv.org/html/2612.01851v1

## LocoMan — 延后

- arXiv `2612.01678v1`，2026-12-01；121 任务、14,510 demonstrations、301 objects、42.37 h、7.6M 未增强图像帧，六种 VLA/WAM 基线和真实 sim-to-real 试验均充分。
- 论文给出每任务 20 个预生成随机配置；另有 8 个未见任务用于 object/compositional generalization。
- 论文全文没有可访问的数据/代码发布入口或数据许可证；arXiv 的 CC BY 4.0 只覆盖论文，不可推定覆盖数据。因此暂不入主清单。
- 论文：https://arxiv.org/html/2612.01678v1

## PersonaRobotBench — 延后

- arXiv `2612.01475v1`，2026-12-01；100 tasks、217 counterfactual personas、1,000 profiles，五个模型家族有大规模文本推断与 Isaac Sim 物理执行实验。
- 论文明确写的是 benchmark 组件“will be released”，未提供当前可访问的数据包和统一数据许可证；Unitree G1 与 Isaac Sim 资产另受各自许可证约束。
- 论文：https://arxiv.org/html/2612.01475v1

## LumiBench — 延后

- 作者项目页给出 5 个策略、10 个 RoboTwin 任务、9 种照明扰动、真实 ARX X5 试验，每个 policy-task-condition 16 次试验，AI 实验充分。
- 项目页明确标注 Benchmark/Code “Coming Soon”；当前没有可访问原始 benchmark 数据或数据许可证。
- 项目页：https://pangym666.github.io/

## RoboBuilder — 延后

- arXiv `2611.41336v1`，2026-11-30；295 个精密装配任务，多种模型/CAD/代码代理有实际实验。
- 作者页使用将来时承诺发布 benchmark tasks/metrics，当前未核得可访问原始 benchmark 数据和许可证。

## RoboLoc-G v3 — 不入主清单

- 2026-12-02 的 v3 是纠正 ground truth 和替换文件的实质数据更新；数据本身可访问、CC BY 4.0。
- 相关论文的物理校正将 RMS 位置误差从 6.10 mm 降至 2.81 mm，但本轮未核得与该数据绑定的可复核 AI 学习实验，故不满足“实际 AI 实验”硬门槛。

## RoboLoc — 排除

- 论文有 PointNetVLAD、MinkLoc3D、PTC-Net 等实际定位实验和约 105,514 submaps。
- 出版方 Data Availability 明确数据因隐私/伦理限制仅可申请、不是公开可访问原始数据，故排除。
