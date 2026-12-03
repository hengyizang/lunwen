# HABIT provenance

- 官方数据页：https://huggingface.co/datasets/configinc/HABIT
- 固定revision：`bae97d251907743f8fb6db7e70c61d361df4dc1e`
- API最后修改：2026-07-01T13:57:58Z；API `usedStorage=250134941418` bytes
- 许可：数据卡`CC BY 4.0`
- 论文：https://arxiv.org/abs/2606.31682v2 （v1 2026-06-30；v2 2026-11-10；NeurIPS 2026 E&D Oral）

`sample_meta/`是固定revision下sample配置的全部7个metadata文件。官方sample中最小完整episode是`sample/data/chunk-000/episode_000012.parquet`（279行、124列、848,862 bytes，SHA-256 `7cda5e9cd722ca255157384f707afd76133a4439bca37aeaef2af59df9e0161e`）。本批按时间等距抽取50行，保留episode/frame/timestamp、三种任务索引及完整`observation.state`/`action`向量；派生CSV与提取脚本公开，完整Parquet不在仓内重复镜像。
