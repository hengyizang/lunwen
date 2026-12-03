# USDCraft v2 代表性 manifest

- 官方数据：<https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K>
- 固定 revision：`6bf954b8215d00cd4c66ebdac9c22dd8d02c680c`
- 许可：Apache-2.0。
- 归属：NVIDIA 与 USDCraft v2 作者。
- 固定实包：761 objects / 280 categories / 7 families；5,758 files / 3,257,148,412 logical bytes。
- 完整 `manifest.csv`：761 行，SHA-256 `1a0a7f96876dd5a7229ac4d3ae9565605048d8ff13069fe0b17348e24769faa2`。

代表表按 family 分组、按 `object_id` 排序后各取前两行，共 14 行；只保留稳定 ID、物理结构计数、逐资产 SHA-256 与源路径。生成过程、固定 revision、源 manifest 校验和及选择规则见 `usdcraft_subset_provenance.json`。

论文附录所称 10,000 objects / 2,500 categories 与当前固定公开仓不同；本目录不声称代表表覆盖未公开的 9,239 个对象。
