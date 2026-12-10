# P246 / D460 — Dataset as Policy + SharpaDex v1.0 审计

审计日期：2026-12-10（Asia/Shanghai）

## 新论文 P246
- Jingliang Li, Daoyuan Zhu, Jindou Jia, Jiahua Dong, Tuo An, Yuxuan Hu, Yuman Gao, Jianfei Yang.
- *Dataset as Policy: Generalizing Dexterity through Agentic Composition*.
- arXiv:2612.14378 v1，首次提交 2026-12-09；尚为预印本，arXiv-issued DOI 10.48550/arXiv.2612.14378。
- 论文： https://arxiv.org/abs/2612.14378
- 作者项目页： https://jingliangli.com/DaP/

## 论文实际AI/机器人实验
DaP将SharpaDex人类遥操作示范按指尖力检测到的手—物接触变化切成contact snippets，按兼容的初末手状态建立图。给定新指令后，coding agent选择图路径，以双目视觉适配物体接触位姿、用指尖触觉缩放闭合动作，并为数据未覆盖的动作编写控制程序；执行中支持失败修订与成功片段记忆。此流程不对机器人策略进行新训练，也不采集新遥操作示范。

- 真机：Sharpa North，双臂、两只22-DoF SharpaWave灵巧手，每指尖触觉传感器。
- 新任务：三种未见瓶盖旋开；闪烁彩色光下抓放；数据集未包含的8阶段盐勺任务。
- 50次真机试验总成功率：DaP 80%，RAX（不使用contact snippets的coding agent）18%，π0.5（在SharpaDex 59任务上微调的VLA）0%。
- 8阶段任务：DaP 8/10成功。
- 三种瓶子：9/10、4/10、9/10；闪烁灯抓放10/10。
- DaP再生成50条已验证执行示范，π0.5微调后在新任务10次中9次成功。

这些是项目页公开的固定任务、每方法每case 10 trials；样本量仍小，未见跨机器人型号/操作者的重复统计或置信区间。不要把50次试验当作50个独立任务或广泛泛化证明。对照π0.5虽然在同数据集59任务上微调，但在这些新对象/新组合任务的成功率为0，反映该测试组合的差异，不代表所有VLA均失败。

## 新数据集 D460：SharpaDex v1.0
官方数据卡：https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0
- 当前官方数据卡快照：2026-12-10；v1.0。HF页面未提供可核实的独立首次上传日期，故不推断数据首次发布日。
- 28,993 episodes、32,396,172 frames、约300.0小时、30 FPS、59项任务、495 collection seasons、224,087条时间对齐语言片段。
- 机器人：两台7-DoF机械臂、两只22-DoF手；四路RGB相机加两路触觉视频；65D state/action，60D十指力/力矩；LeRobot v3.0与v2.1为同一示范的两种导出，不能相加。
- 官方页面当前显示总文件量约7.69 TB。
- 许可：CC BY-NC 4.0，非商业用途；禁止把它误记为CC BY 4.0或允许商业再分发。
- 数据卡只有train split，没有官方固定benchmark test split；明确建议按collection season拆分，跨任务泛化另留出task/task family。不能按帧随机拆分。
- 495 collection seasons是比episode/frame更合理的泄漏控制单位；同一season内近邻示范可能共享场景、布置与操作过程。
- 两种LeRobot格式是同一数据的双导出，不可重复计数。
- 本轮未下载或镜像7.69 TB数据；未计算数据文件SHA-256。由于CC BY-NC 4.0及体量限制，不制作再分发副本。

## 版本、时间与来源关系
- P246论文首次公开：2026-12-09。
- SharpaDex v1.0为论文使用的既有数据；数据卡未明确其首次公开日期。论文日期不能代替数据集发布日期。
- 项目页明确DaP使用SharpaDex v1.0；数据卡提供了独立的规模、schema、双格式说明及CC BY-NC 4.0许可。
- 不将DaP论文和SharpaDex数据集视为同一发布物。

## 准入判断
P246符合“有实际AI/机器人实验、可访问原始数据、明确版本与许可、可核对评估”的主清单条件。D460可列正式数据资源，但必须突出NC限制和无官方固定测试集。未下载/再分发原始数据。
