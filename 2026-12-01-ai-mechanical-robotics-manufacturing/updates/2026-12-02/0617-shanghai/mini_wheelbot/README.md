# Mini Wheelbot v2：真实机器人动力学与学习基准

- 数据：Zenodo v2，DOI [10.5281/zenodo.18260659](https://doi.org/10.5281/zenodo.18260659)，CC BY 4.0。
- 论文：[arXiv:2601.11394v1](https://arxiv.org/abs/2601.11394v1)，2026-01-16 首发。
- 规模：论文报告 11 GB、约 1,300 万状态转移、383 条轨迹、219.7 分钟和 80 次碰撞；Zenodo 的 `data.zip` 为 3.9 GB，官方 MD5 为 `5865f762b8e48812517036db91800dbf`。
- 实验对象：多台 Mini Wheelbot，PVC、纺织物与混凝土地面，1 kHz 主日志、100 Hz Vicon 真值与第三视角视频。

## 实际 AI 实验

1. MLP 在 100 Hz 子采样状态上预测下一状态，以 50 步自回归 MSE 训练；Fig. 3 展示一条留出轨迹的三轴角速度预测。
2. 纯 Python 姿态估计器与 Vicon 真值对照；它是可复现评估示例，但不是学习模型。
3. 小型时间序列 Transformer 从 IMU 序列预测地面、Human/Geometric 参考和机器人实例；Fig. 5 给出序列长度 2、5、10、20、50 的准确率曲线及随机基线。论文没有数值表，本批不把图上像素位置伪装成精确结果。

## 清洗与覆盖

本批把论文 Table I 清洗为 [experiment_inventory.csv](experiment_inventory.csv)，把 Table II 统一为 [signal_schema.csv](signal_schema.csv)，并把模型、任务、评估与划分边界拆成 [ai_evidence.csv](ai_evidence.csv)。[source_manifest.csv](source_manifest.csv) 保留官方入口、规模和校验值。

3.9 GB 原始压缩包未镜像，也没有抽取“代表性原始行”：Zenodo 的在线预览明确无法展开含大量文件的 ZIP，任意下载单轨迹会需要先取得完整大包。本批因此采用用户要求允许的“大数据只保留官方入口并明确覆盖”，所有表格都是论文事实的结构化清洗，不冒充原始数据子集。

## 版本与泄漏审计

- Zenodo 顶部只显示 “Published 2026 | Version v2”，技术元数据是 Created/Modified 2026-01-19。这里把 2026-01-19 记为当前记录的版本时间，不反推成 v1 的首次公开日。
- Table I 的 Racetrack/RL 行仍写 “Available soon”，但总计行写 383 条轨迹。没有检查完整压缩包前，不能断言 v2 已含赛车场数据。
- 论文只说明动力学 MLP 有一条留出轨迹，没有发布固定划分 manifest；Transformer 分类也没有说明具体 split。逐时间行或重叠滑窗随机拆分会让相邻样本跨集泄漏。
- 最低可接受复现协议是按轨迹 UUID 分组；更强协议应分别留出硬件实例与地面，并报告跨实例、跨地面表现。碰撞片段应整轨归属同一 split。
