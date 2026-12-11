# DECO-50 / DECO 实验与数据审计（2026-12-12 03:19 Asia/Shanghai）

## 结论
本轮新增正式候选 P257 / D473。与仓库现有 papers.csv、datasets.csv 和主 README 去重：未发现 DECO / DECO-50 记录。只登记一篇论文与其配套数据，不把同一数据在四个仿真基准上的结果拆成多个数据集。

## 论文身份与日期
- 标题：DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation with a Plugin Tactile Adapter
- 作者：Xukun Li, Yu Sun, Lei Zhang, Bo-Sheng Huang, Yibo Peng, Yuan Meng, Haojun Jiang, Shaoxuan Xie, Guocai Yao, Alois Knoll, Zhenshan Bing, Xinlong Wang, Zhenguo Sun
- arXiv:2602.05513；首发 2026-02-05（以 arXiv 首次提交日记录）
- 同行评审版本：ICML 2026，PMLR 306:70113–70133；会议 2026-07-06 至 2026-07-11。
- PMLR页面未列独立DOI；使用 arXiv DOI 10.48550/arXiv.2602.05513，且保留PMLR正式出版入口。

## 数据身份、规模、许可
- 数据集：DECO-50；官方 Hugging Face：BAAI-Humanoid/DECO-50。
- 论文报告：50小时、超过5,000,000帧，真实双臂机器人遥操作采集；4个场景、28个子任务。
- Hugging Face 当前卡片：Apache-2.0；页面显示72,200 rows，估计23,429,290 rows，文件总量约1.61 TB。rows是托管平台数据行统计，不应替代论文的帧数或轨迹数。
- 数据集独立首发日与不可变版本tag未在当前卡片中明确披露；本轮以 2026-12-12 官方卡片快照记录，不推定数据首发日期等于论文首发日期。
- 结构含每episode颜色图像、左右末端触觉数组及 data.pkl；任务包括Pick and Place、Material Sorting、Waste Disposal、Assembly。
- 数据许可按数据卡声明Apache-2.0；第三方机器人/软件/仿真资产仍需各自遵守上游许可。

## 可核对AI实验
- DECO：将视觉、本体感觉与触觉解耦为专门条件路径的多模态Diffusion Transformer；轻量插件触觉适配器用于向预训练视觉策略注入触觉。
- PMLR论文摘要报告：真实机器人评估超过2,000 rollouts；平均成功率72.25%，较基线提高21%；触觉adapter额外提高10.25个百分点，复杂接触任务提升20%，微调参数少于模型参数的10%。
- 作者代码页当前还提供LIBERO、DexJoCo、UniVTAC、RoboTwin评估：LIBERO 50 trials/task，平均94.2%；DexJoCo 50 trials/task；UniVTAC 100 trials/task；RoboTwin 100 trials/task。将其标为代码页当前可复现实验补充，不误写成论文摘要所述的原始真实机器人2,000次试验。
- 复现资源：Python 3.10、PyTorch 2.6、CUDA 12.4；训练脚本与配置公开。README给出8×A100 40GB、200 epochs、batch size 1024的分布式训练命令；单GPU示例为500 epochs、batch size 128。

## 划分与泄漏风险
- 官方卡片/README说明按4个场景分别训练模型，数据可合并但需重映射 condition_indx。
- 本轮未找到公开、不可变的episode级train/validation/test manifest；不能声称存在明确物理episode留出。
- 真机rollout数量是策略评估单位，不能与5M图像帧或数据平台rows混为一谈。对复现实验应按完整episode、物体实例、子任务条件和采集session分组，不能随机拆相邻帧；若同一对象/场景的episode跨split，需限制泛化结论。
- 官方代码中各仿真基准的trial数与真实机器人rollout属于不同评估协议，不能横向混算。

## 下载、提取与校验
- 本轮没有下载数据二进制文件。数据约1.61 TB；当前执行环境DNS解析失败，无法实际获取文件字节。
- 因此没有提取、清洗、再分发任何子集，也没有生成或声称SHA-256。保留官方入口与许可，不镜像数据。
- 下一次可在具备网络和足够存储的环境中先按单个tar.gz episode shard抽样，再记录来源文件、episode数、字节数、SHA-256与许可归属。

## 正式索引处理
- P257：新增论文记录。
- D473：新增配套数据记录。
- D140/3D-ADAM、D09/FFF热像、P08等均未重复登记。
