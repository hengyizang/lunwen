# ME-AD — Progressive Robotics Anomaly Detection Dataset

审计日期：2026-12-25（Asia/Shanghai）  
方向：AI × 机器人 / AI × 机电一体化  
准入判断：**符合候选主清单条件；建议正式收录，但数据 DOI 必须先澄清**

## 论文与数据记录（日期分开）

- 论文：Giulio Giacomuzzo et al., *Anomaly detection in industrial robotics: A novel dataset and benchmark method*.
- 期刊：Robotics and Computer-Integrated Manufacturing。
- DOI：10.1016/j.rcim.2026.103453。
- 在线出版日期：2026-10-30（Epub / online date）；部分索引给出2027-04-01卷期日期，不能把未来卷期日期当首次发表日期。
- 数据集：ME-AD, Zenodo v1，页面标注发布于2026-06-23。
- Zenodo页面 DOI：10.5281/zenodo.20817531。
- MERL官方ME-AD页面却链接至10.5281/zenodo.20817530。**两个DOI末位不同，属于未解决的发布元数据冲突**；引用和下载前应以作者/MERL确认的规范记录为准，不应静默任选其一。
- 官方入口：[MERL项目说明](https://www.merl.com/research/downloads/ME-AD)，[Zenodo页面](https://zenodo.org/records/20817531)。

## 原始数据与规模

数据来自一台 Mitsubishi Electric RV-7FM-D1-S15 六自由度机械臂的循环 pick-and-place 操作。研究者在第3关节执行器中移除齿轮箱润滑剂，造成逐步机械磨损，记录了从健康状态到机械故障的渐进退化过程。

- 约17,000个 pick-and-place cycles。
- 7个operation tasks，覆盖3类motion families。
- 每周期约280 Hz。
- 每样本包含6关节位置（rad）、6关节速度（rad/s）、6关节加速度（rad/s²）、6关节力矩（Nm），共24个通道。
- 原始CSV按cycle组织；另提供清洗后的Pandas DataFrame（PKL）、低通滤波信号、7个预配置异常检测任务及任务生成/处理脚本。
- 解压后约10 GB；Zenodo单一ZIP文件页面标示10.8 GB。
- Zenodo文件页面列出的MD5：c74dedb954931034d1870db8cd13e33b。此值是发布页MD5，不是本次下载后重新计算的校验和。

## 实际AI实验

论文提出半监督、动力学模型驱动的异常检测方法：
- Gaussian Process Regression（GPR）学习机器人动力学；
- 以预测不确定性感知的异常分数检测偏离健康动力学的行为；
- 评估渐进关节退化，并测试未见运动轨迹/运动条件及执行速度上的迁移。

公开摘要与数据记录足以确认存在实际模型和跨轨迹/速度评估。当前本次可访问的出版方全文内容未提供可核验的完整数值表、精确AUROC/F1、阈值、提前预警周期或置信区间；因此本审计不编造这些指标。正式复现实验应以论文全文与Zenodo包内README、Tasks目录的预配置split为准。

## 许可、复现与风险

- Zenodo数据许可：CC BY-SA 4.0；署名、相同方式共享。可按许可再分发，但需保留归属与许可，并对改编材料遵守SA要求。
- MERL官方页面将数据提供给研究社区作非商业用途；实际使用应同时遵守MERL附加条款（如适用）及Zenodo记录条款，发生冲突时先向发布者澄清。
- 官方包约10.8 GB，不属于适合本轮直接镜像的小型数据；本轮未下载、未解压、未清洗、未生成本地SHA-256。
- 约17,000 cycles来自同一台机器人、同一关节故障诱发机制；cycle不是独立设备。不能据此声称跨机器人/跨硬件泛化。
- 7个预配置任务包含healthy/faulty split；应按完整cycle、operation group和时间顺序隔离，不能随机拆窗口。渐进退化具有时间依赖，随机切窗可能造成相邻周期泄漏。
- 只有一个被诱发的关节润滑缺失故障，故对其他故障模式、不同机器人型号、不同负载和环境的外推仍未知。
- GPR模型与数据处理脚本有助于复现，但应进一步核验论文补充材料中的核函数、超参数、阈值校准及每个任务的具体train/test cycle清单。

## 与本仓库既有内容的关系

本次对 hengyizang/lunwen 的核心 README 进行检索，未发现 ME-AD / Mitsubishi Electric Anomaly Detection 既有登记；GitHub issue/PR检索也未找到该名称的既有条目。此次仅新增独立审计批次，不分配P/D编号，待核心索引合并时按全库最新编号顺序统一分配，避免与并行PR冲突。

## 待解决事项

1. 请作者/MERL澄清Zenodo DOI 20817530与20817531哪个是规范记录。
2. 获取并核对论文全文实验表、7项任务具体划分和数值指标。
3. 下载完整数据后验证ZIP完整性、目录规模、cycle数、README与split manifests，并自行计算SHA-256。
