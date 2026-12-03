# Data-efficient indentation-size-effect mitigation（机械候选）

## 结论

**建议作为 AI × 机械的高质量遗漏纳入。** 该项目同时公开了实验纳米压痕表、固定配置、完整训练代码和明确的材料级外测。论文不是 12 月新作：arXiv v1 于 **2026-04-30** 首发，当前 v4 与 Zenodo 数据 v1.0.0 均为 **2026-10-19**；本轮属于补收高质量遗漏，不能写成 12 月新数据。

## 身份与版本

- 论文：Radmir Karamov、Tagir Karamov，*Data-Efficient Indentation Size Effect Mitigation in Steels Using Machine Learning and a Physics-Constrained Neural Network*。
- 论文版本：`arXiv:2604.27775v4`，通用 arXiv DOI `10.48550/arXiv.2604.27775`；当前仍是预印本，不冒充同行评审期刊论文。
- 数据：Zenodo `10.5281/zenodo.23472790`，版本 `1.0.0`，2026-10-19；概念 DOI `10.5281/zenodo.23472789`。
- 许可：表格数据 CC BY 4.0；代码 MIT。
- 官方 ZIP：373,175 bytes，MD5 `9f0ec77556417696be7df31061bc0e59`（与 Zenodo 一致），SHA-256 `5de7c69e922cc23380a4e658084c6f78c66785f886cfa49f8013185511c49520`；25 个成员、解压 877,150 bytes。

## 原始实验单位与规模

- 三个训练钢试块共 788 条发布行，其中论文规则下 `H_GPa`、`hc_nm` 和 21 个输入/目标均有限的记录为 **782 次压痕**：E212 238、E426 241、E841 303。
- 第四个不同制造商钢试块有 353 条发布行、**346 条有效压痕**，载荷 3/7/15/35/75/150/275/375 mN，与训练载荷 5/10/20/50/100/200/350 mN 错开。
- fused silica 有 **35 条有效压痕**，只作为跨材料机理的 OOD 失败测试。
- 因而**论文评分集合**为 **1,163 次压痕、5 个物理材料状态**；782 行绝不是 782 个独立材料。发布包按 `File_Path` 去重后实际含 **1,180 条物理路径记录**，其中还包括论文规则排除的记录，以及 E841 validation 表中4条只在该导出出现、未进入论文 `N=303` 评分集合的5 mN记录（`Test4/32/48/51.csv`）。三个训练钢的 validation CSV 基本重复训练记录，不是独立实验：E212 239/239、E426 242/242路径重复，E841除上述4条外均重复。
- 发布物是每次压痕的 Oliver–Pharr 派生表和原曲线文件名；`File_Path` 所指的原始载荷—位移曲线**没有随包发布**。

## 可核对 AI 实验

- 七个模型：Ridge、Random Forest、XGBoost、MLP 64-8-64、MLP 64×64、PCNN-FI、PCNN-DI；39 种训练设置 × 5 个种子（42–46）。
- 固定内部划分：782 条有效训练钢记录按 seed 42 随机 90/10，得到 703 train / 79 development；先划分再增强，训练行扩为 2,812。
- 第四钢从未进入拟合、预处理常数或模型设置选择。全部 346 条外测上，论文 MAPE：Ridge 3.65±0.09%、RF 10.19±2.21%、XGBoost 8.51±1.53%、PCNN-FI 3.66±0.27%、PCNN-DI 4.84±0.28%。
- 仅用第四钢 3–15 mN 的 190 次浅压痕，平滑模型的均值预测距 375 mN 参考硬度约 0.03–0.19 GPa；浅点 Nix–Gao 外推高估约 3.1 GPa。
- 留一钢外测揭示强边界：PCNN-DI 在软钢外推 MAPE 10.57±5.79%，但在比训练集更硬的 E841 上为 36.17±10.96%；fused silica 上所有模型失败，PCNN-DI MAPE 31.29±24.70%。
- 本包另用原始703行（无作者增强）做独立烟测：Ridge 的内部 development/external steel RMSE 为约 0.294/0.306 GPa、外测 MAPE 3.60%；RF 为 0.257/0.753 GPa、外测 MAPE 8.64%。该烟测只验证“内部排名在材料外测反转”，不冒充论文五种子结果。

## 划分与泄漏判断

1. 主要材料外测设计合格：第四钢是完整未见材料，载荷网格也错开；这是比随机行划分更有意义的泛化证据。
2. 内部 90/10 development 不是材料级留出。独立重建的 split manifest 显示 21 个“材料×载荷”组全部同时出现在 train 和 development，因此内部 R² 0.978–0.991 只能解释为同试块、同载荷插值。
3. 每个钢只有一个高载荷参考目标并在数百次压痕中重复；有效独立目标只有三个训练钢状态。增强没有增加材料状态，作者自身消融也显示对 PCNN-DI 的收益不清楚。
4. 第四钢仅一个试块，且浅压痕响应接近最硬训练钢 E841；不能据此外推到不同钢族、热处理、设备或实验室。
5. fused silica 的失败是诚实且重要的 OOD 证据；模型没有内置 OOD 警报。

## 实际交付

- `raw/Data-efficient_ISE_mitigation_ML.zip`：byte-identical 官方小型原件。
- `extracted/`：合法再分发的 CC BY 4.0 数据与 MIT 代码；官方 ZIP 中的 `.pyc` 仅保留在原 ZIP，未解出或执行。
- `derived/split_manifest_seed42.csv`：782 条有效训练钢记录的固定 703/79 划分。
- `derived/independent_smoke_results.csv`：独立无增强 Ridge/RF 烟测。
- `derived/audit_summary.json`：规模、哈希、重复身份、划分和风险审计。
- `audit_ise.py`：可重建全部派生审计；不执行作者代码。
