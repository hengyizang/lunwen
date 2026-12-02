# THUD++ 数据、AI 基准与清洗审计

## 来源与时间

- 数据 DOI：<https://doi.org/10.5281/zenodo.18459791>，2026-02-04 创建并发布，record revision 4，无语义版本号。
- 论文 DOI：<https://doi.org/10.1038/s41597-026-07993-8>，2026-08-06 首发；当前 Version of Record 标示 2026-11-23。
- THUD++ 预印本 arXiv:2412.08096 于 2024-12-11 首发。旧论文日、当前数据日、期刊首发和当前版本日分别记录。
- Zenodo 记录许可：CC BY 4.0，公开访问。

## 数据覆盖

官方 Zenodo 四文件共 34,635,165,949 bytes：20,037,654,766-byte RGB-D.zip、14,597,085,368-byte Emulator_UnityProject.zip、419,423-byte Trajectory_Dataset.zip 与 6,392-byte README。官方 README 明确 Zenodo 的 RGB-D 仅为 demo，完整 RGB-D 通过作者 Google Drive 提供；因此 Zenodo 的 20GB 文件不能描述为全部 90,175 帧的完整固定版本，外部全量包也没有 Zenodo 文件级校验和。

论文报告 RGB-D 总计 90,175 帧，其中 5,191 帧来自 PUDUbot2/Kinect V2 真实采集，84,984 帧来自 Unity 合成；13 个场景、91 类、超过 2,000 万标注。真实采集 RGB-D 约15–30 fps，位姿来自40 fps V-SLAM和轮式里程计；时间对齐实测仍有0–3帧误差。

## 完整轨迹包实测

本批下载并保留完整 Trajectory_Dataset.zip。官方与实测 MD5 均为 946fa5a8c0a77f3a381e51a1a1e38fef，实测 SHA-256 为 9cc52f1714e02dc8ae4cfe0879930ff90d0e3d052cf786106e40a707a61cbc72。ZIP 解压为 Gym、Office、Supermarket 三个 TXT，合计 1,093,953 bytes。

逐行解析得到：

- 37,549 个 frame–pedestrian 位置观测；
- 三场景合计 6,343 个场景内唯一 frame ID；
- 三场景合计 1,259 个场景内 pedestrian ID；
- 每条记录四列、数值有限、无重复 scene+frame+pedestrian key；
- 每条轨迹内部 frame 步长均为10，未发现倒序；
- 以文件名坐标范围为准，有 Gym 26、Office 88、Supermarket 193 行超界。文件名范围可能只是场景近似边界，但官方 README 称其为 valid range，故保留为质量警告而不删除。

论文正文写 6,363 frames / 1,257 tracks，摘要则写“over 6,000 pedestrian trajectories”；三者均与当前官方 ZIP 不一致。清洗版 trajectory_clean.csv.gz 只统一列名、把 1.0 形式行人 ID 规范为整数并加 scene 字段，不删除超界值或缺帧。

## AI 实验与评估边界

论文实际运行六类基准：

1. F-PointNet、ImVoteNet、DeMF：真实 Canteen 与合成 Supermarket 的动态/静态 3D 检测。
2. ACNet、RedNet、ESANet、SA-Gate：RGB-D 语义分割。
3. NetVLAD、FeatLoc：两条随机序列重定位。
4. ORB-SLAM3、RTAB-Map、DynaSLAM：Gym/Office/Supermarket × 5/10/15 pedestrians 的九条固定合成序列。
5. Social-GAN、PECNet、Social-STGCNN：三场景轨迹预测，官方写 70%/15%/15%。
6. ORCA、DS-RNN、AttnGraph：500 个随机未见合成导航案例。

论文没有发布70/15/15的具体样本清单，也没有说明是否以 pedestrian ID、时间块或滑窗源轨迹分组。若先从同一人的连续轨迹生成重叠窗口再随机拆分，训练与测试会共享相邻时刻。严格复现应以 scene+pedestrian_id 分组，或按连续时间块留出，并公开窗口生成参数、随机种子和 split manifest。导航案例同样应固定 seed/manifest；当前结论只适用于该仿真器，不能解释为实机安全验证。
