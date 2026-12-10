# P246 / D460 — 一手证据与来源

1. arXiv论文记录（首次提交日期、作者、摘要、论文版本）：https://arxiv.org/abs/2612.14378
2. 作者项目页（完整实验表、50次真机试验、baseline、数据集入口、DaP方法与任务）：https://jingliangli.com/DaP/
3. Sharpa官方Hugging Face数据卡（数据规模、设备、字段、LeRobot版本、495 seasons、split建议、CC BY-NC 4.0）：https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0

## 关键证据定位
- arXiv首次公开：2026-12-09；300小时双22-DoF手遥操作数据及80%/18%/0%摘要结果。
- 项目页“Real-Robot Experiments”与baseline表：50 trials；每方法每case 10次；DaP 80%、RAX 18%、π0.5 0%；8阶段任务8/10。
- 项目页“Data Engine”：50 verified executions转为新任务示范；微调π0.5后9/10成功。
- 官方数据卡Overview/Dataset at a Glance：28,993 episodes、32,396,172 frames、约300h、59 tasks、224,087 language segments；两种LeRobot导出不可重复计数。
- 官方数据卡License and Terms：CC BY-NC 4.0；Dataset Notes/Usage Recommendations：无固定benchmark split，建议按collection season拆分。

本轮未使用既有GitHub或本地资料作为研究发现来源；它们只用于去重和交付。
