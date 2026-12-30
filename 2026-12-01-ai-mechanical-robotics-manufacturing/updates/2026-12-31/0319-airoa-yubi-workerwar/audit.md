# AIRoA-0 / YUBI 16K 与制造工人活动识别数据审计

审计时间：2026-12-31 03:19 Asia/Shanghai

## P266 / D477 — AIRoA-0 与 YUBI A0 16K

### 论文与发布时间
- AIRoA technical report: *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*.
- arXiv:2611.03815，技术报告标注2026年11月；数据发布公告日期2026-12-14。
- 数据集：YUBI A0 16k，Hugging Face collection分为5个LeRobot v3.0子仓库。
- 官方入口：https://huggingface.co/collections/airoa-org/yubi-a0-16k
- 项目与实验：https://a-0.airoa.io/
- 机构发布说明：https://airoa.org/updates/20261214/925/

### 数据规模与模态
官方总量为16,151小时双手操作记录、约10.65M subtask segments（平均5.5秒）、约1.74B timesteps @30Hz。双腕相机各一，gripper pose/opening width本体动作，以及task/subtask两级语言指令。数据由YUBI手持式夹爪采集，不是机器人遥操作；相同夹爪可安装到机械臂作为末端执行器。五部分分别托管，需逐一申请访问。单个part的HF数据卡示例给出episode、frame、task及78 features统计；不能把collection卡片计数或各part viewer rows误作帧数/轨迹数。

### 可核验AI实验
A-0以该数据预训练，再在16个任务集上post-train。官方项目页报告：Franka新地点（训练数据未在该地点采集）十项双臂任务，平均78%，对照四个VLA模型最佳结果14%–27%。每任务平均15次trial，部分完成给予partial credit；基线在多个action horizon、频率和训练步数设置中取各任务最佳值，因此并非完全相同推理预算的单点公平比较。十项任务数据量约3.3–25.8小时/任务。另在TX-G2、OpenArm、UR展示相同模型/夹爪接口，但78%表格是Franka十任务结果，不代表四平台合并成功率。
- 数据规模实验：预训练比例6.25%至100%；从100k-step checkpoint在同一16任务集、相同post-training示范与设置继续训练。官方说明这些post-training示范未被任何预训练比例抽样；held-out demonstration action loss随预训练数据增加而下降。
- 可复现资源：技术报告、post-training代码、YUBI硬件/采集软件、数据和预训练权重均从官方项目页链接。

### 许可/访问限制（关键）
HF数据卡采用AIRoA Dataset Terms of Use D-01 v1（2026-10-07生效），并对该数据附加2026-12-11生效的Philippines Data Sharing Provisions。允许研究和商业用途，但许可是授予接受条款的单一用户/实体、可撤销、不可转让/不可再许可；数据集和衍生数据集不得向第三方再分发或公开提供，除非AIRoA事先书面批准。菲律宾数据共享条款还涉及个人数据保护与安全要求。日文版为控制文本。故此处仅登记官方入口、规模和条款摘要；不下载、不提取、不镜像到GitHub，不将任何子集上传用户仓库。用户如拟访问，须本人审阅并接受原始条款，不能由本次审计代为同意。

### 评估与泄漏边界
- 训练数据是YUBI手持夹爪数据；机器人只在测试部署出现。
- 16个post-training task sets与预训练数据明确分离，是论文的关键held-out设计。
- 十项实机任务每项15次，样本量有限；partial credit成功率不等于严格二元完成率。
- 跨本体演示应记录具体平台、夹爪和task，不能把四平台展示等同于同一完整跨本体test protocol。
- 当前报告是技术报告/预印本，不把2026-11误写成期刊正式出版日。

## 候选补充 — 工人活动识别与泵装配过程数据

论文：Andrea Sbaragli, Matteo Nardello, *A Multimodal IMU-RTLS Manufacturing Motion Dataset for Worker Activity Recognition*, Sensors 2026, 26(20), 6665. DOI: 10.3390/s26206665. 出版方首次发表日期2026-10-21（received 2026-09-21, accepted 2026-10-19）；数据Zenodo DOI 10.5281/zenodo.23266446，论文称公开。

- Gross WAR：814,065 RTLS positioning samples，8个生产布局各重复两次，40+工人。LSTM 86% micro-F1；Industrial DBSCAN 87%，Random Forest 82%。按recording day×setup分组70/15/15；两个setup跨subset但按operator分隔，split spreadsheet提供复现信息。
- Fine Assembly WAR：约7小时、超过1M样本、50次完整泵装配、3名工人；双IMU + RFID smart glove，五类活动。Transformer、ResNet、SqueezeNet比较，test macro-F1分别82.0%、84.3%、85.2%。按完整录制日分配Day1–3 train、Day4 validation、Day5 test；Participant 3 basic operations的完整重复窗口另随机分配，故不能宣称全体严格subject-independent。
- 重要边界：作者在结论中明确未来仍需更多subject/activity并测试跨工业布局泛化；Transition-rich/manual activity最难。此结果是活动分类，不是机器人任务成功率。
- 数据入口：https://doi.org/10.5281/zenodo.23266446
- DOI论文：https://doi.org/10.3390/s26206665
- 许可：论文为MDPI开放获取，但本轮无法独立读取Zenodo record的dataset-specific license字段；论文CC BY许可不自动证明数据包同许可。故保留候选，不建正式D编号，不镜像/再分发，等待Zenodo许可字段可核验。

## 本轮没有做的事
未下载YUBI数据（条款明确禁止未经书面批准再分发）；未下载Zenodo工人数据；未提取/清洗样本；未计算数据文件SHA-256。没有把未完成工作记为完成。
