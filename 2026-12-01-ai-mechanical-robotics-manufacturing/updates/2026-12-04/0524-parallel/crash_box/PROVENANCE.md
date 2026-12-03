# Crash-box AutoGluon 数据清洗与归属

- 官方数据：<https://zenodo.org/records/22025565>，固定 DOI `10.5281/zenodo.22025565`，v1.0，2026-08-20，CC BY 4.0。
- 作者：Zoja Barančoková、Petr Koňas、Kamil Rehak、Radka Janečková。
- `Dataset.xlsx` 是官方原件（477,806 bytes；Zenodo MD5 `3e6ad248c81a4eef15aabf064d137d66`；本地 SHA-256 `d8efacdc07a9b00082ff02eff1915e3b673fb0a27e70f2af423c09ac5428463e`）。
- 原表有 7,488 行：96 个 simulation ID 各 76 条双目标标准时序，另各有一条仅 energy 与一条仅 displacement 的峰值摘要，共 192 条。这些摘要行可能与标准时间戳相撞。
- `cleaned_dataset.csv` 只保留 energy 与 displacement 同时非空的 7,296 行；每个 simulation 恰有 `0,2,...,150 ms` 的 76 点网格。SHA-256 `eadcc57c9cdb45081ef00edb903938c35b369362d6a72f729edb2206b6ff0b71`。
- `representative_6shapes.csv` 从六种截面各取一个完整 simulation，共 456 行。SHA-256 `3622025d1a0a65c2d9113ccfa740ac78a1a20ef8f420b789657e0e73f2c032b8`。

配套论文 DOI 为 `10.3390/engproc2026157005`。论文按 simulation 做 69/12/15 划分，但精确 ID 未发布，并直接用 test 表现从 context length 15–33 中选择 32；因此报告的 R² 只能视为 test-tuned 结果，不能视作严格未触碰测试集。
