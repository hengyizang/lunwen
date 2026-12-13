# 2026-12-13 09:19 — HUMANO 与制造业工人多模态活动识别

## 本轮准入结论

- **P271 / D482：** A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition。满足实际AI实验、可访问原始数据和明确CC BY 4.0数据许可。
- **P272 / D483：** HUMANO: A Large-Scale Benchmark for Generalist Humanoid Loco-Manipulation。满足实际AI基准实验、公开数据托管和Apache-2.0数据集许可。
- 候选但不进入主清单：电池循环生产数字孪生数据描述（10,000模拟场景，但该Data Descriptor未报告可核对的AI模型训练/测试实验）；CFRP混合增材制造AI readiness研究（做了分类实验，但原始机器遥测因法律/商业原因不公开）；曲轴生产线DES+RF论文（150模拟情景、RF回归，但本轮未找到作者/机构正式公开原始情景数据入口）。

## P271 / D482 — Worker Activity Recognition

### 身份与日期
- 论文：Andrea Sbaragli, Matteo Nardello, “A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition”
- Sensors 2026, 26(20), 6665
- DOI: https://doi.org/10.3390/s26206665
- 出版方首次发表：2026-10-21
- 原始数据：Zenodo v1，2026-10-09发布；DOI https://doi.org/10.5281/zenodo.23266446
- 论文和数据日期分开记录，数据早于论文12天。
- 论文/数据均标CC BY 4.0（数据许可以Zenodo记录为准）。

### 原始数据与规模
一个ZIP：WAR_Dataset.zip，Zenodo页面列出82.9 MB、MD5 583700a349432d6e9a311bdac5c72ac4；Zenodo页面统计区域另显示data volume 1.9 GB，口径未解释，故按实际文件表列出的82.9 MB作为单文件下载量，1.9 GB只记为平台统计，不能混用。
- RMS Gross WAR：814,065个RTLS定位样本；8种生产布局/人员配置，每种重复两次；超过40名工人。6个UWB anchors，工人tag 10Hz，工位tag 1Hz，标签来自摄像录像人工标注。
- Assembly Fine WAR：约7小时、超过100万条传感器样本、50次完整泵装配循环、3名工人；两枚IMU（加速度/姿态等，52Hz）+ RFID智能手套（10Hz）。5类活动：P/D、Hex、Jack、Phillips、Manual。
- 两套数据来自独立实验活动，不应混作同一连续采集集。

### 实际AI实验
Gross WAR：一层LSTM（hidden 256、278,536参数；128样本窗口、stride 1）与Random Forest及Industrial DBSCAN比较。总micro-F1：DBSCAN 87%、LSTM 86%、RF 82%；作者因Storage类应用价值选择LSTM baseline（Storage F1 92%，DBSCAN 64%）。Travel最难，F1为LSTM 48%、DBSCAN 52%、RF 29%。
Fine WAR：Transformer、1D ResNet、1D SqueezeNet比较。SqueezeNet 360,325参数，测试macro-F1 85.2%；ResNet 84.3%；Transformer 82.0%。Manual类F1分别SqueezeNet 73.5%、ResNet 69.4%、Transformer 65.9%。
训练细节：Adam；gross seed=1、300 epochs；fine seed=42、最多300 epochs、validation macro-F1 30 epochs无改善则early stop。输入归一化统计仅由训练集拟合。

### 划分与泄漏风险
Gross 70/15/15，按recording day + setup分组；两组例外在不同subset之间按operator拆分，但同一operator在相应day/setup组合中不会跨subset。split表GrossSplit.xlsx随数据包提供。滑窗特征在分割之后生成。该划分仍不是完全跨布局/跨厂验证，论文作者明确将多布局/多受试者外部泛化列为后续工作。
Fine 70/15/15：Days 1–3 train、Day 4 validation、Day 5 test，完整装配录制日不跨集合；Participant 3单独的basic-operations连续录制按完整非重叠重复窗口随机分配。三模型共享源录制划分；Transformer与CNN输入表征不同，架构对比同时含pipeline差异。range.xlsx、DataSplit.txt用于重建。仅3名工人，不能宣称跨人群泛化；Manual转场活动是主要错误来源。
个人信息：论文说明数据匿名化，身份映射未随公开数据集发布；数据处理经过机构隐私审查。再使用仍应遵循CC BY与研究伦理，不尝试重识别。

### 复现状态
论文报告Python 3.11脚本、网络结构、随机种子、划分文件名和训练设置；Zenodo ZIP可公开访问。此轮容器下载请求失败，故没有实际解压、清洗或计算本地SHA-256。Zenodo仅提供发布方MD5，不能冒称本地验证完成。

## P272 / D483 — HUMANO

### 身份与日期
- 论文：Jiajun Fu et al., “HUMANO: A Large-Scale Benchmark for Generalist Humanoid Loco-Manipulation”
- arXiv:2611.41337 v1，首次提交2026-11-30 14:58:15 UTC；arXiv-issued DOI https://doi.org/10.48550/arXiv.2611.41337（不是期刊DOI）。
- 论文v1许可：CC BY 4.0。
- 作者项目页：https://symbiosis-robotics.github.io/HUMANO/
- 作者组织数据页：https://www.modelscope.cn/datasets/SymbiosisRobotics/HUMANO
- ModelScope数据页许可Apache-2.0，页面报告89.21GB；数据集说明Unitree G1，5,000训练示范、20,000 frozen evaluation episodes、100任务/8 suites。
- 论文与数据页面各自许可分开记录；数据许可不自动覆盖引用资产。

### 数据规模与内容
- 100 tasks、8 suites、90 indoor scenes、2K+ object assets。
- 5,000 ID whole-body demonstrations，20.36小时。
- 另有30,000 OOD demonstrations（六类设置，供可选适配/分析，不属于默认ID训练集）。
- HUMANO-Plus 17,500 OOD evaluation episodes（7种偏移×100 tasks×25 rollouts）；另有2,500 ID evaluation episodes，总计20,000 frozen eval episodes。
- 每条轨迹含egocentric RGB、语言指令、本体状态、64-D SONIC motion tokens、左右手各7-D command（动作合计78维）、joint commands及simulation states。
- 由MuJoCo收集/执行whole-body示范，Isaac Sim离线重放渲染图像；PICO VR teleoperation。
- 资产来源包含iTHOR/MolmoSpaces、Synthesis及Objaverse，第三方资产须按各自credit/license遵守，不能因数据仓库Apache-2.0就假设所有外部资产均可任意再分发。

### 实际AI基准实验
六种policy：Diffusion Policy、Flow Matching、ACT、π0.5、GR00T N1.7、Ψ0；统一预测64-D SONIC token + 双手command，并由共享SONIC decoder执行。
ID：各模型按8个suite分别训练，100任务，每任务25 rollouts。整体GR00T N1.7 28.5%，π0.5 23.9%，Ψ0 15.2%，ACT 11.2%，Flow Matching 9.2%，Diffusion Policy 4.6%。
OOD：每task×shift 25 rollouts。GR00T平均20.0%，π0.5 17.8%，Ψ0 9.6%，ACT 5.4%，Flow Matching 5.7%，Diffusion Policy 2.5%。
Pretraining ablation：GR00T在HUMANO预训练后Basic ID 54.4%、OOD avg 41.4%；SIMPLE预训练后16.4%、9.5%；从头训练73 epochs为21.6% ID、15.7% OOD。训练日程：预训练10 epochs+微调5 epochs，对照SIMPLE相同。
Sim-to-real：Unitree G1 + BrainCo Revo2 hands，4个任务；每个策略/任务40 simulation demonstrations，20 sim rollouts、10 real-world trials。GR00T平均sim 72.5%、real 45.0%。真机trial量较小，属于初步迁移证据。
另有3个held-out tasks零额外示范：Pear Picking 8%、Drawer Closing 84%、Bottle Reorientation 0%，说明新技能泛化仍弱。

### 划分、泄漏与复现
标准HUMANO protocol只用5K ID demos训练；7种OOD shift直接测试。30K OOD demos与默认训练分离。每task提供50 training demos、25 ID eval及每种7 OOD condition各25 eval（因此每任务总计250文件级episodes，其中训练与冻结评测需严格分开）。官方ModelScope页面给出task ZIP组织和frozen evaluation bindings。
论文说明训练配置在附录，项目页提供task explorer、baseline results、documentation和leaderboard。复现时须固定数据版本/任务zip校验和、模型checkpoint、SONIC decoder版本、渲染与模拟器版本；不能只凭网页排行榜数字声称独立复现。
Sim-to-real部分每task仅10次真实trial，不能等同于广泛现实泛化。对象/场景资产的来源和版本须随实验锁定。

## 本轮候选排除
1. “Digital Twin–Based Benchmark Dataset for Predicting Material and Performance Outcomes in a Circular Lithium-Ion Battery Production”，Scientific Data，2026-12-11，DOI 10.1038/s41597-026-08539-8：10,000 distinct FlexSim production scenarios；文章是数据描述，当前可核验摘要没有AI模型训练/测试结果，因此不满足主清单AI实验门槛。文章CC BY-NC-ND 4.0，不可把它当作数据本身许可；原始数据仓库/许可还需另核。
2. “Evaluating Machine Tools for Out-of-the-Box AI Readiness: A CFRP HAM Case Study”，2026-12-02，DOI 10.3390/jmmp10120554：确有DT/RF/KNN/LogReg/SVM/XGBoost分类实验，但Data Availability明确机器数据因法律及竞争因素不公开，不能作为开放数据主清单条目。文章CC BY不改变原始数据不可访问状态。
3. “A Simulation-Based Assessment of Automation and Robotics in Automotive-Part Manufacturing: A Machine-Learning Approach”，2026-12-07，DOI 10.3390/modelling7060278：150个Arena DES情景、Random Forest回归，OEE R²=.962，等待时间seen/unseen R²=.896/.878；但本轮未确认作者/机构正式开放原始情景文件及许可，先列候选，不纳入主清单。
4. “Machine learning-based tool wear prediction in turning using decorrelated wavelet features”，2026-12-11，DOI 10.1007/s00170-026-19660-8：实际实验强，但原始数据因企业保密不可公开；仅论文开放，不能新增数据编号。

## 本轮数据获取状态
- Worker WAR ZIP：尝试从Zenodo官方URL下载失败；未解压、未抽取、未清洗、未计算SHA-256。记录页文件表列82.9MB和MD5；页面另报1.9GB统计容量，二者口径未解释。
- HUMANO：89.21GB，不下载；保留作者ModelScope官方入口。
- 没有复制任何第三方或受限数据。
- 没有启动独立子智能体；本轮完成的是单一检索/审计流程，不虚报多智能体并行。

## 关键来源
见sources.md。


### HUMANO 数据版本边界补充
ModelScope作者数据页有“Files and versions”入口，但本轮搜索/页面快照未能确认可引用的固定commit SHA、明确v1.0标签或首次上传日期。因此D483当前记录为“作者托管页当前可访问快照（审计日期2026-12-13），语义版本/首发日未核实”，89.21GB为页面当前显示值；后续复现实验必须锁定实际下载revision与每个ZIP的SHA-256，不能把论文v1日期当作数据发布日。
