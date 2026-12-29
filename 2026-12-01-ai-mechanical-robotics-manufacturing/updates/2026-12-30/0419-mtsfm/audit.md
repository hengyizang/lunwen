# MTSFM — Manufacturing Time-Series Foundation Model

审计批次：2026-12-30 04:19（Asia/Shanghai）  
登记：P266（论文）；不新建D编号  
方向：AI × 智能制造、AI × 机电一体化

## 准入判断

作为制造业时间序列基础模型研究纳入论文索引；不把其65个来源集合包装成一个具有统一许可、统一版本的独立数据集。论文给出可访问的原始数据来源目录、明确的数据筛选和窗口构造方法、实际模型实验及留出协议，但本轮未发现作者发布的统一预处理语料、训练代码或MTSFM checkpoint。因而它是可追溯的多源公开数据研究，不是可一键下载复现的单包数据集。

## 论文与时间

- Jongwon Kim, Minjun Son, Jaechan Lee, Juyoung Ha, Junhui Park, Samuel Yoon, Byunghun Song, Chiehyeon Lim, Hojin Cho, Young Myoung Ko.
- *MTSFM: A Manufacturing Time-Series Foundation Model from Heterogeneous Industrial Data*.
- arXiv:2612.21660 v1，首次提交：2026-12-14 07:29:20 UTC（上海时间15:29:20）。
- arXiv DOI：10.48550/arXiv.2612.21660；该标识对应arXiv，不应误写成期刊DOI。
- 本轮未核实独立同行评审期刊版本或版本修订；以arXiv v1为准。

## 数据来源、版本与规模

作者从105个公开候选数据集筛选：34个因非时间序列、记录结构不明、无可用数值通道或长度不足而排除；6个留作评估；65个用于持续预训练，覆盖11个ISIC Rev.4制造业分部。

预训练处理后统计：
- 65个来源数据集；
- 1,574,434,717个观测时间步；
- 12,063,332个训练窗口；
- 750,923个验证窗口；
- 每窗口512时间步、stride 512（非重叠）；
- 来源文件总量30.05 GB；
- 约12.1M训练窗口为摘要/正文四舍五入值。

来源包括NASA PCoE、XJTU-SY、IMS、PHM Society挑战数据、KAMP、UCI、Bosch CNC Machining、Mendeley、Kaggle及其他机构/研究发布。论文附录A.3逐项列出65项的provider title与来源链接。每个来源的版本、下载快照和许可须分别按发布方核对；论文许可不能覆盖上游数据，且来源集合并非单一license。Chemical Machinery与Liquid-Sugar工厂数据为专有数据，不能当作公开原始数据。

公开评估任务包括：
- Forecasting：Coal-Fired Boiler、Appliances Energy、Tetouan Power；
- Fault classification：TEP、Turning Chatter、Hydraulic System，以及专有Chemical Machinery；
- Liquid-Sugar为另行报告的专有现场案例，不属于公开预训练语料。

本轮未下载原始来源包，未提取/清洗子集，未生成SHA-256；没有统一固定数据版本或作者发布的预处理语料可供校验。因此不建立D编号。

## 实际AI模型与实验

MTSFM由约341M参数的MOMENT-Large持续预训练而来。预训练采用RevIN、patch length 8、每512步输入64个patch、T5 encoder 24层/16 heads、masked reconstruction（mask ratio 0.3）。AdamW，peak LR 1e-5，batch 2048，2 epochs，bfloat16；约5,890 steps/epoch、两轮约24.1M window presentations。

下游冻结backbone，仅训练任务线性probe；MTSFM与未持续预训练的MOMENT-Large使用相同任务划分、调参空间及5个随机种子。

- 三项公开预测任务平均MSE下降3.6%，MAE下降2.9%。
- 四项故障分类任务平均macro-F1从74.1升至77.8（+3.7点，+5.0%）。
- Turning Chatter：59.8→64.9；Hydraulic System：97.8→98.8；Chemical Machinery：38.9→47.6；TEP：99.9→99.9。
- Liquid-Sugar现场案例：38,091个15分钟时间戳，25变量，48步输入预测未来6步；按时间顺序8:1:1分割为11,192/1,399/1,399窗口。MTSFM+AdaPTS测试MSE 46.97，现场Multistage Net为48.88（改善3.9%）。数据和单位受保密约束，且数据专有。

## 留出、泄漏与实验单位

- 预训练按物理设备、生产操作或测试记录分段，防止不同设备/操作混合进同一窗口；每个通道独立形成512步窗口，stride 512，避免相邻窗口重叠。
- 每个连续片段至少有两个窗口时，最后2%（至少1个）作为验证，其余训练。
- 6个评估数据集未进入预训练语料；故不存在论文所述的预训练—评估来源重叠。
- 故障分类按record分割，预测按时间顺序分割；论文指出若随机拆同一记录窗口会导致泄漏，并引用轴承泄漏研究。
- 主要指标按任务窗口计算，5个随机种子报告均值/标准差；不是1.57B个时间步都独立测试。
- TEP几乎满分，需结合其模拟过程和split理解；Chemical Machinery及Liquid-Sugar为专有现场数据，外部研究者无法完整复核。
- MTSFM的平均增益有限且任务差异明显：TEP无增益；公开预测改善1.4%–5.7%不等。不能将平均结果描述成每任务大幅提升。

## 复现边界与许可

论文公开了预处理细节、模型架构、训练超参数、任务定义和数据源链接；基础模型MOMENT-Large可由其官方模型发布获取。但本轮未找到MTSFM作者公开的完整训练代码、权重、统一语料快照、固定source-file checksum清单。65个上游来源许可异构，须逐项核对，不得将其整体标为CC BY/MIT或统一再分发。公开评估源数据应保留各发布方入口与各自版本；专有Chemical Machinery/Liquid-Sugar不得复制。

## 结论

P266作为新论文索引纳入；不新建D编号。它是目前较完整地把公开制造业时序数据组织成制造领域预训练语料并进行多任务实证评估的研究之一。正式可复现性仍受统一语料快照、MTSFM代码/权重缺失及上游许可异构限制。
