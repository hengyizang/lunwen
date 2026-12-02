# PVIS-10K：站点隔离的光伏组件视觉巡检基准

- 数据：[Zenodo v1.0.0](https://doi.org/10.5281/zenodo.23886365)，页面标示 Published 2026-11-02，CC BY 4.0。
- 论文：[arXiv:2611.13892v1](https://arxiv.org/abs/2611.13892v1)，2026-11-10 首发。
- 规模：10,065 张真实无人机 RGB 图像、22 个屋顶光伏站、3,516,675 个图像级多边形实例观测、63,632 个物理光伏组件。
- 完整发布：31.3 GB，按站点独立 ZIP，并提供 MD5、SHA256SUMS 和站点划分文件。

## 本批实际提取与清洗

官方 [station_splits.csv](https://zenodo.org/records/23886365/files/station_splits.csv?download=1) 的 22 行已完整读取。清洗只做两件事：移除 UTF-8 BOM，并把 `NingBo/ShaoXing/ShenZhen` 规范为 `Ningbo/Shaoxing/Shenzhen`；数值、路径和划分保持不变，见 [station_splits_clean.csv](station_splits_clean.csv)。

[station_summary.csv](station_summary.csv) 独立复算：

- 训练：12 站、5,266 图，全部宁波。
- 测试：10 站、4,799 图，其中 6 个宁波站 2,439 图为同城测试，3 个绍兴站加 1 个深圳站共 2,360 图为跨城测试。
- 总计 22 站、10,065 图，与论文和 Zenodo 一致。

31.3 GB 图像/标注包未镜像；[source_manifest.csv](source_manifest.csv) 保存每个站点包的官方大小、MD5 和入口。清洗文件沿用上游 CC BY 4.0，归属 PVIS-10K 作者团队。

## AI 实验

四个监督基线为 Mask R-CNN、HTC、SOLOv2、Mask2Former；另有不在 PVIS-10K 训练或微调的文本提示 SAM 3。完整城市级 Table 6 已结构化为 [model_results.csv](model_results.csv)。

HTC 在宁波、绍兴、深圳的 Mask AP 分别为 72.72%、57.98%、90.49%。深圳只有一个测试站，不能把 90.49% 解释为城市总体性能。SAM 3 在深圳的 Mask AP 仅 2.46%，但前景 IoU 仍有 90.28%；合并所有实例后的覆盖指标会掩盖组件合并、拆分或重复，不能替代实例匹配。

## 划分与泄漏边界

作者在 12 个训练站内部以 station-disjoint 验证选择 10-epoch schedule，再从原始预训练权重重新初始化四个监督模型，使用全部训练站各训练一次。10 个测试站不参与训练和模型选择。SAM 3 的提示在 10 张训练图上比较后固定。

站点隔离能防止同一物理屋顶和组件的多角度图像跨训练/测试，是本条进入核心清单的关键。仍有三项限制：最终模型只有单次训练、深圳仅一站、发布 COCO 没有跨图持久物理组件 ID。详见 [split_audit.csv](split_audit.csv)。
