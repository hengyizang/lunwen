# Gearbox v1 与两篇新实验的版本审计

- 实验版本：Mendeley v1，2024-03-20，DOI `10.17632/p92gj2732w.1`，CC BY 4.0，约6.89 GB，240个60秒CSV、12.8 kHz、8列（key-phase、torque、6轴振动）。
- 当前v2：2024-04-09，DOI `10.17632/p92gj2732w.2`，约6.44 GB。两篇2026实验均明确引用v1，成绩不得迁移到v2。
- 大包仅保留官方入口和DataCite元数据，不镜像。

CGSA（arXiv:2608.21302v1，2026-08-21）先在raw signal层划分互斥offline train/online test，再做1024点、步长16的窗口，避免同窗跨集合；Gearbox总体准确率0.918±0.037。窗口仍98.4375%重叠，独立单位是物理record/工况而不是窗口。

Machines论文（2026-09-17，DOI `10.3390/machines14091060`）用DeepSVDD+RB-HCW+SBQA，与MCD/IForest/LOF/OCSVM/VAE/AE比较；四故障×两载荷宏平均TPR 93.31%、ACC 92.58%、F1 94.02%。每个load只有一条healthy record，同一记录同时用于健康趋势、DeepSVDD训练、92分位阈值和健康侧TN，ACC/F1存在健康窗口再用风险；故障record才是独立测试。无代码发布，未验证跨load迁移或fault-onset/报警延迟。
