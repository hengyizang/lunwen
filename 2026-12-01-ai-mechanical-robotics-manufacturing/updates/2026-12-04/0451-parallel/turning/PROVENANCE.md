# 车削颤振代表子集

- 官方数据：<https://data.mendeley.com/datasets/hvm4wh3jzx/1>
- DOI / 版本 / 日期：`10.17632/hvm4wh3jzx.1`，Version 1，2019-05-29。
- 贡献者：Firas Khasawneh、Andreas Otto、Melih Yesilli。
- 许可：CC BY 4.0。

全原始传感包 `cutting_tests_raw.zip` 为 6,924,922,996 bytes；本批实际下载的处理包为 129,889,215 bytes，SHA-256 `6492dcbab53c5ab7b83803a75528363c5a73b81635dbd74bcd0f325de16472bf`，与官方值一致。处理包有 115 个 machining-run MAT 文件。

`turning_representative_400_rows.csv` 从 stable/chatter/intermediate/unknown 各取一个最小 MAT run，再等距抽取 100 行，保留源相对路径、源 SHA-256、标签、源行号、时间和值。它只用于字段与完整性审计；处理包为 10 kHz 单通道，不能替代 2026 论文使用的 50 kHz 三轴原始输入。

生成逻辑见 `make_turning_subset.py`；代表 CSV SHA-256 为 `0de694b8f3f8ef60965c31454b5f541c606233d1cffa1b2d2ae68a822aae4f91`。
