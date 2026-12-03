# AI × 机械增量核验（2026-12-04 上海）

检索口径：候选只由 arXiv 全文、出版方、作者/机构数据页与 Zenodo 发现；候选成立后才对本地清单核重。`rg` 对 2612.03549、2612.02550、2612.01083、2612.03128 及对应标题/Zenodo DOI 均无命中。未修改主仓库。

## 可直接纳入 1（P + 可复现实验工件；旧原始数据 + 新论文分开标）

### The Hidden Adapter: Transductive Standardisation in Time Series Domain Adaptation

- 论文：arXiv:2612.03549v1，2026-12-02 10:06:56 UTC，arXiv 永久非独占许可；无出版商 DOI，arXiv DOI 10.48550/arXiv.2612.03549 尚待注册。
- AI 实验：12 种 UDA、5 种 source-free、8 种 TTA；1D-CNN 为主，另有 ResNet18/TCN；约 19,700 个训练模型。FD（Paderborn bearing）为 3 类、4 工况、每窗 1×5120；全 12 个有向工况对 × 5 seeds（0–4）。
- FD 数据规模（Zenodo 数据清单）：8 个文件、10,916 窗；每工况 train=1,828、test=901，总 train=7,312、test=3,604。清单 166 文件覆盖论文全部数据，数据本体未再分发。
- 核心结果：保持模型参数不变，仅把“整份 target test 自己的统计量”替换为 source train 统计量，四种 UDA 在 FD 上平均 macro-F1 下降 14.8 个点；原 12 UDA/原始 pairs 合并下降 13.3 点。source-free FD 的下降范围 11.9–16.9 点。校准集统计与整份 test 统计的均值相近，但前者不看未来测试样本。
- 泄漏/信息边界：不是标签泄漏，而是 Level-3 transductive information access；整份测试文件（含未来窗）用于均值/方差。论文清楚区分 source、独立 target calibration、running、complete-test、label-oracle。类排序 stream 下，BN/TENT 在 FD 从 no-adapt 70.3 降到 33.7/33.4；ACCUP 复现相对 no-adapt 在 FD 为 -11.6（shuffled）、-24.3（sorted）、-27.8（sorted-long）点。
- 原始数据：Paderborn Bearing DataCenter，32 个 6203 轴承状态（6 健康、12 人工损伤、14 自然损伤），4 工况，每设置 20×4 s，同步电流/振动并含转速、转矩、径向载荷、温度；CC BY-NC 4.0，非商业学术使用需署名。论文用的是 AdaTime 预处理文件；必须标为“2016 原始数据 + 2026 新审计论文”。
- 实验工件：Zenodo 10.5281/zenodo.24744534，v1.0.0，2026-12-02，CC BY 4.0，单 ZIP 2,958,939 B，Zenodo MD5 `ec296d53e01f930eab992863be1da942`，实测 SHA-256 `b9c1bc2e943740c6c6c664f137ee05616b18675b180c86bbe73a53c78a061b2d`；213 files，解压约 19 MB，含约 16 MB 原始 CSV/log、期望表、脚本、数据 SHA-256 清单，不含受原许可约束的数据本体。
- 复核：安装 archive 的 analysis requirements 后，`reproduce_tables.py` + `check_against_expected.py` 实测 26/26 张表逐一匹配论文。代表工件哈希：`P8_methods.csv` SHA-256 `4e6af3a1fe9bad5a77b683b271ff05b853f516e89c72834a4a16c42b84ee859c`；`data_manifest.csv` `59b54689560e1d2bb4e41bc26ec203cb4266a4b4613e64322134539d1d308fc2`。
- 建议：直接纳入 P；把 Zenodo 记为“结果/代码工件”而非新原始数据集。这个条目还是对既有 AdaTime/Paderborn 条目的核心实质修正：以后跨工况结果必须单列 target-test standardisation 的信息等级，不能与严格 online/source-stat 比较混算。

一手入口：
- https://arxiv.org/abs/2612.03549
- https://arxiv.org/html/2612.03549v1
- https://zenodo.org/records/24744534
- https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter
- https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter/data-sets-and-download

## 可直接纳入 2（P + 合成基准生成器/代码工件）

### Statistical model distillation for discovery of inelastic constitutive models with quantified uncertainty

- 论文：arXiv:2612.02550v1，2026-12-01 14:33:49 UTC，CC BY 4.0；仅 arXiv DOI（10.48550/arXiv.2612.02550，页面称待注册）。
- AI/力学任务：精确 GP 建模带异方差噪声的 9 条应力历史；IAF normalizing flow 学 7 个广义标准材料参数的联合分布；每个试验一个 Wasserstein-1 critic；Sobol 总效应 + 力学允许的约简规则发现 E/VE/EVP/VEEP/VEVP 模型。
- 数据与规模：纯合成 5 类本构 benchmark、9 个独立力学试验。GP 只以确定性 zone-stratified 70% 坐标拟合，30% 留出；posterior 在完整网格查询，留出真值不进入拟合。主 VEVP 做 50 runs，其余 4 类各 10 runs，共 90 runs；观测/GP/NF seeds 随 run 变化。
- 结果：五类结构均可恢复；E/VE/EVP 10/10 正确、VEEP 9/10（另 1 次保留额外运动硬化）。NF 95% 响应覆盖率：VEVP 81.57%、E 100%、VE 87.05%、EVP 79.80%、VEEP 78.87%。VEVP 参数覆盖明显不均：`g_MW` 11/50=22%、`H_iso` 27/50=54%，说明参数可辨识性不足，不能只报高 R²；Maxwell 组合响应在 15/100/120/300 s 为 100/96/98/100%。
- 泄漏：30% 留出观测只作诊断；distillation 使用 GP 在完整坐标上的 posterior prediction，而不是喂入留出应力标签。仍需在条目中注明所有评估都是同一合成生成模型/同一加载协议，不能外推成真实材料泛化。
- 工件：Zenodo 10.5281/zenodo.24712444，v1.0.0，2026-12-01，GPL-3.0，单 ZIP 405,077 B，MD5 `1b96363daf73c95b4c7562f6852aa9ed`，实测 SHA-256 `93dd5119b08cc7d11884d8a21884c7c93389559452cfe4f7c5a70e43732438e3`；108 files，含完整生成器/配置/测试，但不含论文运行输出。
- 本地最小复现：公开 ZIP 直接生成 VEVP seed 42015（论文代表 run 的 observation seed）成功：9 curves，积分点 2,477，测量点 1,394，GP-train 976，held-out 418；manifest SHA-256 `464863461724c8efb44692bdee0a21491969ecb34c517f1de2aec88499fb4f38`。全量 20,000 NF updates × 512 posterior samples、4096 Sobol base samples，需 CUDA/A100/Slurm 级资源；当前只验证了原始合成数据生成链。
- 建议：直接纳入 P；Zenodo 作为“可生成原始合成 benchmark 的软件工件”纳入资源表。若交付代表性数据，明确它是从 v1.0.0 代码生成、不是 Zenodo 原包里的作者输出；保留 seed、配置、9 个 NPZ 与 manifest 哈希。

一手入口：
- https://arxiv.org/abs/2612.02550
- https://arxiv.org/html/2612.02550v1
- https://zenodo.org/records/24712444

## 暂缓

### Feature-Based Knowledge Distillation for Lightweight Vibration Sensing and Bearing Anomaly Detection

- arXiv:2612.01083v1，2026-12-01 06:28:34 UTC；两组 bearing-disjoint reciprocal folds，PRONOSTIA 六轴承；train/cal/test 窗数 Fold A 1350/340/6610（标注评估 1978），Fold B 1054/266/8458（标注评估 2534）。学生 2,841 params/0.265 MFLOPs；3 seeds；99th-percentile calibration threshold；Fold A F1 50.63→55.06，Fold B 82.15→93.59，但 Bearing3_2 recall 11.55%、Bearing3_1 AUROC 98.88→59.20，属于条件性而非普遍改进。
- 原始数据 NASA FEMTO/PRONOSTIA 可下载，但官方页未声明数据许可；论文源包仅 tex/pdf/fig，无代码、模型、窗口级 score 文件或可核对公开 archive URL。论文虽写“archived scores”，公开入口未找到。因此暂缓进入严格主清单；可列候选观察表。不要再分发原数据。
- https://arxiv.org/abs/2612.01083
- https://arxiv.org/html/2612.01083v1
- https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/

### Dual Deconvolution Filtering-aided Waveform Segmentation for Quantitative Fault Diagnosis

- arXiv:2612.03128v1，2026-12-02 04:28:50 UTC。仿真：F1/F2 训练、F1–F4 非重叠样本测试，6000 点/样本、1 MHz、-10 dB；自然退化台架：NTN 6205，1 MHz，30 Hz/10 kN，3 s 每 5 min，19 h 58 min、238 records；仅取 5 items 训练、15 items 测试。D2FWS 仿真 PA/MPA/FWIoU 94.22/88.55/89.20%，台架 93.43/74.82/89.10%，10 repeats。
- 暂缓原因：自然数据与标注、仿真生成脚本、代码、license 均未公开；且论文所述测试 15 items 覆盖 cycles 1,808,190–1,935,450，训练 5 items 也覆盖 1,808,190–1,844,550，存在训练 item 被计入测试范围的明显重叠/泄漏风险，需作者澄清逐 item IDs 后才能纳入。
- https://arxiv.org/abs/2612.03128

## 排除/日期修正

`Calibrated modelling-assisted fault diagnosis method for few-shot learning`（DOI 10.1016/j.ijmecsci.2026.112238）出版商页面显示卷期日期 2026-12-01，但可核首发在线日期为 2026-10-26；不能作为本轮新发布。CWRU + 自有实验两案例有实际 IPINN/稳定学习（1-shot F1 92.17/91.64%），但自有台架数据/代码/许可未公开，排除主增量。

## 截止时间结论

arXiv API 按 submittedDate 检索 bearing、fault diagnosis、constitutive model、structural mechanics；截至检索时最新相关项仍为 2026-12-02。未发现 2026-12-03 17:33 UTC 之后首次公开/实质更新且满足严格门槛的 AI×机械候选。本报告的两个“可直接纳入”均是此前遗漏的高质量回补，不得写成截止后新发布。
