# PRISM — Precision and contact-rich Real-world Industrial Skill dataset

审计批次：2026-12-11 12:19（Asia/Shanghai）  
正式登记：P254 / D471  
方向：AI × 机器人、AI × 机电一体化、AI × 智能制造

## 结论

准入。PRISM同时满足：真实工业接触操作数据、可访问的官方数据托管页、明确Apache-2.0数据许可，以及在同一研究中可核验的真实机器人模仿学习实验。论文不是仅有数据规模宣称：作者训练ACT、Diffusion Policy（DP）和π0，并在Realman双臂平台的三项任务上进行实体机器人评估。

## 论文与日期

- Tengbo Yu, Jiahao Wu, Hanning Wang, Rui Chen, Chuanhou Liu, Chuang Sun, Hangxin Liu.
- *PRISM: Precision and contact-rich Real-world Industrial Skill dataset with Multimodal sensing*.
- arXiv:2608.17962 v1，首次公开2026-08-18。
- IROS 2026会议论文，页码6547–6554；DOI 10.1109/IROS61738.2026.11777370。
- arXiv日期与会议出版记录分别记录；不把会议举办日当成数据集首次发布日。

## 数据版本与访问

- 官方作者项目页链接至ModelScope数据仓库。
- ModelScope：Turboyuuuu/PRISM；页面显示53.02GB、Apache License 2.0、updated 2026-09-29、页面累计下载量52,820（平台动态指标，不是数据规模）。
- 论文报告25+工业操作任务、5,000+机器人轨迹、5,000+配对人类示范、45+小时、约2,700万张视觉及视触觉图像。
- 多视角RGB-D；6DoF力/力矩100Hz；视觉15Hz；视触觉图像256×256、30Hz；关节状态/力矩15Hz。触觉仅覆盖部分episode，不能表述为每条轨迹都有触觉。
- 数据跨Franka、Realman、LEJU三类平台/配置；三种遥操作方式：外骨骼、tracker、VR；8名采集志愿者。
- 数据页可访问且声明Apache-2.0。首次上传日期与不可变revision/commit本轮未核实，故将2026-09-29只记作页面更新日，不冒充首发日或固定版本号。

## 实际AI实验

作者比较ACT、Diffusion Policy、π0，在Realman双臂机器人上测试：
1. 电子元件插拔；
2. 游标卡尺包装；
3. 传送带分拣。

训练先用全PRISM约5,000条示范预训练，再对目标任务微调；任务数据量比较100/200条，每个配置在真实机器人上重复20次。采用LeRobot v3.0数据格式和官方baseline配置；π0示例总优化30,000步（3,000预训练、27,000微调），action chunk=15，对应15Hz下1秒。

200条任务示范下成功率（每格20次）：
- ACT：插拔10%、卡尺包装45%、传送带分拣25%。
- DP：插拔5%、卡尺包装50%、传送带分拣25%。
- π0：插拔20%、卡尺包装80%、传送带分拣75%。

100条任务示范时：
- ACT：5%、30%、15%；
- DP：0%、25%、10%；
- π0：10%、65%、50%。

预训练对照并非所有格子都改善：ACT插拔10%不变，DP传送带25%降至20%；π0三个任务均改善（20→25、80→85、75→85）。论文正文“consistently improves”表述与表V部分数字不一致，主清单按表格原值记录，不重复作者概括性结论。

遥操作数据质量实验中，exoskeleton示范优于VR示范；但评估仍在与采集相同Realman平台/场景附近，不能解释为跨本体零样本泛化。

## 划分、泄漏与复现风险

- 论文没有发布可独立核验的固定train/validation/test episode manifest，也没有证明三项真机评测episode与预训练全集在对象实例、场景、操作者、采集session层面完全隔离。
- 任务特定200条示范与全数据集预训练的去重/来源关系需进一步核实；在复现实验时必须按源episode、session、对象实例、操作者、场景和任务模板分组，不能随机拆帧。
- 约2,700万图像是帧/图像单位，不是独立示范或独立实验数；主要实验统计单位为每配置20次真机trial。
- 当前baseline仅在Realman上评估，尽管数据包含多本体，不能据此宣称跨Franka/LEJU/Realman策略迁移已被证明。
- 论文声称同步和校准，但不同传感器原生频率不同，使用时间戳索引/近邻匹配或插值；精确同步误差分布仍应在复现时检查。
- 论文称采用LeRobot v3.0与官方配置；本轮未下载数据、未执行训练或真机复跑，未核实模型checkpoint、所有随机种子和完整硬件校准文件。

## 数据再分发与本轮处理

Apache-2.0由ModelScope数据卡明确声明，可按许可证条件使用与再分发；仍应保留上游归属、NOTICE及数据来源元信息。本轮未下载53.02GB数据、未提取/清洗子集、未生成SHA-256，故不提供本地镜像或校验和声明。

## 一手证据

见同目录sources.md。