# AI×机械增量审计（2026-12-04 上海日期）

本文件仅记录独立检索与核验结论；未修改主仓库。候选从出版方/机构公开页发现，候选确定后才用 GitHub/本地交付物核重与核验数据发布状态。

## 1. 建议纳入：Data-Driven Predictive Maintenance for Industry 4.0

- 论文：Alisher Yelseitov, Zhalgas Bolatbayev, Berdakh Abibullaev, Arash Farnam, Tohid Alizadeh, *Data-Driven Predictive Maintenance for Industry 4.0: Combining Node-RED, MQTT, and Ensemble Learning for Fault and Pressure Monitoring*，Machines 14(12), 1427。
- DOI：https://doi.org/10.3390/machines14121427
- 实际首次公开：Version of Record PDF 于 2026-12-01 14:40 CET 上传；更新版 HTML/PDF 于 2026-12-02。期号为 2026，不存在未来期号误判。
- 论文许可：CC BY 4.0。数据/代码仓库许可：**未选择许可证，作者明确要求复用前联系**；因此只列官方入口，不复制、清洗或再分发数据。
- 实验对象：Festo MPS 500 Handling Station，Siemens CPU 314C-2 PN/DP；三只接近传感器产生四个方向段的行程时间；压力人工设为 3.5/4/5/6 bar，机械阻力故障人为施加。
- 原始/训练数据：四段分别为 `forward_AC` 424、`forward_CB` 422（修订分析；原始训练 CSV 为 424，含 2 个重复/无法匹配原始记录的行）、`backward_CA` 421、`backward_BC` 421 条；每条含压力 bar、时间 ms、二元故障标签。每段最多可恢复 16 个 recording runs（4 压力×4 故障组合），无采集日期/会话标识。
- AI 任务：故障二分类（Time+Pressure）与压力回归（Time only）；Random Forest、Gradient Boosting，并比较 Logistic/Ridge、Decision Tree、SVM/SVR、单隐层 16 单元 MLP、dummy/mean predictor。
- 主协议：85/15 随机行划分（seed 42），训练内 5-fold grid search；更可靠的补充协议为 3 outer folds × 3 repeats 的 run-wise nested CV，内层 3-fold，seed 407，保证整次 recording run 不跨训练/测试。
- 主要证据：随机行 RF 准确率 93.5/89.4/94.1/92.6%；run-wise RF 为 90.9/62.5/86.4/89.2%。压力回归 run-wise RF RMSE 为 0.66/0.55/0.73/0.31 bar，mean predictor 0.86/0.86/0.87/0.87 bar。`forward_CB` 从随机行 89.2% 降至分组 62.1%，显示同一 run 跨划分会明显高估。
- 泄漏/外推风险：随机行协议把同一 recording run 的相似行分到两侧；压力与故障比例相关，Pressure 也可充当 block proxy；单机架、人工单一故障强度，不能声称跨设备；无采集日期；dashboard 仅模拟遥测且 MQTT 主题不一致；无真正 end-to-end latency。
- 复现：论文明确链接作者发布页；最新核验提交 `97f51919ee7f34538ee53502cb638747b2ffe94b`（2026-11-27）。修订目录含输入快照、锁定划分、outer split manifest、逐折指标、逐样本预测、运行 manifest 与警告日志。原始 notebook 仍含 `forward_CB` 424 行，而修订分析使用清理后的 422 行，复现应锁定修订目录而非旧 notebook。
- 官方来源：
  - 论文全文：https://www.mdpi.com/2075-1702/14/12/1427
  - 版本记录：https://www.mdpi.com/2075-1702/14/12/1427/notes
  - 作者数据/代码入口（由论文 Data Availability 指定）：https://github.com/zhalgasbolatbayev/Data-Driven-Predictive-Maintenance-for-Industry-4.0
- 建议标注：**P 纳入；D 仅列官方入口、license=none/contact authors、不可再分发。**

## 2. 建议纳入（P-only）：KPGNet

- 论文：Muhammad Tahir, Hongfeng Li, Ghulam Murtaza, Wajid Khan, Xizhen Huang, Seif Al Bustanji, Ievgen Zaitsev, *KPGNet: knowledge-guided semantic projection network for cross-speed bearing fault diagnosis*。
- DOI：https://doi.org/10.1186/s13634-026-01386-0
- 首次公开：2026-12-02，Article in Press；Received 2026-08-13，Accepted 2026-11-21。不能把后续正式卷期当发布日期。
- 许可：文章 CC BY-NC-ND 4.0；HUST/CWRU 原始数据页未给出可核对的数据许可证，故不再分发原始信号。
- 模型/任务：自适应小波并行特征提取器 + GCN 类语义图 + 类别特定投影；分类、对比、正交、对角分数联合损失。对比 WDCNN、AGNCN、QCNN、IQNRNN。
- 数据：HUST（25.6 kHz，每记录 262,144 点，约 10.2 s；5 类用于本文；11 工况）与 CWRU（本文用 12 kHz、2 HP、1730/1750/1772/1797 RPM；4 类）。原始信号切成不重叠 1024 点窗并逐窗 z-score。
- 留出：每个任务训练速度与测试速度互斥；HUST HT0–HT5、CWRU CT0–CT5 共 12 个 cross-speed/cross-condition 任务。目标速度不参与训练、checkpoint、early stopping。
- 风险：源域训练/验证是 80/20 **window-level** 随机划分，论文承认同一 recording 的窗可同时进入两侧；HUST 维护者说明同一故障状态的不同速度来自同一只 bearing，故这是同一轴承/同一台架跨速度，不是跨轴承/跨设备泛化。按速度留出降低目标泄漏，但 checkpoint 仍受同记录窗口相关性影响。
- 结果：HUST 六任务平均 98.12%，CWRU 98.45%；5 dB 分别 92.73%、93.13%。GCN→MLP 降至 94.20/95.40%，共享投影 93.90/95.20%，简单编码器 92.80/94.10%。十个 clean seeds 为 0–9。
- 复现：Adam 1e-3、batch 128、100 epochs、每 30 epochs lr×0.5、early stopping patience 40/min improvement 1e-4；PyTorch、Kaggle T4。Supplement 给出 clean 十次运行数字、消融、图结构与统计表，但未给代码、固定窗清单、预测或实验日志；supplement 明示“source predictions and experimental logs were not supplied”。只能算部分数值复现。
- 官方来源：
  - Springer 论文页：https://link.springer.com/article/10.1186/s13634-026-01386-0
  - Springer supplement：https://static-content.springer.com/esm/art%3A10.1186%2Fs13634-026-01386-0/MediaObjects/13634_2026_1386_MOESM1_ESM.docx
  - CWRU 机构数据页：https://engineering.case.edu/bearingdatacenter/download-data-file
  - HUST 作者发布页（论文 Data Availability 指定）：https://github.com/CHAOZHAO-1/HUSTbearing-dataset
- 本地仅作核验的出版方文件：`kpgnet.pdf` SHA-256 `d81dbc2f8eaef6f070b91eb06d8a8c0d35229ef73de8ca11ced2c7330fc7c378`；`kpgnet_supp.docx` SHA-256 `645ec4870de570c4c7977491d61e8953371fd173d6a993daafff8f51c04b3864`。
- 建议标注：**P 纳入；不新建 D。**

## 3. 排除：rock UCS PGML（存在目标泄漏）

- 论文：Ze Ding, Xiaocheng Huang, Yuanqiang Chen, *Integrating Physical Constraints into Machine Learning for Rock UCS Prediction: A Physics-Guided Approach*。
- DOI：https://doi.org/10.32604/rimni.2026.085914
- 实际首次公开：页面标注 `Issue published 04 December 2026`；引用元数据写 2027, 43(2)，应记录为 2026-12-04 首次在线，不把 2027 卷期误当发布日期。
- 数据/实验：TC304 304 dB 公开库共 4,025 条，筛出 1,409 条训练 UCS 回归；另有 36 个现场岩样仅按请求提供。PGML 对比 EMP 与 MLPNN；80/20 分层随机划分、5-fold CV、50 个随机种子；摘要报告优化模型 RMSE 16.562 MPa、MAE 9.829 MPa、R² 0.931、a20 83.63%。论文 CC BY-NC-SA 4.0；原数据库许可未在论文中给出。
- 致命问题：优化模型对每个样本计算每条经验式与真实 UCS `y_i` 的误差，再取 `argmin_k (s_k(x_i)-y_i)^2` 选择该样本的“最佳”物理基线。该选择在预测时需要真实标签；论文又把此选择用于最终预测/验证，因此验证目标泄漏，不能作为可核对的泛化证据。
- 次要问题：未公开训练代码、固定划分/样本 ID；公共库筛选 4,025→1,409 的可执行规则不足；80/20 与 5-fold/“independent validation set”表述不够清晰；36 样本工程验证不公开。
- 官方来源：https://www.techscience.com/rimni/v43n2/70323/html
- 结论：**主清单排除；可在排除日志保留“标签驱动公式选择导致目标泄漏”。**

## 4. 排除为本轮增量：bi-level Pareto feature selection

- DOI：https://doi.org/10.1016/j.rineng.2026.112528
- Elsevier 当前页显示 2026-12 最终条目，但 Journal Pre-proof 至少在约三个月前已经公开，故不是 12 月 3–4 日首次公开；只属于排版/Version-of-Record 更新。
- 论文有实际 AI 实验：HUST、XJTU、CWRU 三个公开故障数据集，五类分类器，摘要称 15 个 dataset-classifier 组合 clean mean 98.1%，RF 在 0 dB 上三库均 >94%。
- 不纳入原因：窗口/样本级随机划分（HUST 1606/642/965、XJTU 2632/1053/1580、CWRU 2331/932/1399），未证明按原始 recording/specimen/condition 分组，存在强相关窗口泄漏风险；无公开代码、固定划分或预测；Data Availability 仅写数据按请求提供，尽管所用基准本身公开；非本轮首次公开。
- 出版方来源：https://www.sciencedirect.com/science/article/pii/S2590123026035449

## 核重

- 本地主目录中未检出上述四个 DOI/标题；检索只用于候选确定后的交付核重。
- 已确认重复并排除：`10.3390/pr14233921`（P113）、`10.3390/machines14121429`（P105）、`10.3390/machines14121445`（P114）。
