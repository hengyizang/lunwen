# AI × 机器人：高速人手物体交互与时序视触觉抓取稳定性
核验日期：2026-12-21（Asia/Shanghai）
本批次：1519-robotics-dexterity
新增：P268/D479、P269/D480。未镜像原始数据；两项数据许可均限制商业再分发/改编，且体量较大。

## P268 / D479 — DexHOI
**论文**：Leiyao Cui, Lifang Liang, Lecheng Ruan, Zihang Zhao, “DexHOI: A Dataset of High-Speed Hand-Object Interactions for Understanding and Learning Dexterous Manipulation,” arXiv:2611.39826v1，首次公开 2026-11-29。DOI: 10.48550/arXiv.2611.39826（arXiv DOI，不是期刊DOI）。
**官方入口**：
- 论文：https://arxiv.org/abs/2611.39826
- 项目：https://dexhoi27.github.io
- 数据：https://huggingface.co/datasets/Leiyao-Cui/DexHOI
**数据版本与规模**：HF数据集首次可核验创建时间 2026-12-01；核验revision ed3b8d9fcd6c7d2dcaa98e94fabf5bdcdd0c403b（需后续固定更完整commit）；272序列、16名参与者、17类任务、30个物体、10,553,992 RGB帧；8路同步RGB（7外部+1头戴）、400Hz、1920×1440。每帧提供手部分割、MHR/MANO手部重建与6D物体位姿。HF索引显示总量约354,058,895,509 bytes（约354GB）；数据卡另有发布镜像/浏览页面口径，不能把较小页面缓存体积当完整仓库总量。
**许可**：数据录制、标定、作者原创标注为CC BY-NC 4.0；第三方网格组件/艺术资产保留各自条款。非商业使用，须署名并标注修改；不可将第三方资产一并按CC许可再授权。访问/下载需接受发布方条件。代码与MHR_Hand checkpoint另为Apache-2.0，不等于数据许可。
**实际AI实验**：
- Egocentric hand reconstruction：HaMeR、HaWoR；14 subjects训练、2 subjects测试。HaMeR fine-tune后MPVPE/MPJPE从27.34/28.46mm降至11.07/11.08mm；HaWoR从22.64/23.67mm降至9.86/9.89mm。
- Hand-conditioned object dynamics：DeXplicit及自建autoregressive world model；同样14/2跨参与者划分；报告400Hz条件下ATE 13.93mm、ARE 26.13°、RTE 0.75mm、RRE 1.33°。频率消融30/60/120/200/400Hz保持34-step预测长度，故物理预测时长随频率变化，不可把频率效应完全归因于数据量。
- Dexterous robot learning：MuJoCo Warp 2kHz仿真；以单条pen-spinning序列为参考，每只手/每条参考序列单独训练30k RL steps；Wuji Hand 2和Sharpa Wave W01跟踪成功率分别92.36%和90.52%。这是仿真策略跟踪，不是真机成功率。
**复现/风险**：论文称25条pen-spinning序列尚待发布（HF卡TODO），而机器人学习实验依赖pen-spinning参考序列；公开数据完整性对该部分复现构成限制。机器人学习按单序列训练，不代表跨序列泛化。手重建与动力学使用subject-disjoint划分，避免同一参与者泄漏；但同一对象/任务仍可能跨参与者。人手动作并非原生机器人控制命令，跨具身映射是额外建模问题。未发现固定统一benchmark split文件或seed清单。
**交付决定**：正式收录论文与数据记录；不下载/镜像354GB数据，不抽取图像或网格，不计算本地SHA-256。

## P269 / D480 — Temporal Visuo-Tactile Grasp Stability
**论文**：Ken Nakahara, Aleksei Buvailik, Prokhor Kotov, Roberto Calandra, “Temporal Visuo-Tactile Learning for Dexterous Grasp Stability,” arXiv:2610.10283v1，首次公开2026-10-07。DOI: 10.48550/arXiv.2610.10283。
**官方入口**：
- 论文：https://arxiv.org/abs/2610.10283
- 作者项目页：https://lasr-lab.github.io/dexterous-grasp-stability/
- TU Dresden OPARA数据记录：https://doi.org/10.25532/OPARA-1588
**数据版本与规模**：OPARA记录日期2026-10-08；10,000次真实机器人抓取试验、200个日常物体。平台为7-DoF xArm7、16-DoF四指Tilburg Hand、每指Digit 360触觉传感器、RealSense D435i。记录外部RGB-D、本体感知、四路触觉图像/音频/IMU/压力及动作命令，含阶段时间戳和稳定/不稳定标签；试验稳定定义为抬起后3秒不掉落。OPARA列出archive_listing.txt及data01–data19共19个压缩包，单包约37.69–75.60GB，总体约1.0TB级（以OPARA逐文件列表为准）。
**许可**：数据HDF5试验、参考图与dataset.csv为CC BY-NC-ND 4.0（由作者发布说明/代码仓库许可清单标示）；不可商业使用，也不可分发改编版本。代码src为MIT，项目页模板CC BY-SA 4.0；各项许可不可混用。原始数据公开可申请/下载，但体量巨大。
**实际AI实验**：VideoMAEv2时序视觉/触觉编码器 + Transformer本体感知与触觉序列分支，跨模态、跨时间、跨手指注意力融合，预测pre-lift稳定性。5-fold object-disjoint CV，所有验证对象的抓取记录留在对应fold；视觉+本体+触觉平均准确率83.55%，移除触觉降至79.56%；ResNet-Transformer 81.42%，VideoMAEv2 83.55%。在线部署为lift/regrasp gate，在20个训练未见物体上每物体10次/策略，触觉gate执行抬起成功164/200=82.0%，比无触觉gate高10.5个百分点。
**复现/风险**：随机抓取和物体级划分降低同物体泄漏风险；真机测试仅20个未见物体，且200次试验来自单平台、同一机械手/传感器配置，不证明跨机器人或跨传感器泛化。传感器数据异步记录，复现需按时间戳/phase start重采样，不能直接把原始异步帧视为同步。作者公开可视化/重采样工具，但项目页没有承诺完整训练代码；需核对论文补充材料。
**交付决定**：正式收录；不下载/镜像约1TB原始数据，不制作改编子集，不计算本地SHA-256。

## 本轮排除/暂缓
- SAGE-LabBench（arXiv:2612.01851，2026-12-01）：10项真实wet-lab任务、Flexiv Rizon 4与Franka Research 3、2,000示教/53.67h；InternVLA-A1.5与pi_0.5总体成功率67.8%/67.5%，长时任务最高平均56.3%，WAM 18.1%。但本轮未从作者/机构官方数据页核实可访问原始数据版本及许可，故不进入正式清单。论文：https://arxiv.org/abs/2612.01851。
- Dataset as Policy / SharpaDex：已在既有P246/D460覆盖，不重复登记。
- HuGEM：数据托管入口与独立许可仍未核实，不新建编号。
