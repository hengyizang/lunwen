# Preserving channel identity：跨域故障诊断公开工件审计

## 身份、日期和版本

- 官方数据：<https://doi.org/10.17632/jgh87tpkmn.1>，Mendeley Data **v1**。
- 固定版本公开日：**2026-10-29 09:42:19 UTC**。文件均于10月26日前生成；没有把文件修改日当成公开日。
- 作者：Xiaoxiao Li、Huaming Liu、Ziheng Pan、Xiaowei Xu；机构为武汉科技大学。
- 许可：Mendeley记录为 **CC BY 4.0**；包内使用的UCI Hydraulic Systems原始数据同为CC BY 4.0。
- 这是支持稿件 *Preserving Channel Identity in Multivariate Fault Diagnosis: A Controlled Study on a Six-Wheel Independently Driven Chassis* 的公开复现工件。截至本轮检索，没有发现该稿件已正式发表的论文DOI，因此建议只建数据/实验工件条目，不建论文条目。

官方五个文件合计 **4,345,200,319 bytes**：

| 文件 | bytes | SHA-256 |
|---|---:|---|
| code_results.zip | 27,584,664 | `b38e4809…1153f` |
| external_hydraulic_validation.zip | 119,817,766 | `08fc2ca1…ebe0` |
| measured_support.zip | 485,139 | `7f52e034…6057` |
| simulation_data_part1.zip | 2,078,784,148 | `0047e211…c9f0` |
| simulation_data_part2.zip | 2,118,528,602 | `872fe59b…e7a` |

本交付保留完整小包 `measured_support.zip`、官方文件API清单、关键结果/划分表和一个合法代表子集；两个约2GB仿真包及119.8MB外部验证包保留官方入口，不重复镜像。

## 实际 AI 实验

主仿真基准为六轮独立驱动底盘的39类轮级故障诊断：18个原始随机run、234条积分轨迹、702个class-run组合、15,444个1秒窗口（1 kHz、0.5秒步长、21通道）。完整run被固定分到train/validation/test各6个run、5,148窗；配对轨迹和重叠窗不会跨集合。

模型包括CA-Net、通道拼接CNN、wide CNN，以及无注意力池化/带注意力拼接等表示消融，均有三个seed、checkpoint和逐样本预测。主要结果：

- `concat_actual`：accuracy **0.95519 ± 0.00313**，macro-F1 **0.95741 ± 0.00300**；
- `CA-Net actual`：accuracy **0.60969 ± 0.15787**，训练seed高度不稳定；
- 表示消融中 `attention_concat`：accuracy **0.96212 ± 0.00249**，macro-F1 **0.96355 ± 0.00220**；
- 六个新随机实现上冻结模型的 `attention_concat` macro-F1 **0.96352 ± 0.00235**。

外部实测验证使用旧UCI Hydraulic Systems数据：2,205个完整60秒负载循环、六路压力通道、四种阀状态。36种冷却器×泵泄漏×蓄能器状态组合按组互斥地固定为21/7/8组train/validation/test；每循环仅一个样本，归一化只拟合训练集。五模型×三seed共15次训练中，joint CNN accuracy **0.99522 ± 0.00368**、macro-F1 **0.99369 ± 0.00446**；shared-concat为0.99403/0.99268，差距很小，独立复核明确“不足以证明统计显著优势”。

## 代表原始数据与复核

- `raw_official/measured_support.zip` 是完整485,139-byte官方CC BY小包，含22个文件、五条对齐实测健康CAN记录、DBC、检查脚本和合成传感器扰动结果；ZIP CRC和平台SHA-256均通过。
- `derived/representative_test_cycles.csv.gz` 从外部验证的官方`prepared.npz`抽取每个阀类别一条完整test循环，共4循环×6通道×1,000点=24,000行。它保留原压力值、源cycle、nuisance group、状态字段和split，不把片段冒充独立试验。
- `scripts/build_representative_subset.py` 可从官方`prepared.npz`重建代表子集；`scripts/audit_delivery.py` 重算文件规模、run划分、关键指标、外部group split和代表子集覆盖。

## 泄漏与外推边界

1. run级划分避免同run重叠窗泄漏，但18个run和六个确认run都来自**同一仿真器/同一底盘模型族**，不是18或24台实车。
2. 新随机实现只检验同仿真器的seed外推，不能证明模型误差或真实场景迁移。
3. `measured_support`只有健康实车背景；其噪声/掉线是软件合成，不能称为实测执行器故障。
4. UCI外部任务是液压阀状态识别，不是轮位置/车辆执行器故障。36个组是辅助部件状态组合，不是独立采集会话；原数据没有session ID，仍不能排除所有跨循环相关性。
5. 外部实测的最高模型与次优模型只有约0.10个百分点macro-F1差，不能据此主张“通道身份结构普遍优越”。最稳妥的结论是：在当前仿真任务上拼接/注意力有效，而旧液压数据上多种架构都接近饱和。
