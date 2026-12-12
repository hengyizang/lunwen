# MIRACLE 候选 — 一手学术来源

1. **arXiv v1（2026-12-10）**：https://arxiv.org/abs/2612.16936。论文全文报告跨本体无动作示范基准、每任务24条actionless demos、5个训练seed、核心算法比较、初始状态jitter与600次Franka物理评估。
2. **arXiv PDF**：https://arxiv.org/pdf/2612.16936。用于核对实验表、统计单位、任务定义和真实机器人评估协议。
3. 本轮没有找到独立的出版方数据仓库、作者项目主页或机构数据发布页来确认原始示范文件的下载版本、文件清单及数据许可。论文中的GitHub代码链接不作为本次事实或许可证据；按用户规则，GitHub仅用于交付、去重、写入和回读验证。

## 实验重点
- 5 seeds；Student-t 95% intervals；每评估点10 episodes、每run 50个评估点。
- 核心任务-本体组合9个；GAIFO aggregate Demo AUC/final 0.565/0.701。
- 36个cell pair的算法排序平均Spearman 0.41（95% bootstrap CI 0.31–0.57）。
- 600次Franka物理试验；MoveToRegion 300次全部到达；FixColour仿真满分checkpoint真机得分仅0.00–0.70。

## 其他候选的学术/作者项目证据
- SHEAR论文：https://arxiv.org/abs/2612.16675；作者项目页：https://jdi-5701.github.io/SHEAR/。30条haptic-knob demos、+25%成功率、policy stalling降低40%；未确认原始示范数据发布许可。
- FINEST作者项目页：https://awilekong.github.io/FINEST-Paper/；页面明确“Dataset Coming soon”，尽管展示7,500条成功轨迹和实验结果；因此不能声称完整原始数据已公开下载。
- RoboMetriX论文：https://arxiv.org/abs/2612.08560。20任务、9 VLM、3,600 trajectories；论文称benchmark/framework将开源，未确认当前可下载数据包。
- SLA-TriMix论文：https://arxiv.org/abs/2612.14281。565条真实参考示范、9,000条合成轨迹、真机决赛106/200=53%；未确认独立公开数据许可。
- Sisyphus论文：https://arxiv.org/abs/2612.10240。真实机器人对象复位基准，TTR 1.29 vs 2.95，未确认原始日志包许可。
- 7,000条机械传动振动数据论文：https://www.nature.com/articles/s41597-026-07435-5；DOI 10.1038/s41597-026-07435-5。数据许可/固定下载版本仍待核实。

**检索说明：** 本轮未使用Exa专用接口；主要使用arXiv全文、作者项目主页和Nature出版方页面。未以GitHub作为候选事实或许可证据。
