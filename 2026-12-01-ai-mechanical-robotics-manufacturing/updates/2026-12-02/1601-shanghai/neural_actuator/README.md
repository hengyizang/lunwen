# NeuralActuator / Neural Actuation Dataset (NAD)

## 为什么进入核心清单

这是三种真实机械臂上的执行器建模数据，不是只有传感器文件的“数据集论文”。配套 RSS 2026 论文在固定协议中实际训练 1.44M 参数 Transformer，并评测可微模拟滚动、无传感器外力估计、电机状态、在线适配及真实机器人行为克隆。数据、模型任务、测试证据、许可和复现入口齐全。

## 版本与规模

- 官方固定 revision：`88838bce278e381a830a71af83e27dfbb1dac414`（提交说明为 “Add franka viewer config”，2026-07-13）。
- 当前页面：417,146 行、3.31 GB、MIT。
- OpenManipulator-X：35 个任务行、350 个轨迹分配、约 319k 帧。
- SO-101：10 个任务-载荷组合、100 条轨迹、约 66k 帧。
- Franka：五个载荷，每载荷 7 次，共 35 条轨迹、约 33k 帧。
- 独立轨迹为 465 而非 485：OMX 两个名义 no-force 任务复用 20 条已存在轨迹。

视频共 430 个（OMX 330、SO-101 100；Franka 无视频）。数据卡残留 “430 of the 450 trajectories” 是加入 Franka 前的旧句；当前不能把它解释为 485 个分配中的 430 个或 465 条独立轨迹中的缺失 35 个以外还有额外缺失。

## 清洗样本

源文件为固定 revision 的 `data/franka/lift_hold/test/200_006.csv`：929 行、72 列、1,020,944 字节。完整文件 SHA-256：

`86d49d30d60821021a6da1a884937f49be601999bba47cda00cb9d3ff7234cf9`

本目录实际保存：

1. `franka_test_200g_200_006_first100_raw.csv`：表头 + 前 100 行，字段和值不改。
2. `franka_test_200g_200_006_first100_clean.csv`：保留位置、速度、实测/外部力矩、命令、马达状态、末端力和 lifting；添加 `source_row`。仅对三个力列处理哨兵：`-999` 置空，并建立 `*_missing`。

200 g 轨迹的 `force_z` 恒为 `-1.9620000000000002` N；`force_x/force_y` 恒为 `-999`，因为 Franka 部分没有直接末端力传感器。不要把后两列当成 −999 N 物理载荷。

重建命令：

```bash
python clean_sample.py /path/to/200_006.csv --rows 100 --output-dir .
```

## 复现与解释边界

- 规范输入是 `data/` 下原始 CSV；官方 Parquet 只是按平台为数据查看器重打包。
- 必须按完整 trajectory 分组；逐行随机拆分会把相邻帧和九帧历史窗口泄漏到测试。
- OMX/SO-101 官方 val/test 是相同命令的重复执行。Franka 则是相同任务及相同载荷的新 trial。
- Franka 论文实验输入含未来位置 `q(t+5)`，因此表中 0.28 N@500 是离线未来状态条件结果，不是可因果在线部署结果。
- OMX `force_sensor` 子集才有六轴力/力矩传感器；SO-101 和 Franka 使用已知载荷标签。

详细数值见 `model_results.csv`，划分风险见 `split_leakage_audit.csv`，来源与校验和见 `source_manifest.csv`。
