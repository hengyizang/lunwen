# RPM-GPT 数据审计

论文：[arXiv:2612.05964v1](https://arxiv.org/abs/2612.05964v1)，实际首次提交为2026-12-03 UTC；没有期刊DOI。

## 三个数据源

1. [Granite measurements](https://doi.org/10.5281/zenodo.14182650)：CC BY 4.0，10个XLSX/172,862 bytes。记录Published为2024-11-18，技术元数据created 2024-12-11、modified 2025-06-13，三者不混写。
2. [Mendeley Data v2](https://data.mendeley.com/datasets/b47nz2g3gb/2)：CC BY 4.0，单ZIP约5.86GB；v1创建2023-09-07，v2创建2024-03-08。
3. [SINTEF/NIRD IBDP](https://archive.sigma2.no/dataset/E762ED7F-26CD-41C0-8401-794FD37AEDEA)：67.5GB，2022-03-09发布、2025-12-25修改；定制许可允许使用/改编/共享并要求署名和DOI，但禁止出售原Licensed Material。

`rpm_gpt_granite_reliable_range.csv`取论文使用的五个饱和workbook、18个sheet，按GR025名义0.2–100Hz和GR550/GR800名义0.2–400Hz保留314行。实际频率端点有小测量漂移，脚本以1%容差包含名义100/400Hz行。该表SHA-256为 `a1c736394638ead7fee844c2c1f244ac2c101725076f09a2879d353d1876c098`，可由`build_granite_subset.py`逐字节重建。

## 实验边界

- 78个已在训练corpus中的程序×相同135配置×5次初始化得到664/675首名结构；这是已见程序恢复，不是未见family。
- 34条实测频响曲线在同curve/specimen内做约60:20:20频带留出。模量四组优于训练中位数，但extensional loss四组均更差。
- 四井中CCS1/CCS2用于选择，VW1/VW2完全留出；两口测试井才是独立重复单位，井内7,750个深度点高度相关。论文没有公开RPM-GPT代码或权重，故复现等级只列partial/medium。
