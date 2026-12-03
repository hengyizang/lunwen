# 官方数据发布增量扫描（上海 2026-12-04 05:24 后）

本轮严格以 `2026-12-03T21:24:00Z`（上海 05:24）为截点。证据来自 Hugging Face、Zenodo、Figshare 等官方 API/固定 revision；既有本地材料只用于与上一固定快照做差分。结论：**没有达到主清单全部硬门槛的独立新增；有两项应并入既有条目的固定差分，其中 EgoSteer 是截点后的文件覆盖实质更新，SimSure 是上一批之后但截点之前遗漏的 placement 覆盖修正。**

## 1. EgoSteer：截点后新增 264 个 RGB 视频，语义总量不变

- 官方入口：https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric
- 本轮固定 revision：`2eb86b5844cba37b012a8aae34b9cdc48ad3dea8`
- `lastModified=2026-12-03T21:32:36Z`（上海 05:32:36）。
- 固定快照：11,334 个 live files；API `usedStorage=2,211,978,242,274` bytes；公开、无 gate；聚合卡仍为 `license: other`，须按八个来源分别核许可。
- 相对上一固定 revision `40ac426d41b042d589ab64f24243496975459600`（11,070 files）：**恰好 +264 文件，全部是 `egocentric_100k/videos/.../*.mp4`；无删除、无 parquet 新增。**
- `egocentric_100k` 当前有 7,810 个 data parquet、2,214 个 RGB MP4；按 7,812 个预期分片计算，视频覆盖率为 **28.34%**（上一快照 1,950/7,812，24.96%）。
- 逐项下载固定 revision 下八个 `meta/info.json`：合计仍为 **3,001,216 episodes / 974,544,367 frames**，各来源计数均未变化。因此这是可访问文件覆盖补齐，不能报成新 episode 或新训练样本。
- 八份原始 info 与汇总文件见 `raw/egosteer_info_2eb86/`；汇总 SHA-256：`05c8363644bc2336cb259bd03897015fef641b8b3d1e027df2c7fc8a757a3686`。

## 2. SimSure：当前 revision 增加 75 条视觉 placement，核心对象索引不变

- 官方入口：https://huggingface.co/datasets/3dailab/SimSure-100K
- 当前固定 revision：`a7249542ea2023905988ee7626f25f9b62b75496`
- `lastModified=2026-12-03T21:13:32Z`（上海 05:13:32），即**早于本轮 05:24 截点**，但晚于上一交付固定的 `76653ef70a9c04cc813242f82dfc93d39b6a22b3`，故作为遗漏修正报告。
- 194 个 live files；API `usedStorage=221,658,185,703` bytes；路径集合无新增/删除。
- `index.parquet` SHA-256 仍为 `d37b6f6e2b0800ec794359cafb2f2ef10fd4a712806d66ec5a61c858cc2a3e80`，逐字节一致：仍为 **85,879 objects / 19,585 articulated / 17,802 has_grasps**。
- 八个视觉清单中，六个解压内容逐字节一致；只有 `objaverse_art` 从 4,321 增至 4,390（**+69**），`simready` 从 2,046 增至 2,052（**+6**），合计 **+75 placement records**。这不是 +75 objects，也不是新 grasp/articulation 标记。
- 对应 Terms 仓当前 revision `5d4ac52c49d407db92559e2fe029d0785ab9724b`，`lastModified=21:13:35Z`、52 files，亦早于截点；本轮未见截点后语义变化。

## 3. OpenNeoData_OXT 与 SUDA：真实文件增加，但仍不可升格

### OpenNeoData_OXT

- 官方入口：https://huggingface.co/datasets/NeoteAI/OpenNeoData_OXT
- 固定观察快照：`1f2f59d38b1a7d1b63574d4ef2a93a908c2a7cc3`，`lastModified=21:28:43Z`；3,104 files；API `usedStorage=1,134,299,655,621` bytes。
- 相对上一快照 `5fefea907bc62193d93e4190e9e471c6c9fee017`（3,098 files）：新增 6 个 `.zarr.zip`，明确对应 4 个 `arx5_single` episode（1101、1893、1894、2049）和 2 个 `flexiv` episode（15716、17988），无删除。
- 许可标签为 CC-BY-NC-SA-4.0，但文件为 auto-gated；扫描中 head 连续移动，固定文件无法未认证读取，不能核实内容内语义计数、split、gate 条款与论文 AI 实验映射。结论：**真实上传增量，但仍是移动仓，不进入主清单。**

### SUDA-400K

- 官方入口：https://huggingface.co/datasets/AmurBear/SUDA-400K
- 固定观察快照：`73489960fefe991a6f43d47ab1231029dbe017b8`，`lastModified=21:33:12Z`；29,735 files；API `usedStorage=442,330,023,498` bytes。
- 相对截点附近 revision `0f4c7c0ae20ccf5b8b93f28b23f926bec08cedb7`（29,700 files）：+35 paths，组成 **5 个完整 LeRobot part 目录**（day 00117/00118、morning 00065/00066、night 00047），每个 7 个文件，无删除。
- 但仓库为 manual-gated，卡片无许可字段；实际 episode 数和选择索引无法在未获准访问下复核，也未建立本轮新增 part 与固定 AI 评估的映射。结论：**记录为上传覆盖进度，不升格。**

## 4. Zenodo 24799517：有 AI 实验，但缺原始输入数据，未达硬门槛

- 官方记录：https://zenodo.org/records/24799517
- DOI：`10.5281/zenodo.24799517`；创建/修改 `2026-12-03T21:30:34Z`；CC BY 4.0。
- 论文声称 160 参数 MLP、60 次闭环运行、5 subjects/4 environments；closed-loop intent accuracy 94.7%，grouped leave-one-environment-out 93.2±1.8%，并明确随机 test split 因重叠窗口而乐观。这些属于可核对的真实 AI 实验与泄漏风险说明。
- 但记录仅有两个脚本：`estimator_filter_study.py`（12,357 bytes，SHA-256 `f17cb0f8eb78e6386d135980d738d99521f096ec24340c6a08668b3403e44126`）和 `subject_aware_analysis.py`（2,509 bytes，SHA-256 `fde02885e862d1a4699c615247c5c9c32c64bb6ceb3d084fc2b46d92dd09b13b`）。脚本分别要求外部 `f.csv` 与 `runs.csv`，官方记录并未发布这两份原始/逐运行输入；可运行的 `--sim` 只是合成轨迹，不能替代声称的 60 次实体闭环数据。
- 结论：**不满足“可访问原始数据”硬门槛，不能进入主清单。** 若作者后续补发 `f.csv`、`runs.csv`、窗口级训练输入和 subject/environment split manifest，再复审。

## 5. 其他噪声与排除

- `luhr/MSC-mobilebench-boards`：revision `65b0557...` 的提交标题明确为 `heartbeat 2026-12-03 21:25`；341 files，无许可；排除心跳噪声。
- `MrBlue300632/calvin_rerobot`：截点后持续“Add N verified CALVIN episodes”，固定快照前累计 142 episodes，但仓库无卡片、无许可、无 split/论文实验映射，且 head 持续移动；延后。
- `r07522802/synthicl-pseudo-demo-rlbench`：固定快照前截点后 16 次提交、标题合计 179 episodes，但同样无卡片、许可和固定评估；延后。
- `Tonic/drone-detectonic-raw-shared`：manual-gated、无卡片/许可，不能核实原始内容与实验映射；延后。
- Figshare 官方 API 在截点后未返回四方向的实际发布/文件修改；搜索索引的 crawl freshness 未作为发布日期。Zenodo 另一个截点后记录 24799457 是机器人众筹文本研究，非机械/机器人实验数据且无许可字段，排除。

## 给主智能体的合并建议

1. 对既有 EgoSteer 条目更新固定 revision 至 `2eb86b...`，只累计 +264 RGB MP4 与覆盖率 28.34%，保持 episode/frame 总数不变。
2. 对既有 SimSure 条目更新固定 revision 至 `a724954...`，在上一批 +202 placements 之后再累计 **+75 placements**；对象、articulated、has_grasps 均不变。
3. OXT/SUDA/Calvin/SynthICL 只写移动上传观察，不进入主清单；Zenodo 24799517 进入“候补/缺原始数据”而非主清单。

完整固定快照与判定见 `inventory.csv`。本子任务未修改主仓。
