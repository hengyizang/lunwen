# AI × 机器人增量复核（上海 2026-12-04 05:24 截点）

## 结论

- **合格新增：0。** 本轮没有发现同时满足“公开原始数据可实际取得、许可清楚、实际 AI 实验可核对、版本/规模/split/复现信息完整”的新条目。
- **合格实质修正：1。** 已交付条目 **D141 EgoSteer-Egocentric** 是持续上传仓；05:24 截点必须从上一批固定的 `40ac426d41b042d589ab64f24243496975459600` 更新为 `38dda421dbab188156ba5daddd1e09ea26d690a5`。这不是语义样本规模变化，而是 `egocentric_100k` 配套视频的继续上传。

## D141 截点修正（可直接合并）

| 字段 | 05:24 截点证据 |
|---|---|
| 固定 revision | `38dda421dbab188156ba5daddd1e09ea26d690a5` |
| revision 时间 | 2026-12-03 21:22:26 UTC = 2026-12-04 05:22:26 上海 |
| 下一次提交 | `5118f5e7a4039d7b04d72bb41cbc7e36091d4211`，21:27:29 UTC；晚于截点，排除 |
| 固定 revision 文件树 | 11,200 个 sibling；逐文件 blob `size` 求和 1,849,221,692,108 bytes |
| 相对上一批 `40ac...` | +130 个文件、+42,742,207,138 bytes；新增恰为 130 个 MP4 |
| `egocentric_100k` 当前覆盖 | 数据 parquet 7,810 / 7,812；配套 MP4 2,080 / 7,812；另有 391 个 episode-index parquet、1 个 task parquet，不能误计为新增语义样本 |
| 语义规模 | 仍为 3,001,216 episodes、974,544,367 frames；由固定 revision 下八个 `meta/info.json` 的 `total_episodes`、`total_frames` 求和，未随上传文件数变化 |
| 许可 | 仓级 `other / per-dataset-see-readme`；逐来源许可不一。`egocentric_100k` 上游 Apache-2.0、该派生子集 CC-BY-4.0；其他来源包含 CC-BY-SA、CC-BY-NC、CC-BY-NC-ND、CDLA-Permissive、自定义条款，不能把整仓统一写成开放许可 |
| 数据完整性结论 | 仍是**不完整移动快照**；视频覆盖率 2,080/7,812≈26.62%，不可宣称 `egocentric_100k` 视频已经全部上传 |

### 一手入口

- 固定 revision 数据页：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric/tree/38dda421dbab188156ba5daddd1e09ea26d690a5>
- 固定 revision API：<https://huggingface.co/api/datasets/EgoSteer/EgoSteer-Egocentric/revision/38dda421dbab188156ba5daddd1e09ea26d690a5?blobs=true>
- 固定 revision README：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric/blob/38dda421dbab188156ba5daddd1e09ea26d690a5/README.md>
- 提交历史：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric/commits/main>

### 本地核验产物（仅证据缓存，不作选题来源）

- `raw/egosteer_cutoff_info.json` SHA-256 `5224b9ee5e9fb8e545f68a6d8ddf6ad419a3b009dcf09fbff6c6094811bbd801`
- `raw/egosteer_cutoff_README.md` SHA-256 `d485d8c497e24bd56b8db5a3c042903b32d74ad1d1d49644c259bd964694fd24`
- 八个固定 revision `meta/info.json` 已保存于 `raw/egosteer_meta/`；汇总为 3,001,216 episodes / 974,544,367 frames。

## 硬门槛排除说明

本轮发现的 RoboProbe / RP-Bench 虽有实际 AI 评测（五类物理违例，891 视频，RoboProbe 平均 AUROC 0.894），但作者项目页只公开嵌入式示例；arXiv v1 源包不含论文所称 `videos-150MB.zip` 与 `annotations_891.csv`，直接附件路径返回 404，代码又明确写为“接受后公开”。因此原始基准当前不能实际完整取得，**不进入主清单**。其余截点附近移动仓（CALVIN 转换、RLBench 伪示范、触觉仿真）缺 README/许可/论文闭环或处于连续上传态，也均未升格。

