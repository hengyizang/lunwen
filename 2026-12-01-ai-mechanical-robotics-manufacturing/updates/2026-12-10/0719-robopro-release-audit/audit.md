# RoboPRO 数据发布状态复核（2026-12-10）

## 结论
既有记录 P206 / D220 已存在，本轮不重复编号。与 2026-12-07 的资料状态相比，官方项目页当前已明确链接训练数据集与公开 baseline per-task evaluation records；Hugging Face 数据卡可直接读取，并声明训练数据许可为 CC BY 4.0。

## 当前可核验发布
- 论文：RoboPRO，arXiv:2611.26971 v1，首次提交 2026-11-20。
- 官方项目页：https://robopro-bench.github.io/RoboPRO/
- 训练数据：https://huggingface.co/datasets/RoboPRO/RoboPRO_data
- 评估记录入口：https://huggingface.co/datasets/JackLiu0406/RoboPro-Baselines/tree/main
- 训练集Viewer：单一 train split，2.91M Parquet observation-action rows。
- 项目页报告：80项双臂任务、4个家具化室内仿真场景、16,000条示范、5.6K条语言指令；原论文另说明60 atomic + 20 compositional任务。
- 数据卡许可证：CC BY 4.0。此许可只按数据卡所列训练数据集记录，不自动覆盖独立baseline评估包、仿真器、模型或其他上游资产。

## AI实验
论文比较 π0、π0.5、X-VLA，在SAPIEN/Aloha-Agilex仿真中评估干净场景、障碍物密度、视觉/语言/物体扰动；指标包括成功率SR、硬成功率HSR（成功且无危险接触）及碰撞相关指标。官方项目页提供per-task评估记录入口，clean设置展示的总体结果为：
- π0.5：SR 70.3%，HSR 65.7%
- π0：SR 60.1%，HSR 55.9%
- X-VLA：SR 49.5%，HSR 46.7%
每模型约1,600次评估试验（80任务×20次），不是1,600个独立环境或真实机器人试验。

## 划分与泄漏风险
- HF训练卡只有train split；没有标准化的独立train/validation/test三分割。
- 论文的测试通过同一任务/场景上的视觉、语言、物体扰动与障碍密度变化构造；4,000条评测语言变体与1,600条训练改写分离，但任务语义和四个场景仍重叠。
- 16,000 demonstrations、2.91M rows不能视为独立样本量；episode、task、scene存在层级相关性。
- 不应把结果解释为held-out task、held-out scene、跨仿真器或真实机器人泛化。

## 本轮操作
只读取官方项目页与Hugging Face数据卡/评估入口；没有下载数据、镜像、提取或再分发。没有计算SHA-256。baseline评估包的许可与第三方资产条款仍未单独核清，因此不复制该包。

## 版本记录
本轮是2026-12-10对公开页面状态的核验快照，不声称数据集发布了新语义版本。既有D220保留原ID，论文P206不变。
