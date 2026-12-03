# AI × 机电一体化增量检索报告（0557）

- 检索日期：2026-12-04（上海日期）
- 结论：**主清单合格新增 0 项；实质修正 0 项。**
- 原因：本轮最新、最接近门槛的候选均在“官方原始数据当前可访问”或“数据与已发表 AI 实验可核对地闭环”处失败。没有把 GitHub 当作选题或事实来源，也没有把未来解禁日当作发布日期。
- 原始数据再分发：0 个。唯一最新官方数据候选仍处于 embargo，文件清单为空；另外两个候选只有作者 GitHub/Baidu 入口，依照本项目证据规则不下载、不转存、不计算伪造的文件校验和。

## 1. 最新候选：MONOCAB Wheel Flat Data Set（延期，不入主清单）

### 官方数据记录

- 数据记录：[Zenodo 23040506](https://zenodo.org/records/23040506)，版本 DOI [10.5281/zenodo.23040506](https://doi.org/10.5281/zenodo.23040506)。
- 实际首次公开：Zenodo `publication_date=2026-12-02`，`created=2026-12-02T12:40:11Z`；核验时记录修订时间为 `2026-12-03T19:26:22Z`。
- 归属：Alexander Löwen（Paderborn University, Chair of Dynamics and Mechatronics）、Raphael Hanselle（Ostwestfalen-Lippe University of Applied Sciences and Arts, Institute for Energy Research）。
- 许可：CC BY 4.0。
- 数据描述：真实 MONOCAB 测量与多体仿真；四类为 healthy、front-wheel flat、rear-wheel flat、front+rear flats；仿真扁疤名义长度 10/20/30/35 mm。通道包括三轴加速度（m/s²）和前/后驱动转矩（Nm），长表按时间点和通道存储；`id_sys` 将测量运行与相应仿真连接。
- **硬阻断**：记录为 `access_right=embargoed`，解禁日 `2026-12-16`；核验时 `files=[]`，文件 API 返回 403。因而当前无法核验行数、字节数、文件级校验和、实际 run 数或官方 split。

### 关联 AI 实验及“不闭环”问题

- 出版方论文：[Multilevel fault diagnostics for railway applications using limited historical data](https://doi.org/10.36001/phmap.2025.v5i1.4449)，PHM Asia-Pacific 2025。
- 论文中的 MONOCAB 实验是四次物理测量 M01–M04；内部/外部传感信号采样率分别为 2 kHz/5 kHz。它从 10 s 段的 10–40 Hz 幅值提取方差、标准差、极差、四分位距，训练 one-class SVM 检测 trim-mass stabilization 是否失活；四个测量案例均报告 precision ≥80%、recall ≥90%。
- **关键不一致**：论文实验标签是稳定系统 active/inactive，Zenodo 2026-12-02 数据描述的标签却是四类轮扁疤；Zenodo 记录未给论文关联标识，论文也早于这份记录且未声明该 wheel-flat 文件集。因此不能把论文指标直接归给这份新数据。
- split/泄漏风险：论文以 M01–M04 测量案例呈现结果，但当前无法从 embargo 数据验证 train/test 的 run 级隔离。Zenodo 说明健康仿真和故障仿真共享同一测量 `id_sys` 及测得的转矩输入；未来若随机按时间行/窗口切分，会把同一物理运行及其派生仿真分到不同集合，形成严重组泄漏。合格 split 必须按 `id_sys`（最好再按测量日/物理运行）分组，并避免同一 measured torque profile 跨集合。
- 复现判定：现阶段不合格。待 2026-12-16 后应重新抓取官方文件，核对文件数、总字节、CSV 行数、每类 `id`/`id_sys` 数、采样间隔、文件校验和；并另寻直接使用 wheel-flat 数据的论文/预印本及可执行训练配置。

## 2. Hydraulic Actuator Condition Monitoring Dataset（延期，不入主清单）

- 出版方论文：[A Hydraulic Actuator Condition Monitoring Dataset for Machine Learning](https://doi.org/10.36001/ijphm.2026.v17i1.4337)，International Journal of Prognostics and Health Management，2026-02-28。
- 物理单位与规模：六个工业液压执行器，工况覆盖 baseline、gear damage、seal damage；论文表中六个 actuator 的 case 数依次为 104、105、101、105、106、77，共 **598 cases**。
- AI 证据：论文包含 CNN 状态分类，并设计留出 actuator / 留出 fault-type 的泛化实验；作者明确显示最严格的未见故障类型测试泛化失败，属于有价值的负结果。
- **硬阻断**：论文指向的数据与代码入口是 Virginia Tech NSI 的 GitHub；未找到出版方/机构数据仓的版本 DOI、稳定原始文件、官方许可或可核验 split manifest。按本项目规则，GitHub 不能成为选题或事实来源，所以不能把 598 cases 的论文描述替代为“可访问原始数据”。
- 泄漏风险：六台 actuator 与损伤类型高度耦合；随机 case/window 切分会把同一执行器特征泄漏到测试集。只有按 actuator 身份完全留出、并显式报告 fault-type 留出，才是可信外推。
- 复现判定：论文可核验 AI 任务，但数据发布链不合格；等待机构数据仓/DOI 版本后再评估。

## 3. GD-HDD harmonic-drive dataset（延期，不入主清单）

- 出版方论文：[Artificial Intelligence for Fault Diagnosis in Harmonic Drives of Industrial Robots: A Comprehensive Real-World Dataset and a Review](https://doi.org/10.1109/TMECH.2026.3699839)，IEEE/ASME Transactions on Mechatronics，Early Access 实际发布日期 **2026-06-25**。
- 物理实验与任务：工业机器人 harmonic drive 的真实故障诊断；同步振动、伺服及计量信号；12 个 operating conditions，覆盖 7 个常见故障、3 个双复合故障和 1 个三复合故障。论文提供 AI fault-classification / generalization 实验框架。
- 时间处理：只采用 IEEE Early Access 日期 2026-06-25；不把未来卷期/期号日期当作首次发布日期。
- **硬阻断**：原始数据/元数据只定位到作者 GitHub 和 Baidu 入口；CC BY-NC 4.0 声明也仅出现在该 GitHub 发布页。未发现出版方或机构数据仓版本、数据 DOI、稳定文件规模/校验和或官方 split。因此不满足本项目的原始数据与许可证据门槛。
- 泄漏风险：一个物理 drive/run 在多 operating conditions 与多传感模态中产生相关样本；若按窗口随机切分，故障实例、运行轨迹和同步模态都可能跨集合。应按 physical drive + fault instance + acquisition run 分组，再做工况外推。
- 复现判定：论文 DOI/早期发布日期/实验任务可核验；数据版本、规模、许可和 split 不能从允许的来源闭环，延期。

## 4. 公开来源发现后核重（不新增）

| 公开候选 | 官方证据与本轮核验 | 核重结果 |
|---|---|---|
| Multi-Sensor Condition-Monitoring Dataset of a Brushed DC Servo Motor | Data in Brief DOI [10.1016/j.dib.2026.113451](https://doi.org/10.1016/j.dib.2026.113451)，online 2026-11-19；Mendeley Data v13（2026-10-12），CC BY 4.0；98 condition×speed points、385 files、约 8.25 GB | 公开来源发现后才对既有交付核重，已为核心条目 **D67**，不重复 |
| Multi-Block Wire Drawing Process Dataset | 官方 Zenodo [10.5281/zenodo.21526135](https://doi.org/10.5281/zenodo.21526135)，2026-07-24，47,706 records，CC BY 4.0，含数据与脚本 | 已为核心条目 **D46**，不重复 |

## 5. 本轮审计结论

1. 不建议向主清单写入任何条目，也不建议更新核心索引。
2. 最高优先级回访点是 MONOCAB 的 **2026-12-16 解禁后**核验，但“解禁”仍不自动等于合格：必须找到直接对应 wheel-flat 数据的 AI 论文/实验，或亲自运行可复现 baseline，并按 `id_sys` 做组级留出。
3. Hydraulic actuator 与 GD-HDD 两项应等待作者把数据发布到出版方/机构仓并提供明确版本、许可、文件清单与 split；在此之前不以 GitHub 内容补齐事实字段。

## 6. 本地审计材料（未改主仓）

- `raw/zenodo_23040506.json`：Zenodo 官方 API 元数据快照；其中 `files=[]`，所以无数据文件校验和可计算。
- `raw/monocab_paper.pdf` / `raw/monocab_paper.txt`：出版方公开论文及仅供核验的文本抽取。
- `raw/*.json`：Zenodo 最新记录检索响应，仅用于候选筛选，不作为主清单事实替代品。

