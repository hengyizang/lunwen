# 2026-12-03 03:36（上海）增量：跨显微镜钢铁微组织分类

本批在 **AI × 智能制造** 方向新增 1 个数据集（D64）和 1 篇有实际 AI 实验的论文（P63）。选题与事实只来自出版方正文、Zenodo 官方记录/API 和实际下载的官方 ZIP 元数据；GitHub 仅在证据闭合后用于 DOI/标题核重与交付。

## 新增内容

- 数据集：5,327 张贝氏体/马氏体 PNG 图块，来自 20 个钢样、3 台光学显微镜和 20×/50×/100×成像条件；官方 ZIP 为 301,907,090 bytes，MD5 `4fc9b0567c218e9e5290985da4d62a74`，CC BY 4.0。
- AI 实验：DenseNet-201、Inception-v4、ResNet50、VGG16（含/不含 BN），比较随机初始化、ImageNet 和 MicroNet 预训练。最佳 Inception-v4 + ImageNet + 标准化的全数据随机 80/20 F1 为 99.91%。
- 跨域证据：20×→50× accuracy 57%，50×→20×为 83%；20×保持原生 96 px、同时将高倍率图下采样后，50×验证从 56% 升至 89%，全数据无完全相同训练文件验证从 57% 升至 96%。这说明模型会响应上采样纹理，而不只是材料相特征。
- 实际清洗：从官方 ZIP 的中心目录和 byte range 提取完整官方 XLSX 元数据，并按 `(MicroscopeID, Magnification, Phase)` 固定抽取 14 张代表图；每张均验证 ZIP CRC32 并记录 SHA-256。另输出 5,327 行清洗 CSV、5,558 项 ZIP 清单和分组审计。

## 泄漏/独立性结论

官方元数据只有 228 个 `(SampleIDHarm, Phase, PatchID)` 物理补丁组，每组对应 18、19、38 或 57 个跨设备/倍率/采集配置变体，全部 5,327 张图都属于多变体组。若按图像独立随机 80/20，理论上约 98.8% 的物理补丁组会同时跨训练和测试；论文没有发布 split manifest，故不能声称实际跨组数，但风险为 **critical**。

论文把 “without leakage” 定义为验证时排除训练文件本身，并不等于按钢样、ROI 或物理补丁分组。配准同一区域本来适合控制形貌、研究成像域偏移；但这种设计不能同时证明对未见钢样/未见 ROI 的泛化。建议两套协议分开：

1. 新材料泛化：按 `SampleIDHarm` 留一或成组划分；
2. 成像域迁移：可保留配准对，但必须明确这是 paired/correlative test，并另报按 `(SampleIDHarm, Phase, PatchID)` 成组的未见形貌测试。

[数据集增量](datasets_added.csv) · [论文增量](papers_added.csv) · [模型结果](model_results.csv) · [切分审计](split_leakage_audit.csv) · [原始数据与清洗说明](steel_micro/README.md)

