# AIRoA MoMa 5k：2026-11论文与2026-10-07数据条款D-01复核

复核日期：2026-12-30 21:19 Asia/Shanghai  
既有记录：P245 / D245（2026-12-09 04:28批次）；本记录是实质性论文与许可条款补充，不重复分配P/D编号。

## 一手来源与日期

- 论文：Takanami et al., *AIRoA MoMa: A Fleet-Scale Platform for Mobile-Manipulation Data Collection, Conversion, and VLA Pre-Training*, arXiv:2611.40310 v1，首次提交2026-11-30。arXiv DOI：10.48550/arXiv.2611.40310。
- AIRoA项目论文页：列出论文、数据集、模型和代码入口，并给出完整数据统计。
- AIRoA官方发布公告：2026-08-03，说明交付于2026-07-31公开。
- 数据集专属页面：airoa-org/airoa-moma-5k；LeRobot v3.0。页面显示使用AIRoA Dataset Terms D-01 v1（2026-10-07生效），日文为控制文本。

## 数据口径

论文与作者项目页报告的原始采集池为80,809小时、2,474,213次Short-Horizon Task (SHT)执行、18,580,436个Primitive Action (PA)片段，来自56台Toyota HSR、8个站点。

公开AIRoA MoMa 5k并非上述全部原始池，而是：
- 1,184,259个成功PA episodes；
- 180.9M frames；
- 5,025小时；
- 425,518个SHT execution UUID；
- 75个任务标签、93个SHT模板、358种实际观察到的PA标签；
- 44台HSR、5个站点；
- LeRobot v3.0，所有通道10Hz；
- 每帧含head/hand RGB、8维关节状态、11维相对动作、六轴腕部wrench的100样本历史及11轴servo telemetry。

不要把18.6M原始PA片段、公开1.184M PA episodes、180.9M帧或425,518个SHT execution当作同一统计单位。公开集是success-only，失败执行不包含在公开5k中。

## AI实验与可复现边界

作者从π₀.₅基础模型出发，在另一个内部数据集上持续预训练：4,046,550 PA episodes、15,952小时、75个任务、93个SHT模板；250k updates、global batch 2,048、64张NVIDIA H200，语言骨干冻结，action expert/head更新，视觉编码器使用rank-16 LoRA。**15,952小时训练集不是公开5,025小时MoMa 5k**，因此仅凭公开集不能完整复现该CPT checkpoint。

公开checkpoint与训练/微调代码由作者页面链接。微调后真实HSR实验：5项下游任务、14个PA步骤，合计60/70次成功（85.7%）；各PA从指定初始状态独立测试。该数值是PA-level成功率，不是整条SHT任务端到端完成率。D4 microwave为13/20（65%），D5 mug为10/10（100%）。长流程家庭任务仅作定性展示。

## 许可/访问条款的实质修正

本轮直接读取数据集页面内嵌的AIRoA Dataset Terms of Use D-01 v1（生效日2026-10-07）：
- 对适用数据，条款允许研究、开发和业务用途，包括商业用途；授权无偿、全球、非独占、可撤回、不可转让且不可再许可。
- 该授权仅给予同意条款的具体用户/法人，不自动扩展到其他法人或合作方。
- 第6条规定，未经AIRoA书面事前批准，不得向第三方再分发、公开传输、出租或使第三方可检索/查看/恢复数据集全部/部分或派生数据集。
- 数据集定义明确排除另有单独许可的RAW数据；模型、参数、训练中间状态及源代码也分别适用其自身条款。
- 因此，不能把本数据写成CC BY、Apache或一般开放再分发许可；也不能沿用过度宽泛的“只允许非商业研究”描述。更准确表述是：须接受D-01；在适用范围内可商业使用，但不可自行向第三方再分发数据/派生数据，且须检查数据集个别条件及模型独立许可。
- HF页面要求先同意条款后访问文件。页面无明确不可变revision或完整文件清单可供本轮确认。

## 数据泄漏与实验复现建议

每个PA episode带有父SHT execution UUID、模板位置、站点、机器人和成功标签。训练/测试应按完整SHT UUID分组，并进一步报告robot/site/task-template留出；同一SHT中连续PA不可随机拆分。由于公开数据为成功样本，不能仅用它估计失败检测或完整任务失败恢复性能。论文训练集为内部15,952小时，公开5k仅是不同的success-only collection，数据域/采集池不可混淆。

## 本轮操作边界

未下载受条款约束的数据，未提取或清洗子集，未计算本地SHA-256，未镜像数据。记录官方入口与条款，不对第三方再分发作任何承诺。
