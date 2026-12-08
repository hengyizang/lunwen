# Spa-Bench 数据与实验审计（2026-12-08）

## 纳入结论
新增 D240 / P227。选题依据为作者论文、作者项目主页及官方 Hugging Face 数据卡；GitHub仅用于清单去重与交付。

## 论文时间与身份
- 标题：Spa-Bench: A Real-Robot Benchmark for Spatial Grounding in Vision-Language-Action Models
- 作者：Justin Tien-Smith、Matthew Pidden、Rolandos Alexandros Potamias
- arXiv:2610.12696，v1首次提交 2026-10-08。
- arXiv DOI：10.48550/arXiv.2610.12696；未发现期刊正式发表记录，按预印本登记。

## 原始数据及规模
- 真实平台：SO-101机械臂。
- 训练：1,200个遥操作episode、612,733帧、约5.7小时、30 FPS、五路同步RGB相机、六维状态与六维动作；25个物体、11个形态族、321条独特指令。
- 六个任务族各200条训练示范：Counting、Ordinal Position、Physical State、Referential Description、Relational Placement、Relative Size。
- 评测：总计2,892个真实机器人rollout，来自五种策略。三种策略各完成900条完整协议；另两种提供部分ID基线，合计192条。五策略总数不能误解为每个模型都完成完整OOD协议。
- 训练数据仓库约29.4 GB；完整π0.5 rollout仓库记录920次，其中0–899为计分协议，900–919为额外录制，不应将920都纳入论文计分分母。
- 官方入口：训练集 https://huggingface.co/datasets/Spa-Bench/spa-bench-training-teleoperation-1200 ；评测信息 https://huggingface.co/datasets/Spa-Bench/spa-bench-data-information ；π0.5完整评测示例 https://huggingface.co/datasets/Spa-Bench/spa-bench-eval-rollouts-pi-0-5-full 。其他策略各有独立HF仓库，见作者项目页。

## 许可
训练集及五个策略rollout数据卡标记 Apache-2.0；汇总评测信息仓未明确显示许可。此许可仅按各自数据卡声明记录，不外推到模型权重或第三方对象素材。未镜像数据，不涉及二次分发。

## 可核对AI实验
五种策略：VLA-0、MolmoAct2、π0.5、GR00T-N1.7 Frozen LLM、GR00T-N1.7 Full Fine-Tune。
- 三种完整评测策略ID空间配置成功率67.5–73.3%，OOD组合配置40.7–52.0%。
- 同场景、同目标、同动作的直接点名指令成功率81.7–89.2%；相对空间指令提升28.3–40.0个百分点。
- OOD每任务50次/策略；直接指令每任务20次/策略；匹配比较使用120个共享场景/策略。
- Counting的OOD三策略均失败；no-intervention诊断显示模型未可靠学会何时应保持不动。
- 项目页报告Wilson 95%置信区间，具体各条件分母须按页面图表/论文表格逐项引用。

## 划分、独立性与泄漏风险
- 训练/测试主要以withheld-cell组合构造：概念、物体和大类动作在训练中均有支持，但特定组合被保留测试。它测量组合泛化，不是未见词汇、未见物体、未见机器人或跨工作区泛化。
- 直接指令与空间指令在匹配场景上成对比较，属于配对诊断，不是独立场景样本。
- episode是评测单位；不得将视频帧数当独立样本数。三种完整策略900 rollout与两种部分基线必须分别报告。
- 单SO-101、单工作区、有限物体、英语指令；跨机器人/跨场地/开放家庭环境泛化尚未验证。

## 本轮操作边界
未下载29.4GB训练集或评测视频；未提取子集，未生成本地SHA-256。保留官方入口与许可信息，不声称完成原始数据清洗。
