# 归属与许可

## 上游作品

- 数据/报告标题：*Measurement and analysis archive for: Training-Free Inference-Budget Reduction in Flow-Matching Vision-Language-Action Models for Robot Manipulation: A Prespecified Evaluation Against a Fixed Task-Success Margin*。
- 作者：Jungwoo Lee、Jong-Deuk Lee、Young-Ho Choi、Goobong Chung。
- 机构：Korea Institute of Robotics and Technology Convergence (KIRO), Pohang, Korea。
- 固定来源：https://doi.org/10.5281/zenodo.23610014
- 原论文：https://doi.org/10.3390/robotics15110227

## 许可边界

- 上游官方声明：生成的数据与报告为 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)；代码为 Apache-2.0。
- 本候选再分发的上游文件是生成评估数据、审计日志、协议、报告和元数据，按 CC BY 4.0 保留作者、标题、固定 DOI 与来源。
- 未再分发模型 checkpoint、LIBERO/Meta-World 基准资产、视频或外部代码；它们各自受上游许可约束。
- PushT 衍生权重未被上游档案分发，理由是基础仓库未声明许可证；本候选同样不包含这些权重。
- `scripts/audit_vla_archive.py` 与 `derived/` 是本次独立核验产生的辅助材料，不冒充作者原始分析。

## 改动说明

上游原始 JSON、日志、协议、README 和 CHANGELOG 未修改。候选包只做了路径筛选：从完整官方档案中提取全部原始 B1+B2 主要分析 cell 和四份风险/修订报告；新增中文说明、来源清单、机器可读候选记录、独立审计脚本与审计输出。
