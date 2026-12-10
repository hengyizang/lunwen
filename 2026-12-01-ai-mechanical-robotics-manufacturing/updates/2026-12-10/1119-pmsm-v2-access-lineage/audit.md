# PMSM Drive Fault Dataset：v1→v2→v3 可访问性与论文实验关联审计

审计日期：2026-12-10 11:19（Asia/Shanghai）  
既有登记：P13 / D14  
本次性质：既有记录的版本与访问状态补证；不新增论文或数据集编号。

## 结论

D14 已登记该数据资源的 v3（Zenodo record 24275093）及其扩展内容。本轮从出版方和Zenodo记录核实出一个此前需要明确写入的版本链：

| 版本 | Zenodo记录 | 首发/版本日期 | 文件访问 | 许可证 |
|---|---|---|---|---|
| v1 | [22744390](https://zenodo.org/records/22744390) | 2026-09-14 | Restricted，文件需登录权限 | 记录元数据列CC BY 4.0 |
| v2 | [23367145](https://zenodo.org/records/23367145) | 2026-10-14 | Open；17.1 MB Training_constantspeed.zip可下载 | CC BY 4.0 |
| v3 | [24275093](https://zenodo.org/records/24275093) | 已在既有D14登记 | 既有登记记录为7个文件、约1.651 GB | CC BY 4.0 |

因此，不能笼统说“论文引用的数据一直受限”：论文的Data Availability Statement指向v1 DOI（22744390），而同日发表的v2（23367145）已经提供公开下载。v3是后续既有登记，不是本轮新增。

## 论文与AI实验

出版方论文：

- Mazzone, Alessandro; Di Rito, Gianpietro; Lucarini, Marco.
- *Development and Model-in-the-Loop Validation of a Neural-Network Algorithm for the Detection and Isolation of Faults in PMSM Drives for UAV Propellers*.
- Actuators 2026, 15(10), 539.
- DOI: [10.3390/act15100539](https://doi.org/10.3390/act15100539)
- 出版日期：2026-10-14。

模型为6输入、75隐藏单元、10输出的前馈神经网络，识别健康、六类MOSFET开路故障和三类相开路故障；NN输出再经Stateflow counter逻辑完成故障隔离。

主要实验协议：

1. 数据由MATLAB/Simulink R2024a高保真PMSM+FOC+逆变器+UAV螺旋桨气动模型生成；采样链10 kHz。
2. 每条仿真run按恒定参考转速生成时间序列；故障在仿真中点注入，健康类占比约50%，存在明显类别不平衡。
3. 10-sample固定窗口平均；按完整参考转速划分，6300/6400 rpm作为测试，6200/7000 rpm作为验证；标准化均值/方差只从训练集估计。
4. 75隐藏单元最终模型重复训练20次：训练准确率94.86±0.33%，验证95.12±0.33%，测试95.01±0.27%。
5. 瞬态MIL评估覆盖14个初始速度、九种故障；参数鲁棒性测试对电阻R、电感L各取50个值，形成2,500组参数组合，每组测试九类故障。

## 数据泄漏与外推边界

- 按完整参考转速留出，避免同一转速run的时间窗跨训练/测试；比随机窗口拆分严格。
- 但测试仍来自同一套Simulink模型与参数化结构，不是未见物理电机、未见逆变器或真实飞行环境。
- 类别不平衡使总体accuracy可能掩盖少数故障类别表现；应同时看每类TPR/F1和隔离延迟。
- 论文明确只完成Model-in-the-Loop验证，未完成HIL或实体电机实验。
- 公开v2文件为恒速训练数据；论文的瞬态、长时健康和Monte Carlo结果属于仿真MIL评估，不应误称为v2压缩包内的独立实测数据。
- 未发现作者发布固定的逐样本split manifest、全部训练脚本和可重放的MIL工程包。

## 版本/规模解释

Zenodo v2页面列出一个17.1 MB的恒速训练ZIP和CITATION文件；该页面同时显示聚合数据流量统计，流量不是数据集文件大小。D14现有v3登记包含Monte Carlo扩展，不能把v2的17.1 MB与v3约1.65 GB混为同一版体积。

本次未重新下载或镜像v2文件，也未重算SHA-256；D14既有数据镜像与哈希记录保持不变。仅更新版本可访问性说明。

## 复现入口

- [论文全文](https://www.mdpi.com/2076-0825/15/10/539)
- [论文DOI](https://doi.org/10.3390/act15100539)
- [Zenodo v1（Restricted）](https://zenodo.org/records/22744390)
- [Zenodo v2（Open，CC BY 4.0）](https://zenodo.org/records/23367145)
- [Zenodo v3（既有D14登记）](https://zenodo.org/records/24275093)
