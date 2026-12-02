# 2026-12-02 16:01（上海）增量：NeuralActuator / NAD

本轮轮换到 **AI × 机电一体化**，新增 D51/P48。选题与事实核验只使用论文全文、RSS、作者项目页和官方 Hugging Face 数据发布页；GitHub 仅用于既往交付核重和本批写入。

## 实质增量

- **Neural Actuation Dataset (NAD)**：固定官方数据 revision `88838bce278e381a830a71af83e27dfbb1dac414`。当前发布为 417,146 行、3.31 GB、MIT；覆盖 OpenManipulator-X、SO-101 和 Franka Panda。
- **计数纠偏**：数据卡的任务表合计 485 个轨迹分配，但 OMX 两个名义任务复用已经存在的 20 条轨迹，所以是 **465 条独立轨迹**。视频有 430 个；“430 of 450 trajectories”是 Franka 加入前遗留的旧口径，不能用于当前 485/465 口径。
- **实际 AI 实验**：1.44M 参数 Transformer 以九帧历史联合预测仿真等效力矩、三维外力/接触门和电机状态；涵盖长时滚动、推力计、跨平台载荷、电机状态、在线适配和真实机器人行为克隆。
- **划分审计**：OMX/SO-101 的验证和测试是同一命令轨迹的重复执行；Franka 测试也共享任务与载荷值。它们检验重复性和同设置硬件噪声，不支持新任务、新命令或新载荷泛化结论。
- **实际清洗**：从官方固定 revision 下载 Franka `test/200_006.csv`（929 行、72 列），保存前 100 行逐字节样本和清洗样本。清洗仅把 `-999` 哨兵转为空值并增加缺失标记，不插值、不改其他数值。

## 文件

- `datasets_added.csv` / `papers_added.csv`：主清单新增记录。
- `candidate_review.csv`：四个近期候选及未入核心的原因。
- `neural_actuator/dataset_inventory.csv`：平台、任务、轨迹和帧数口径。
- `neural_actuator/model_results.csv`：可核验实验结果。
- `neural_actuator/split_leakage_audit.csv`：划分与信息泄漏风险。
- `neural_actuator/source_manifest.csv`：版本、入口、许可、校验和与覆盖。
- `neural_actuator/franka_test_200g_200_006_first100_{raw,clean}.csv`：实际提取样本。
- `neural_actuator/clean_sample.py`：确定性重建脚本。

## 主要入口

- [数据发布页](https://huggingface.co/datasets/frankzydou/NAD)
- [固定 revision](https://huggingface.co/datasets/frankzydou/NAD/tree/88838bce278e381a830a71af83e27dfbb1dac414)
- [论文全文](https://arxiv.org/abs/2607.11734)
- [RSS DOI](https://doi.org/10.15607/RSS.2026.XXII.159)
- [作者项目页](https://people.csail.mit.edu/frankzydou/projects/NeuralActuator/index.html)

所有再分发样本沿用 NAD 的 MIT 许可；论文与网页仅链接，不镜像。
