# AI × 机械增量复核（2026-12-03 23:42 批次）

## 建议纳入：P118（不新增数据集 ID）

**论文**：Yuli Niu et al., *Cross-View Time-Frequency Evidence for Interpretation-Guided Bearing Life Prediction*, *Machines* 14(12), 1423. DOI: `10.3390/machines14121423`。

- 出版方页面标记 **2026-12-01** 上线；版本记录同日给出 Version of Record PDF/XML。不能把 14(12) 的卷期日期替代实际上线日期。
- 本轮先由出版方/机构公开页发现并完成事实核验，随后才在当前交付树中查重；未发现题名或 DOI，建议使用下一编号 **P118**。
- 本条是“旧公开数据 + 2026-12-01 新 AI 论文”，不能把 XJTU-SY、PHM 2012 或 CWRU 写成 2026 新数据。

### 实际 AI 实验与可核对结果

论文使用冻结的 `Qwen2-VL-7B-Instruct`（4-bit、temperature 0）读取 STFT/CWT/GASF 三幅图，另以三个专属 CNN 编码器形成 384 维中心化跨视图残差，与 32 个手工特征及 CWT 描述量融合后交给 TCN 预测归一化剩余寿命；报告中的趋势类别只在训练期进入辅助一致性损失，报告文本和故障类别不作为寿命预测输入。

- **XJTU-SY**：15 个完整 run-to-failure 轴承；三种工况各 5 个。完整模型的轴承级 RMSE 为 `0.082 ± 0.004`，标签-only 为 `0.109 ± 0.006`，最强重训外部基线 TCN-Transformer 为 `0.111 ± 0.006`；五个训练随机种子。
- **PHM 2012/PRONOSTIA**：官方 6 个 learning bearing 和 11 个 official test bearing 保持原角色；寿命 RMSE 用后续 full-run extension，challenge score 在官方截断点计算。完整模型 RMSE `0.091 ± 0.004`、challenge score `0.471`，label-only 为 `0.118 ± 0.006`、`0.402`。
- **CWRU**：161 个记录文件（37 normal、124 fault），冻结 VLM 的 file-level 故障族准确率 `94.4%`、macro-F1 `0.953`；124 个故障文件的包络谱一致率 `84.7%`。该路径只作解释/核查，不参与寿命回归。
- 论文还重训 LSTM、Li–Ding–Sun CNN、MS-CNN、graph-RUL、hypergraph-RUL、Physics-EDV、TCN-Transformer 等，并给去部件消融、五种辅助权重、噪声鲁棒性与 24 轴承受控仿真。

### 原始数据、时间、规模与版本边界

| 数据 | 官方入口与时间边界 | 规模单位 | 本文用途 |
|---|---|---|---|
| XJTU-SY | 作者/机构数据页；论文访问日 2026-10-12；数据为历史发布，页面未给固定版本号或 DOI | 15 个 LDK UER204 run-to-failure 轴承；3 工况×5；25.6 kHz；每分钟一次 32,768 点双通道记录 | 寿命预测与报告核查 |
| PHM 2012 / PRONOSTIA | NASA PCoE/FEMTO Bearing 官方归档；论文访问日 2026-10-12；无版本号/DOI | 6 learning + 11 test 轴承；25.6 kHz；0.1 s 快照；三工况 | full-run 寿命预测；官方截断点 challenge score |
| CWRU | Case Western Reserve University Bearing Data Center；论文访问日 2026-10-12；无版本号/DOI | 本文使用 161 个记录文件，其中 124 fault；12 kHz，0–3 hp，三种缺陷直径 | 文件级冻结 VLM 故障族报告与包络谱核查 |

### 划分、实验单位与泄漏判断

- **XJTU-SY**：每折按实体轴承留出；每个工况各留 1 个 validation 和 1 个 test，轮换至 15 个轴承各测试一次。测试轴承的窗口不进入训练，解决最常见的相邻重叠窗口泄漏。
- **PHM 2012**：官方 11 个 test bearing 不参与训练，也不参与 `alpha` 选择。论文把 full-run extension 的 P1–P11 明确映射到 Bearing1_3…Bearing3_3；challenge score 仍在官方截断点计算。
- **CWRU**：评估单位是 161 个记录文件，不是 1024 点窗口；但这是冻结预训练 VLM 的直接读取实验，不能声称训练集层面的“未见 CWRU”，且无法排除 Qwen2-VL 预训练语料污染。
- 时间窗长度 1024、hop 512；同一轴承内部窗口高度相关，因此论文正确以轴承均值和 15/11 个轴承进行 Wilcoxon/自举，而不是把窗口当独立样本。
- PHM 的 full-run extension 与官方截断测试来自同一物理轴承；它使真实失效时间可见，适合离线评估，但不是仍然封存标签的竞赛测试。必须与 challenge 的原始 truncated test 明确区分。

### 许可与再分发

- 论文正文为 **CC BY**；本目录只转录 CC BY 论文中的逐轴承结果表及必要事实。
- Qwen2-VL-7B-Instruct 官方模型卡标记 **Apache-2.0**。
- XJTU-SY 官方页称公开、任何人可用于验证并要求引用；NASA PCoE 要求致谢并声明使用风险；CWRU 提供公开下载。三者公开页均未给出可核对的标准再分发许可证。
- 因此本批 **不镜像任何原始振动信号**，只保留官方入口和论文 CC BY 派生证据。公开可访问不等同于 CC BY/公共领域。

### 可复现性结论

论文公开完整预处理、架构、训练超参数、五个随机种子协议，以及 15+11 个测试轴承逐轴承 RMSE；这些足以核对聚合结果和划分单位。精确重训仍不完整：没有公开训练代码、模型权重、固定 split manifest、逐 seed 预测、Qwen 模型 revision，也未逐字公开完整 prompt（Appendix B 明说只给五块结构而不重现全文）。因此建议写成“**方法级可复现、逐值可核，未达到字节级复现**”。

## 同轮拒收/暂缓

1. **Geometry–Evidence Collaborative Selective Adaptation for Cross-Condition Open-Set Bearing Fault Diagnosis**, DOI `10.3390/machines14121441`：2026-12-02 early access 只有摘要页，完整 HTML/XML 尚未发布；摘要同时包含 CWRU 与 75 次 in-house cross-speed 结果，但当前无法核对 in-house 原始数据入口、许可、精确 split 和复现配置。暂缓，待 Version of Record 全文与 Data Availability 可读后再审。
2. **Temporal Degradation Learning for Bearing Condition Assessment in Induction Motors Using Multimodal Measurements**, DOI `10.3390/asi9120262`：有真实 CNN/TDL 实验，但 Data Availability 仅称“Data are included in the article; further inquiries…”；文章只有 20 条实验记录的描述和结果，没有可下载的原始 20 kHz 多模态记录，违反“可访问原始数据”硬门槛。
3. **ESTOGU v2**, DOI `10.5281/zenodo.18222578`：Zenodo 元数据公开但文件 embargo 到 2028-12-01，不满足当前可访问原始数据。

## 一手证据入口

- 论文与全文：<https://www.mdpi.com/2075-1702/14/12/1423>
- DOI：<https://doi.org/10.3390/machines14121423>
- 版本记录：<https://www.mdpi.com/2075-1702/14/12/1423/notes>
- XJTU-SY：<https://biaowang.tech/xjtu-sy-bearing-datasets/>
- NASA PCoE/FEMTO Bearing：<https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/>
- CWRU Bearing Data Center：<https://engineering.case.edu/bearingdatacenter>
- Qwen2-VL-7B-Instruct：<https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct>

