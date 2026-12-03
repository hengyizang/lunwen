# PreDist v2：区域供热换热站预测性维护数据审计

本包核验的是 Zenodo **固定版本 v2**（`10.5281/zenodo.19496480`），而不是把概念 DOI 或论文卷期日期当成数据版本。数据 v1 于 2025-11-04 首发；v2 于 2026-04-10 发布，新增两家制造商全部换热站的 `configuration_types.csv`。配套 Energy 论文于 **2026-04-28 online**，卷 355 的 2026-07-15 是卷期日期。

## 原始数据与版本

- 官方固定记录：https://zenodo.org/records/19496480
- 固定版本 DOI：`10.5281/zenodo.19496480`
- 概念 DOI：`10.5281/zenodo.17522254`
- v2：2026-04-10；CC BY 4.0。
- 官方 ZIP：266,814,500 bytes；MD5 `298b6425df12ee0d93c05bd67efa3b75`；本地 SHA-256 `bbd95677835110a953146441f2215ad4ebd207bf3aca70496ce799605cfc218e`；CRC 全部通过。
- 93 个换热站（制造商 M1 35 个、M2 58 个）、93 个运行 CSV、共 11,930,730 个十分钟级运行行；论文将覆盖量汇总为 239 substation-years，平均 completeness 91%。
- 标签：73 个 fault reports（M1 33、M2 40）、328 个 disturbances（165、163）、65 个预定义 normal events（35、30）。

原始 266.8 MB ZIP 未在仓库重复镜像；`record-*.json` 保存两个固定版本的官方 API 元数据，`metadata_subset/` 合法保留 v2 README、特征说明、配置类型和事件表。`audit_output/representative_subset.csv.gz` 是从两家制造商各自 `substation_1.csv` 的最初七个完整日按同一规则提取、统一字段名的 2,016 行代表子集；保留源路径和源行号，SHA-256 为 `401545fd4bc62d38be75037c5813490fe494dadcde76ec2933d3a6b418be17cb`。

## 实际 AI 实验

论文比较默认 autoencoder、加入小时/星期条件的 conditional autoencoder，以及 day-of-year autoencoder，并用 ARCANA 做根因分析。每个事件单独训练：训练数据最长回溯两年，结束于报告前两周；模型内部以 80:20 训练/验证选择架构，报告前七天为测试窗口。训练 anomaly score 的第 99 百分位作为异常阈值；criticality threshold 在事件标签上做五折分层交叉验证。

经过可评估性过滤后，故障事件为 M1 29、M2 26，normal events 为 M1 35、M2 30。总体结果：

| 模型 | Accuracy | F0.5 | Precision | Recall | 平均提前量 |
|---|---:|---:|---:|---:|---:|
| 默认 AE | 0.98±0.01 | 0.82 | 0.97 | 0.51 | 3.2 天 |
| Conditional AE | 0.98±0.01 | 0.83 | 0.92 | 0.60 | 4.0 天 |
| Day-of-year AE | 0.98±0.01 | 0.86 | 0.89 | 0.75 | 5.4 天 |

作者把 conditional AE 视为整体更稳妥的方案，因为 day-of-year 的 precision 较低且容易受季节信息影响。

## 划分与泄漏风险

- 每个事件的训练段和七天测试窗有两周时间隔离，不存在同一时间点直接重叠。
- 但论文明确没有独立事件级 test set：criticality threshold/超参数在同一事件集合上交叉验证后，又用该集合汇总报告。稀有故障有的只出现一次，作者承认过拟合风险；“每制造商一个配置”只能缓解，不能消除。
- 评估人为构成约 50:50 的 fault/normal 事件，远高于真实故障发生率；论文明确指出 reliability/precision 会因此偏乐观。
- normal events 来自报告与人工目检；未上报故障可能混入正常集合。事件是实验单位，不能把 11,930,730 个时间点当作独立重复。

## 复现边界

`audit_predist.py` 可对官方 v2 ZIP 重新生成成员清单、运行文件行数、事件计数、代表子集和哈希；本批已实际运行。模型结果来自出版方全文，没有在本轮重训 93 个换热站的逐事件 autoencoder。论文实现使用 EnergyFaultDetector/ARCANA；精确复现仍需固定其软件依赖并执行事件级训练。

论文：Roelofs et al., *Enabling predictive maintenance in district heating substations: A labelled dataset and fault detection evaluation framework based on service data*, Energy, DOI `10.1016/j.energy.2026.141178`。
