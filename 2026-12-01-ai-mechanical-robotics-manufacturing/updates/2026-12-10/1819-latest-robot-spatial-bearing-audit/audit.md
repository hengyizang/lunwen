# 2026-12-10 18:19 — 新近公开研究与数据资源审计

## 结论

本批完成四方向公开资料检索与全文复核。没有把尚未满足“可访问原始数据 + 明确许可 + 可核对AI实验”的候选强行提升为正式论文/数据集编号；因此不修改 papers.csv、datasets.csv 或核心README。此批仅保存候选审计，避免重复登记及把论文中提及的数据规模误当作新公开数据。

## A. AI × 机器人：SpaVLA / ManiSpatial-565K

- 论文：*SpaVLA: From Explicit 3D Spatial Understanding to Robotic Manipulation*
- arXiv:2612.11628 v1；首次提交 2026-12-07 18:25 UTC（上海时间 12月8日凌晨）。DOI: 10.48550/arXiv.2612.11628（arXiv-issued DOI，页面注明注册处理中）。
- 全文：https://arxiv.org/abs/2612.11628
- 项目页：https://blinleaf.github.io/spavla
- 作者：Bin Wang et al.; Zhejiang University / Shanghai AI Lab / Fudan / SJTU 等。
- 方法：Qwen3-VL-4B + VGGT-1B + DINOv2-L-reg；显式3D几何融合；三阶段空间QA至动作联合训练；flow-based action expert。
- 新衍生监督：ManiSpatial-565K，共565,305对QA，来自54,000条Bridge V2、Fractal、DROID示范；251,057 Spatial Manipulation QA、314,248 Spatial Scene QA。来源分解：Bridge 21,025 demos/211,689 QA；Fractal 29,047/323,545；DROID 3,928/30,071。
- 评估：SimplerEnv-Spatial 20任务、每模型1,440次试验/3 seeds；65.6%成功率，对照最强适配基线37.3%；Google Robot Visual Matching 83.1%；Franka Research 3在遮挡序数重排83.3%、目的地移动>20cm时68.8%，基线0%；多步任务配GPT-6 planner 69.0% vs InternVLA-M1 37.0%。空间理解MMSI-Bench 48.6%、MindCube 95.1%。
- 标注核验：人工抽审1,406 QA/150 trajectories，接受率93.5%；GPT-6 Astra审阅74,444 QA/7,500 trajectories，接受92.7%。DROID 12,312对象对距离误差中位数4.1cm；方向关系24,970判断一致率97.3%。
- 数据访问/许可：原始Bridge V2、Fractal、DROID各有上游官方入口及各自许可；本论文衍生的ManiSpatial QA数据包当前未在本文全文中给出可核验的独立下载版本/许可证。不能把上游数据许可自动扩展到新生成QA包。项目页本轮浏览器无法读取，因此不登记D新编号、不镜像。
- 泄漏/可复现风险：ManiSpatial由完整示范的RGB、depth、robot state、initial/middle/final frames离线构建；QA目标/目的地可参考终态，但policy只接受当前观测。训练使用Fractal空间QA增强数据；测试需按source demonstration/episode分组，避免同一轨迹的QA或片段跨训练测试。作者说明对应基准只用指定train partitions，排除若干bench test split。需进一步核对原始episode manifest与公开代码后才能声称完全无泄漏。
- 处理：高优先级候选；不正式入库，等待作者发布衍生QA包、许可证和固定split。

## B. AI × 机械：BEACON 轴承噪声鲁棒诊断

- 论文：Ji et al., *BEACON: continuous-depth convolution for bearing fault diagnosis*.
- Scientific Reports Article in Press；首次在线发表 2026-12-03；收到 2026-08-06、接受 2026-11-27。DOI 10.1038/s41598-026-83237-4。
- 出版方：https://www.nature.com/articles/s41598-026-83237-4
- PDF：https://www.nature.com/articles/s41598-026-83237-4_reference.pdf
- 方法：Neural ODE连续深度卷积 + DSNA扩散式噪声增强（逐样本cosine采样噪声尺度，Gaussian/Uniform/pointwise masking）；比较CNN、CNN+DSNA、ODE、ODE+DSNA、matched residual、wide-kernel CNN、residual shrinkage。
- 数据：CWRU及AITHE。CWRU使用2048点、stride 2048；保留0/1/3 HP三种负载，560/590/591窗口、30个原始记录。AITHE张量178×1×3571，9类（7类各20条、2类各19条）。
- 划分：CWRU按原始记录及负载留出，test load、相邻load validation、其余train；3 seeds，共9 runs。作者明确无source record或raw interval跨split。AITHE重复分层5-fold CV×3 seeds，每fold 113–114 train、29 validation、35–36 test；原始record IDs缺失，不能认证record-level独立性。
- 关键结果：10 dB Gaussian噪声时，ODE由33.67%升至75.41%（CWRU），47.01%升至90.49%（AITHE）；但同一10 dB条件下CNN+DSNA为77.96%/92.17%，不能把提升归因于ODE。干净信号上ODE+DSNA反而比ODE低6.93pp（CWRU）和3.13pp（AITHE）。Clean CWRU ODE 84.47±9.82%，ODE+DSNA 77.54±6.53%；AITHE ODE 95.30±3.82%，ODE+DSNA 92.17±6.43%。B021 recall在三个CWRU held-out loads均低于6%。
- 可复现材料：论文称BEACON代码Zenodo DOI 10.5281/zenodo.22907746；但原始数据仅“向通讯作者合理请求提供”。CWRU可从官方Bearing Data Center取得；AITHE完整原始数据访问需作者回应。论文CC BY-NC-ND 4.0，不应镜像改编论文内容。
- 泄漏/局限：CWRU记录级+负载留出较严谨，但不是新物理轴承/新台架留出；AITHE无record IDs，无法确认独立采集单位。合成噪声不等于真实工业噪声/传感器故障。训练内归一化为每个窗口自身均值方差，未拟合跨集合统计。
- 处理：可作强论文候选，但AITHE数据不能公开访问，故本轮不正式新增主清单；继续等待Zenodo代码记录核验及AITHE作者数据答复。

## C. AI × 机械：新开放圆柱滚子轴承原始数据

- Mendeley Data v1：*Cylindrical Roller Bearing Vibration Dataset with Multiple Defect Orientations and Widths under Varying Speeds and Loads*.
- DOI 10.17632/h7mwygbj5c.1；2026-11-04发布；CC BY 4.0。
- 官方页：https://data.mendeley.com/datasets/h7mwygbj5c/1
- 规模：3.67 GB ZIP；372实验工况；1,488条原始记录，每工况4次重复；每条1,000,000点、20 kHz、50秒；单通道振动。5类（N/IR/OR/B/ORB）、0/1 HP两负载、5/7.5/10/12.5/15/20 Hz六转频；缺陷宽0.2/0.4/0.6mm、深1.0mm，内外圈方向30/45/90度，滚动体90度。
- AI实验准入：Mendeley记录明确称支持ML/DL，但未给出配套论文、冻结模型、实际benchmark指标或官方split。不能把“可用于机器学习”当作已完成AI实验。
- 处理：不新建正式D编号；保留为高质量开放原始数据候选。后续需找到作者/出版方实际模型实验或建立可审计基线，按物理轴承/试验重复而非窗口随机拆分。

## D. AI × 机电一体化：BEACON之外的新同步电机数据描述

- 论文：*Synchronized Vibration Data Collection for Fault Diagnosis of Induction Motors under Varying Rotating Speeds and Loading Conditions*.
- Scientific Data；首次发表 2026-09-14；DOI 10.1038/s41597-026-08143-w。
- 出版方：https://www.nature.com/articles/s41597-026-08143-w
- 设备：Siemens S7-1500 PLC + INVT GD20-1R5G-S2 VFD；两只ADXL355（轴承座/机壳）采六轴振动；Teensy 4.1；4 kHz。
- 数据：60 CSV、1.72 GB；五个转速10–50 Hz（10Hz步进）、5kg/空载两种机械负载；正常、机械松动、水平/垂直轴错位3mm/5mm六类故障；论文摘要称12 fault classes。
- AI验证：RF 99.79%、XGBoost 96.73%、MLP 92.96%。但摘要未给出可核验的record-wise或speed-wise固定split细节，不能据此宣称跨转速泛化；高准确率需回全文确认划分单位、各类样本数和是否同一文件窗口跨集合。
- 数据入口：本轮未从出版方页面取得可直接核验的独立数据仓库DOI/下载链接；文章开放获取，但具体数据许可和数据文件下载入口需继续核查。
- 处理：不正式新增；优先后续取得全文Data Records/Data Availability段和原始数据仓库入口。

## E. AI × 智能制造：本轮未发现满足全部准入条件的新条目

另检索了工业表面检测、工艺参数优化和工业视觉数据；本轮不把只有论文摘要、无原始数据入口或缺少实际留出实验的结果列入主清单。

## 四方向状态与后续

1. 机械：优先核实BEACON Zenodo代码包及AITHE数据访问；对1,488条圆柱滚子轴承数据寻找配套论文/基线。
2. 机器人：跟踪SpaVLA的ManiSpatial-565K实际下载、许可证、source-episode split manifest。
3. 机电一体化：追踪同步感应电机60 CSV数据包、许可与完整split协议；继续GD-HDD原始文件与AI基准复核。
4. 智能制造：继续找有原始产线数据和独立工件/设备留出的质量检测、加工参数优化与数字孪生实验。

本批未下载或重新分发任何原始数据；未计算本地SHA-256。原因是新圆柱滚子数据虽CC BY 4.0但3.67GB，且无AI基准实验；SpaVLA衍生数据包许可/下载未核实；BEACON原始AITHE数据仅按请求提供；同步电机数据的官方直接下载入口和许可未确认。没有使用GitHub作为选题或事实来源。
