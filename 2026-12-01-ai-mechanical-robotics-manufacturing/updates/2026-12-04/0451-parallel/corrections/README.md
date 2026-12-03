# D139 / D141 固定版本修正

## D139 SimSure

固定 public revision `76653ef70a9c04cc813242f82dfc93d39b6a22b3`。相对上一批 `62e35f8…`，`index.parquet` 字节完全不变，仍为 85,879 public objects / 19,585 articulated；只在 `grutopia`、`objaverse_art`、`simready` 三份视觉清单增加 47/115/40 条 placement，共 202 条。不能计作 202 个新对象。

Terms revision `d414fdec…` 的 52 个 live files、路径、大小和内容 identity 全部不变，只是仓库历史存储口径移动。

## D141 EgoSteer

本批最终固定 revision `40ac426d41b042d589ab64f24243496975459600`，UTC 2026-12-03 21:12:17；11,070 live files，固定树逻辑字节 1,806,479,484,970。八个 `meta/info.json` 与上一快照逐字段一致，总数仍为 3,001,216 episodes / 974,544,367 frames。

`egocentric_100k` 固定树实际只有 7,810/7,812 data parquet 和 1,950/7,812 RGB MP4（24.96%）；因此当前只是上传覆盖增加，不能称完整发布。HF `usedStorage` 是仓库/历史口径，不是 revision-pinned，核心表同时保存固定树和 API 两种单位。

`official_inventory.csv` 是扫描阶段快照；此后 main 又继续移动。最终固定树计数与八 config 聚合分别为 `egosteer_tree_counts_40ac426.json`、`egosteer_info_40ac426.json`；11,070 项完整 API 文件表保留官方固定入口，不在本库重复镜像。
