# P266 / D477 — AIRoA-0 与 YUBI A0 16K 双臂操作数据审计

审计日期：2026-12-24（Asia/Shanghai）
状态：纳入主索引；仅登记官方受限访问入口，不下载、不镜像、不再分发。

## 结论

这是本轮符合“真实AI实验 + 可访问官方原始数据入口 + 明确数据使用条件”的新增长。论文/技术报告先于数据发布：AIRoA-0 arXiv v1 于 2026-11-02 首次提交；YUBI A0 16K 数据集于 2026-12-14 由 AIRoA 宣布公开，不能把论文首发日当作数据首发日。

## 论文与实际实验

- 论文：Yueh-Hua Wu et al., *AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data*，arXiv:2611.03815 v1，首次提交 2026-11-02。
- 模型：以 Physical Intelligence 的 π0.5 权重为起点；用 YUBI 手持双夹爪示范进行大规模预训练，再按新任务少量示范后训练；系统包含数据处理、预训练、后训练和推理执行四部分。
- 采集方式：YUBI handheld gripper，不在机器人上遥操作采集；每段包含左右腕部相机、夹爪位姿/开合状态，以及任务级和子任务级语言指令。
- 实机评估：Franka 双臂平台，在训练数据未采集过的另一地点测试10项任务；每项15次，表格报告成功率并对部分完成给予部分分数。A-0平均78%；同任务示范后训练的四个VLA基线最佳结果范围14%–27%，其中π0.5平均27%。这是站点外测试，不等于所有任务/场景均完全OOD。
- 十项任务A-0结果（%）：towel folding 73、letter blocks 84、orange pyramid 90、parts kitting 83、colour sorting 97、robot vacuum 73、fuel bracket 93、pencil case 73、cup pyramid 80、earbuds 30。
- 数据规模效应：报告在16个任务集上比较不同预训练数据比例；每个模型从100,000步检查点后训练，并在相同设置下比较。项目页给出后训练loss幂律 L=0.063 D^-0.035、R²=0.98；该关系是项目报告的拟合，不应外推为普适缩放律。
- 资源：作者报告单节点8×H200可在4小时内完成新任务后训练。项目页展示Franka、TX-G2、OpenArm、UR四类平台，但公开量化的十任务主表是Franka，不能把视频演示等同于四平台同协议统计泛化。

## 数据版本、规模与格式

- 官方数据发布：AIRoA 2026-12-14公告；Hugging Face collection “YUBI A0 16k”，分为5个LeRobot v3.0数据仓库。
- 全集声明：16,151小时；约10.65 million subtask segments（平均5.5秒）；约1.74 billion timesteps @30 Hz；双腕相机；夹爪pose/opening；任务级与子任务级语言指令。
- 官方数据卡可见的分片统计：
  - part 1：3,089,390 episodes；711,515,437 frames；6,588.1 h；5,377 tasks；480×640 RGB双相机；78 features。该仓库页面标示25.2 TB。
  - part 2：1,672,464 episodes；224,146,300 frames；2,075.4 h；921 tasks；78 features。
  - part 3：961,059 episodes；217,424,428 frames；2,013.2 h；805 tasks；74 features。
  - part 4、5：collection页约1.94M / 0.588M episodes、3,935 h / 1,540 h；以各自数据卡和后续快照为准，本次未将四舍五入值冒充精确计数。
- 数据卡于2026-12-15记录part 2、3新增/更新4个features（包括joint_states sin/cos）；仓库仍是可变main快照，需在实际使用时固定commit SHA并保存每片meta/info.json、meta/episodes及features schema。不同页面抓取时统计/文件大小可能变化，不能把HF页面的25.2 TB误称为全集大小；数据共享条款的全数据量估算约59 TB。
- 当前访问需要逐个分片登录并接受条款；一个分片获准不自动授权其余四片。

## 许可、隐私与再分发边界（关键）

不是OSI/Creative Commons开放许可。数据卡适用 AIRoA Dataset Terms of Use D-01 v1（2026-10-07生效）及 Data Sharing Provisions (Philippines) v1（2026-12-11生效）。
- 允许获许可的使用者进行商业及非商业研究、开发和业务用途；授权只覆盖实际同意条款的个人/法人，不自动覆盖关联公司、合作方或承包商。
- 用户产生的模型、代码、产品等成果可商业使用。
- 原始数据及派生数据集均不得在未获AIRoA事先书面许可时再分发或向第三方提供。
- 含采集者外观、身体部位与动作等个人数据；条款要求目的限制、访问控制、安全保护、事件24小时报告等。不得把原始数据或可重建其内容的衍生数据上传至本仓库。
- 因此本次只保存元数据审计、官方入口、许可摘要和实验协议；不提取、清洗、镜像、生成代表性样本或计算数据文件哈希。即便小子集也可能构成未经许可再分发。

## 可复现性与泄漏风险

- 官方公开预训练/后训练权重、后训练代码和推理代码入口；YUBI硬件设计及采集软件另有官方开源仓库。
- 复现至少需固定五个HF分片的commit、数据卡条款版本、meta/info与episode metadata、模型权重revision、推理代码commit、机器人控制/夹爪/相机标定和任务示范划分。
- 论文项目页没有在当前摘要视图中给出完整的episode级训练/验证/测试manifest，也未证明跨操作者、跨物体实例、跨任务和跨地点的所有维度均隔离。应以完整recording/session、operator、task、object instance、collection site分组，禁止把同一示范切出的相邻帧或subtask segment跨split。
- 10项任务每项15次，样本规模仍小；且部分完成可计部分分，需与二元完整任务成功率区分。基线每项选择多个action horizon、频率和更新步数设置中的最佳结果，而A-0使用统一配方，比较预算不完全对称。
- 训练数据无机器人teleoperation不等于不存在人类采集者隐私或数据治理风险；需遵守适用的Data Sharing Provisions。

## 与既有记录的关系

目录已有 AIRoA MoMa 5K（P/D既有记录），这是不同数据集/发布线。YUBI A0 16K是AIRoA-0的16,151小时手持双臂预训练语料，不能与MoMa 5K合并统计，也不能把旧YUBI/UMI Arena遥操作数据计入本数据集。
本记录分配 P266 / D477；只引用既有项目，不复制既有数据或历史条目。
