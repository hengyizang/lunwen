# AI × 智能制造独立增量核验（2026-12-04 上海）

检索截止：2026-12-04 01:33（Asia/Shanghai；对应 2026-12-03 17:33 UTC 之后窗口）。选题与事实依据仅来自论文全文、出版方、机构/作者数据发布页；本地/GitHub 只在候选成立后用于核重或定位复现物。

## 结论

- **可直接纳入 1 项（历史高质量漏收，不冒充本轮新发）**：3D-ADAM。原始数据、固定版本、许可、规模、AI 基准实验与物理工件级划分均有一手证据；建议以“2025 数据 + 2025 arXiv + 2026 ICRA 终版”分开标注。
- **本时窗没有发现可直接纳入的全新条目**。2026-12-03 新发的工业视频基础模型论文有真实 AI 实验，但原始数据未被作者再发布、代码与权重仅可索取，且本地交付记录已经暂缓，故不构成新增。
- 3D-ADAM 当前 prepared tree 的 `validation/good` 路径与论文所述“缺陷工件按 60:40 分到 test/validation”存在可复核差异；纳入时必须保留此警告，不宣称当前 prepared tree 可无歧义复现论文验证集。

## 纳入：3D-ADAM（历史漏收）

### 身份与时间

- 论文：*3D-ADAM: A Dataset for 3D Anomaly Detection in Additive Manufacturing*。
- arXiv：2507.07838；v1 2025-07-10，v2 2025-09-23。
- ICRA 2026 终版 DOI：10.1109/ICRA57385.2026.11697283；IEEE Xplore 显示 added 2026-09-30。未来会议期号/年份不应被写成数据首次公开日。
- 论文入口：https://arxiv.org/abs/2507.07838
- DOI：https://doi.org/10.1109/ICRA57385.2026.11697283

### 原始数据与固定版本

- 完整原始数据官方入口：https://huggingface.co/datasets/pmchard/3D-ADAM
- 数据 DOI：https://doi.org/10.57967/hf/5526
- 固定 commit：`ed7530023e03173d304b7d6ab51a6ee4796ba7f7`
- 创建 2025-05-16T09:45:27Z；最近实质更新时间 2025-10-13T15:48:34Z。
- 官方存储统计：673,954,238,510 bytes（673.954 GB；627.669 GiB）。论文口径：14,120 次高分辨率扫描、217 个独立 3D 打印工件、4 种工业深度传感器、27,346 个缺陷标注（12 类）与 27,346 个机械元素标注（16 类）。
- 许可：CC BY-NC-SA 4.0（允许再分发但限非商业、需署名、相同方式共享）。

### prepared Anomalib 子集

- 官方作者 prepared 入口：https://huggingface.co/datasets/pmchard/3D-ADAM_anomalib
- 固定 commit：`b1081b2953e8075a1985dde729cabd498e67d84b`
- 创建 2025-09-30T15:01:49Z；最近实质更新时间 2025-10-13T11:25:59Z。
- 官方存储统计：15,717,631,589 bytes（15.718 GB；14.638 GiB）；`adam3d_cropped.zip` 5,185,524,153 bytes，LFS SHA-256 `ffc4c52afa1566a4165c42300c21758ec8292ff04305c65e81e830abb8200c36`。
- 当前固定树逐文件核算：2,732 对 RGB+XYZ 扫描（train 1,179；validation 384；test 1,169），另有 1,788 张 ground-truth mask；23 个工件类别。
- 当前 test 缺陷路径计数：bulge 230、crack 80、cut 249、hole 225、over_extrusion 144、under_extrusion 241。

### 可核对 AI 实验

论文以 3D-ADAM 进行图像级/像素级异常检测基准，含 2D、3D 与 RGB+3D 模型。代表结果：

| 模型 | 模态 | Image AUROC | Image F1 | Pixel AUROC | Pixel F1/AUPRO |
|---|---:|---:|---:|---:|---:|
| PatchCore | 2D | 0.962 | 0.959 | 0.865 | Pixel F1 0.069 |
| UniNet | 2D | 0.924 | 0.923 | 0.899 | Pixel F1 0.053 |
| DinoMaly | 2D | 0.834 | 0.903 | 0.959 | Pixel F1 0.200 |
| PatchCore | RGB+3D/3D benchmark | 0.976 | 0.977 | 0.842 | Pixel F1 0.061 |
| 3DSR | 3D | 0.485 | — | 0.494 | AUPRO 0.184 |
| TransFusion | 3D | 0.633 | — | 0.644 | AUPRO 0.310 |
| GLFM | 3D | 0.791 | — | 0.820 | AUPRO 0.603 |

实验表明已有异常检测模型在该制造场景上接受了实际评估；论文还明确指出 3D 模型相较 MVTec 3D 明显退化。仅报告固定划分，未见重复种子或置信区间，因此不应把微小差异解释成稳定显著优势。

### 划分、单位与泄漏风险

- 论文声称：无异常样本构成训练集；缺陷工件在 test/validation 间按 **物理工件实例** 60:40 划分，以避免同一工件不同视角跨集合泄漏。这比图像级随机划分更合格。
- 仍有域重叠：23 个 CAD/工件类别以及制造/采集流程跨划分共享，因此不检验未见几何、材料、打印机或传感器泛化。
- 论文基准使用单一 MechMind-Nano prepared subset，并不等于完整四传感器、14,120 扫描全集。
- **关键复现警告**：固定 prepared tree 的 validation 路径均位于 `validation/good`，但存在 validation ground-truth masks；同时 train 也有 ground-truth masks。它与论文对缺陷 test/validation 60:40 的文字描述不透明一致。可能是机器元素掩码与异常掩码语义混合，也可能是打包差异。使用前须按物理 part-instance manifest 审计，不能仅按目录名断言标签。

### 可再分发代表性原始样本

已从固定 prepared revision 提取同一 test/bulge 样本的 RGB、XYZ、缺陷掩码，并保留归属/许可/固定版本说明：

| 文件 | bytes | SHA-256 |
|---|---:|---|
| `1m1__test__bulge__rgb__000.png` | 1,376,898 | `8772a8aec209216066c01b076b6478405509c0f903d46f5ba16aebff9959eb0f` |
| `1m1__test__bulge__xyz__000.tiff` | 709,925 | `b71d09b78ddce51c2f2607af9c57112f2510a5b9890b802113b3972fdcfc3fb8` |
| `1m1__test__bulge__ground_truth__000.png` | 3,640 | `fec2205483fcd1151f57076a44579a1e2618fe1d76127540f9b1a3390a5c7f8c` |
| `README.md` | 1,306 | `d71005649b499de6a3753b427499f58c68fe2892feec38dea0dad905ffa0fd56` |

RGB/mask 为 1024×1024；mask 阳性像素 3,158（0.30117%）；XYZ TIFF shape 为 1024×1024×3。位置：`manufacturing_0133/3d_adam_subset/`。

## 暂缓：Industrial Foundation Model for Action Recognition in Manufacturing and Maintenance Processes

- 出版方：https://www.mdpi.com/2227-7080/14/12/816
- DOI：https://doi.org/10.3390/technologies14120816
- 发布 2026-12-03。使用 VideoMAE V2；UIDS 含 3,009 个工业 YouTube 视频、约 329 GB、约 280 小时、30 种流程；联合 11 个标注数据集/901 类，对 8 个下游数据集用两种种子（42、131）评估。
- 线性探测平均提升：balanced accuracy +8.9pp、macro-F1 +9.9pp；全量微调 +5.2pp/+6.1pp。仅 UIDS 的消融提升很小：balanced accuracy +0.25pp/+0.16pp；macro-F1 +0.29pp/-0.39pp。
- **不纳入原因**：论文明确称因存储规模不再分发数据；代码和权重仅“合理请求”获得。因而缺少可访问原始数据及公开复现物，不满足主清单门槛。本地既有交付中已作同理由暂缓，不是本轮增量。

## 排除/暂缓：MS-AD

- 论文 DOI：https://doi.org/10.1109/ETFA68377.2026.11724790
- 报告 1,480 张图像，但机构发布页未找到可下载的配套原始数据文件、固定版本或明确数据许可；在这些要素补齐前不宜进入主清单。

