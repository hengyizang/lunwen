# D139 / D141 移动仓固定差分

## D139 SimSure-100K

- 上一固定版：`76653ef70a9c04cc813242f82dfc93d39b6a22b3`。
- 本批固定版：`a7249542ea2023905988ee7626f25f9b62b75496`，官方时间 2026-12-03T21:13:32Z（上海 05:13:32）。
- 194 个 live files，live-tree 191,727,615,600 bytes；API `usedStorage=221,658,185,703` bytes，后者含历史 LFS 口径。
- `index.parquet` 逐字节不变：85,879 objects、19,585 articulated、17,802 has_grasps。只新增 75 条 visual placements：Objaverse-Art 69、SimReady 6；其他六个视觉清单不变。
- `simsure_added_visual_ids.csv` 给出 75 个实际 ID。它们不是新对象，不能把 D139 规模加 75。

## D141 EgoSteer-Egocentric

- 上一固定版：`40ac426d41b042d589ab64f24243496975459600`。
- 本批固定版：`2eb86b5844cba37b012a8aae34b9cdc48ad3dea8`，官方时间 2026-12-03T21:32:36Z（上海 05:32:36）。
- 固定树 11,334 files、1,892,829,388,960 logical bytes；API `usedStorage=2,211,978,242,274` bytes。
- 相对上一版恰增 264 个 `egocentric_100k` RGB MP4；`egosteer_added_videos.csv` 列出路径和逐文件字节。`egocentric_100k` 覆盖由 1,950 增至 2,214/7,812（28.34%），data parquet 仍只有 7,810/7,812。
- 八个固定 `meta/info.json` 的语义总量仍为 3,001,216 episodes / 974,544,367 frames。变化是可访问媒体覆盖，不是新 episode 或新训练样本。

`fixed_snapshot.csv` 保存两项最终固定口径；`api_snapshot_checksums.json` 保存本轮取得的官方 API 快照 SHA-256。移动 `main` 此后仍可能变化，复现必须使用上列 revision。
