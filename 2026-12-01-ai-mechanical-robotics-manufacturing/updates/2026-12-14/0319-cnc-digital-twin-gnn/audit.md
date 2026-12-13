# P267 / D477 审计：CNC动态数字孪生图神经网络

## 结论
正式新增论文P267；新增原始数据登记D477。论文是2026年新研究，原始数据并非新数据：Mendeley V1于2024-05-31发布，论文于2026-11-26发表。不得混淆论文与数据首发日期。

## 论文与模型
- Dan Wang, “Digital twin mapping model of CNC machining process based on sensor data stream sequence and graph neural network”.
- Frontiers in Mechanical Engineering，2026-11-26。
- DOI: 10.3389/fmech.2026.1933762；论文CC BY。
- 模型：7节点多传感输入、机械物理先验mask、动态相关边权、ST-GCN、Transformer编码器、虚实闭环残差校正。
- 对照：SVR、LSTM、TCN、CNN-LSTM、STAGCN；相同验证搜索预算（30 trials），报告5个随机种子均值。

## 数据D477
- JUST_CAS_milling / Multi-Sensor monitoring dataset for milling process with varied parameters and materials。
- DOI: 10.17632/8jk3kyxmbn.1；Mendeley V1，2024-05-31；CC BY 4.0。
- 共115条记录：100条全因子侧铣记录（G1_01至G4_25，四组各25）+15条槽铣/力系数标定记录。
- 本论文只使用前100条全因子记录。
- DX-650三轴CNC；7030铝合金与CK45钢；四刃硬质合金立铣刀，直径6mm、螺旋角48°。
- 力、振动、噪声、电流，原始50kHz；每条稳定切削记录1秒、每通道50,000点。
- 论文重采样到10kHz；18帧/record，窗口1024点、步长512点；形成2448帧。原始记录单位仍是115条，不能把帧数当原始样本数。
- 论文CC BY与数据CC BY 4.0分别记录；本轮未下载原始文件，未提取子集、未清洗、未计算本地SHA-256。

## 实验与划分
- 原始100条全因子记录构造多参数切换序列；共136个拼接段、2448帧。
- G1/G2/G3/G4/G6按原始样本归属7:1:2分到train/validation/test，所有同一原始样本产生的重叠窗口留在同一split。
- G5（20个三参数极端跨度拼接记录）作为整组留出测试块。
- 唯一源记录：train 70、validation 10、test 20；帧数1458/216/774。
- 切削力映射RMSE：稳态2.26N，切换过渡3.05N；五seed比较。
- 固定图结构后切削力RMSE由2.45N升至3.30N；去掉Transformer为3.16N。
- 外部zero-shot：Haas VF-1（14把刀、968 cycles）和DMC 60H（33 experiments）；传感器配置与目标标签不同。

## 关键有效性风险
1. 原数据无逐样本刀具磨损测量；磨损输出由Taylor扩展关系估算，是proxy，模型MAE不是实测磨损精度。
2. 切削力输出与输入图节点共享同一力通道；主轴负载扰动proxy由输入电流包络构造。常规全通道分数含同源信息；论文另有去除对应输入通道的隔离实验。
3. 单台DX-650、单实验室环境；工况切换由100条离散稳态记录拼接模拟，不能代表真实连续渐变切换。
4. 复现时须按原始record ID分组，禁止随机拆帧。

## 资源
- 论文全文：https://www.frontiersin.org/journals/mechanical-engineering/articles/10.3389/fmech.2026.1933762/full
- DOI：https://doi.org/10.3389/fmech.2026.1933762
- Mendeley原始数据：https://data.mendeley.com/datasets/8jk3kyxmbn/1
- 数据论文：https://doi.org/10.1016/j.dib.2024.110703

## 执行边界
完成出版方全文、原始数据发布页、数据论文与仓库索引去重核验。没有下载数据文件，没有创建数据镜像，没有计算SHA-256。未实际启动并行子智能体。
