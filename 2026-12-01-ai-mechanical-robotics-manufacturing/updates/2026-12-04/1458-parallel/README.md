# 2026-12-04 14:58（上海）并行增量

本轮六个独立子任务分别深挖机械、机器人、机电一体化、智能制造，并另做原始数据和交叉复核；主流程仅在发现后用既有仓库核重和交付，未以GitHub或本地材料发现候选或支持事实。

## 主清单新增

| ID | 方向 | 增量 | 关键审计结论 |
|---|---|---|---|
| D200/P192 | 机械 | BWB equal-budget benchmark v3 | v3是实质纠错；111个run按seed比较，RANS只是五冠军一致性检查，不是飞行验证 |
| D201–D203/P193 | 机械 | RPM-GPT + 三个旧数据源 | 664/675只恢复训练语料内程序；实验室同curve拆分，现场只有2口独立test井；代码/权重未公开 |
| D204/P194 | 机器人 | TacFiLM Dataset 1.0.0 | 当前348 episodes与论文320 demos不一致；公开val不是1020次实机rollout，但ID/OOD实机实验可核 |
| D205 | 智能制造 | L-PBF NoCTUS/SVM/RF工件 | 开发val按相邻层拆分有相关性；最终12个物理试件独立，记录自身含冻结模型和执行notebook |

核心现为198个数据集和194条研究记录。D205没有可核的关联文章标识，故只新增数据/软件工件，不虚构论文DOI。

## 版本、许可与原始数据处理

- BWB记录从2026-09-22 v1、2026-11-17 v2到2026-12-04 v3分别记录；完整97,120,585-byte数据代码包MD5与Zenodo一致。本批保存200行四分层代表子集、八条代表run和完整headline/CFD汇总。
- RPM-GPT把2022/2023/2024旧数据与2026-12-03新预印本分开。Zenodo的10个CC BY 4.0 XLSX共172,862 bytes全部保存并逐文件核验；可靠频带314行清洗表可由脚本逐字节重建。
- TacFiLM固定HF commit `d2c3c630…`；完整树108文件/9,795,382,842 bytes。本批只保存数据卡、文件库存和四个TFDS `dataset_info.json`，许可仅由数据卡声明，固定树没有独立LICENSE。
- L-PBF完整ZIP 6,193,524,730 bytes，MD5 `49280d…`，不入Git；保存Zenodo记录和官方README。数据为CC BY 4.0，软件未另列独立代码许可，故不把数据许可扩写成MIT等代码许可。

## 主要风险边界

- BWB所有策略共享9,800设计pool，独立不确定性单位是run/seed；Euler为20拟合+12留出，RANS只选择五个策略冠军。
- RPM-GPT的实验室频带留出不是未见试样；四井现场实验应按2个测试井而不是7,750个深度点计独立样本，并保留middle-zone负R²及loss劣于基线的不利结果。
- TacFiLM的公开train/val共享硬件、场景和固定指令，未披露采集批次/操作者分组；论文真实评估rollout和OOD数据未发布。
- L-PBF开发集层级拆分会受相邻层相关性影响，但最终评估的12个试件与6个开发试件分离；像素和层不能替代物理试件计数。

## 暂缓/排除

`candidate_review.csv`保留FINEST、RoboChrono、EgoProof、CADAgentBench、Wind2Damage、NEPD、TDL bearing、AnoPrune、OWA-LAD和MAPF仓储工件的证据缺口或泄漏风险。SeeingTouch已在13:39批次交付，本轮交叉复核命中后只去重，不重复计数。
