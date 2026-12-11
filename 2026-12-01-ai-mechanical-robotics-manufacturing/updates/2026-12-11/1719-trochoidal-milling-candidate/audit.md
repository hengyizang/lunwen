# 候选审计：Physics-guided machine learning for trochoidal milling

核查日期：2026-12-11（上海日期）  
状态：**候选，不进入 papers.csv / datasets.csv；不分配 P/D 编号**。原因是论文已明确给出开放原始数据 DOI，但本轮无法从 Zenodo 记录页面独立核实数据文件许可及版本元数据。不能用论文 CC BY 4.0 自动推定独立数据包也采用相同许可。

## 论文与首次公开时间

- Gorka Urbikain-Pelayo, Daniel Olvera-Trejo, Luis Norberto López de Lacalle, Alex Elías-Zúñiga 等。
- *Physics-guided machine learning for trochoidal milling: force and power prediction and limits of cross-diameter generalisation*。
- DOI：10.1007/s00170-026-19657-3。
- Springer 版本记录首次在线：2026-12-10；收到 2026-09-18，接受 2026-11-29。不要把期刊卷期年或引用中的其他日期替代 online date。
- 论文许可：CC BY 4.0（出版方 Rights and permissions）。

## 实际实验与模型

- 材料：AA7075-T651。
- 真实CNC加工：Kondia B640三轴立式铣床、Fagor CNC 8070；Kistler 9255B三分力测力仪。
- 72次独立trochoidal milling试验；8、10、12 mm三种立铣刀，每种24次。每个直线槽加工试验作为建模行；每次试验约10–115秒。
- Fx/Fy/Fz有效采样约25 kHz；主轴功率约16 Hz（由驱动电流估算，不是独立瞬时功率传感器）。
- 目标：面内平均力、峰值/分位峰峰值、最大轴向力、平均主轴功率及扣除空载后的净切削功率。
- 特征：最小5变量结构；混合结构增加最大未变形切屑厚度 h_max 与切削严重度指数 CSI；扩展结构再加入原始啮合变量。
- 模型：LSBoost（MATLAB fitrensemble，树最多10 splits、150 learning cycles、learning rate 0.1）；对照线性回归、100棵bagged trees。
- 72行试验级数据，重复5折交叉验证10个随机分区（seed 42–51）；另做leave-one-out、2000次bootstrap，以及严格leave-one-diameter-out（48训练/24测试，每种直径轮流完全留出）。
- 五变量结构：Fxy mean R²=0.88±0.02、Fxy ptp=0.81±0.02、Pmean=0.93±0.01、Pnet=0.72±0.05；峰值力R²仅约0.24。
- 最重要的负面结果：留一刀径后，力指标MAE增至随机CV的1.4–5.2倍；12种目标-刀径组合中8种LSBoost不优于训练均值。不能宣传为可泛化到未见刀径的通用模型。
- 复现信息：文章给出变量定义、预处理、同步校正、过滤、MATLAB模型配置、fold seeds与分组评估策略；但本轮未独立取得Zenodo原始数据包，也未复跑代码。

## 原始数据

出版方Data availability声明：Zenodo DOI https://doi.org/10.5281/zenodo.23688554

覆盖：
- 24个原始力记录文件；
- 24个主轴功率记录文件；
- 72次试验的输入参数和输出指标工作簿。
- 试验记录中每个直径独立采集session；每把刀24次，试验顺序按轴向切深递减。
- 论文指出力/功率两套采集系统无公共触发，逐文件估计时间偏移（-18.1至+6.1秒），以功率活动和力信号活动互相关校准。

## 数据泄漏与解释限制

- 随机5折将同一刀径的试验分散到训练和测试，只测同一实验域内插值；不是跨刀径泛化。
- 72行是72次加工试验，不是约25 kHz的所有采样点作为独立样本。原始文件/NC程序实例应保持组级隔离。
- 严格留一刀径是更有意义的外推检验，但仍有刀具直径与单独采集session、刀具悬伸、刀具刚度、跳动等混杂。
- 每种直径仅一把刀，且每种直径独立session；试验顺序与轴向切深递减，磨损/热漂移可能与切深混杂。
- 刀具磨损不是过程中连续测量；振动也未测量。
- 主轴功率采样远低于力采样，且是控制器由驱动电流估算值；不应把它描述为同步高频功率真值。

## 收录决定

论文满足真实AI/ML实验要求；原始数据存在明确公开DOI及内容描述；论文许可为CC BY 4.0。**但数据包自身许可与版本/文件元数据本轮未能独立验证**，因此仅作为候选记录，不更新核心CSV，不创建正式编号。待Zenodo记录的license、文件清单、版本时间戳核实后再决定正式登记。

## 数据处理与校验

本轮没有下载原始数据、没有抽取或清洗文件、没有制作镜像、没有计算SHA-256。不得把论文报告的文件或记录数当作本地下载和校验结果。
