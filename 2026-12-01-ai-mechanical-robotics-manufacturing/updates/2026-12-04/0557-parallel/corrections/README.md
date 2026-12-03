# D139 / D141 移动仓固定差分

## D139 SimSure-100K

- 上一固定版：`a7249542ea2023905988ee7626f25f9b62b75496`。
- 本批固定版：`30ec04ed3905ce49d55141075f07061885e59c5a`，官方时间2026-12-03T21:44:22Z（上海05:44:22）。
- 194个live files，live-tree 191,727,768,020 bytes；API `usedStorage=221,719,825,043` bytes，后者包含历史LFS口径。
- `index.parquet`逐字节不变：85,879 objects、19,585 articulated、17,802 has_grasps。只新增113条visual placements：Objaverse-Art 88、SimReady 25；无修改和删除。
- `simsure_added_visual_ids.csv`给出113个实际ID。它们不是新对象，不能把D139规模加113。

## D141 EgoSteer-Egocentric

- 上一固定版：`2eb86b5844cba37b012a8aae34b9cdc48ad3dea8`。
- 本批固定版：`38a7319f759f7f0b9da53514cfb1f08438835c19`，官方时间2026-12-03T22:03:40Z（上海06:03:40）。
- 固定树11,642 files、1,992,328,725,405 logical bytes；API `usedStorage=2,311,477,546,071` bytes。
- 相对上一版恰增308个`egocentric_100k` RGB MP4；`egosteer_added_videos.csv`列出路径和逐文件字节。视频覆盖由2,214升至2,522/7,812（32.28%），data parquet仍为7,810/7,812。
- 八个固定`meta/info.json`的语义总量仍为3,001,216 episodes / 974,544,367 frames；变化是可访问媒体覆盖，不是新episode或新训练样本。

`fixed_snapshot.csv`保存最终固定口径。移动`main`此后仍可能变化，复现必须使用上列revision。
