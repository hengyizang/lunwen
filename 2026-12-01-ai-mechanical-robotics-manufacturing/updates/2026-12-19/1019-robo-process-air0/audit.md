# 2026-12-19 机器人方向增量审计：RoboProcessBench 与 AIRoA-0/YUBI

## P266 / D477 — Robo2Process / RoboProcessBench

### 日期与版本
论文：Dayu Xia et al., “Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation”, arXiv:2606.13040。v1首次提交2026-06-11，v4于2026-10-15更新；NeurIPS 2026录用。论文不是本周新论文。本次实质增量是作者HF数据仓库于2026-12-18附近更新，公开完整SFT/Eval表、split manifests、源数据拆分统计、asset_licenses、重建说明、提示模板、LoRA adapter和预测结果。当前main为可变revision，记录观察日期2026-12-19，不伪称不可变版本。

### 数据规模与许可
- 57,892 QA rows：48,841 SFT、9,051 Eval；12类诊断问题、260项操作任务。
- 四个来源冻结QA项：GM-100 15,500；RH20T 15,800；REASSEMBLE 17,165；AIST-Bimanual 9,427。它们是QA项来源计数，不是原始轨迹总量。
- HF仓库约206 MB，包含数据表、manifest、metadata、示例、LoRA adapter及结果；不是仅QA表大小。
- 作者原创问题、答案标注、benchmark组织、split manifests和metadata为CC BY 4.0。完整上游视频和全帧导出不随包再分发；GM-100、RH20T、REASSEMBLE、AIST-Bimanual原始视频/轨迹/传感器数据仍受各自条款约束，CC BY不替代上游许可。
- 虽原创QA材料可按CC BY使用，但包内视觉引用指向第三方素材。本轮未从混合包抽取或镜像任何数据；保留官方入口，避免误再分发上游受限素材。

### 实际AI实验
- 任务：VLM理解操作阶段、接触、运动方向、双臂协调、局部进度、运动状态、结果预测、时间排序、当前/下一primitive和primitive链恢复。
- 12类任务全部以多选视觉问答形式评估。
- 论文评估16种VLM基线，并对Qwen2.5-VL-7B、InternVL-3-8B使用ProcessData-SFT做LoRA微调；rank 8、alpha 16，冻结vision encoder；4×NVIDIA H200训练、1×H200评估；temperature 0.01、max output 512 tokens。
- SFT后两模型在local state、motion、progress、primitive-aware cues上持续改善。该指标是过程理解/监测准确率，不是机器人动作成功率。
- 论文表格给出12任务族逐项准确率；例如Qwen3-VL-8B在T1/T2/T3/T5/T7/T8/T9/T10/T11/T12分别34.1/42.3/30.1/32.7/60.7/15.9/52.2/32.9/59.0/84.8%。任务难度差异大，不应只报告单一平均数。
- 官方发布包含Qwen LoRA adapter、训练配置、预测结果和split manifests，复现资源较好；但重建视觉输入需单独获得原始数据并遵守各自许可。

### 留出与泄漏风险
- 官方卡明确按episode/recording/scene隔离；源单位依来源而异。GT由source-native signals生成，评测模型不可访问这些原生信号。
- 同一任务模板/对象语义可能跨SFT与Eval；这不是严格held-out task或held-out object泛化。
- QA row不是独立实验样本；置信区间应按源episode/recording聚类。
- 不能将视觉QA准确率表述为真实机器人操作成功率。

## P267 / D478 — AIRoA-0 / YUBI A0 16K

### 日期与版本
论文：Yueh-Hua Wu et al., “AIRoA-0: Long-Horizon, Precise, Cross-Embodiment Manipulation from Handheld Data”, arXiv:2611.03815 v1，首次提交2026-11-02；模型于2026-11-06发布，完整16,151小时YUBI数据于2026-12-14发布。

### 数据规模与模态
- 总采集16,151小时；约10.65 million subtask segments（平均约5.5秒）；约1.74 billion timesteps，30 Hz。
- 左右gripper各一腕部相机；每侧gripper pose与opening width动作；task-level及subtask-level语言指令。
- LeRobot v3.0，分5个HF仓库分片。
- Part 1页面明确：3,089,390 episodes、711,515,437 frames、6,588.1小时、5,377 tasks、2路480×640 RGB H.264、78 features。Part 1统计不能外推为全部五片的episode/frame总量。
- 五片分别约6,588.1h、2,075h、2,013h、3,935h、1,540h，合计约16,151h；总量以AIRoA发布说明为准。

### 条款与再分发
- 不是MIT/Apache/CC开放许可；HF卡标注自定义条款airoa-dataset-terms-d01。
- 使用者须同意AIRoA Dataset Terms of Use D-01 v1（2026-10-07生效）及Data Sharing Provisions (Philippines) v1（2026-12-11生效）；每个分片分别申请。
- 条款允许获授权用户进行商业/非商业研究开发，但许可只给接受条款的用户/实体，不自动延伸至关联公司、合作研究者或承包方。
- 原始数据与派生数据未经AIRoA书面事先批准，不得向第三方再分发、公送或提供可检索/恢复/抽取的访问。
- 合法使用数据产生的模型、代码、产品等成果按条款归使用者；这不允许公开可恢复原始数据的派生集。
- 本仓库不复制、镜像、提取或清洗任何YUBI原始数据，只登记入口和条款。

### 实际AI实验
- A-0以π0.5为起点，使用16,151小时无机器人遥操作的人手YUBI示范预训练；未用robot teleoperation、RL或on-robot correction。
- 双臂VLA使用双腕相机输入，输出本体无关gripper pose和opening width；包含历史状态/任务阶段建模及streaming action generation。
- Franka平台、训练数据未采集过的地点：10类任务，每任务15 trials；A-0平均78%，同任务示范post-training的四个VLA中最强π0.5为27%（XR-1 23%、GR00T N1.7 16%、MolmoAct2 14%）。
- 任务成绩：毛巾折叠73%、字母积木84%、橙子金字塔90%、零件kitting 83%、颜色分拣97%、机器人吸尘器维护73%、燃料支架93%、铅笔盒73%、杯子金字塔80%、耳机30%。
- 跨本体演示覆盖Franka、TX-G2、OpenArm、UR四种双臂平台；不可把跨本体演示与Franka 10-task/15-trial表混成同一统计。
- 数据规模消融：6.25%、12.5%、25%、50%、100%预训练数据；取100k-step checkpoint后在相同16个任务集post-train。post-training后action loss符合L=0.063 D^-0.035，R²=0.98；预训练数据翻倍，loss约下降2.4%。
- 作者报告单节点8×H200 GPU可在4小时内完成新任务post-training。

### 复现风险
- 十项任务在未见采集地点评估，但每项任务post-training仍使用3.3–25.8小时对应任务示范，不是零样本新任务泛化。
- 每任务仅15次试验，且部分任务评分允许部分完成；78%不能简单理解为严格二元成功率或已充分建立统计显著性。
- episode、subtask segment、timestep和小时是不同单位。
- 论文称16个post-training任务示范未被各预训练份额抽样；实际复现仍应核对官方split/manifest，避免任务语义或演示重复。
