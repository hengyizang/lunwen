# FDN：振动丰富机器人接触中的无传感器 wrench 预测审计

审计日期：2026-12-31 20:19（Asia/Shanghai）

## 论文与版本
Hyeonbeen Lee, Min-Jae Jung, Tae-Kyeong Yeu, Jong-Boo Han, Daegil Park, Jin-Gyun Kim, “Frequency-aware Decomposition Learning for Sensorless Wrench Forecasting on a Vibration-rich Hydraulic Manipulator”, arXiv:2604.12905 v1，首次提交 2026-04-14。Zenodo补充材料于2026-09-29发布，v1.0，DOI 10.5281/zenodo.23026021。论文旧于数据发布，日期分别记录。

## AI实验
Frequency-aware Decomposition Network (FDN) 从机器人本体状态历史预测未来多步六维wrench。将输出分解为低频确定性趋势和高频概率残差，并通过频率感知层调整输入频谱、施加输出频带先验。真实任务为6-DoF KnR HYDRA-UW3液压机械臂执行石膏块旋转磨削；输入包括6关节角、关节差压（替代关节扭矩）及由关节角因果Savitzky–Golay滤波估计的速度/加速度。训练标签/评估真值来自腕部HBK MCS10六轴F/T传感器，部署推理不需要F/T输入。

论文报告：在假设时间延迟下，高频带误差相对基线最多降低47%；预测1000 ms horizon在单CPU线程上用时11 ms；从RH20T迁移预训练使低频带误差额外改善8%。需注意8%为探索性迁移结果，高频动力学呈现域特异性。原文没有把该结果表述为跨机器人高频泛化。

## 数据与许可
Zenodo DOI 10.5281/zenodo.23026021，v1.0，2026-09-29发布，CC BY-NC-SA 4.0。归档说明含：
- 预处理后的石膏块遥操作磨削数据：data_hydraulic.tar，366.0 MB；
- RH20T公开数据的预处理子集：多个分卷，沿用RH20T原许可；
- 复现论文表格/图的模型checkpoint分卷。
Zenodo页面列出的文件合计18.6 GB；其统计区另显示374.8 GB data volume，口径不一致，不能混用。数据采样率100 Hz，采集日期：2022-07-16（Soft episodes）、2022-10-20（Stiff episodes）。归档仅提供预处理数据：episode bias对齐、15 Hz低通等；不是原始传感器原始采集文件。因而作为有AI实验和可访问数据的补充资源/候选，不声称满足“原始未处理数据”主清单准入。

## 复现与泄漏风险
Zenodo说明提供训练checkpoint；论文称代码可用，Zenodo指向项目代码。论文全文和归档需结合核实数据切分、episode级split和随机种子；复现必须按完整episode/采集日期/软硬石膏条件分组，不能把同一episode相邻时序窗口拆到训练与测试。RH20T子集须保留上游许可，不可因主归档CC BY-NC-SA而改写其授权。当前未下载归档，未计算本地SHA-256；页面MD5仅为发布者声明，不是本地校验。

## 结论
高价值AI×机器人接触/磨削数据与模型；由于只公开预处理数据且混合RH20T上游数据，暂列补充候选，不新建正式D编号，不将数据镜像至本仓库。
