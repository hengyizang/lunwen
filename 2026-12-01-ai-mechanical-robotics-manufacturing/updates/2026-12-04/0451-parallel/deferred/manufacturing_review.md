# AI × 智能制造增量复核（上海 2026-12-04 04:51 后）

## 结论

- **严格按时间窗：没有发现上海 2026-12-04 04:51 之后首次公开或实质更新、且同时满足全部门槛的新条目。** 本轮检索时 arXiv 最新制造相关列表仍停留在 2026-12-03 的批次，Mendeley/Zenodo 新命中也均早于截止点。
- **有一项可作为实质补录的旧候选闭环：MVTec AD 2 + 2026 IJCV 数据论文 + VAND 4.0（2026-10）挑战论文。** 仓库当前没有 `MVTec AD 2`、DOI `10.1007/s11263-026-02743-0` 或 arXiv `2610.04392`。它有真实工业图像、多种实际 AI 模型、隐藏测试、公开评估协议、许可和可复现入口；但不是截止点后的新发布，且官方原始包**无编号版本/文件清单校验和、需填表下载**。若主智能体坚持“只收本时间窗新增”，应不交付；若接受“此前 deferred 的实质核验补录”，建议纳入并明确这些限制。

## 建议补录：MVTec AD 2（旧数据）+ 两篇 2026 论文（分开记时）

### 1. 数据集：MVTec AD 2

- 官方入口：<https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2>
- 官方首次发布：**2025-04-01**。来源是 MVTec 2025 挑战公告：<https://www.mvtec.com/knowledge-base/news/article/advancing-anomaly-detection-vand-2025-challenge-at-cvpr-2025>。
- 版本：产品名为 **MVTec AD 2**；官方当前下载页未给数据包版本号、数据 DOI、文件清单或校验和。应写成“官方未编号分发版；2026-12-04 访问快照”，不能虚构 `v1`。
- 规模与实验单位：**8,004 张高分辨率图像、8 类场景/物体**（can、fabric、fruit jelly、rice、sheet metal、vial、wall plugs、walnuts），单图约 2.3–5.0 MP。实验单位是图像/拍摄场景，不是独立工厂、生产批次或机台。
- 精确划分：
  - 训练：2,528 张正常图像；
  - 验证：302 张正常图像；
  - `TESTpub`：1,084 张（379 正常 / 705 异常），图像与像素级掩码公开；
  - `TESTpriv`：2,045 张，图像公开、标签仅服务器持有；
  - `TESTpriv,mix`：2,045 张，图像公开、标签仅服务器持有；
  - 测试合计 5,174 张，总计 8,004 张。
- 各类训练/验证/三套测试的原始表见官方预印本第 6 页：<https://www.mvtec.com/fileadmin/Redaktion/mvtec.com/company/research/datasets/MVTecAD2_arXiv_preprint_2503.21622v1.pdf#page=6>。
- 原始数据可访问性：官方页通过表单提供训练、验证、公开测试和两套私有测试图像；私有测试像素标签不下发，只能在 <https://benchmark.mvtec.com/> 评估。官方页另提供 PyTorch dataloader、提交结构检查、运行时/显存测量代码。
- 许可：**CC BY-NC-SA 4.0**，官方页明确禁止商业用途。8,004 张高分辨率图像且表单有访问流程，本轮未下载、未清洗、未重分发；交付时应只保留官方入口和覆盖说明。

### 2. 绑定论文 A：MVTec AD 2 数据论文

- 题名：*The MVTec AD 2 Dataset: Advanced Scenarios for Unsupervised Anomaly Detection*
- 出版方全文：<https://link.springer.com/article/10.1007/s11263-026-02743-0>
- DOI：**10.1007/s11263-026-02743-0**。
- 时间：arXiv `2503.21622v1` 于 **2025-03-27**；期刊 online / version of record 均为 **2026-03-09**。`International Journal of Computer Vision 134, article 175 (2026)` 是卷/文章号，不应把 `134(4)` 或期号当发布日期。
- 实际 AI：八种无监督工业异常分割方法——EfficientAD、Reverse Distillation、RD++、INP-Former、PatchCore、MSFlow、SimpleNet、DSR。作者使用各方法官方实现和 MVTec AD 默认设置，通常缩放到 256×256，未做按类别训练时长调参。
- 评估证据：
  - 当前最佳方法在 MVTec AD 2 上的平均 `AU-PRO@0.30` 最高 **58.7%**；
  - 更严格的 `AU-PRO@0.05` 上，INP-Former 在 `TESTpriv` 平均 **31.6%**；
  - 大分辨率可使部分方法的 `AU-PRO@0.05` 约翻倍，但 INP-Former 推理约 400 ms/图、PatchCore 约 2 s/图；
  - 运行时间在 RTX 2080 Ti、batch=1、float32 下以 1,000 次预热 + 1,000 次前向测量，峰值显存也有固定测量方法。
- 任务与划分：仅正常训练/验证；阈值/训练时长只能用正常验证集确定；异常测试标签不参与训练。`TESTpriv` 是训练照明，`TESTpriv,mix` 是同一场景在正常与未见照明混合下的压力测试。

### 3. 绑定论文 B：VAND 4.0（较新的 2026 隐藏测试实验）

- 题名：*Detecting Defects that Matter: An Application-Driven Benchmark for Anomaly Detection in Manufacturing and Retail Logistics (VAND 4.0 Challenge)*
- 全文：<https://arxiv.org/abs/2610.04392>
- 版本与时间：**arXiv:2610.04392v1，2026-10-03 提交**（公开列表显示 10 月 6 日批次）。本轮未核到出版方 DOI；主清单应记 arXiv 标识，不得假称会议正式论文或自行补写 DOI。
- 制造赛道实际 AI：9 个 regular 提交、5 个 zero-shot 提交，均在 MVTec AD 2 隐藏 `TESTpriv` / `TESTpriv,mix` 上评估；完整参赛结果需同时提交公开报告和可复现代码/权重说明。
- 结果：
  - regular 最佳像素 `SegF1` 约 **57%**，SuperADD 以 DINOv3 特征和正常特征 memory bank 为核心；
  - zero-shot：BALM 为 **42.64 / 41.45**（`TESTpriv` / `TESTpriv,mix`），ProtoFuse 30.50 / 30.44，SPR 23.96 / 24.05；
  - 提交预算为制造赛道每 7 天 3 次，降低反复调隐藏测试的风险；
  - 效率指标同时纳入质量、30 fps 目标吞吐、64 GB 内存预算和 56 W 功耗预算；统一硬件为 Core Ultra Series 3 + 64 GB RAM。SPR 的制造效率分最高 0.1937，但质量分仅 0.2401，说明性能—效率权衡明显。
- 这篇论文是 2026-10 的新增实验，不应把它反写成 2025 数据集的发布日期。建议数据集、IJCV 数据论文和 VAND 4.0 挑战论文分别记录。

## 划分、实验单位与泄漏风险

1. **主测试标签隐藏是优点。** `TESTpriv` / `TESTpriv,mix` 仅提供图像，像素标签在官方服务器；挑战还限制提交频率，明显降低测试标签直接泄漏和无限 leaderboard 调参。
2. **公开测试会被方法开发使用。** `TESTpub` 有完整像素标签，适合本地调试，但不能当最终无偏泛化证据；主清单应优先引用隐藏测试结果。
3. **两套私有测试不是 4,090 个独立场景。** 论文明确 `TESTpriv,mix` 与 `TESTpriv` 描述的是**同一场景**、只改变照明条件。因此它们是配对鲁棒性测试，不能合并当作 4,090 个独立生产件；联合处理两套图像还可能利用场景匹配泄漏条件信息。
4. **不等于跨工厂/跨机台。** 八类图像来自受控采集设置；没有独立工厂、产线、机台或生产批次留出。结果支持“跨照明条件”，不支持“跨工厂泛化”。
5. **阈值选择边界清晰。** 官方协议要求只用正常验证图像确定阈值/训练时长；若用 `TESTpub` 的异常掩码选模型或阈值，必须另行标为开发集选择，不应与隐藏服务器结果混写。

## 可复现性与交付建议

- 官方数据页提供 dataloader、提交打包检查和运行时间/显存测量代码；数据论文说明八个基线实现与参数；VAND 4.0 要求最终条目公开代码/技术报告。证据链足以满足“实际 AI 实验 + 评估 + 复现入口”。
- **本轮不建议镜像原始图像或做代表性子集**：官方需填表、含 8,004 张高分辨率图像，分发页无不可变版本和校验和。只应保存官方入口、许可、明确覆盖范围以及“未下载/未校验字节”的说明。
- 如果进入主清单，建议写为：
  - 数据：`MVTec AD 2`，`official unnumbered distribution`，首次发布 2025-04-01，CC BY-NC-SA 4.0，8,004 images；
  - 论文 P1：DOI `10.1007/s11263-026-02743-0`，VOR 2026-03-09；
  - 论文 P2：arXiv `2610.04392v1`，2026-10-03；
  - 数据可访问覆盖：所有图像；`TESTpub` 掩码公开，两个 private test 掩码仅评估服务器；
  - 复现状态：可按官方协议运行，但本轮未下载数据、未做模型重跑。

## 本轮其它命中

### 已交付，核重排除

- **Milling-entry force and vibration / quaternion networks**，Mendeley DOI `10.17632/y93db8mvhm.1`，已是 D81（`2026-12-03/1227-parallel`），不重复。本轮从官方页重新下载 3,143,534-byte ZIP，SHA-256 为 `18d9366830dba09ea4642edb3c6f546a906e980a12b1ac179fa336862001e5b6`；作者脚本再次通过：94 文件尺寸/SHA-256、466,560 个通道值、35,316 条逐记录决策与 654 个聚合计数全部一致。
- **22MnB5 热冲压硬度 OFAT/XGBoost**，Mendeley DOI `10.17632/76gyw5fkrt.1`，已是 D80，且既有条目已记录实包行数/重复与随机折泄漏问题。
- **工业拉丝机 47,706 条状态记录**，Zenodo DOI `10.5281/zenodo.21526135`，已是 D46，既有条目已完成维护周期/状态片段分组泄漏审计。

### 不进入主清单

- **WAAM predictive-reactive digital twin**，arXiv `2612.04040v1`，2026-12-02 UTC：有 12 件/3 几何的物理制造评估，但方法是有限元热模型 + 平衡截断 + CP-SAT 集合划分 + FIFO 队列调度，论文自己称 `physics-based, training-free`，不是实际 AI/ML 实验；原始数据也只“合理请求后提供”。
- **SoliDAIR Bosch injector data**，Zenodo DOI `10.5281/zenodo.22300180`，v1 2026-09-04、修改 2026-09-18：生产 CSV 137.7 MB、仿真 CSV 50.5 kB，许可 CC BY-NC-ND 4.0。官方页仅称数据“可用于”混合模型并评估预测改进；项目/用例页是目标陈述，没有与该数据绑定的模型、数值结果、固定 split 或逐单位实验。不能据此进主清单；NC-ND 也不应清洗后再分发。
- **煤流 3D LiDAR 点云**，Mendeley DOI `10.17632/zdvvwm9rss.1`：484 原始帧/472 保留帧、CC BY 4.0，但仍未找到与之绑定且可核对的实际 AI 模型实验；继续 deferred。

## 主要事实源

- MVTec AD 2 官方数据页：<https://www.mvtec.com/research-teaching/datasets/mvtec-ad-2>
- MVTec AD 2 发布公告：<https://www.mvtec.com/knowledge-base/news/article/advancing-anomaly-detection-vand-2025-challenge-at-cvpr-2025>
- Springer 正式论文：<https://link.springer.com/article/10.1007/s11263-026-02743-0>
- VAND 4.0 全文：<https://arxiv.org/abs/2610.04392>
- VAND 4.0 官方挑战页：<https://sites.google.com/view/vand4-cvpr2026/challenge>
- SoliDAIR 官方数据页：<https://zenodo.org/records/22300180>
- 铣削入口官方数据页：<https://data.mendeley.com/datasets/y93db8mvhm/1>

