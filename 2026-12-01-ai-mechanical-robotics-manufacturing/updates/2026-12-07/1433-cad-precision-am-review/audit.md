# 2026-12-07 14:33 — CAD / 精密装配 / 增材制造候选审计

## 本轮结论

本轮未发现满足主清单全部准入条件的新增数据集或论文，因此不修改 datasets.csv、papers.csv 或 README，不分配 D/P 编号，也不复制任何原始数据。重点复核三个近期候选，并排除一个容易误判为新数据的旧数据集。

## 候选 A：CADAgentBench（暂缓正式收录）

- 论文：Jiale Liu et al., *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*。
- 首次公开：2026-12-03，arXiv:2612.06015v1；当前检索未发现 DOI。
- 实验：200个公开任务（Reconstruction 100、Design 100），从601个经验证容器任务中分层抽取；另401个私有任务。11个LLM agent评测。最佳 overall 75.0%；Gemini 4 Argon在重建Solved 89.0%，GPT-6.1 Sol在Design feasibility 70.0%。公开任务中设计赛道可见约束通过率98%，但独立final judge在未见载荷下把最高可行率降至70%，显示in-loop过拟合。
- 方法学优点：真实毫米尺度B-rep；隔离Docker sandbox；设计赛道含FEM solver；最终离线规则验证器检查隐藏载荷；来源名称剥离、关键尺寸扰动；图纸可解性审计。
- 数据覆盖限制：论文称公开200 tasks，但本轮没有找到作者/机构正式数据包的可访问固定版本、文件清单、版本号与许可声明。论文可读不等于任务原始资产可下载。故不进入主清单。
- 重要风险：公开任务可被模型开发或预训练接触；401 private tasks虽可作保留评测，但访问机制/未来版本尚需作者正式发布页说明。不同agent harness、预算和模型能力不同，跨harness分数不应视为纯模型能力比较。
- 官方入口：https://arxiv.org/abs/2612.06015

## 候选 B：RoboBuilder — Precision Assembly Benchmark（暂缓正式收录）

- 论文：Vineet Bhat et al., *RoboBuilder: A Precision Assembly Benchmark for Robot Foundation Models*。
- 首次公开：arXiv页面时间2026-11-30；编号2611.41336v1；未发现独立DOI。
- 基准规模：295 tasks，其中280个短程单步任务、15个长程多步装配；Franka Panda + Robotiq 2F-85；使用来自Fusion360和IKEA-Manual等装配资产。
- 实验：GPT-6 Astra语言目标下10mm positional SR 48.2%，1mm仅1.8%；CAD目标将1/2mm提升至4.6%/14.3%；加Codex harness与更高token预算为5.7%/15.7%。长程15个装配中，CAD目标+harness仅1个装配所有部件达到10mm；两种3D打印装配的定性真机研究显示精度问题也会迁移到实物。
- 评价指标：质心位置误差1/2/5/10mm SR、3D IoU和装配进度；任务通过oracle轨迹、6DoF抓取与IK可执行性验证。
- 数据开放：论文写明“will release benchmark tasks and metrics”；本轮没有确认正式可下载的任务包、版本、许可证和checksum。项目链接当前未能通过本次网页抓取核验，故暂缓编号。
- 风险：语言指令由LLM生成后人工修订；来源装配资产存在上游权利链；短程任务与长程任务难度及指标不可混为单一总分。
- 官方入口：https://arxiv.org/abs/2611.41336
- 作者项目入口：https://vineet2104.github.io/RoboBuilder/

## 候选 C：FFF 红外热像数据集（不符合“必须有已执行AI实验”的主清单门槛）

- 论文：Robrecht Abts et al., *An infrared thermal image dataset for failure detection in fused filament fabrication*。
- 首次在线发表：2026-11-23；Scientific Data；DOI 10.1038/s41597-026-08207-x。论文标记为early/accepted article，仍可能替换为Version of Record。
- 原始数据：256次ABS单壁FFF打印；335GB；256个HDF5文件、778,065 thermal frames、24,361 PNG、256段视频、总热记录约6小时45分；IR相机640×480、32Hz。每次打印改变打印速度、风扇速度、层高和几何长度。
- 标签：Failure 73 prints、Transition 108、Success 75；Fleiss κ=0.49，专家标签一致性仅中等。
- 数据入口：https://doi.org/10.48804/B0CMEN
- 重要限制：论文是数据描述论文，本轮可核实的技术验证为采集/测量/专家标签描述，没有找到足以满足主清单标准的已报告AI模型训练与独立测试结果。因此只列候选观察，不分配D/P编号。
- 许可：期刊开放获取并不自动等于数据文件可任意再分发；数据仓库具体许可字段仍待直接核验。本轮不下载、不镜像335GB数据。

## 排除/去重：3D-ADAM

IEEE ICRA 2026论文DOI 10.1109/ICRA57385.2026.11697283在2026-09-30进入IEEE Xplore，但原始arXiv数据论文首次公开于2025-07-10（arXiv:2507.07838），不是2026年新数据。官方HF卡显示原始仓库CC BY-NC-SA 4.0、9,000 rows、669GB；论文摘要报告14,120 scans、217 unique parts、27,346 defect annotations。两个规模口径不同，不能把HF的9,000 rows误写成全部扫描数。该项目已在既有主清单中出现，本轮不重复新增。

## 证据边界与后续

- 本轮使用学术全文/arXiv、IEEE出版记录、Springer Nature数据论文和Hugging Face原始数据卡；未使用既有用户GitHub作为研究选题或事实证据。
- 当前环境未暴露可调用的Exa专用接口，也没有可实际启动的独立子智能体，因此不声称完成Exa检索或多智能体并行。
- 未提取任何原始数据：FFF包335GB且AI实验准入不足；3D-ADAM许可为CC BY-NC-SA；CADAgentBench与RoboBuilder缺可核验的数据发布许可/固定包。
- 下一轮优先追踪CADAgentBench作者发布的200-task正式artifact、RoboBuilder任务资产及许可，以及FFF数据是否有独立论文在其上报告真正的AI预测/早期预警实验。
