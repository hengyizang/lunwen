# 2026-12-12 05:19 — LESS 触觉成像数据与论文 v2 审计

## 本轮结论

新增 **P258 / D474**。这是一次有实质论文修订（arXiv v2，2026-12-06）的机器人触觉成像研究增量。数据不是12月新采集：Zenodo记录分别于2026-05-03、2026-05-24发布/创建，须与论文修订日期分开记录。

## P258 — More with LESS: Local Scene Representations for Tactile Imaging

- 作者：Zohar Rimon, Elisei Shafer, Tal Tepper, Daniel Kozin, Alon Malka, Roy Holland, Aviv Tamar。
- RSS 2026，DOI：10.15607/RSS.2026.XXII.167。
- arXiv:2606.14344；v1首次提交2026-06-12；本轮审阅v2，修订日期2026-12-06。v2不是首次公开日期。
- LESS（Local Encoder for Spatial Sensing）把触觉场景表示为二维空间网格上的局部GRU编码器；每个编码器只处理其空间感受野内的pose-force序列，共享权重。Force-Location Encoder融合局部化位置编码与力读数；解码器预测未来力并将局部latent经转置卷积拼接成2D/3D内部结构图像。
- 数据采集：Franka Panda + 三套电动剪式升降台，Xela uSCu ALHA触觉传感器100Hz；40个insert、8个shell；约30天近连续采集、约800小时触觉交互；MRI（3T Siemens Prisma）提供内部结构ground truth。每个phantom在data-poke/data-primitive各采100条轨迹，data-handheld每个phantom 70条。
- 实验：三随机种子（train/test split与初始化）。3D训练结果F1 83.5±0.7%；零样本组合泛化中，仅以单inclusion训练，测试未见多inclusion phantom时LESS F1 71.1±0.0%，GLOBAL 44.6±1.3%；4倍底面积large phantom上LESS 71.3±3.6%，GLOBAL 1.1±0.5%。手持测试F1 41.3±2.9%（含primitive训练）对34.7±4.2%（不含primitive）；手持CoM误差仍为8.4mm，机器人设置为1.6mm，不能忽略域差。
- 复现：作者项目页列出Python 3.9、两阶段训练（先表征学习、冻结后训练图像重建）、WandB sweeps；下游配置中的checkpoint run ID需人工从Stage 1运行结果填入。代码MIT；数据Zenodo记录各自CC BY 4.0。
- 适用边界：这是软体phantom/MRI重建研究，不是人体临床诊断验证；实机采集主要依赖Franka平台，手持部分是小规模proof-of-concept。OOD是phantom形状/多inclusion与大尺寸留出，不等于跨设备、跨患者或临床泛化。

## D474 — LESS Artificial Palpation data release set

将同一论文实验所需的多个官方Zenodo组件合并为一个逻辑数据集条目，但逐个保留DOI、版本和日期：
1. Artificial Palpation Poke-Orientation Dataset，Zenodo record 20001263，v1页面日期2026-05-03，DOI 10.5281/zenodo.20001263，48.6GB；页面提示存在较新版本，当前可见v1记录与latest版本之间的差异尚未解析。
2. Artificial Palpation Primitives Dataset，record 20367198，v2，页面记录创建/修改2026-05-24，DOI 10.5281/zenodo.20367198，19.3GB。
3. LESS OOD Dataset，record 20367501，v1，2026-05-24，DOI 10.5281/zenodo.20367501，合计6.4GB（handheld 14.0MB、poke_big 820.3MB、poke_multi 5.6GB）。
- 三个Zenodo页面均显示CC BY 4.0。仅按页面许可登记，不推断其涵盖第三方MRI/传感器软件之外的其他权利。
- 规模单位优先用论文报告的约800小时，不将轨迹、触觉采样、MRI体素或压缩文件混成同一单位。
- 官方项目页称主训练集合并poke与primitive；数据集Zenodo说明中poke包描述为data-v1与orientation的并集。不同版本/子集的术语存在歧义，复现时必须保留原始目录及元数据，不把文件包数量视作独立trajectory数量。
- OOD record提供未见多inclusion、大phantom与handheld数据；paper中零样本组合测试只在data-poke单inclusion训练后评估专门制造的未见phantoms。
- 本轮尝试下载14MB handheld ZIP，但执行环境DNS无法解析zenodo.org，下载失败。没有解压、清洗、镜像、重分发或计算本地SHA-256；Zenodo页面给出的MD5仅作为发布方元数据，不冒充本地校验。

## 其他候选筛选

- 电机合成振动研究（Kozhubaev等，Automation 2026-11-16，DOI 10.3390/automation7060190）：8000个1秒合成片段、8类，RF/XGBoost/WDCNN/STFT-CNN/CWT-CNN/PatchTST；合成集Macro-F1 99.6–99.8%，但zero-shot到真实CWRU时仅21–42%，真实CWRU其他负载训练可达RF 95.5%、1D-CNN 93.2%。合成数据与生成代码仅按请求提供，故不进入开放数据主清单；CWRU是既有外部数据源，不新建重复D编号。
- KROVER-AID多传感器诊断（Springer 2026-09-18，DOI 10.1007/s10791-026-10479-1）：振动/电流/扭矩，Kronecker fusion + UNVAE + ERM，报告约99% accuracy、98.5% AUC、2048样本窗1.61ms；数据仅向通讯作者申请，不满足开放原始数据条件，不新增P/D。
- UMFDD v2（Mendeley 2026-11-23，DOI 10.17632/3bz24t6tf4.2）是本仓库既有D28；不重复新增。它整合多个来源，统一单位并非跨物理设备完全独立留出。
- HRC operator trajectory Zenodo v2（2026-11-30，CC BY 4.0，42.8MB）尚未找到与该版本严格对应且可核对实际模型实验/完整基准的出版方或作者论文，故暂缓。

## 交付/完整性

- 新增P258、D474；更新papers.csv、datasets.csv、README.md。
- 没有将原始数据复制到仓库；只保留官方入口与许可证信息。
- 未运行独立子智能体；当前可用工具中没有可验证的子智能体执行接口。未发现专用Exa工具，检索使用出版方、arXiv、RSS proceedings、Zenodo及作者官方项目页。
