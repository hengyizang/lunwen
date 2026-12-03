# AI × 机械增量检索报告（2026-12-04 05:57 上海截点后）

## 结论

- **本轮硬门槛合格新增：0。**
- **实质修正：0。**
- 在公开论文全文、出版方页面、作者/机构页及数据官方页完成候选发现和事实核验后，才用本地交付清单核重。未把 GitHub 或本地材料作为选题、实验事实或版本事实来源。
- 截点后对 Zenodo 最新记录页/API 做了即时扫描；保存的官方返回快照为 `zenodo_latest.json`。首屏记录覆盖 UTC 2026-12-03 21:54:57–21:59:39（上海 05:54:57–05:59:39），未出现同时满足机械主题、实际 AI 实验、开放原始数据、许可和可复现划分的新增记录。
- 因没有新的合格主条目，本轮没有重复下载或再分发已交付数据，也没有修改主仓。

## 公开一手源发现后核重：已交付，不重复

| 候选 | 一手源核验到的闭环 | 核重结果 |
|---|---|---|
| [Phononic crystal datasets v2](https://zenodo.org/records/24400464)，DOI `10.5281/zenodo.24400464` | 2026-11-20 v2，CC BY 4.0；12,005 条 factorial-grid、1,100 条集中 off-grid、1,000 条独立 off-grid。v2 重算标签：网格 527/12,005 行、首个 off-grid 569/1,100 行的 gap count 相较 v1 改变；旧预印本 DOI `10.5281/zenodo.23087026` 的 80/10/10、XGBoost/RF/LSTM/GRU/Transformer/MLP 成绩仍基于 v1，不能冒充 v2 成绩。 | 已交付为 **D76/P71**，且已有 v2 独立实验和版本错配审计；不重复。 |
| [22MnB5 热冲压硬度 OFAT 数据](https://data.mendeley.com/datasets/76gyw5fkrt/1)，DOI `10.17632/76gyw5fkrt.1` | 2026-12-02 v1，CC BY 4.0；页面声称 23 条实验记录、93 条扩增记录及 nested 5-fold XGBoost，但公开包实际仅一个 12,212-byte `database.xlsx`，无声明的 Python 代码/固定折。随机按行划分会把插值/重复近邻跨折。 | 已交付为 **D80**；既有审计已确认实包 88 行、40 个唯一五元组、前后 44 行完全重复，并报告按参数分组后性能大幅下降；不重复。 |
| [Milling-entry force and vibration recordings](https://data.mendeley.com/datasets/y93db8mvhm/1)，DOI `10.17632/y93db8mvhm.1` | 2026-12-02 v1；54 条真实记录，每条 1,440 时刻 × 6 通道、12 kHz；七类模型、录音级外层留一进给组、35,316 条逐记录决策；数据 CC BY 4.0、作者代码 MIT。 | 已交付为 **D81**；完整 3,143,534-byte 包和 22,783-byte 索引、SHA-256、逐决策复算均已审计；不重复。 |
| [Lateral-torsional buckling of composite beams](https://data.mendeley.com/datasets/27xts4ddtx/1)，DOI `10.17632/27xts4ddtx.1` | 2026-12-01 v1；10,000 个合成薄壁复合梁、五类 ML、泄漏消融及 10 根旧文献实体梁盲测，CC BY 4.0。 | 已交付为 **D45** 并完成公式循环、铺层组重叠和分组留出修正；不重复。 |
| [CFD-informed wavy-channel surrogate v7](https://data.mendeley.com/datasets/5b5n3cg32n/7)，DOI `10.17632/5b5n3cg32n.7` | 4,608 个 CFD 样本、18 几何 × 256 工况，固定 split、RF 训练脚本和结果文件，CC BY 4.0；论文 DOI `10.1016/j.aitf.2026.100051`。 | 已交付为 **D108/P95**；不重复。 |

## 暂缓/排除候选

### 1. Digital Machining Database for Machine Learning

- 论文：[Elsevier / Manufacturing Letters](https://doi.org/10.1016/j.mfglet.2026.07.065)，DOI `10.1016/j.mfglet.2026.07.065`；卷期显示 Volume 49 Supplement、October 2026，但不把卷期月份当作数据首次发布日期。
- 一手页说明数据库由确定性时域/频域铣削仿真组成，每个数据集含数百个主轴转速–轴向切深组合及位移、速度、加速度、切削力和稳定边界。
- **不合格原因：**公开论文摘要和可访问正文信息只说明数据库“用于”训练、验证和 benchmark，没有在该数据库上报告实际已执行的 AI 模型、固定 split 和评估成绩。数据库托管入口指向 Kaggle，亦未找到作者/机构侧的版本化许可清单。故不以“可用于 ML”代替实际 AI 实验。

### 2. Longitudinal turning roughness / dimensional-error multivariate time series

- 论文 DOI [`10.1016/j.dib.2026.113325`](https://doi.org/10.1016/j.dib.2026.113325)，在线 2026-10-09；官方数据 DOI [`10.25835/9xffqwnc`](https://doi.org/10.25835/9xffqwnc)，首次可用 2026-06-01。
- 453 次纵向车削过程，HDF5 约 982.2 MB；官方数据页标注 CC BY 3.0。
- **不合格原因：**Data in Brief 明示无 related research article，仅称数据支持 ML；没有可核对的模型、任务、split 或指标。
- **建议的泄漏边界：**若后续出现论文，必须按切削过程/工件/材料批次分组，不能把同一次切削的相邻时间行随机拆分。

### 3. Brushed DC servo motor multi-sensor condition monitoring

- 数据论文 DOI [`10.1016/j.dib.2026.113451`](https://doi.org/10.1016/j.dib.2026.113451)，在线 2026-11-19；Mendeley v12 DOI [`10.17632/g28trvywnx.12`](https://doi.org/10.17632/g28trvywnx.12)，2026-10-09，CC BY 4.0。
- 386 个原始文件、98 个工况点、四种模态、四类状态并区分是否反转；单台电机、每工况一次、无外载。
- **不合格原因：**发布包/数据论文没有在这批新采数据上报告实际 AI baseline；旧研究使用相同装置不能替代对当前发布版本的实验。
- **泄漏/外推风险：**应按完整工况/采集 session 留出，并单列 leave-speed / leave-condition；随机窗口划分会泄漏同一录音。

### 4. Physics-informed DeepONet for unseen motor housings

- 出版方论文 DOI [`10.1016/j.ymssp.2026.115102`](https://doi.org/10.1016/j.ymssp.2026.115102)，页面日期 2026-12-01；不把未来卷期当作首次公开日。
- 实际实验闭环存在：PI-DeepONet、COMSOL 动态响应、未见电机壳几何评估，论文报告平均 MAPE 3.32%。
- **不合格原因：**没有找到出版方、作者或机构提供的可访问原始数据、split manifest 或版本化数据发布页；因此无法核对 unseen-geometry 的实验单位和重现留出。

### 5. Cold-formed steel sigma / lipped-channel beams v1.3–v1.4

- Zenodo v1.3 DOI [`10.5281/zenodo.23685592`](https://doi.org/10.5281/zenodo.23685592)，2026-10-27；最新检索到 v1.4 页面为 [`10.5281/zenodo.23725981`](https://doi.org/10.5281/zenodo.23725981)，2026-10-28。
- 元数据宣称 96 个四实验室试件、3,875 个非线性壳 FE 分析、15 个线弹性/特征值分析；v1.2 加入 active learning 的 400 个非线性分析，v1.3 加入按整截面留出的 screened ML fits 和外部 slotted-web 数据测试；数据 CC BY 4.0、代码 MIT。
- **不合格原因：**当前记录明确为 restricted，公开页仅能看到约 13.4 kB 元数据，原始输入 deck、结果、代码和 split 无法匿名访问；大 ODB 仅“向作者索取”。许可声明不等于可访问原始数据。

### 6. Phononic v2 作为“新论文成绩”的版本陷阱

- v2 README 明示 v1 不应再用；v2 将 grid gap-positive 从 1,630 改为 1,542，首个 off-grid 从 414 改为 680，并新增独立 1,000 条 off-grid。
- 当前公开预印本 PDF 仍报告 v1 的 13.6% / 37.6% gap prevalence、80/10/10 随机折、测试 F1 0.988，以及基于 v1 的 MAE/R²；这些数值不能归给 v2。
- 本地核重确认既有 D76 已把这点作为版本修正处理，并另做 v2 实验；因此本轮既不新增也不重复修正。

## 时间、规模、split 与可复现性核查要点

- **首次公开与卷期分离：**Motor-housing 论文以出版方 2026-12-01 页面日期为准；turning 数据以 2026-06-01 数据首发和 2026-10-09 论文上线分别记录；DC motor 数据以 v12 的 2026-10-09 和论文 2026-11-19 分别记录。
- **实验单位：**时间序列按 recording/cut/session 留出；结构代理模型按完整几何/截面族留出；材料工艺扩增按原始试验来源与插值族分组，不能按行随机切分。
- **许可和覆盖：**本轮唯一可合法再分发且同时有完整 AI 证据的小型新候选均已存在于核心清单；为保护同日先前批次，不复制其原始文件。其余候选只保留官方入口。
- **复现缺口：**Digital Machining、turning、DC motor 缺在当前版本上的已执行 AI benchmark；PI-DeepONet 缺公开原始数据/split；cold-formed steel 缺匿名文件访问。

## 交付建议

本轮不应创建新的主清单条目。下一轮优先监测：

1. `10.17632/76gyw5fkrt` 是否发布 v2，修复实包行数/重复、补齐 Python 代码并提供按原始研究分组的 nested CV；
2. `10.1016/j.ymssp.2026.115102` 作者/机构是否放出 motor-housing COMSOL 样本和 geometry-held-out manifest；
3. `10.5281/zenodo.21836310` 是否出现 phononic v3 或与 v2 标签一致的新预印本/论文；
4. cold-formed steel Zenodo 是否解除文件限制，或正式论文给出可公开复核的 whole-section-held-out 结果。
