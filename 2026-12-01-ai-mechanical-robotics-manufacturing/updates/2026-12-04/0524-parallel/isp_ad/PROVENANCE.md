# ISP-AD 固定版本证据

- 官方数据：<https://zenodo.org/records/14911043>，固定 DOI `10.5281/zenodo.14911043`，v1.0，首次公开 2025-03-10；2026-07-28 只是元数据修改，版本列表仍只有 v1.0。
- 数据作者：Paul Josef Krassnig、Matthias Haselmann、Michael Kremnitzer、Dieter Paul Gruber。
- 数据许可 CC BY-NC-SA 4.0；论文许可 CC BY 4.0，两者不可混同。
- `zenodo_14911043.json` 是官方 API 快照；`files_manifest.csv` 列出 8 个原始文件、18,634,823,055 bytes 及平台 MD5。主体约 18.63 GB，未在本仓重复分发。
- 配套论文 DOI `10.1007/s10845-025-02778-z` 于 2026-01-31 在线正式发表；2026-12 是卷期日期，不是首次公开日。

559,049 的单位是图像 patch，不是独立工件。作者在 patch 提取前先分原始采集样本，但 test 的 256×256 窗以 stride 160 重叠；论文没有 validation split，且 optimal-F1 阈值来源不清，严格复现应从训练端按原始样本另留 validation 并冻结阈值。
