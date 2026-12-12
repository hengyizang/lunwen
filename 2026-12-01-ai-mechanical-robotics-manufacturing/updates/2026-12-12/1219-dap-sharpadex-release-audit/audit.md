# DaP / SharpaDex 官方发布审计（2026-12-12 12:19 Asia/Shanghai）

## 判定
- 既有论文：P246；既有数据集：D460。**不新增编号**。
- 本轮属于实质数据发布信息补全：许可、总字节量级、episode/frame/season/annotation统计、双格式重复计数、split状态。
- 论文首次公开：arXiv:2612.14378 v1，2026-12-09。DOI: 10.48550/arXiv.2612.14378（arXiv-issued DOI；页面说明注册状态待定）。

## 论文与AI实验
Li et al., *Dataset as Policy: Generalizing Dexterity through Agentic Composition*.
- Sharpa North；两条7-DoF机械臂、torso、两只22-DoF SharpaWave手；每指视觉触觉，触觉6轴wrench 30Hz；头部立体相机和两腕相机480×480@30Hz。
- 数据源SharpaDex v1.0：28,993遥操作示范、59任务、约300小时。
- 以指尖法向力阈值1 N定位接触变化，按手分段：56,904 grasp + 99,320 manipulation + 55,423 release = 211,647 snippets。
- 方法：接触片段图 + coding agent检索/组合；双目视觉拟合新物体并重定位contact frame；指尖触觉闭环调整抓握力度；动作不可由片段覆盖时由agent写代码。
- 真机比较：五个测试case，每方法每case 10 trials，共50 trials。DaP 40/50=80%；RAX 9/50=18%；fine-tuned π0.5 0/50。三种未见瓶盖9/10、4/10、9/10；闪烁灯pick-place 10/10；八阶段盐任务8/10。
- RAX与DaP共享Claude Opus 5.5及机器人接口，区别为DaP有contact snippets；但DaP/RAX在评估前可在机器人上生成和优化任务程序，属于任务级准备，不能当作完全未经适配的零样本。
- 另一个data-engine实验：DaP在新水果入碗任务收集50条已验证执行；π0.5在这50条上微调后9/10成功。此实验不并入50次主比较。
- 小样本限制：每case仅10次，瓶2只有4/10；未报告置信区间。数据是同一Sharpa North型号另一台机器人采集，场景/照明/桌面/相机位置变化，但不是跨机器人型号/手型迁移。

## 官方数据发布核验
数据集：SharpaDex v1.0
- 官方入口：https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0
- 官方数据集官网：https://sharpadex.sharpa.com.cn/
- 版本：v1.0；HF main为可变分支。页面记录有552 commits；需复现实验时固定实际下载commit SHA与season清单。
- 规模：28,993 episodes；32,396,172 frames；约300.0h@30FPS；59 tasks；495 collection seasons；224,087 temporal language segments；45 skill labels；6路同步视频；60维指尖wrench；7.69TB。
- LeRobot v3.0与v2.1每个season均有，二者是同一示范数据的两种导出；不能将episodes/frames翻倍。
- 官方许可：CC BY-NC 4.0。允许非商业分享/改编并需署名、链接许可、标明修改；商业使用禁止。该许可不自动覆盖依赖的外部资产或下游模型。
- 无官方固定benchmark split。发布按task与collection season组织；官方要求用户记录任务/season划分。建议按完整season及任务留出，不能随机拆帧/窗口。
- 数据卡的185,855 rows是Hub viewer行数，不是episode数；不得混用。
- 部分任务名、场景/子任务注释随season变化；优先使用对应season随包metadata。

## 再分发/提取审计
- 总量7.69TB；本轮没有下载或提取原始episode，未制作子集、未计算SHA-256。
- 原因：当前任务只需修正官方规模/许可/划分记录；任意抽取视频帧会产生较大派生资产且须逐项检查图像/人物/上游权利。没有把网页统计伪装为本地校验结果。
- 建议可复现实验：先选一个体量可控任务（如assemble_gears_on_base或insert_plug_into_socket），固定HF commit与season；以season为group做train/val/test，报告episode级成功率；避免同一episode的多帧跨split。

## 本轮更新
- 更新papers.csv中P246限制/发布信息。
- 更新核心README。
- 新增本批次audit.md与sources.md。
- 不修改D460 ID，不复制大体积数据。
