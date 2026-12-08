# D235 / P222 — ToolBook / HumanoidToolBench 审计

核验日期：2026-12-08（Asia/Shanghai）

## 结论
新增 D235（ToolBook 示教数据）与 P222（HumanoidToolBench 论文/基准）。这是一项此前核心清单中未出现的机器人数据增量；没有复制原始数据。数据由作者团队 SNU PI 发布在 Hugging Face，数据许可为 CC BY-NC 4.0；评测代码 MIT，第三方工具/场景资产保留上游条款。

## 数据身份与规模
- 数据集：ToolBook: HumanoidToolBench demonstrations
- 官方数据入口：https://huggingface.co/datasets/snupilab/humanoidtoolbench-teleop
- 论文：arXiv:2610.02089 v1，2026-10-01 首次提交；无独立期刊 DOI 核实。
- HF 数据集页面：CC BY-NC 4.0；LeRobot v2.1，50 Hz，Parquet/MP4/JSON/JSONL。
- HF 仓库统计快照：90,332,998,037 bytes（约90.33 GB）；Hub元数据记录创建时间2026-09-06。该时间是平台仓库创建时间，不应自动等同于论文发表日。
- 论文定义的 curated demonstrations：3,094条：3,003条仿真、91条真实 Unitree G1。注意仿真3,003条中含1,803条从L1/L2原始尝试截取的L0前缀，不能当作3,003次独立采集。
- HF Viewer显示约3.76k行、21个subset/config；这不是论文3,094条curated trajectory的同一计数口径，不能把viewer行数替代独立示教数。

## 实际 AI 实验
HumanoidToolBench包含3个场景（BallMove、BallRetrieve、IceBreak）× 3个执行级别（L0选取并举起工具、L1原地使用、L2移动中使用）× 2种工具集合模式（标准/decoy），共18个条件；55种工具资产。机器人为Unitree G1，29个身体关节及双Dex3七关节手。

仿真评估比较7种策略：ACT、Diffusion Policy、π0.5、Ψ0、GR00T N1.7、Cosmos 3 Edge Policy、FastWAM；真实G1评估3种策略。作者重点分析GR00T N1.7对未见工具的选择泛化，以及不相关语言指令下仍继续执行的问题。

从论文Table III转录的代表性仿真结果（BallMove / BallRetrieve / IceBreak，成功率%）：
- FastWAM，标准工具集：L0 64/62/98；L1 76/57/86；L2 9/20/69。
- FastWAM，decoy工具集：L0 74/45/93；L1 75/45/82；L2 8/11/61。
- GR00T N1.7，标准工具集：L0 77/73/88；L1 64/36/66；L2 10/9/31。
- GR00T N1.7，decoy工具集：L0 67/59/75；L1 58/30/63；L2 30/5/48。
该结果展示“能选/拿到工具”与“完成静态/移动工具任务”之间的明显落差。数值是作者报告的benchmark rollout成功率，不是跨机器人独立样本统计。

## 划分与泄漏风险
- ToolBook示教包没有标准train/validation/test三分区；论文策略训练使用仿真示教，真实策略再用91条真实G1示教微调。
- L0数据由L1/L2尝试轨迹截断生成，存在源轨迹重叠；任何重切分都必须将前缀与完整源轨迹放入同一分区。
- MuJoCo轨迹及其Isaac重渲染视图不是独立采集；应按原始source trajectory ID分组。
- 55种工具资产中含Objaverse/MolmoSpaces来源；数据许可CC BY-NC 4.0不能覆盖第三方资产的独立许可。
- 仿真测试由程序生成episode，不应将演示数据viewer的单一train split误称为benchmark隐藏测试集。

## 复现信息与限制
论文公开任务定义、G1状态/动作接口（32维状态、36维动作）、18条件、策略列表和成功判定。官方评测代码为MIT；数据记录CC BY-NC 4.0。完整固定数据revision、随机种子、训练权重来源及逐episode评测manifest仍需在复现实验时锁定。训练管线并非全部包含在数据卡中。

## 交付边界
- 未下载90GB数据。
- 未提取或重分发样本；CC BY-NC许可虽允许非商业分享，但本轮无必要镜像。
- 未生成SHA-256；官方Hub页面没有提供本轮可核对的全量manifest。
- GitHub只用于去重、归档审计和交付。
