# AI × 机器人增量复核（上海 2026-12-04 04:51 截止后）

## 结论

建议主智能体交付两项实质内容：

1. **新增主条目（高置信历史漏收）**：USDCraft v2 / USDCraft-Daily-10K。论文有真实 coding-agent、仿真动作、自改进留出测试和 sim-to-real 实验；NVIDIA 官方 HF 仓提供可固定 revision 的 Apache-2.0 OpenUSD 原始资产。必须把论文声称的 `10,000` 对象与当前实际公开的 `761` 对象分列。
2. **实质修正 D141 EgoSteer-Egocentric**：截止点后继续上传 `egocentric_100k` 视频。固定新 revision `f9c49c165bf9408ff240be93628fa5a8fadf769a`（UTC `2026-12-03T20:56:50Z`；上海 `2026-12-04 04:56:50`）显示表格/标签分片齐全，但 RGB 视频只有 `1,758 / 7,812` 个分片（22.50%），尚缺 `6,054` 个。此前把 repo 级 `usedStorage` 当固定 revision 大小不可靠，应改用固定 tree 逻辑字节数。

PACE、Robots’ Last Exam、SUDA-400K 和截止点后 SO-101 rollouts 暂不进主清单，原因见末节。

## A. 建议新增：USDCraft v2 / USDCraft-Daily-10K

### 身份、时间、版本、DOI

- 论文：**USDCraft v2: Self-Improving Physics-Typed Programmatic Modeling of Everyday Objects for Simulation**。
- arXiv `2612.03411v1`，首次公开 `2026-12-02`；当前无 DOI。全文：<https://arxiv.org/html/2612.03411>。
- NVIDIA/作者项目页：<https://nvlabs.github.io/USDCraft/v2/>。
- 官方数据页：<https://huggingface.co/datasets/nvidia/USDCraft-Daily-10K>。
- HF 创建时间 UTC `2026-11-27T03:54:57Z`；内容提交 `d3f64b5f21ebbfd0941f24336fbec152f11acc4a`（UTC `2026-12-03T08:37:37Z`）说明为 761 个通过 PhysX action tests 的对象。
- 固定复核 revision `6bf954b8215d00cd4c66ebdac9c22dd8d02c680c`，UTC `2026-12-03T08:57:34Z`；该次为 viewer refresh，原始内容未变。

### 可访问原始数据、规模、许可

| 单位 | 固定 revision 实际值 |
|---|---:|
| 对象 / 类别 / family | 761 / 280 / 7 |
| 文件 / 固定-tree逻辑字节 | 5,758 / 3,257,148,412 B |
| `model.usdc` | 761；1,207,428,018 B |
| PNG 缩略图/纹理 | 3,472；2,047,595,799 B |
| JSON | 1,522；1,239,678 B |
| `manifest.csv` | 503,516 B；761 行 |

- `manifest.csv` SHA-256：`1a0a7f96876dd5a7229ac4d3ae9565605048d8ff13069fe0b17348e24769faa2`。
- 数据卡声明每个对象通过 drop、3 次 pick 及适用的 fold/squeeze/hang/stretch/open-close 测试；公开资产生成模型为 **DeepSeek-V4.1-Flash**。
- 每个对象是 SimReady package `1.0.0`，含 flattened PhysX `model.usdc`、元数据、逐资产 SHA-256、缩略图/纹理；数据卡给出 Isaac Sim 6.0+ 读取环境。
- 数据 **Apache-2.0**；论文 HTML 正文 **CC BY 4.0**。
- HF 自动 viewer 显示 `2.32k rows`，与固定源 `manifest.csv` 761 行及数据卡 761 objects 冲突；落表应以固定 manifest 和对象目录计数为准。

### 可核 AI 实验

DailyAct 中所有方法使用 GPT-6 Astra（low reasoning effort），与公开 761 资产使用 DeepSeek-V4.1-Flash 生成不同；不得把公开资产冒充论文 DailyAct 的逐对象输出。

- **DailyAct**：60 个照片对象（8 rigid/articulated、52 deformable）；130 annotated actions，每动作 3 次（原姿态、±15° 旋转且 grasp 扰动最多 1 cm），共 390 runs（51 rigid、339 deformable）。
- USDCraft v2：rigid Action SR `100%`；deformable stable `98.1%`、component accuracy `95.1%`、Action SR `90.0%`。项目页同表：<https://nvlabs.github.io/USDCraft/v2/>。
- Lightwheel 243 个 human-modeled articulated objects：part F1 `90.9%`、static/articulated gIoU `0.662/0.624`、joint-axis angle/location errors `5.0°/0.009`。
- **self-improvement split**：24 development objects 与 60 DailyAct test objects 分离；agent 无访问 test。49/60 test 属于 development 未见 object types；单次 loop 将 test SR `64.4→76.4%`，19 个 cord test objects `45.6→76.2%`。
- liquid 独立实验：8 development prompts、6 held-out prompts，每个生成两次；最终 held-out `9/12` 通过。
- **sim-to-real**：仅在生成资产仿真训练，部署 UR7e/PiPER；fold towel、rope-to-square、hand-over-USB 的真实成功率按平台为 `75/65/85/80%`，对应仿真 `90/80/100/95%`。

### split、泄漏与复现边界

- DailyAct 实验单位是 **object → action → perturbed run**，不能把 390 runs 当成 390 独立对象。
- 24 development / 60 test 是 object-level 分离；若重新按 run 随机拆分，同一对象/action 的姿态扰动会跨集合，严重泄漏。
- 公开 761 资产仓只有 `train` manifest，不是 DailyAct 60-object benchmark 的机器可读 split。
- 论文 Appendix B.3 写 USDCraft-Daily-10K 为 `10,000 objects / 2,500 categories`；当前官方公开只有 `761 / 280`，必须分写“论文描述规模”和“公开可访问规模”。
- 全文给出动作次数、扰动、`1/120 s` 时间步长、基线时限、指标和消融；项目页提供 Paper/Code/Dataset 入口。但数据仓没有单独打包 DailyAct 60 张输入照片、动作标注和 390-run 轨迹，因此应标“资产数据完整可取、论文 benchmark 部分可复现”，不可写端到端完整复现。

### 本轮合法代表性提取

从固定 revision 的 Apache-2.0 `manifest.csv` 实际提取 14 行：每个 family 按 `object_id` 排序取前两行，只保留稳定 ID、物理结构计数、资产 SHA-256 与源路径。

- `usdcraft_manifest_representative.csv`：14 数据行，3,340 B，SHA-256 `2e2e95d5e0408123e27e99e57774bb58f9c6191867f6758fef2f357197752fd4`。
- `usdcraft_subset_provenance.json`：714 B，SHA-256 `501f206469ea29c9f54be5fe2c0a6bc584c583436a62ad37d350be2386063109`。
- 归属：NVIDIA 与 USDCraft v2 作者；源数据 Apache-2.0。未再分发 3.26 GB USD/PNG。

### 核重

候选先由公共 arXiv、全文和 NVIDIA 官方数据页发现，后检索本地交付索引。既有资料仅 discovery XML 出现标题，`datasets.csv`、`papers.csv` 和主清单无正式条目，属历史漏收。

## B. 建议实质修正 D141：EgoSteer 上传仍未完成

官方页：<https://huggingface.co/datasets/EgoSteer/EgoSteer-Egocentric>。

| 固定 revision | UTC 时间 | 全仓文件 | 固定-tree逻辑字节 | `egocentric_100k` 文件 |
|---|---|---:|---:|---:|
| `8e436ea7fa25489f660376dea7c338b41554ae65` | 18:49:01 | 9,284 | 1,224,222,176,578 B | 8,371 |
| `f9c49c165bf9408ff240be93628fa5a8fadf769a` | 20:56:50 | 10,878 | 1,744,314,304,365 B | 9,965 |
| 增量 | — | +1,594 | +520,092,127,787 B | +1,594 |

增量全部在 `egocentric_100k`，是截止上海 04:51 后的原始媒体上传，不是 heartbeat。

`egocentric_100k/meta/release.json` 声明 `1,952,994 episodes / 869,292,000 frames / 7,812 file_pairs / 391 episode-meta files`，split 仅 `train: 0:1952994`，视频为 456×256、30 fps、H.264；标签派生许可 CC BY 4.0，源 Egocentric-100K Apache-2.0。固定 tree 实际：

- data parquet `7,812/7,812`；episode metadata `391/391`；
- RGB video `1,758/7,812`（22.50%），缺 `6,054`。

因此 D141 不可写媒体已完整公开。8 config 元数据总规模仍是原有 `3,001,216 episodes / 974,544,367 frames`，变化是原始 RGB 可访问覆盖；论文 12-source/9.60K-hour 与公开 8-source release 仍需分列。

HF repo-level `usedStorage` 查询旧 revision 也可能返回当前/历史仓级值，不是 revision-pinned。建议分写：新 fixed-tree `1,744,314,304,365 B`；当前 API repo storage `2,063,463,206,015 B`（非版本固定）；旧 fixed-tree `1,224,222,176,578 B`。此前 `1,543,371,247,192 API usedStorage bytes` 不应继续当作 `8e436e…` 固定版本大小。

AI 实验事实保持既有、由论文 v2 核验：<https://arxiv.org/html/2607.09701v2>。Qwen3-VL-2B + flow-matching action expert + DINOv3 world-model objective；45 tasks×15 trials 总体 75%；四困难任务各10 trials，DAgger `62.5%` 对普通 FT `22.5%`；10-task 比较 EgoSteer/Being-H0.5/π0.5 为 `74/39/22%`。公开 8-source 只有 train；应按 source dataset + source_media 分组，避免相邻窗口/同人同场景泄漏。

## C. 暂缓/排除

### PACE（2612.04051v1）

论文实验扎实：LIBERO 四 suite 共同微调、随机初态 500 trials、平均 `98.7%`；真实四任务各 60 demos、每方法 50 rollouts、平均 `74%`。官方模型页 <https://huggingface.co/spikefly/PACE-LIBERO> 有固定 checkpoint `9332d90bbd4e2b8927f41fe9df6d633ecdf63ce0`，MIT，权重 10,172,092,487 B；模型卡复跑 `98.6%` 与论文 `98.7%` 已分开说明。

暂缓原因：模型卡只写四个 `*_no_noops` LIBERO LeRobot 数据，未固定精确 dataset repo/revision；官方 LIBERO 原始套件与多个第三方 no-noops 转换的行数/许可不一致。真实 240 demos 和 rollout labels 也无官方原始入口，尚不满足“精确原始数据版本 + 实验复建”门槛。

### Robots’ Last Exam（2612.04318v1）

论文/站点可找到，但未发现官方固定版本题集、轨迹/日志和数据许可，暂不纳入。

### SUDA-400K

HF 截止点后出现 revision，但 manual-gated；公共页面不能核对 commit 内容，且未找到对应公共论文/作者项目页的 AI 实验、split、许可闭环。

### SO-101 BusyBox Cosmos3 rollouts

UTC `20:54:04–20:54:20` 连续提交 600/1,200/2,400/4,900-episode generated rollout videos，确属截止后实质更新。但个人仓无论文、明确许可、训练/评估 split 或独立任务结果，不能作为高质量主条目。

## 建议落表

- **USDCraft**：新增论文+数据成对条目；公开规模写 `761 objects / 280 categories / 3,257,148,412 logical bytes`，论文 `10,000 / 2,500` 单列为未完全公开覆盖；许可 Apache-2.0；复现等级“资产完整可取、DailyAct 逐-run输入未同仓打包，部分可复现”。
- **EgoSteer D141**：保留旧 revision；追加 correction 到 `f9c49c…`，明确 `7,812` data shards 完整、`1,758/7,812` video shards 可取、main 仍移动且视频未完成。不要覆盖成“全部上传完成”。
