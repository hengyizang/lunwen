# AI × 智能制造增量复核（上海时间 2026-12-04 05:24）

## 结论

本轮找到 **1 个可进入主清单的实质增量**：**ISP-AD（Industrial Screen Printing Anomaly Detection Dataset）及其 2026 年正式论文**。它不是截点后新发布，而是此前主索引漏收的“旧数据 + 新论文”组合，二者日期必须拆开记录：

- 数据：Zenodo v1.0，公开日期 **2025-03-10**，单一版本 DOI `10.5281/zenodo.14911043`，概念 DOI `10.5281/zenodo.14911042`；Zenodo 元数据最后修改 **2026-07-28**，但版本列表仍只有一个 v1.0，不能把修改时间写成新版本发布日期。
- 论文：Springer *Journal of Intelligent Manufacturing*，在线正式发表/Version of Record **2026-01-31**，DOI `10.1007/s10845-025-02778-z`；卷期的 **December 2026** 只是 issue date，不得误写成首次公开时间。

本地既有交付仅在完成公开源核验后用于核重；`rg -i "ISP-AD"` 未在核心数据/论文索引中命中，因此属于可交付新增。

## 主清单候选：ISP-AD

### 官方证据

- 出版方全文：<https://link.springer.com/article/10.1007/s10845-025-02778-z>
- 数据概念 DOI（始终指向最新版本）：<https://doi.org/10.5281/zenodo.14911042>
- 数据固定版本 DOI：<https://doi.org/10.5281/zenodo.14911043>
- Zenodo 公开元数据 API（可核日期、版本、文件、校验和）：<https://zenodo.org/api/records/14911042>
- Springer Table 8（逐模态 split 数量）：<https://link.springer.com/article/10.1007/s10845-025-02778-z/tables/8>

### 数据、规模、许可与来源

- 制造场景：汽车装饰件的工业丝网印刷表面质检；单一工厂现场、单一产品设计，三种光学模态：LSM-1 暗场线扫、LSM-2 透射线扫、ASM 明场面阵。
- 样本单位：图像 **patch**，最终主要输入为 `256×256`；LSM 的部分附加/人工缺陷 patch 为 `512×512`。LSM PNG 为 8-bit RGB，ASM PNG 为 8-bit 单通道；监督训练流保存在 HDF5。
- 总规模：**559,049 patches**，其中正常 **312,674**，缺陷 **246,375**（合成 **245,664**，真实工厂缺陷 **711**）。Zenodo 8 个文件合计 **18,634,823,055 bytes（约 18.63 GB / 17.36 GiB）**。
- 开放状态：Zenodo `access_right=open`。
- 数据许可：**CC BY-NC-SA 4.0**。论文自身是 CC BY 4.0，不能混同；数据再分发仍受非商业与相同方式共享条件约束。
- 数据来源时间应记为 2025-03-10（v1.0）；2026-07-28 只是记录修改时间。论文首次正式在线时间应记为 2026-01-31，不是 2026-12 的未来期号。

### 固定版本文件与校验和

| 文件 | bytes | Zenodo MD5 |
|---|---:|---|
| `README.md` | 7,988 | `abcc53f2f928d7a2a2cc7e73f02c3325` |
| `unsupervised.zip` | 425,983,226 | `edfb54cb26629b53963fa08bec9e4a6b` |
| `supervised_ASM.zip` | 5,458,494,843 | `548c1e903ade648d2d379a0291accc3b` |
| `supervised_LSM_1.zip` | 3,745,976,563 | `8d315b5fb9441e0d2b90f4eebae264e8` |
| `supervised_LSM_2.zip` | 2,022,713,799 | `9a74b548e3affbc7820747a54ad8b787` |
| `additional_ASM.zip` | 554,655,282 | `9df16fc8b764870572a285328b7f8404` |
| `additional_LSM_1.zip` | 4,292,880,966 | `dd2e2ec415658d01fbef4ad873b0f8f2` |
| `additional_LSM_2.zip` | 2,134,110,388 | `28074c0c63facfe5410efd34b794a9d8` |

数据总体较大，本轮按规则只保留固定版本官方入口与完整文件校验和，不复制 18.63 GB 原始包，也不制作会破坏物理样本分组语义的随意图片子集。

### 官方 split（实验单位为 patch）

Springer Table 8 的列含义为：训练端分无监督 normal、监督 normal/synthetic/real area/real points；测试端共用 normal/area/points。

| 模态 | train: unsup normal | train: supervised normal | train: synthetic defect | train: real area | train: real points | test: normal | test: area | test: points |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LSM-1 | 3,678 | 100,669 | 99,331 | 120 | 52 | 1,470 | 49 | 46 |
| LSM-2 | 401 | 50,036 | 49,964 | 62 | 66 | 382 | 63 | 33 |
| ASM | 500 | 103,622 | 96,369 | 37 | 109 | 1,916 | 33 | 41 |

另有未增强正常 patch：LSM-1 20,000、LSM-2 10,000、ASM 20,000。论文明确 **没有 validation split**。

### 实际 AI 实验（满足主清单门槛）

1. **混合监督异常检测/二分类**：以正常 + 合成缺陷构成冷启动流，再以 `p_inj=1/32` 注入真实缺陷；比较 ResNet-18/50、EfficientNet-B0/B4、ConvNeXt-Tiny，并比较 oversampling 与 mixed training。真实缺陷按 1/16、1/8、1/4、1/2、全量嵌套比例实验。论文报告 ConvNeXt-Tiny 仅注入 10 个真实缺陷即达到 MCC **0.96**；全量时多种骨干达到约 **0.98**，且所有骨干推理低于 1 ms/patch（RTX 4080，batch 128）。
2. **无监督异常检测与像素定位**：在三模态上实测 EfficientAD、U-Flow、GLASS、DDAD；指标包括 image AUROC、MCC、FPR、recall，以及 pixel AUROC、PRO。LSM-1 的 MCC 范围约 **0.60–0.89**、FPR 约 **1.0–2.4%**、PRO **4.1–28.3%**；LSM-2 最高 MCC **0.96** 且 PRO 可超过 **99%**；ASM 最佳 image AUROC 仍降至约 **85.5%**，最低像素 PRO 约 **4.0–4.5%**，显示该数据并非饱和基准。
3. **计算与训练复现信息**：论文给出 Windows 10/11、Python ≥3.9.15、PyTorch ≥2.1、CUDA 11.8、PyTorch Lightning 2.4、RTX 3090/4080、64 GB RAM；给出 Anomalib early stopping（pixel AUROC 30 epoch 无提升，最多 300 epoch）、DDAD 3,000 steps、GLASS 最多 160 meta-epochs、batch 8、学习率范围及输入 resize/crop。论文还声明配置文件已随数据仓库公开。

### split 单位与泄漏/偏差风险

- **积极控制**：作者是在 patch 提取前先把原始正常/缺陷采集样本分配到 train/test，再分别提取 patch；这降低同一原始大图跨 split 泄漏的风险。写索引时应把“底层物理件/原始采集图像”作为推荐分组单位，而不是随机拆 patch。
- **patch 内相关性**：正常测试 patch 用 `256×256` 滑窗、stride 160，测试 patch 彼此重叠；同一物理样本能产生很多高度相关 patch。因此 559,049 是 patch 数，绝不能解释成独立工件数；置信区间/显著性检验应按原始样本或生产批次聚类，而非按 patch 独立抽样。
- **阈值选择泄漏**：论文没有 validation split，同时称 image/pixel 阈值用 image-level optimal F1 确定。若该 optimal F1 直接在 test 上选阈值，则 MCC/FPR/recall 对部署性能偏乐观；AUROC 等阈值无关指标受影响较小。复现时必须从训练端另留 group-wise validation，冻结阈值后再测 test。
- **监督 normal 噪声**：自动提取的监督正常训练 patch 未逐一筛净；作者抽查 LSM-1 500 张，估计 **2–5%** 含漏标缺陷。它是现实噪声，不应被误写为纯净 normal。
- **缺陷嵌套比例**：1/16→1/8→1/4→1/2→全量来自一次 shuffle 后的嵌套子集，且论文承认主要结果依赖初始随机选择、未做多 seed 统计。不能把相邻比例当独立重复实验。
- **域覆盖**：单一工厂、单一产品设计；三模态丰富但不是跨厂、跨产品泛化证据。
- **标注局限**：真实训练缺陷只有弱 image-level 标签，无像素 mask；测试像素 mask 由同一位专家结合 ilastik/形态学生成，缺少多标注者一致性估计。ASM 的手工缺陷 patch 还有边缘遮罩伪影，可能成为捷径特征。

### 建议入库字段

- 数据条目名：`ISP-AD / Industrial Screen Printing Anomaly Detection Dataset`
- 数据固定 DOI：`10.5281/zenodo.14911043`
- 数据概念 DOI：`10.5281/zenodo.14911042`
- 数据日期/版本：`2025-03-10, v1.0`；备注 `Zenodo metadata modified 2026-07-28, still single v1.0`
- 论文 DOI：`10.1007/s10845-025-02778-z`
- 论文日期：`online/version of record 2026-01-31`; `issue date 2026-12 (not first publication)`
- 规模单位：`559,049 image patches`, not parts/images; 711 real-defect patches
- 许可：`CC BY-NC-SA 4.0 (dataset)`；`CC BY 4.0 (article)`
- split：按 Table 8 逐模态记录；附注 no validation、pre-patch sample assignment、test-window overlap
- 数据下载：仅保留 Zenodo 固定版本入口和上表 MD5；不随交付再分发大包

## 暂不进入主清单的近期候选

### Real-IAD Variety（暂缓）

- 出版方：<https://www.sciencedirect.com/science/article/pii/S0031320326003195>，DOI `10.1016/j.patcog.2026.113354`；官方项目页：<https://realiad4ad.github.io/Real-IAD-Variety/>；官方 HF：<https://huggingface.co/datasets/Real-IAD/Real-IAD_Variety>。
- 论文和官方项目页有真实 AI 基准（MUAD、zero/few-shot，I-AUROC/P-AUPR），规模也完整：198,950 图像、160 类、5 views、train 3,991 normal objects/19,955 images，test 35,799 objects/178,995 images。
- 但 HF 当前自动门控、282 GB、`cardData=null`，公开页面没有可核验的许可证字段或 dataset card；官方项目页也未明确许可证。因此不满足“许可可核对”硬门槛。本轮不以第三方页面的 CC BY-NC-SA 声称替代官方证据，待作者在官方数据页补许可后再升级。

### IEC3D-AD / Open-Industry（仍暂缓）

- IEEE DOI `10.1109/TCSVT.2026.3723149` 与作者 HF 数据页可确认实验和数据存在，但上一轮已记录其 HF 顶层 CC BY-NC-ND 与 README “reserve all rights/研究用途授权”冲突、自动门控且无公开固定 split manifest。本轮未出现能解决许可冲突的新官方版本，故不重复纳入。

## 本轮检索覆盖说明

检索优先覆盖 2026-12-03 至 12-04 的制造异常检测、缺陷检测、预测维护与 Zenodo 新记录；没有发现一个在截点后首次公开且同时满足“正式 AI 实验 + 可访问原始数据 + 官方许可 + 可核 split”的条目。因此本轮提交的是一个高质量历史漏项，不声称它是截点后新发布。
