# 2026-12-08 公开来源筛选审计：FORGE 与 GD-HDD

本记录只记录准入审计与候选状态，不将不合格候选写入 datasets.csv / papers.csv。选题事实来自论文/出版方/数据发布页面；GitHub 仅用于本仓库交付与去重检查。

## 1. FORGE — AI × 智能制造候选，暂不进入主清单

- 论文：Xiangru Jian et al., *FORGE: Fine-grained Multimodal Evaluation for Manufacturing Scenarios*。
- arXiv 首次提交：2026-04-08 v1；最后修订：2026-04-12 v2。arXiv DOI：10.48550/arXiv.2604.07413。
- 正式会议版本：Findings of EMNLP 2026，题名调整为 *FORGE: Fine-grained multimodal evaluation for manufacturing quality assurance*。
- 论文实际实验：18种 MLLM；工件型号核验、表面缺陷检查、装配核验三项任务；真实2D图像和3D点云。项目页报告3,320个evaluation cases、14类工件、90个型号。论文还报告Qwen2.5-VL-3B领域SFT在留出制造场景上最高90.8%相对准确率提升。
- 复核结果：项目页给出任务级结果；例如WorkVeri image零样本GPT-5为74.7%、Gemini-3-Flash为72.2%，SurfInsp few-shot Gemini-3-Flash为47.1%。任务划分应进一步逐表复核，不能把评估case总数与独立工件数混为一谈。
- 数据入口：https://huggingface.co/datasets/AI4Manufacturing/forge 。当前页面显示需登录并同意分享信息后才能访问文件；dataset card 的Description/Structure/License均为Placeholder，无法从该数据发布页确认数据集许可。
- 许可判断：arXiv论文/论文文本的许可不能自动覆盖图像、点云及第三方材料。未取得明确数据许可前不下载、再分发或登记为合格开放数据。
- 结论：实际AI实验充分，但数据文件访问条件和数据许可未满足主清单要求；列为高优先级待核候选，不新增D/P编号。

证据：
- 论文及版本历史：https://arxiv.org/abs/2604.07413
- EMNLP正式版本：https://aclanthology.org/2026.findings-emnlp.888/
- 项目页及任务指标：https://ai4manufacturing.github.io/forge-web/
- 数据卡及访问提示：https://huggingface.co/datasets/AI4Manufacturing/forge

## 2. GD-HDD — AI × 机器人/机电一体化候选，暂不进入主清单

- 论文：Guo Yang, Zhibin Zhao, Yaohua Deng, Ruxu Du, Yong Zhong, *Artificial Intelligence for Fault Diagnosis in Harmonic Drives of Industrial Robots: A Comprehensive Real-World Dataset and a Review*。
- IEEE/ASME Transactions on Mechatronics Early Access；出版方记录日期2026-06-25；DOI 10.1109/TMECH.2026.3699839。
- 数据集：GD-HDD，两个数据部分。公开说明涵盖同步振动、伺服电机信号和高精度计量；12种工况；7种常见故障、3种双重复合故障和1种三重复合故障。
- Dataset 1：RB08工业机器人第5轴谐波减速器；3个负载（空载/3kg/8kg）、4档速度（1247/2492/3739/4985 rpm）；振动采样512 Hz，三个正交加速度传感器。页面列出二分类健康识别及噪声下多分类故障识别用途。
- Dataset 2：六轴工业机器人第4/5/6轴谐波减速器；振动采样2560 Hz，伺服在线数据采样800 Hz；含编码器位置/速度/跟踪误差及Hall电流/转矩信息。页面列出复合故障、半监督/少样本和缺失模态实验用途。
- 许可：数据说明明确CC BY-NC 4.0；下载需访问码。不得将其作为可商业再分发数据。
- AI实验准入审计：可见论文题名和摘要将工作定位为系统综述+数据集发布；当前可核对材料未能证明该论文对GD-HDD完成了一个有量化基准、模型对照和留出划分的原创AI实验。README中列出的“可用于”实验方向是建议用途，不等于作者已完成实验。
- 结论：数据本身很有价值，但不满足主清单“每个条目必须有可核对的实际AI实验”门槛。保留官方入口作为候选，不新增D/P编号、不镜像数据。

证据：
- 出版方记录：https://ieeexplore.ieee.org/abstract/document/11579435
- 作者数据说明/许可/下载入口：https://github.com/GDUT-YANGGUO/Harmonic-Drive-Dataset

## 3. 其他本轮筛选

- 2026-11-20 Springer *Distribution-guided synthetic data generation for data-scarce industrial inspection*（DOI 10.1007/s00170-026-19352-3）确有检测模型对比与外部数据验证，但核心实验使用专有工业数据，公开外部数据的逐项许可/规模和可复现划分不足；不作为开放数据主清单新增。
- 2026-11-24 Springer *Model-based detection of localized bearing faults in three-phase induction motors*（DOI 10.1007/s00202-026-03825-5）有真实实验室验证（四种采样率、五种负载，电压/电流测量），但属于参数估计的模型驱动故障检测，不是AI训练实验；不符合主清单AI实验门槛。
- KU Leuven Motor-Bearing Dataset（DOI 10.48804/AZC8LR，v1，2026-10-02，CC BY-SA 4.0）已在既有记录中；24个CSV文件、4种状态、3种转速、2个传感器位置，每文件约600,001样本。本轮不重复登记。

## 4. 仓库去重检查

检查了现有 datasets.csv、papers/papers.csv 和 README.md。当前主清单尚无FORGE或GD-HDD条目。由于二者均未达到全部准入条件，本轮只提交本筛选审计，不修改核心CSV/README，不分配D/P编号，也未下载或重新分发原始数据；因此没有声称生成数据SHA-256。

## 5. 后续核验优先级

1. FORGE：等待数据发布者补齐可访问的文件清单、明确数据许可、固定评估划分和可核对样本数。
2. GD-HDD：获取IEEE全文及配套实验表，确认是否存在作者实际运行的CNN/Transformer等基准实验、具体指标和独立试件划分；同时遵守CC BY-NC 4.0与访问码限制。
3. 工业检测：优先寻找具有开放原始图像、明确许可、真实产线留出测试和模型训练细节的非专有数据。
