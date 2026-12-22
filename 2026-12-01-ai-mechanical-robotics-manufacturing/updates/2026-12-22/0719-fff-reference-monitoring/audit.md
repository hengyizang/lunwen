# P312 / D511 — FFF参考图像特征分类与数据版本审计

审计日期：2026-12-22（Asia/Shanghai）

## 论文与日期

Sebastian Bast, Kai Scherer, Michael Wahl, Stefan Naumann, Guido Dartmann, Stephan Didas, “Reference-based monitoring for defect detection in fused filament fabrication using image feature classification”, *The International Journal of Advanced Manufacturing Technology*, 144, 2047–2059 (2026).

- DOI：10.1007/s00170-026-17844-w
- 出版方首次在线 / Version of Record：2026-04-10
- 收稿：2025-08-29；接收：2026-03-05；期次日期：2026年5月。不得将期次日期代替首次在线日期。
- 论文使用的数据版本：Zenodo v2.0.0（论文参考文献明确指向该版本）。

## 可核验的AI实验

- 任务：熔融长丝制造（FFF）打印件图像的四类识别：extrusion errors、layershifts、stringing、error-free prints。
- 模型：预训练 ResNet-50 仅作特征提取器；k-nearest neighbors（kNN）作分类器。
- 出版方摘要报告：各类 F1 范围 0.757–0.990，weighted-average F1 = 0.812。
- 论文补充材料包含三台相机各自的 ROC/PR 曲线。
- 出版方页面称数据与源代码公开，并给出作者机构 GitLab 入口；本审计以出版方论文、补充材料、Zenodo和作者机构页为证据，未把GitLab作为选题或实验事实来源。

## 原始数据与版本链

**D511 — Quality Control in Additive Manufacturing: Image Dataset for Defect Detection in Fused Filament Fabrication**

- Zenodo DOI：10.5281/zenodo.18628777
- 版本：v2.0.0
- Zenodo发布日期：2026-02-13；记录修改日期：2026-03-19
- 许可：CC BY 4.0
- 数据来源：Trier University of Applied Sciences；FFF生产过程中的打印件图像，包含缺陷和无缺陷样本，采自三个相机视角。
- 官方文件：
  - base_data.zip：19.6 GB；官方MD5 "b5b3354970c0a229ea63334b1346da07"
  - test_data.zip：12.6 GB；官方MD5 "3d6e8295621bd033d193a196f11025e3"
  - additional_defect_data.zip：16.1 GB；官方MD5 "11ea08432cd0306b93ab880f8d0493be"
- Zenodo显示总文件体积约48.4 GB；分项显示值因四舍五入相加为48.3 GB，保留平台总量，不伪造精确字节数。
- 前身记录：Zenodo DOI 10.5281/zenodo.14712897（2025-01-22创建），含base_data.zip与test_data.zip。v2记录中这两个文件的官方MD5与前身一致；v2新增additional_defect_data.zip（16.1 GB）。这构成可核验的实质数据增量，而不是仅更换标题。
- 数据集图像总数/独立打印件数未在Zenodo摘要元数据中给出，本条不推算。

## 划分、单位与泄漏风险

- 出版方公开摘要与补充材料没有披露足以复核的完整 train/validation/test manifest、独立打印件数量或按打印任务/对象分组的精确划分。
- Zenodo提供base/test命名，但不能仅凭文件名推断论文模型的实际切分规则。
- 多相机视图、同一打印件的原图/裁剪图及连续生产帧可能高度相关。若随机按图像拆分，同一打印件、同一缺陷事件或相邻帧进入训练与测试会夸大泛化。
- 推荐复现：按完整打印任务/实体工件/生产批次分组；同一工件所有相机视图、裁剪派生图和连续帧必须留在同一partition；额外报告跨打印批次和跨相机测试。
- 当前只将论文摘要的F1结果记为作者报告值，不推断其统计独立性或跨工厂泛化。

## 复现与许可边界

- 数据可按CC BY 4.0使用、改编和再分发，须署名并标注改动。
- 论文页面提供源代码入口，但未在本轮独立确认代码仓库的明确软件许可证；不得把数据CC BY 4.0自动套用到代码。
- 原始数据约48.4 GB。本轮未下载归档、未提取子集、未制作镜像、未计算本地SHA-256。页面列出的MD5是Zenodo提供的文件校验值，不是本地实测SHA-256。
- 因未下载文件，文件内部图像数、目录清单、原始文件尺寸分布与实际解压后字节数仍未核验。

## 准入判断

P312满足“真实制造过程 + 可核验AI模型/任务/量化结果 + 可访问原始数据 + 明确数据许可”的主清单门槛。数据规模较大且模型评测协议公开信息不足，故不声称完全一键复现；应将split manifest缺失列为主要限制。
