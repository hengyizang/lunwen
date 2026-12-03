# 官方数据发布增量扫描（上海 2026-12-04 05:57 后）

本轮以 `2026-12-03T21:57:23Z`（上海 05:57:23）为新截点，检查 Hugging Face 最新修改流、Zenodo 六组关键词、Figshare 六组关键词，并对上一交付固定的 EgoSteer、SimSure、OpenNeoData_OXT 和 SUDA-400K 做逐路径 revision 差分。结论是：**没有满足主清单全部硬门槛的独立新数据集；有两项应更新既有条目的固定版本修正。**

## 1. D141 EgoSteer：新增 308 个 RGB 视频，语义规模不变

- 官方入口：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric>。
- 本轮固定 revision：`38a7319f759f7f0b9da53514cfb1f08438835c19`，`lastModified=2026-12-03T22:03:40Z`（上海 06:03:40）。
- 固定树为 **11,642 files / 1,992,328,725,405 logical bytes**；当前 API `usedStorage=2,311,477,546,071 bytes`。API usedStorage 会随历史 LFS 对象移动，固定 revision 的可复现规模应使用 live-tree bytes。
- 相对上一批 `2eb86b5844cba37b012a8aae34b9cdc48ad3dea8`，新增 **308 个文件且全部是 `egocentric_100k` RGB MP4**，另 `.gitattributes` 随 LFS 路径增加而扩大；没有 parquet 新增或删除。
- `egocentric_100k` 当前固定树有 `7,810/7,812` data parquet 和 `2,522/7,812` RGB MP4，视频覆盖率 **32.28%**。上一版为 2,214/7,812。
- 固定版本的八个 `meta/info.json` 合计仍是 **3,001,216 episodes / 974,544,367 frames**；逐配置数值与上一批一致。因此这是文件可访问覆盖更新，不是新 episode、frame 或新来源。
- 许可仍是聚合卡 `other`，需继续按八个上游来源分别处理；本批不再分发媒体。

实际新增的 308 个路径和逐文件字节见 `evidence/egosteer_added_videos.csv`；八配置汇总见 `evidence/egosteer_info_summary.json`。

## 2. D139 SimSure：新增 113 条 visual placement，核心 index 不变

- 官方入口：<https://huggingface.co/datasets/3dailab/SimSure-100K>。
- 本轮固定 revision：`30ec04ed3905ce49d55141075f07061885e59c5a`，`lastModified=2026-12-03T21:44:22Z`（上海 05:44:22）。它早于本轮 05:57 截点，但晚于上一交付固定的 `a7249542…`，故属于上一批之后遗漏的实质修正。
- 194 个 live files、**191,727,768,020 live-tree bytes**；API `usedStorage=221,719,825,043 bytes`。
- `index.parquet` 的 blob ID、大小与 SHA-256 均逐字节不变：SHA-256 `d37b6f6e2b0800ec794359cafb2f2ef10fd4a712806d66ec5a61c858cc2a3e80`，仍为 **85,879 objects / 19,585 articulated / 17,802 has_grasps**。
- 只有两个视觉清单改变：`objaverse_art` 从 4,390 增至 4,478（**+88**），`simready` 从 2,052 增至 2,077（**+25**）；新增记录无覆盖修改或删除，合计 **+113 placements**。不能把它写成 113 个新对象或 grasp/articulation 增量。
- Terms 仓固定 `74676e95…`，52 files / 46,006,875,382 live-tree bytes；本轮只见 revision/历史存储移动，没有 live-tree 语义变化。

113 个新增 ID 见 `evidence/simsure_added_visual_ids.csv`。

## 3. OXT 与 SUDA：真实上传继续，但仍不满足可访问/许可门槛

### OpenNeoData_OXT

- 固定 revision `e5ebb142d36bee6056e5679c8b98c8fbaa243d90`，上海 06:04:45，3,111 files，API usedStorage 1,137,101,918,341 bytes。
- 相对上一版 `1f2f59d3…` 新增 **7 个 `.zarr.zip` episode 文件**：4 个 `arx5_single`、2 个 `flexiv`、1 个 `ur`，无删除。
- 仓库仍为 auto-gated，扫描期间 head 连续移动；未经认证无法固定读取新增内容、核内部计数或建立精确 split/论文实验映射。许可标签为 CC BY-NC-SA 4.0 不足以替代 gate 条款和内容核验，继续暂缓。

### SUDA-400K

- 固定 revision `97cf69a84fb1693fc41ddcd1bc5e370d6a5214ec`，上海 05:59:08，29,847 files，API usedStorage 446,897,412,832 bytes。
- 相对上一版 `73489960…` 新增 **112 paths = 16 个完整 LeRobot part 目录**，每个恰有 data、episodes、info、stats、tasks、part 和 RGB MP4 七个文件；无删除。
- 仓库仍为 manual-gated，数据卡没有许可字段，无法核新增 part 的 episode 数、选择规则或固定评估映射，继续暂缓。

新增路径分别见 `evidence/oxt_added_paths.txt` 和 `evidence/suda_added_paths.txt`。

## 4. 截点后新仓与官方发布页检查

- HF 截点后出现 `jmhf46/so101_push_v2`：Apache-2.0、59 个 train-only episodes / 68,503 frames，原始 LeRobot 数据可取；但卡片的 Homepage/Paper 均为 `More Information Needed`，没有模型、固定 split 或评估结果，不能满足“实际 AI 实验”门槛。
- `AutoRLBench/armnet_q1-dsrl-c03-ep400-c01-night` 有 60 个 train-only episodes，但修改时间是截点前，且同样没有论文/固定 AI 评估；不纳入。
- `r07522802/synthicl-pseudo-demo-rlbench` 继续批量上传，但无卡片、许可和冻结评估，仍是移动仓噪声。
- Zenodo 以 robotics、robot、manufacturing、mechanical、mechatronics、industrial 六组关键词按 `mostrecent` 扫描，六组最新创建时间均早于本轮截点；无新记录。
- Figshare 同样以六组关键词和 `published_since=2026-12-03T21:57:23Z` 扫描；仅 `mechanical` 返回两项文本匹配，均不是机械工程/机器人/制造数据，排除。

## 5. 合并建议

1. 将 D141 固定到 `38a7319f…`，写明相对 `2eb86b58…` 增加 308 个 RGB MP4，视频覆盖 2,522/7,812；episode/frame 总数不变。
2. 将 D139 固定到 `30ec04ed…`，写明新增 113 条 placement（88+25），index/object/articulated/has_grasps 均不变。
3. OXT、SUDA 只保留移动上传观察，不进入主清单；`so101_push_v2` 因无实际 AI 实验映射排除。

`inventory.csv` 给出最终固定 revision、时间、规模和判定；`evidence/SHA256SUMS` 可验证本轮精简差分证据。本子任务未修改主仓。
