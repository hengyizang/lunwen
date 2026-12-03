# WRD RGB–IR severe-winter road dataset：机械方向候选审计

## 结论

**建议纳入 AI × 机械。** 该条目具有真实车辆平台采集、物理摩擦参考、开放原始数据、明确 CC BY 4.0 许可、连续采集 session 隔离的划分，以及 ConvNeXtV2、SwinV2、EdgeNeXt 在单模态和双模态配置上的实际训练/测试结果。论文由 Scientific Data 于 **2026-12-02** 首次上线，DOI 为 `10.1038/s41597-026-08779-8`。

## 数据与版本

- 数据名称：WRD: RGB-IR dual-spectral dataset for road surface classification in severe winter。
- 论文引用的冻结版本：Zenodo `10.5281/zenodo.19503581`，创建/发布于 2026-04-11；`WRD.zip` 为 19,000,210,137 bytes，平台 MD5 `679a40673323be7ecebe737cc3064a95`。
- 当前版本：Zenodo v2 `10.5281/zenodo.23984476`，创建/发布于 2026-11-05；`WRD.zip` 为 18,890,597,789 bytes，平台 MD5 `507d1c796be4735beeb7092a3b413082`，CC BY 4.0。
- 两版属于同一 concept DOI `10.5281/zenodo.19503580`，但 ZIP 大小和 MD5 均变化，公开元数据未给逐文件变更清单。因此论文成绩只绑定其 Data availability 明确引用的 v1，不能无条件移植到 v2。
- 论文规模：196,084 个同步且空间配准的 RGB–IR 图像对，即 392,168 张单模态图像；8 类冬季路面。论文给出的 8 类逐分区计数合计严格等于 196,084。
- 原始 ZIP 约 18.9–19.0 GB，本候选不镜像大包；保留两个版本的官方 API/DOI、大小和平台 MD5，并重录 CC BY 4.0 论文表格作为可核查的小型派生表。

## 真实采集与标注单位

数据由哈尔滨车辆搭载的硬件同步 RGB/热红外相机采集，视频以 25 fps 记录；采集覆盖四天的中午和下午时段。图像经单应变换配准并裁剪为 240×360 patch，论文估计面内路面目标的残余配准误差约 4 pixels。

TRFC 不是每张图逐帧实测的连续回归标签。作者先在受控场地针对基准路面类别进行物理摩擦测量：每种状态在不同位置测量 30 次，车速约 10 km/h、环境约 −20°C，再把类别均值映射到图像类别。因此该数据的直接机器学习任务是 **8 类路面分类**，只能通过类别字典间接引用 TRFC：

- 纯冰来自专门构造的测试轨道，未自然出现在采集视频中；
- `Di-asphalt` 是经融雪剂处理的干沥青；
- `Sand–gravel` 因表面不均匀无法直接测量 TRFC，使用类别级参考而非逐图测量；
- 质量控制子集为 1,000 对图像、3 名标注者，Fleiss κ = 0.868，细化类别的成对一致率约 0.887/0.888/0.882。

## 划分、实际 AI 实验与结果

- Train/Val/Test = 156,756 / 19,676 / 19,652 对（79.94% / 10.03% / 10.02%）。
- 划分单位是完整连续 acquisition session，而不是随机图像；同一 session 的同步 RGB–IR 对保留在同一分区。若一段连续记录跨多个路面类别，图像只在该分区内按类别归档，不会被移到其他分区。
- 训练输入 224×224、batch 32、150 epochs；ConvNeXtV2、SwinV2、EdgeNeXt 均从头训练，单 NVIDIA RTX 4090、AdamW、3 个随机种子，报告 Top-1 与 Macro-F1 的均值±标准差。
- 模态配置：IR-only、RGB-only、Dual-branch（DB）和 Shared-parameter（SP）。完整结果见 `benchmark_results.csv`。最高常规划分结果为 ConvNeXtV2+SP Top-1 97.92±0.05%，而最高 Macro-F1 为 ConvNeXtV2+DB 94.77±0.48%。
- 论文另做整天留出 cross-date 评估，仅覆盖 6 类：SP Top-1 98.45±0.11%、Macro-F1 95.80±0.28%；IR-only 分别为 61.76±0.16% 和 52.17±0.35%。结果见 `cross_date_results.csv`。

## 泄漏与外推风险

1. session 级分区可阻止同一连续视频的相邻帧直接跨 Train/Val/Test，是比逐帧随机拆分更合理的控制；但公开论文没有给独立 session-ID manifest，本候选未下载 19 GB ZIP，无法重新计算 session 数和跨集哈希。
2. 图像以 1 秒间隔抽帧，同一城市、车辆、相机、冬季季节和采集流程仍跨分区；结果不是跨城市、跨传感器、跨车辆或跨冬季泛化。
3. 主表类别极不平衡：dry concrete 为 77,124 对（39.33%），wet concrete 只有 1,284 对（0.65%）。Macro-F1 比 Top-1 更能反映少数类。
4. cross-date 评估只覆盖 8 类中的 6 类；论文明确四天采集仅含中午/下午，虽有低照度帧但不覆盖完全黑暗夜间。
5. 任务是路面类别识别，不是逐图连续 TRFC 估计；类别级物理参考不能被写成 196,084 次独立摩擦测量。
6. v1 和 v2 的单体 ZIP 内容发生变化但没有公开变更清单。需要把“论文 v1 结果”和“当前 v2 数据入口”分列，而不是把 v2 当成已复现论文成绩的相同包。

## 交付文件

- `source_manifest.csv`：论文、v1、v2 的来源、版本、规模、许可与平台哈希。
- `class_split_counts.csv`：论文 Table 3 的 8 类 Train/Val/Test 计数。
- `benchmark_results.csv`：论文 Table 5 的 12 个模型×模态单元及三种子结果。
- `cross_date_results.csv`：论文 Table 6 的整天留出结果。
- `repro_params.csv`：论文披露的训练与硬件条件。
- `SOURCES.md`：一手证据入口与证据边界。

本候选使用出版方全文和 Zenodo 官方记录/API作为事实证据。既有本地仓库只在一手证据核实完成后用于 DOI/标题核重，未作为选题或事实来源。
