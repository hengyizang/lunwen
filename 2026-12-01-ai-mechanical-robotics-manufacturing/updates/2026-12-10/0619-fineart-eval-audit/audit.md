# FineART / FineART-VLA 官方评测口径补充审计

审计日期：2026-12-10（Asia/Shanghai）

## 结论与既有编号
本批不创建重复记录。FineART 已登记为 D241，配套论文 FineART: Fine-Grained Annotated Robotic Trajectory Dataset and Vision-Language-Action Model for Bimanual Manipulation 已登记为 P228。本批是对官方作者发布页和当前 Hugging Face 数据卡的增量核验。

## 论文与数据分别记录
- 论文：arXiv:2609.36416 v1，首次提交 2026-09-29。当前核对未发现可确认的期刊 Version of Record DOI。
- 数据：Hugging Face `lerobot/FineART`，LeRobot dataset v3.0。官方卡没有语义版本 tag，也没有独立、明确的 first-release 字段；不要把第三方目录索引所报的创建日当成官方版本发布日期。
- 规模：40,543 teleoperated episodes；185,534,500 frames；1,718小时；533,913条人工子任务标注；151项任务。Trossen Stationary AI / ALOHA式双臂平台；四路360×640 RGB，30fps；14维双臂关节与夹爪状态/动作。
- 数据许可：CC BY 4.0。模型权重是独立制品，继承其Gemma/PaliGemma/π0.5衍生模型许可约束；训练代码为Apache-2.0。不得把数据、权重、代码许可合并表述。

## AI实验及新增官方评测口径
FineART-VLA在π0.5家族初始化上进行中期训练，将高层任务指令到下一子任务的语言预测与子任务条件化动作生成组合为单一策略。官方作者发布页于2026-10-29报告累计3,400次真实世界评估（该数是评估运行总量，不是数据集episode数，也不是固定测试集大小）。

已报告的代表性实验结果：
- 空间指令消歧：成功率从32.0%提升至100.0%。
- 未见长时程任务：逐步人工子任务指导使成功率从16.0%提升至76.0%。
- 新机器人YAM迁移：固定微调预算下，中期训练模型约以基线十分之一的数据量达到相近表现；这是数据效率比较，不等于零样本普遍成功。

官方checkpoint配置卡给出训练配方：约30% task-to-subtask、70% subtask-conditioned action；300k-step训练，50-step action chunk，10次flow-matching inference steps。实际复现仍需固定checkpoint revision、训练数据快照、任务级评测清单和硬件/成功判据。

## 划分与泄漏审计
官方FineART数据卡只有一个train split（0:40543），没有官方validation/test manifest。独立样本单位应是完整episode；随机拆frame会让同一episode的相邻状态/动作、四视角帧及重复的episode级语言标注跨集合。应按episode分组，并在更强的泛化实验中按task、物体实例、场景/采集批次分组。151项任务中约77%的时长来自日常pick-and-place/sorting，长尾接触丰富技能仅约23%，需按task-aware方式采样。

## 本轮处置
- 不新增论文或数据集编号；D241/P228保持不变。
- 不下载或镜像约1.86 TB数据；CC BY 4.0虽允许按条件再利用，本轮没有执行大规模数据复制。
- 不生成SHA-256；没有本地文件可供校验。
- 该批只补充官方评估规模与模型/数据/代码许可边界，避免将3,400次实机评估误写为数据集测试样本。
