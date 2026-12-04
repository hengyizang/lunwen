# EgoSteer移动main固定快照

- 官方入口：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric>
- 固定revision：`506f9b3b1d5b196719d339d4b74d7de7b2d8ad86`
- 官方UTC时间：`2026-12-03T23:51:11Z`（上海`2026-12-04 07:51:11`）
- 固定树：12,598 files、2,303,741,704,576 logical bytes；API `usedStorage`为2,622,890,423,906 bytes，后者包含仓库/Xet历史，不能替代固定树逻辑大小。
- `egocentric_100k`：7,810/7,812个data Parquet、3,478/7,812个RGB MP4。与上一固定revision `38a7319f…`相比新增956个MP4。
- 八个`meta/info.json`合计仍为3,001,216 episodes、974,544,367 frames；本轮是媒体可访问覆盖增加，不是语义样本增加。
- 数据卡README仍称仓库不含图像或视频，但固定树实际含MP4；本文以固定API/tree事实为准，同时保留这一发布文档不一致。
- 逐来源许可不统一，且上传仍在进行；本批不复制任何媒体，只保存固定revision和覆盖计数。
