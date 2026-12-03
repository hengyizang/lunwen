# AI × 智能制造增量检索报告（2026-12-04 04:28 上海批次）

## 结论

本轮未发现 **2026-12-04 02:45（上海）之后** 首次公开且同时满足原始数据、许可、版本、实际 AI 实验和可复现划分的智能制造新增。找到 1 个此前漏收、可作为“复现实验/泄漏审计资源”纳入的数据包；另有 2 个候选因公开协议或全文证据缺口暂缓。

### 建议纳入数据集/实验资源（论文清单暂缓）

**CRAFT-AD：Evidentially controlled evaluation of machine-learning methods for cross-process anomaly detection in manufacturing**

- 官方记录：<https://doi.org/10.5281/zenodo.21856512>；Zenodo API 的 `created` 与 `updated` 均为 2026-08-09，记录没有 version 字段，不能自行写成 v1。固定 ZIP 191,354 B，官方 MD5 `c707c89de615fefcd5b7fbd4e8a13e2d`，CC BY 4.0。
- 文献状态：包内 README 明写 “Submitted to Journal of Intelligent Manufacturing”。检索不到公开论文全文、arXiv ID 或论文 DOI；因此可以加入**数据/复现实验包**，不应把它写成已发表论文。可核验 DOI 仅为 Zenodo 记录 DOI。
- 实际 AI 实验：跨制造过程异常检测；Caxton 增材制造工艺时刻与 SECOM 半导体制造样本作为两域。模型含随机森林、梯度提升、One-Class SVM、Isolation Forest、LOF，比较 8 维统计元特征与 PCA-6，并含 SMOTE、直接跨域迁移、合并域评估、few-shot、标签置换和 AI4I 修订实验。
- 量化证据（作者固定 JSON 与 `show_headline_values.py`）：SECOM 将 SMOTE 放在划分前会把 F1 从正确流水线的 0.0339 抬到 0.992（约 29.3 倍）；直接迁移 Caxton→SECOM / SECOM→Caxton F1 为 0.127 / 0.000；合并域整体 F1 0.9632，但 SECOM 域 F1 0.000；修订实验 few-shot S→C, k=5 的 ΔF1 = −0.465（50/50 次为负），AI4I L→M, k=5 的 ΔF1 = +0.496，置换源标签约为 0。
- 数据与固定字节：Caxton 2,313 行（2,312 有效、1,465 异常、6 个入模工艺特征）；SECOM 1,567 行、作者拼接文件 590 个 `feature_*` 列并保留 562 个低缺失特征、104 个 fail；AI4I 10,000×14。三份精确 CSV 已由官方脚本下载/拼接并通过作者 SHA-256。
- 逐子集许可：Caxton 官方来源 <https://doi.org/10.17863/CAM.84082> 为 CC BY 4.0；SECOM <https://doi.org/10.24432/C54305> 与 AI4I <https://doi.org/10.24432/C5HS5C> 的 UCI 当前官方页均标 CC BY 4.0。固定包 README 仍说 UCI 记录未声明许可并因此不镜像；交付时应保留这个“包制作时判断 vs 当前官方页”的时间差，不要改写作者原话。代码为 MIT。
- 复现：Python 3.10/3.11；固定 `numpy==1.24.3`、`pandas==2.0.3`、`scikit-learn==1.3.2`、`scipy==1.11.1`、`matplotlib==3.7.2`、`imbalanced-learn==0.11.0`。主分析宣称 3 个种子×5 折/抽样，修订 few-shot 为 50 trials；canonical 结果 3,757 个叶值可逐值核对。2026-08-08 修订把 PCA 改为 `svd_solver='full'`，避免随机 SVD 漂移。

#### 必须随主清单保留的泄漏/实验单位警告

1. **Caxton 目标泄漏/近似同义预测**：异常标签由 `flow_rate_class/feed_rate_class/z_offset_class/hotend_class == 0` 生成，而输入直接包含 `flow_rate/feed_rate/z_offset/target_hotend/hotend`。模型几乎是在从生成标签的同一工艺量恢复阈值状态，不等价于从独立传感信号预测质量缺陷。
2. **组/时间泄漏**：随包 Caxton CSV 的 2,312 个有效样本全部 `print_id=0`，是同一次打印的连续时刻；作者在样本行上做随机分层 5 折，没有按 print、零件、机器或工艺批次留出。因此 Caxton 域的近 1.0 F1 不能解释为跨打印泛化。
3. **全目标域预处理**：跨域与合并域实验在整域上先拟合 StandardScaler / PCA / 元特征标准化，再进行目标评估或随机 CV；这是无标签但传导式的 test-distribution 使用。SECOM“proper leakage”演示本身则把 imputation/scaling/SMOTE 放入折内。
4. **实验单位不齐**：Caxton 单位是一个 print 的连续帧/工艺时刻；SECOM 单位是半导体制造样本。所谓 cross-process 结论混合了采样层级、异常率和标签机制差异。
5. **主分析与修订实验范围不同**：AI4I 只在 revision 脚本出现，不要写成主 canonical 两域之一。

本地核重（候选事实成立后才做）：既有清单中未发现 `CRAFT-AD`、`21856512`、论文标题或固定 SHA-256，属于高质量历史漏收。

合法原件：[`artifacts/craft_ad/`](./artifacts/craft_ad/) 保存 Zenodo ZIP 和三份经作者 checksum 验证的完整小型 CSV；来源、逐文件许可、规模与校验和见 [`SOURCE_MANIFEST.md`](./artifacts/craft_ad/SOURCE_MANIFEST.md)。

## 暂缓候选

### Open-Industry + Open3D-AD（arXiv:2604.01171）

- 论文：<https://arxiv.org/abs/2604.01171>，v1 首发 2026-04-01；作者数据页：<https://huggingface.co/datasets/HanzheL/open-industry>。
- 实际 AI：开放集监督 3D 点云异常检测，Open3D-AD 与 PointMAE/PointBERT 改造的 DevNet、DRA 对照；五样本时 Open-Industry O-AUROC/P-AUROC 84.39/70.52，十样本 82.74/76.29；论文称五折交叉验证。
- 数据：论文报 2,400 点云（1,500 normal + 900 anomalous）、每云约 90k 点、五种缺陷、异常点均值 1.20%。但同一正文又写 20 类且每类 100 normal + 60 anomalous，理论总数应为 3,200；Table 2 只列 15 类，恰与 2,400 总数相符。论文还称跨“80 categories”汇总，而三个基准声明的类别数为 20+12+50=82，表格覆盖也不完整。
- 访问/许可：HF 当前为自动门控，顶层 metadata 是 CC BY-NC-ND 4.0；README 同时写“reserve all rights”并另给研究用途再分发/修改授权，条款存在冲突。当前树只见约 3.51 GB `OPEN-INDUSTRY.zip` 与 4.63 GB `IEC3D-AD.zip`，没有未登录即可核对的固定 split manifest。
- 暂缓原因：类别数/总量/表格覆盖与“样本数还是已知异常类数”存在互相冲突；数据门控且额外条款不清；无法核对 specimen/零件 ID、跨折近重复和生产线独立性。既有本地清单无重复，但在作者澄清或取得门控包并核验 manifest 前不建议进入主清单，也不应再分发。

### KM-IAD + IEEE Access 论文

- 数据：<https://doi.org/10.5281/zenodo.14998203>，v1 页面发布 2026-09-18，技术元数据创建 2026-09-16、修改 2026-09-24；13 类、2,385 图像，训练 1,604 个正常，测试/验证池 288 正常 + 493 异常，像素级掩码；ZIP 2.8 GB，MD5 `1972b1a5e0bd74db68cc442a40ed0501`；CC BY-NC-SA 4.0。
- 论文 DOI 经 Crossref 验证为 <https://doi.org/10.1109/ACCESS.2026.3736478>，IEEE Access 14, 147473–147489，Crossref record created 2026-09-24；不要用未来卷期替代实际公开时间。Crossref 给出的文章许可是 CC BY-NC-ND 4.0，与数据许可不同。
- 暂缓原因：IEEE 全文端点在本环境返回 418，公开搜索结果不足以可靠提取具体模型、逐类基准结果、split 和零件级泄漏控制。仅凭 Zenodo 的“请引用论文”不能满足主清单的实际 AI 实验核验门槛；待取得开放全文后再审。

## 未纳入的最新发现

Hugging Face 上约 2026-12-03/04 更新的 `simforge-probe-contact` 合成探针接触数据标 CC BY 4.0、约 2.11k 行，但未找到出版方/作者论文或任何可核对的 AI 模型实验与 benchmark，故不进入候选主清单。

