# STS2R v2 代表原始数据与归属

- 官方固定版本：<https://zenodo.org/records/22076622>，DOI `10.5281/zenodo.22076622`，v2.0.0，2026-08-25。
- 作者：Xiang Mo、Song Zheng、Yeqi Guan、Zhezhuang Xu、Ping Huang。
- 作者创建的点云、标注、元数据、canonical templates 与文档为 CC BY 4.0；第三方 generation assets 保留逐文件上游许可，未随本目录重分发。
- `STS2R_metadata.csv`、`UPSTREAM_README.md`、`LICENSE.txt` 与 `release_manifest.json` 均来自固定 v2 官方包。
- 官方 `real_test_data.zip` 的首个真实点云通过 HTTP Range 精确提取，ZIP CRC32 `0640399f` 验证通过；原件 281,939 点、1,897 个正类点，SHA-256 `6c58e32996b761a4970bbf582c141d79c5031994c72f687ca279e5429194e1a7`。14.35 MB完整原件未在仓内重复分发。
- `real_test_prototype_A_100_even4096.txt` 对完整原件做全程等距索引，保留 4,096 点和 24 个正类点，统一 LF；SHA-256 `55023727e766e8ff6f0be4711a0a8b77a75071510d69c6a8e31dc391c45a80b1`。它只用于格式复核，不是论文 split。

论文 DOI `10.1038/s41597-026-08268-y`：1,000 个合成点云按 10 个 design groups 做 8/2（800/200）留出，67 个真实扫描完全作为 test。真实扫描只来自 3 个物理原型，不能把 67 次扫描当作 67 个独立鞋型。
