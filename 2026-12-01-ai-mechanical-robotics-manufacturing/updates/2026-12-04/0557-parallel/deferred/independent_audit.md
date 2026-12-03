# 独立复核报告：InspecSafe-V1

复核日期：2026-12-04（Asia/Shanghai）  
结论：**建议作为 AI × 机器人 / AI × 智能制造的合格新增收录，但必须把“点位级 split 未证实互斥”和“闭源 API 精确复现受限”写入主清单。** 当前主目录去重为 0 命中。

## 0. 05:57 批次合并前独立 PASS/FAIL

主智能体追加要求后，对 `data_scan_0557`、`manufacturing_0557`、`mechanical_0557`、`mechatronics_0557` 的报告和精简证据做了独立复核。这里的 PASS 表示“该报告的交付判定可合并”，不等于候选本身进入主清单。

| 报告/事项 | 判定 | 合并建议与复核结果 |
|---|---|---|
| `data_scan_0557`：EgoSteer D141 文件覆盖修正 | **PASS，固定截点** | 相对 `2eb86b58…` 确为新增 308 个唯一 MP4，全部位于 `egocentric_100k/videos`，新增逻辑字节 99,499,303,797；episode/frame 语义总数不变。证据 CSV 308 数据行（309 行含表头），SHA-256 `cb239c7334147a75ad458dfde7080cd64b2c8205128364e1a89ca6deb4cd5767`。应固定本批 cut-off revision `38a7319f759f7f0b9da53514cfb1f08438835c19`（上海 06:03:40），因为复核时移动 head 已前进到 `bb04299f6a625abc6898eb7c2926d4077bcf843f`（06:08:42）；**不要为追无限头部而改写本批结果**。 |
| `data_scan_0557`：SimSure D139 placement 修正 | **PASS** | 相对 `a7249542…` 的 `index.parquet` 不变；113 个唯一新增 visual ID，objaverse_art 88 + simready 25。CSV 113 数据行（114 行含表头），SHA-256 `d10aefd9d26c35749a309b3ea8707e0d147633bca71c0ce7586c4c8011110776`。措辞必须是 placements，不是 113 个新对象。固定 revision `30ec04ed3905ce49d55141075f07061885e59c5a`。 |
| `data_scan_0557`：OXT / SUDA 移动上传 | **FAIL（主清单）/ PASS（暂缓观察）** | gated、许可/条款或内容核验不完整；SUDA 在复核时 head 又前进到 `5c44b7bc…`。不追 head，不进入主清单；如保留观察记录，只引用报告的 fixed cut-off revision。 |
| `data_scan_0557`：so101_push_v2 等新仓 | **FAIL（主清单）** | 只有 train-only 原始轨迹，没有绑定论文、固定评估或模型指标，未过“实际 AI 实验”门槛。 |
| `manufacturing_0557`：AdditiveLLM2 | **FAIL / 暂缓主清单** | 论文有真实多阶段 LLM 实验，但当前不满足本项目的完整许可与复现硬门槛：OA 训练语料 `license=other` 且缺逐文章/图像权利映射；benchmark 的仓库级 MIT 不能自动覆盖课程题、学生提交、论文/产品图；第六项 Peregrine LPBF 任务没有公开 config；所有五个 config 都只是存储 `train` split；FDM 100 图、机器识别子集和 5 trials 缺固定样本清单/seed；melt-pool 有可证实训练污染。建议只保留官方入口和审计，等待权利映射、Peregrine 数据、固定 split/prompt/seed/逐 trial 输出后再纳入。 |
| AdditiveLLM2 两份 cleaned CSV 的技术正确性 | **PASS（技术）/ FAIL（再分发）** | 技术复算通过：multiple-choice 127 数据行，melt-pool 464 数据行；`wc -l` 为 128/465（含表头）；无完全重复行；SHA-256 分别为 `1f4755ad4aa1a8c131e1f598a5a75640af692c65a403eaa5cf5dc3450f2fb2dc`、`2731095e81bfe7841cb52ed2013ffe9ddf37d04a3f541c66435e72db50c24db8`。但上游权利链未闭合，不建议把 CSV 提交为可再分发数据；可提交 provenance、字段统计和哈希，不提交内容。 |
| AdditiveLLM2 DOI 重合审计 | **PASS** | 原 parquet 464 行复算：`10.1016/j.addma.2019.04.021` 14 行，`10.1016/j.addma.2020.101084` 4 行，共 **18/464**；DAPT text 侧 1,704 行、1,692 个唯一 DOI 的审计结论与报告一致。不能把 melt-pool 结果描述为完全未见来源。 |
| `mechanical_0557` | **PASS（0 新增/0 修正）** | 候选均明确卡在实际 AI 实验、开放原始数据或版本匹配门槛；不应为了凑数创建条目。 |
| `mechatronics_0557` | **PASS（0 新增/0 修正）** | MONOCAB 仍 embargo 且关联论文标签不一致；hydraulic actuator 与 GD-HDD 缺允许的一手版本化数据发布链。延期结论合理。 |

合并优先级建议：先合并 EgoSteer 与 SimSure 的两个**固定 revision 修正**；AdditiveLLM2 暂缓；机械和机电报告作为“本轮无增量”的审计记录；本报告下方 InspecSafe-V1 是另一个独立盲搜新增，主智能体可在去重后单独决定是否纳入。

## 1. 候选身份与公开时间线

| 项目 | 已核事实 | 一手证据 |
|---|---|---|
| 论文 | *Multimodal Benchmark for Safety Assessment in Industrial Inspection Scenarios* | [Nature / Scientific Data](https://www.nature.com/articles/s41597-026-07796-x) |
| 论文 DOI | `10.1038/s41597-026-07796-x` | Nature 正文、PMC XML 中 DOI 一致 |
| 首次公开 | arXiv v1：**2026-01-29 02:18:24 UTC** | [arXiv:2601.21173](https://arxiv.org/abs/2601.21173) 的 submission history |
| 实质版本 | arXiv v2：**2026-06-30 15:51:54 UTC**；标注已被 Scientific Data 接收 | 同上 |
| 正式发表 | **2026-08-17**，Scientific Data 13，文章号 1198 | Nature 文章页；1198 是文章号，不作为发布日期 |
| 数据固定版本 | **1.0.1**，公开日期 **2026-04-30**；record 创建 `2026-04-30T09:15:15.917367Z` | [Zenodo fixed record 19885643](https://zenodo.org/records/19885643) |
| 数据 DOI | 固定版本 `10.5281/zenodo.19885643`；概念 DOI `10.5281/zenodo.19885642` | Zenodo API 元数据 |
| HF 固定快照 | commit `f3cb7d3e7827c1afc1c5bfd0524257984bba46ab`，lastModified `2026-04-30T15:43:25Z` | [机构/作者数据页](https://huggingface.co/datasets/Tetrabot2026/InspecSafe-V1/tree/f3cb7d3e7827c1afc1c5bfd0524257984bba46ab) |

时间应分开表述：论文预印本先于数据公开；可下载数据于 2026-04-30 发布；正式出版版本于 2026-08-17 发布。不能用 2026 年卷期或文章号 1198 代替首次公开日。

## 2. 硬门槛逐项复核

### 2.1 真实机械/机器人/制造场景与可访问原始数据：通过

- 原始数据来自 **41 台**已部署的轮式或轨道式巡检机器人，覆盖 **2,239 个有效巡检点位**、**5,013 个带注释巡检实例/帧**。
- 五类工业域：隧道、电力、冶金/烧结、油气化工、煤炭输送栈桥。
- 每个实例统一提供 RGB 关键帧、像素级多边形、场景文本和安全等级；按平台可再含可见光视频、红外视频、音频、深度/LiDAR 点云、气体、温度、湿度。
- RGB 标注覆盖 **234 个对象类别**；目录以 inspection point 为基础单元，同一点位可以有多个 instance。
- Zenodo 固定记录开放下载；Hugging Face 固定 commit 提供相同的 train/test 组织、README、加载器和评估代码。

### 2.2 规模与文件单位：通过

Zenodo 1.0.1 固定记录：

| 文件 | 字节 | Zenodo 公布校验和 |
|---|---:|---|
| `train.tar.gz` | 17,886,855,594 | MD5 `a2b84da421c32a67b025240ad4365048` |
| `test.tar` | 6,199,326,720 | MD5 `51890d4e6c5bac6d7e22d6f655265c83` |
| 合计 | **24,086,182,314** | — |

Hugging Face 固定 commit 的归档形式略有不同：`train.tar.gz` 17,886,855,594 B，SHA-256 `ef03b9eb2f9bd91b03f203a8e6cfcc3464cb0d9f0215349a80ad95281fa88cd6`；`test.tar.gz` 5,748,799,871 B，SHA-256 `818086e696f970e036bf6a76758e4fb851fa26f771fe4eac56f8dc073b44358d`。因此不能把 HF 的 23.64 GB 压缩总量与 Zenodo 的 24.09 GB 混作同一字节清单；Zenodo 的 test 文件是未压缩 TAR。

### 2.3 许可：通过，但论文与数据许可必须分开

- **数据：CC BY 4.0**。Zenodo 元数据和 HF 固定 README 一致，可在保留归属和修改说明的前提下再分发。
- **论文：CC BY-NC-ND 4.0**。不得把论文的许可误写成数据许可，也不应把改编后的论文图表作为可自由再分发数据。
- Nature Data availability 声明隐私或安全敏感内容在发布前已匿名化或移除。

### 2.4 可核对的实际 AI 实验：通过

任务是对 **1,250 张测试 RGB 帧**做通用 VLM 的零样本/提示式评测。每张图像输入固定工业安全提示，模型输出：

1. 自然语言场景描述；
2. 四级安全等级。

指标为安全等级 Accuracy 与基于 BGE-M3 句向量余弦的 Semantic Similarity（SemSim）。论文 Fig. 6 报告 15 个模型；可直接核对的代表性结果如下：

| 模型 | Accuracy | SemSim |
|---|---:|---:|
| doubao-seed-1-6-vision-250815 | **0.8128** | 0.6511 |
| qwen3-vl-32b-thinking | 0.7688 | 0.6490 |
| qwen3-vl-235b-a22b-thinking | 0.7544 | **0.6575** |
| grok-4.1-fast | 0.7296 | 0.6264 |
| qwen3-vl-235b-a22b-instruct | 0.7240 | 0.6481 |
| qwen3-vl-8b-thinking | 0.7024 | 0.6335 |
| qwen3-vl-8b-instruct | 0.6936 | 0.6190 |
| qwen3-vl-32b-instruct | 0.6824 | 0.6259 |
| gpt-5.2 | 0.6248 | 0.6481 |
| glm-4.6 | 0.4168 | 0.5649 |

论文的成对主张可以由数值复核：Qwen3-VL-32B thinking 比 instruct 高 0.0864，约 8.6 个百分点。补充材料 S3 给出全部混淆矩阵；GPT-5.2 对真实 Level IV/正常样本有 64+113+133=310 个异常等级误报，约占 999 个正常样本的 31.0%，支持正文“超过 30% 正常内容被判不安全”。

### 2.5 split、实验单位与泄漏：有明确记录，但存在必须披露的未决风险

- 训练：**3,763 帧**（3,014 normal，749 abnormal）。
- 测试：**1,250 帧**（999 normal，251 abnormal）。
- **无官方 validation split**；README 明示用户需从训练集自建验证集。
- 论文称 train/test 都通过“uniform intra-point sampling”构造，并从 RGB 视频固定间隔取关键帧，以减轻相邻帧相似导致的泄漏/偏差。
- 但论文、补充材料、README **没有明确声明 train/test 的 inspection-point ID、robot ID、site 或 route 完全互斥**，也未公开 split manifest。措辞是“点位内采样”，不是“按点位分组后切分”。因此无法排除同一巡检点位或同一视频近邻进入两个 split。
- 正确的独立实验单位应至少是 **inspection point（更保守时为 site/robot/route）**，不能把 5,013 帧都当作独立现场样本。主清单应将此列为**中高泄漏风险**，直到作者提供 point-disjoint manifest 或全量归档核验完成。
- 域和平台严重不平衡：T3 C05 与 T3 S05 两种轨道平台合计占点位 64.0%；冶金异常仅 0.1%。总体 accuracy 会掩盖平台、域、类别的长尾表现。

### 2.6 可复现信息：协议可复核，闭源模型精确复现受限

有利条件：

- 补充材料 S2 给出完整提示词，S3 给出 15 个模型的混淆矩阵。
- HF 固定 commit 提供数据加载器、API 批处理脚本、BGE-M3/Ollama 相似度脚本和混淆矩阵脚本。
- 代码固定快照中四个脚本 SHA-256：
  - `dataset_loader.py`: `4c353371abf79b5511810189f823f52ebc52a63eae57b79dd0cc41c2716b0c8f`
  - `model_api_generate_results.py`: `70ac21176a1d2051ea182cf04d5ca0b2b5636317367b62c82f0e743c27761448`
  - `model_benchmark_evaluation.py`: `023fe122426040271ba0f4f614b295f73175a4c4471f836c29ade3bf4f0fec6d`
  - `model_confusion_matrix.py`: `488f4e00aa9813936fcaa0a7dd3b80a04d3d348591003e13e749a6ba45a86a71`

限制：

- API 脚本通过第三方聚合端点 DMX 调用闭源模型，只设置 `temperature=0.1`；没有推理日期、API snapshot/seed、原始响应包、依赖锁文件或硬件/运行环境清单。
- BGE-M3 仅写模型名，没有固定权重 digest 或 Ollama build；精确复算 SemSim 不能保证位级一致。
- 相似度脚本实际比较预测 TXT 与 GT TXT 的**全文**；GT TXT 包含安全等级，预测 TXT 也包含等级。这与论文公式描述的“只比较场景描述”存在实现口径疑点，主清单应注明并建议作者澄清。
- S2 的最终正常类写作 `Level four`，公开 API 脚本中正常类写作 `no abnormalities observed`；混淆矩阵解析器又将结尾 `observed` 映射到 normal。协议可以运行，但这三处字符串口径并不完全一致。
- 公共数据的时间晚于多数带日期的模型快照名，因此由公开发布造成的训练集污染风险相对低；但闭源 API alias 是否冻结、作者内部数据是否曾用于训练不可核验。

综合判断：**可重跑开放 Qwen 模型并复算数据侧评估；论文中闭源模型的精确数值只能近似复现，不能视为完全可重复。**

## 3. 合法代表性子集已实际提取、清洗

从 Zenodo `test.tar` 通过 HTTP Range 提取了第一个完整异常样本：

`coal_conveyor-Level02-SuspendedRail-002312-001`

- 原始 JPG：242,835 B，1920×1080，SHA-256 `d85b6086f93c6ec5b353b656c8562adced56d49bfd31a035903c6b49d1684dc2`
- 原始 LabelMe JSON：331,271 B，9 个多边形，SHA-256 `bcfe67bd3b52536c9abc501f53111e92a8b853af0830d6162a8b67edaebe47c4`
- 原始文本：119 B，SHA-256 `87d0ee3a60691ac793593268c64a20daff2beb942a85d66fbe92daa8becd2777`
- 清洗版 JSON：删除冗余 Base64 `imageData`，保留所有多边形、尺寸、路径；7,111 B，SHA-256 `0e401cafe7681bd1013ab9e6423ceb81dcb7c2dcac50ad50c2ce6d2290585ac8`

归属、来源、许可、提取方式和逐文件校验和见 [`sample/MANIFEST.md`](sample/MANIFEST.md)。全量 `test.tar` 未下载，因此没有冒充独立重算 Zenodo 公布的全文件 MD5。

## 4. 盲搜后核重

候选依靠 Nature/PMC 全文、arXiv 时间线、Zenodo 固定记录与作者/机构 HF 数据页建立事实链后，才在本地既有交付中核重。命令：

```bash
rg -n -i 'InspecSafe|s41597-026-07796|19885643|2601\.21173' \
  repo/2026-12-01-ai-mechanical-robotics-manufacturing \
  --glob 'README.md' --glob '*.csv' --glob '*.md' --glob '*.json'
```

结果：exit 1，**0 命中**。记录在 `raw/dedupe_hits.txt`。

## 5. 建议主清单写法

> **InspecSafe-V1 v1.0.1**（数据 2026-04-30；论文首次公开 2026-01-29，Nature VoR 2026-08-17；paper DOI `10.1038/s41597-026-07796-x`；data DOI `10.5281/zenodo.19885643`）。41 台真实巡检机器人、2,239 点位、5,013 帧/实例、234 类、五类工业域，多模态原始数据约 24.09 GB（Zenodo 文件字节总和），CC BY 4.0。15 个 VLM 在 1,250 帧测试集上执行安全四分类和场景描述；最佳 Doubao accuracy 0.8128，Qwen3-VL-235B-thinking SemSim 0.6575。train/test=3,763/1,250，无 validation。**风险：未证明 inspection-point/robot/site 分组互斥；frame-level 指标可能受同点位近邻泄漏影响；闭源 API 版本与 BGE-M3 权重未完全固定。**

## 6. 一手入口

- 论文 VoR：[Nature](https://www.nature.com/articles/s41597-026-07796-x)
- 预印本版本史：[arXiv:2601.21173](https://arxiv.org/abs/2601.21173)
- 数据固定版本：[Zenodo 19885643](https://zenodo.org/records/19885643)
- 数据概念 DOI：[Zenodo 19885642](https://zenodo.org/records/19885642)
- 作者/机构数据与代码固定快照：[Hugging Face commit f3cb7d3e…](https://huggingface.co/datasets/Tetrabot2026/InspecSafe-V1/tree/f3cb7d3e7827c1afc1c5bfd0524257984bba46ab)
- 补充材料：[Springer static content](https://static-content.springer.com/esm/art%3A10.1038%2Fs41597-026-07796-x/MediaObjects/41597_2026_7796_MOESM1_ESM.pdf)
