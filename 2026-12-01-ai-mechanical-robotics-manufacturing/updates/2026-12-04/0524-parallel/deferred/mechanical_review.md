# AI × 机械增量检索报告（上海 2026-12-04 05:24 截止）

本轮先从论文全文、出版方页面和机构数据页发现候选，再以现有主清单进行题名、DOI 与数据 DOI 核重。未用 GitHub 或本地资料做选题和事实发现。核重结果：以下两个数据 DOI、论文题名和论文 DOI/标识均未命中当前主目录；其中条目 1 建议直接进入主清单，条目 2 建议带显著的数据清洗与泄漏警告进入，若主清单要求“精确 split ID 可复现”，则应将条目 2 暂列候选而不是主条目。

## 1. 强增量：OLBC / 18 个复杂边界条件神经算子基准

**建议动作：新增 1 个数据集合条目 + 1 篇论文条目。**

- 数据集合：*Datasets for “Imposing Boundary Conditions on Neural Operators via Learned Function Extensions”*
  - ETH Zurich Computational Mechanics Group / Zenodo 官方集合页：<https://zenodo.org/records/18377370>
  - 数据 DOI：<https://doi.org/10.5281/zenodo.18377370>
  - 首次公开：2026-01-26；集合记录标注 `v1`；集合页最后修改 2026-05-07。
  - 许可：集合及 18 个子记录均为 **CC BY 4.0**（Zenodo API/记录元数据）。
- 论文：Sepehr Mousavi, Siddhartha Mishra, Laura De Lorenzis, *Imposing Boundary Conditions on Neural Operators via Learned Function Extensions*。
  - PMLR / ICML 2026 正式全文：<https://proceedings.mlr.press/v306/mousavi26a.html>
  - PMLR 书目信息：Proceedings of the 43rd ICML, PMLR 306:90631–90679，会议日期 2026-07-06 至 2026-07-11。PMLR 页面未给论文 DOI，不应虚构 DOI。
  - arXiv 全文与可核对标识：<https://arxiv.org/abs/2602.04923>；arXiv DOI 为 <https://doi.org/10.48550/arXiv.2602.04923>，v1 首次公开 2026-02-04。数据早于论文公开，二者日期应分开记录。

### 数据、规模和单位

- 18 个彼此独立的 FEM 数据集：
  - Poisson：3 种几何（Circle、Square、Boomerang）× 3 种边界配置（Dirichlet、Mixed、Mixed+）= 9；
  - 线弹性：3 种带孔几何 × 2 种材料（Steel、Bone）= 6；
  - 超弹性：3 种带孔几何 × Rubber = 3。
- 每个数据集 **8,704 个 PDE/FEM realization**：`train.nc` 8,448 个，`test.nc` 256 个。18 个数据集合计 **156,672 个 realization**。
- 论文训练实际使用每集 8,192 train + 256 validation，并在独立 `test.nc` 的 256 个 realization 上报告测试指标；split 单位是**完整 PDE realization**，不是网格节点。
- 各几何非结构三角网格约 11,700–17,600 节点；超弹性先在约 44,000–67,000 节点细网格求解，再下采样存储。文件含坐标、SDF/SDF 梯度、边界函数、（可用时）harmonic extension、solution；弹性数据另含 strain 与 Cauchy stress。
- 18 个子记录文件总量按 Zenodo 官方 API 的逐文件字节数求和为 **384,713,964,328 bytes（384.714 GB 十进制；358.293 GiB）**。不适合在交付仓库中再分发，保留官方集合入口及 18 个子 DOI 即可。
- 官方格式说明与字段结构：<https://zenodo.org/records/18377370/preview/readme.md?include_deleted=0>。
- 代表性子记录（超弹性、Circle^H、Rubber）：<https://zenodo.org/records/18377723>，`test.nc` 650.9 MB（MD5 `1d97ea65649ed8b36b138043a5bd6f41`），`train.nc` 21.5 GB（MD5 `bad20575a120cdaa843dd0fc12e47321`）。

### 实际 AI 实验与评估闭环

- 任务：由几何域输入、域源函数与复杂非均匀边界条件预测 Poisson 解，或弹性/超弹性的位移、应变和 Cauchy 应力场。
- 模型：learned pseudo-extension（cross-attention extender）接 RIGNO 或 GAOT；对比 zero extension、harmonic extension 和 BENO。主实验统一超参，训练 2,048 epochs、batch 8、AdamW、2×RTX 3090；验证误差改进时保存 checkpoint。
- 指标：256 个测试 realization 上的 median relative L2；弹性/超弹性还报告剔除每样本幅值最大 0.2% 奇异点后的分量误差，并以 recall 与相对 Chamfer distance 评估奇异点位置。
- 可核对结果：在 9 个线弹性/超弹性数据集上，RIGNO 的 learned extension 将平均测试误差从 **30.6% 降至 11.0%**；GAOT 加 extender 的平均绝对误差下降 **1.4 个百分点**。Rubber / Circle^H 的应变场对比中，细网格 FEM 参考下，LX(R) 13.8% / 5.9 ms，LX(G) 13.3% / 3.7 ms，而 11.8k 节点 FEM 为 12.2% / 125 s。论文 Appendix F.1 还给出每个材料×几何的位移、应变、应力 L2/recall/Chamfer。
- 复现：论文 Appendix C–E 给出样本生成、归一化、损失、架构、优化器、学习率、epoch、硬件和指标；Zenodo 固化 train/test 文件；集合页关联作者软件入口。数据本身已经固化测试文件，训练/验证从 `train.nc` 内部再分 8,192/256，精确验证索引由配套代码流程控制，论文正文未逐 ID 列出。

### split、泄漏和外推边界

- **低节点泄漏风险**：train/validation/test 的单位均是完整 realization，不能把同一场的节点随机拆到不同 split；官方基准已用独立 `test.nc`。
- **必须保留组别语义**：每个数据集固定几何和材料/方程配置，主要变化来自边界条件。单数据集的测试结果是同一生成分布上的 BC 插值能力，不能写成“未见几何零样本泛化”。
- 论文的跨几何/跨物理结果是“预训练后用目标域样本微调”（主文示例为 512 个目标样本），不是纯 zero-shot；合并 18 个数据集重新随机切分会制造几何/配置泄漏，应禁止。
- 归一化统计量应只由训练数据计算；论文明确用训练数据统计量。复现实验不得把 test 文件参与均值方差或 checkpoint 选择。

## 2. 新增但需警告：96 个 crash-box 显式 FE 时序 + AutoGluon

**建议动作：可以新增 1 个数据集 + 1 篇论文，但主条目必须同时记录原始表的两类峰值摘要行和 test-set 调参风险。**

- 数据：*Data for a publication - Initial Study of Machine Learning Algorithm Selection for Crash Box Performance Prediction Using AutoGluon*
  - Zenodo 官方页：<https://zenodo.org/records/22025565>
  - DOI：<https://doi.org/10.5281/zenodo.22025565>
  - v1.0，首次公开 2026-08-20，记录最后修改 2026-11-12；CC BY 4.0。
  - 官方原始文件 `Dataset.xlsx` 477,806 bytes，Zenodo MD5 `3e6ad248c81a4eef15aabf064d137d66`；本轮下载 SHA-256 `d8efacdc07a9b00082ff02eff1915e3b673fb0a27e70f2af423c09ac5428463e`。
- 论文：*Initial Study on Machine Learning Algorithm Selection for Crash Box Performance Prediction Using AutoGluon*。
  - MDPI 出版方全文：<https://www.mdpi.com/2673-4591/157/1/5>
  - DOI：<https://doi.org/10.3390/engproc2026157005>
  - 在线发表 2026-09-22；Engineering Proceedings 2026, 157(1), 5。页面另称于 2026-10-08 会议报告；该会议日期不是首次公开日期。

### 数据审计与本轮实际清洗

- 96 个完整 PAM-CRASH v2020.5 显式 FE 仿真；6 种截面（square、rectangular、circular、elliptical、octagonal、hexagonal），每种 16 个设计；厚度 1.0–2.5 mm。
- 每个仿真的标准时序是 0–150 ms、2 ms 步长，共 **76 个时间点**；预测目标是 absorbed energy（J）和 crush displacement（mm）。论文把样本单位表述为 96 个 simulation，正确 split 单位也应是 simulation_ID。
- 原始工作簿实际为 **7,488 行**，即每个 simulation_ID 78 行。除 7,296 个双目标完整时序行外，另有 **192 个峰值摘要行**：每个仿真各 1 行只填 energy、1 行只填 displacement，另一目标为空；其 timestamp 是峰值时刻，可能与标准 2 ms 网格相撞。若不先按 `energy.notna() & displacement.notna()` 清洗，会把峰值摘要误当时序并产生重复 timestamp/缺失标签。
- 本轮已实际下载并生成：
  - `raw/Dataset.xlsx`：原始 477,806 bytes，SHA-256 `d8efacdc07a9b00082ff02eff1915e3b673fb0a27e70f2af423c09ac5428463e`；
  - `cleaned_dataset.csv`：7,296 数据行 + 表头；每个 ID 恰为 76 个时间点且时间网格为 0,2,…,150；SHA-256 `eadcc57c9cdb45081ef00edb903938c35b369362d6a72f729edb2206b6ff0b71`；
  - `representative_6shapes.csv`：每种截面取首个 simulation_ID（1、17、33、49、65、81），共 6×76=456 数据行 + 表头；SHA-256 `3622025d1a0a65c2d9113ccfa740ac78a1a20ef8f420b789657e0e73f2c032b8`。
- 这两个 CSV 是对 CC BY 4.0 原始数据的可再分发清洗/代表性子集；交付时需保留作者（Zoja Barančoková、Petr Koňas、Kamil Řehák、Radka Janečková）、数据 DOI、原始 v1.0 日期、CC BY 4.0 和上述清洗规则。

### 实际 AI 实验与结果

- 模型：AutoGluon-TimeSeries 1.5.0，比较 DeepAR、PatchTST、DLinear、TiDE、Simple Feed Forward、Temporal Fusion Transformer 和 Weighted Ensemble。
- split：按完整 simulation 切分 **69 train / 12 validation / 15 test**；验证集按 6 种截面分层。公开表未含 split 列，论文也未列出 96 个 ID 的精确归属，因此只能复现计数和策略，不能逐样本复现原报告 split。
- 上下文 32 个时间点，预测 44 个时间点；每模型训练时间上限 1,800 s。评估 R²、MAE、RMSE。
- 测试结果：energy 的 Weighted Ensemble R²=0.9750、MAE=424 J、RMSE=506 J；displacement 的 TFT R²=0.9863、MAE=5.60 mm、RMSE=6.91 mm。其余各模型完整对比见出版方 Table 1。

### 关键泄漏与复现限制

- **高风险：论文明确说 context length 15–33 的 grid search 以 test set 的最高预测精度确定最终值 32。** 这把 test set 用于模型/超参数选择，最终 test R²、MAE、RMSE 不是严格未触碰的泛化估计；主清单不得把 0.9750/0.9863 写成无偏 benchmark。
- validation 按截面分层，但 test 的抽样策略与精确 ID 未公开；同一截面的相邻厚度同时落入不同 split 很可能使任务偏向设计空间内插。若做更严格的新基准，应发布固定 ID manifest，并考虑按截面族或厚度区间 group holdout。
- Zenodo 只含 XLSX 与字段 README，无训练代码、模型权重、AutoGluon 配置或 split manifest。因此“原始数据可访问、方法可重做”，但“论文数值精确复现”证据不足。

## 3. 本轮不进入主清单的候选

- **TimoDS**：<https://zenodo.org/records/19324945>。60,000 个 Timoshenko beam 实例、CC BY 4.0、167.2 MB，但数据页仅称“intended for ML”，本轮未找到与该固定版本闭环的已公开 AI 训练/测试论文，暂不满足“实际 AI 实验”。
- **SDF metamaterial dataset**：<https://zenodo.org/records/21893035>。v3、47.6 GB、CC BY 4.0，描述称配套 Neural Operator Transformer 与 diffusion inverse design；本轮未完成出版论文、明确 split 和指标的独立核验，暂缓。
- **Cold-formed steel bending/torsion v1.3**：<https://zenodo.org/records/23685592>。记录描述很完整并有 ML 修正，但当前文件为 restricted；不满足本轮“可访问原始数据”。

## 4. 给合并者的最小落表字段建议

### OLBC 数据集条目

- 方向：AI × 机械（计算力学 / 结构力学）
- 名称：OLBC 18-dataset collection for variable boundary conditions
- 数据 DOI：10.5281/zenodo.18377370；版本 v1；首次公开 2026-01-26；修改 2026-05-07
- 规模：18 datasets；156,672 FEM realizations；384,713,964,328 bytes；每集 8,448 train-container + 256 test，论文实际 8,192/256/256
- 单位：完整 PDE realization
- 许可：CC BY 4.0
- 论文：PMLR v306 `mousavi26a`；arXiv 2602.04923 / DOI 10.48550/arXiv.2602.04923
- 风险：同配置生成分布插值；跨几何结果含 target fine-tuning；禁止节点级随机 split 和跨配置混洗。

### Crash-box 数据集条目

- 方向：AI × 机械（碰撞吸能 / 代理建模）
- 数据 DOI：10.5281/zenodo.22025565；v1.0；2026-08-20；CC BY 4.0
- 规模：96 simulations × 76 标准时间点 = 7,296 双目标时序行；原始表另含 192 峰值摘要行
- 单位：完整 simulation_ID
- 论文 DOI：10.3390/engproc2026157005；在线 2026-09-22
- split：69/12/15 simulations；精确 ID 未发布
- 风险：context length 用 test set 调参；原论文 test 指标偏乐观；原始表须先清除单目标峰值摘要行。
