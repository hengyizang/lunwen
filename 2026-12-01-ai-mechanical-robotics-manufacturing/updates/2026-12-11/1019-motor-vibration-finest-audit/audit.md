# 2026-12-11 10:19 — 电机振动与精密装配基准审计

## 本轮结论

本轮未新增 papers.csv / datasets.csv 编号。检索到两项与目标高度相关的资源，但均未同时满足“原始数据可访问、版本可固定、许可可核验”的正式收录门槛；另有一项FINEST精密插入基准，论文实验充分、生成代码与文档可访问，但项目主页仍明确标注 Dataset Coming soon。为避免把代码可生成数据、论文摘要或托管平台元数据误写成可下载原始数据，本轮只提交审计，不修改核心索引。

## A. AI × 机电一体化：变转速三相感应电机同步振动数据

**论文**：Tuan M. Le, Duy T. Le, Long TonThat, Ke Wang, Hung V. Pham, et al., “Synchronized Vibration Data Collection for Fault Diagnosis of Induction Motors under Varying Rotating Speeds and Loading Conditions,” *Scientific Data* (2026).

- DOI：10.1038/s41597-026-08143-w
- 出版方记录：2026-09-14 Published；2026-03-23 Received；2026-08-12 Accepted。
- 官方论文：https://www.nature.com/articles/s41597-026-08143-w
- 论文明确报告：60 CSV、总计1.72 GB；每个文件含6个振动通道和数值故障标签；ADXL355两只三轴加速度计；Teensy 4.1采集，4 kHz。
- 工况：5个驱动频率（10、20、30、40、50 Hz）×两种负载（5 kg与空载）；健康、机械松动、水平不对中3 mm/5 mm、垂直不对中3 mm/5 mm六类物理情形。论文摘要称分类为12个标签，正式复现时需逐一核对12类标签编码与六种物理故障情形的映射，不能把二者混写。
- AI验证：Random Forest 99.79%、XGBoost 96.73%、MLP 92.96%准确率。
- 重要复现风险：摘要没有给出按完整原始记录、运行批次或电机状态分组的train/test split细节；高准确率不能自动解释为跨转速或跨负载泛化。若同一CSV内部切窗后随机拆分，结果可能因相邻窗相关性偏高。
- 数据访问状态：出版方摘要可核实文件数与总大小，但本轮无法从出版方页面解析出可用的原始数据托管URL、固定数据版本或独立数据许可。文章采用开放获取许可不自动证明原始数据文件可按同一许可再分发。
- 决定：暂不登记为正式D编号；待定位作者/机构数据存储页并核实数据文件、版本、license与split后再升级。

## B. AI × 机械：模块化机械传动系统振动基准

**论文**：“Benchmark Dataset of Vibrational Signals for Artificial Intelligence Applications in Mechanical Systems,” *Scientific Data* (2026).

- DOI：10.1038/s41597-026-07435-5
- 出版方首次上线：2026-09-14；收到2026-01-07；接受2026-05-11。
- 出版方：https://www.nature.com/articles/s41597-026-07435-5
- 数据存储关联DOI：10.5281/zenodo.18151812（本轮由DBLP数据工件记录检索到；Zenodo落地页未能成功打开，故不据此推断文件可下载或许可）。
- 规模：7,000条振动信号，来自模块化机械传动系统；涵盖齿轮、V带、滚子链等互联系统，健康与人工诱导故障。
- AI实验：统计特征上的经典无监督故障检测，以及深度学习autoencoder；论文报告聚类效果较低、异常标签对齐困难。这是有价值的“难基准”而非追求高准确率的数据集。
- 重要风险：同一机械系统的配置、故障传播及相邻工况可能导致随机信号级划分泄漏；评测应按物理配置、运行批次或故障诱导实例分组。
- 数据规模单位：信号条数，不等于独立机器、独立故障事件或独立运行。
- 许可/文件清单：本轮无法核实Zenodo版本、文件列表、文件字节数及license。
- 决定：暂不正式收录；等待Zenodo API/landing可用后确认元数据和原始文件。

## C. AI × 机器人 / 智能制造：FINEST精密插入基准

**论文**：Pengwei Zhang et al., “FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback.”

- arXiv：2612.04960 v1，首次提交2026-12-03 04:27 UTC。
- 论文：https://arxiv.org/abs/2612.04960
- 作者项目页：https://awilekong.github.io/FINEST-Paper/
- 文档：https://awilekong.github.io/FINEST/
- DOI：arXiv记录所列10.48550/arXiv.2612.04960为arXiv发行DOI；本轮未发现独立期刊/会议正式DOI。

### 数据与任务
- 10项任务：五种截面peg-in-hole、USB-A、Type-C、两针充电器插入、齿轮啮合、peg-gear装配。
- 官方项目页报告7,500条成功轨迹、5,032,287个trajectory steps。
- 轨迹按任务：五项peg-in-hole各1,000；其余五项各500。
- 变量包括位置、姿态、摩擦、插入间隙和目标位姿观测扰动；peg-in-hole单边间隙0.01–2.0 mm。
- 观测包括global/wrist RGB、末端位姿及可选六轴腕部力/力矩；策略动作50 Hz，笛卡尔控制器500 Hz。
- 论文描述仿真RL专家生成的direct与exploratory轨迹；保留成功轨迹，其中可包含探测、修正、退出和重试。

### 实际AI实验
- 五类策略：ACT、Diffusion Policy、π0.5、ViTacFormer、Reactive Diffusion Policy。
- 每个任务/演示模式100条示范；3个训练seed；每个seed 100次评估rollout。
- 十任务宏平均成功率：direct 10.3–15.5%，exploratory 68.1–77.7%。
- ACT peg-gear消融：direct/no F/T 12.7%，direct/F/T 21.3%，exploratory/no F/T 54.3%，exploratory/F/T 63.0%。
- 探索示范+F/T使tail mean contact force降低25.5%、torque降低48.4%（相对direct/no-F/T设置）。
- 真机Flexiv Rizon 4S三任务、每条件每任务20次：direct/no-F/T平均16.7%，exploratory+F/T 66.7%。
- 论文的10任务模拟结果与真机三任务结果应分开报告；真机另采示范，不能将模拟轨迹与真实演示数据混作同一数据集。

### 关键准入限制
- 作者项目页目前明确显示“Dataset Coming soon”；尽管7,500条轨迹规模、AI实验和代码/文档已公开，原始示范数据包尚未公开可下载。
- 当前官方文档支持用户自行生成RL专家和示范，但“能运行生成器”不等于论文所用固定7,500轨迹已发布。
- 许可：本轮未核实可适用于论文固定轨迹数据的独立数据许可。
- 决定：不新增正式论文/数据集编号；列入高优先级候选，待数据实际发布和许可确认。

## D. 其他候选：金属增材制造过程—性能整理数据

Mendeley Data：
https://data.mendeley.com/datasets/p724gncswg/1
DOI 10.17632/p724gncswg.1，Version 1，2026-09-03，CC BY 4.0。整理异质公开研究中的材料、工艺参数、构建方向、孔隙率、表面状态及拉伸/疲劳等性能，并保留来源溯源；部分文献记录由LLM辅助抽取和审计。
该资源对AI辅助最小化材料测试很有价值，但当前数据描述是数据产品用途说明，没有找到与此数据版本一一对应、可核验的模型训练/测试基准结果。因此不满足主清单“每条必须有实际AI实验”的准入条件；仅作为待配对论文的数据候选。

## 本轮交付边界

- 不分配P/D编号，不改papers.csv、datasets.csv或README。
- 未下载任何原始数据包；没有提取、清洗或计算SHA-256。
- 未声称已完成Exa专用接口检索；本轮使用公开网页检索、出版方页面、作者官方项目页和数据托管索引。
- 未实际启动多个独立子智能体；四方向由同一检索流程独立排查。
- 后续升级条件：原始数据链接可访问、版本/文件清单可固定、许可可核验，并且论文实际AI评估协议足以复现。
