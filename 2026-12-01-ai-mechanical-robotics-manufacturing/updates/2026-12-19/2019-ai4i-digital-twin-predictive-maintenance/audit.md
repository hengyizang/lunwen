# P266 — AI4I上的数字孪生预测维护框架审计

## 文献身份与日期
- Jayasree, M. S., Pandithurai, O., Praveenkumar, J. *A digital twin-driven IoT framework for predictive monitoring and intelligent fault diagnosis in smart manufacturing*.
- Discover Computing 29, article 1009 (2026).
- DOI: https://doi.org/10.1007/s10791-026-10866-8
- Springer Version of Record首次在线：2026-12-16；收到2026-06-29，接受2026-11-16。卷期年份不能替代在线发布日期。
- 本条编号P266；数据复用既有D90，不新增D编号。

## 实际AI实验
框架包括物理启发特征、类别不平衡分类器、SHAP、软件数字孪生健康分数与模拟RUL、规则故障模式诊断及成本敏感维护建议。比较六种class-weighted模型：LightGBM、Random Forest、XGBoost、CatBoost、MLP、SVM。
- 数据：AI4I 2020，10,000条单点快照；9,661正常、339故障（3.39%，28.5:1）；14列。
- 固定分层80/20 holdout，seed=42；训练8,000，测试2,000（68个故障）。
- 另做shuffle seed=42的stratified 5-fold和10-fold CV；所有数据依赖预处理在训练分区/各训练fold内完成。
- Holdout LightGBM：F1 .809、MCC .802、PR-AUC .875、ROC-AUC .982；检测55/68故障，漏13、误报13。
- 10-fold LightGBM：F1 .788±.056、MCC .782±.058、PR-AUC .862±.040、ROC-AUC .982±.012。与RF的F1差异不显著（p=.77）；PR-AUC相对RF较高（p=.014）。
- 物理启发特征令CV F1由.735升至.788（p=.008），主要收益来自过程温度与空气温度差。
- LightGBM单样本推理0.58ms、338KB；比较基于双虚拟核CPU。

## 数据与许可
- D90既有原始数据：UCI AI4I 2020 Predictive Maintenance Dataset，DOI 10.24432/C5HS5C；官方捐赠日期2020-08-29；10,000行、14列、CSV约509.8KB；CC BY 4.0。
- 官方入口：https://archive.ics.uci.edu/dataset/601/ai4i
- 这是合成数据，不是真实工厂采集，也不是10,000台独立机器或连续run-to-failure轨迹。每行是一个snapshot，不能将样本数解释为设备数或寿命序列数。
- 论文CC BY-NC-ND 4.0，与数据CC BY 4.0不同；论文许可不改变D90数据许可。

## 复现与风险
- 论文列出Python 3.13.16、NumPy 2.5.3、pandas 3.0.5、scikit-learn 1.9.1、XGBoost 3.4.1、LightGBM 4.7.0、CatBoost 1.2.10、SHAP 0.52.0；补充文件S1声明含完整实现、实验和图表生成代码。该ZIP本轮未成功取回/执行，因此没有独立重跑。
- Holdout与CV是对同一合成分布的行级分层评估；没有设备ID/工厂ID/时间序列，无法做机器、批次或时间外推。
- 论文明确指出RUL不是实测寿命：在其他变量固定的假设下逐分钟推进tool wear，直到预测故障概率越过0.5。概率随磨损非单调，结果只能称模拟健康趋势，不是经过验证的RUL预测。
- 故障诊断规则直接复现数据生成器的已知阈值；HDF/PWF/OSF完美precision/recall是规则实现检查，不是独立诊断能力证据；RNF无法从传感变量诊断。
- 成本参数为示例假设，不来自实际工厂财务/停机记录。200-machine fleet与节省金额均是仿真决策示例，未部署验证。
- 结论定位为集成架构proof-of-concept，不得宣传为真实生产线已验证数字孪生或预测寿命方案。

## 本轮处置
- 新增P266，复用D90。
- 未下载或重新分发AI4I CSV（D90已有完整合法归档）；未计算新SHA-256。
- 未运行补充代码；未新增数据集编号。
