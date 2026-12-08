# SoftVTBench 数据与实验审计（2026-12-08）

## 判定
新增 D239 / P226。研究与数据均可从作者/官方发布页访问，存在真实可核对的策略实验；但公开托管覆盖、论文声称规模及许可边界不完全一致。仅登记官方入口，不下载、镜像或再分发任何数据/资产。

## 论文身份与日期
- 主要实验全文：arXiv:2608.18701，v1 首次提交 2026-08-19。
- 早期版本/早期论文记录：arXiv:2607.04234，v1 2026-07-05，v2 2026-08-19，标注 Early Version / accepted by ECCVW。
- 作者项目与代码README仍引用2607.04234；较完整实验文本为2608.18701。二者题名略有差异且共享同一作者/数据体系，本次不把早期记录另计为第二篇论文。
- 数据镜像在作者代码README中记为2026年7月上线；未核实到精确首发日。2026-12-08为本轮核验快照，不冒充数据发布日期。

## 数据范围
- 论文/项目主页口径：4,000条专家示教、40个pick-and-place任务、4套、50+资产，20 Hz。
- 当前代码README标示托管公开版本为1,628条示教、33资产：Object-Soft 500、Spatial-Soft 500、Object-Rigid 421、Spatial-Rigid 207。应以可核实的当前公开覆盖为可下载规模；4,000仅作为论文设计/总数据口径，不可当作当前完整公开下载量。
- 同步流：第三人称及腕部RGB、双指触觉RGB/marker motion、本体状态、语言、动作；软体套件另有策略不可见的FEM状态、接触/drop事件。
- 仿真：Isaac Sim 4.5、Isaac Lab 0.41.3、Franka Panda、GelSight Mini模拟触觉；物理60Hz、控制/观测20Hz。
- 当前公开数据仓库：Hugging Face Arthur12137/SoftVTBench；ModelScope同名镜像。文件/资产拆分目录见sources.md。

## 许可与再分发
- 当前HF数据卡检索结果声明Apache-2.0；但旧归档数据卡明确要求在取得所有资产书面再分发许可前保留license: other，并特别禁止未经许可镜像eval-assets/及soft-assets/。代码仓库Apache-2.0不能自动覆盖数据、场景、纹理、触觉运行时、LIBERO/Tabero/NVIDIA第三方资产。
- 因许可声明存在历史冲突且按资产许可仍不完整，本轮不下载、不清洗、不镜像、不再分发任何数据文件或资产。用户可访问官方HF/ModelScope入口；使用前逐目录核对最新dataset card及第三方声明。

## AI实验
- 主要论文比较Diffusion Policy、π0.5、FastWAM；每个policy家族配vision-only与visuo-tactile配置，另有π0.5的binary/continuous gripper action消融。
- 关键指标：Task Success Rate (TSR) 与 Deformation-aware Success Rate (DSR)。DSR要求任务完成且全程峰值归一化FEM变形不超过对象专属阈值；策略看不到评估用FEM状态。
- ID：每套/每配置500个held-out episodes（每任务50）；OOD：两个soft套件各有9种单因素条件，每条件复用对应ID任务、初始状态和seed，总计每套/配置900 episodes。OOD改变照明、质量、Young's modulus。
- 论文结果示例（Object-Soft）：Diffusion Policy VO-C TSR/DSR 37.4/33.6%，VT-C 40.0/30.4%；π0.5 VO-C 41.6/38.4%，VT-C 41.4/35.0%；FastWAM VO-C 62.0/58.0%，VT-C 57.6/54.4%。Spatial-Soft FastWAM VO-C 37.0/36.6%，VT-C 56.4/56.0%。触觉不是普遍提升ID峰值，但OOD六组TSR比较全胜、DSR五胜。
- 重要负面结论：12个ID配置均有任务完成但超过变形容差的rollout；Diffusion Policy VT-C的Object-Soft与Spatial-Soft各有24%的成功轨迹不满足变形阈值。
- 当前公开代码v0.1主要开放π0.5训练/闭环评估工作流，8 GPU默认、global batch 256；评估默认每任务50 episodes。训练环境分离：Isaac Sim/Isaac Lab评估端Python 3.10，OpenPI训练端Python 3.11，保留lock文件。完整论文比较的Diffusion Policy/FastWAM不等于当前代码包全部一键可复现。

## 数据泄漏/评估边界
- 论文固定train、ID与OOD split，且每次ID/OOD复用配对任务/初始状态/seed，便于单因素因果比较。
- 不应将OOD九条件视为独立新任务或独立采集示教。
- 论文/项目页4,000总示教与当前代码README/HF可见托管1,628示教、33资产不一致；当前HF目录数据卡又声明4,000 videos，需维护者澄清release completeness。清单采用1,628作为当前代码README明确列出的公开覆盖，并把4,000作为论文总口径。
- 所有结果均来自Isaac仿真，不能视作真实Franka/GelSight物理机器人验证；FEM阈值是benchmark操作性安全标准，不是材料破坏或现实伤害阈值。
- 视触觉增益受动作空间和训练batch差异影响；论文明确指出Diffusion Policy/FastWAM部分VT配置有效batch较小，π0.5的binary/continuous对照才是较干净的动作粒度消融。

## 本轮执行边界
- 已核对论文全文、作者项目页、代码README、HF当前与归档数据卡。
- 未下载数据文件，未生成或声称SHA-256。
- 未启动独立子智能体；未使用专用Exa接口。
