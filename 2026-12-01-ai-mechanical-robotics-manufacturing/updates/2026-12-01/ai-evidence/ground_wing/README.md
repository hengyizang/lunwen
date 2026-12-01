# Ground-Wing · 770 个赛车前翼 CFD 工况

这张表汇集 194 种几何、27 种翼型以及 30、45、60、75 mm 四种离地高度下的数值仿真。论文用 DoMINO、X-MeshGraphNet、AB-UPT、GeoTransolver、GAOT、AeroJEPA 六种神经网络预测翼面压力系数和壁面切应力，再计算整体升阻力。本文附表保留整体气动力和工况数值，可用于训练表格代理模型。复现论文中的场预测需另行下载发布者的三维网格及场数据。[论文 v3](https://arxiv.org/abs/2611.04571v3) · [作者数据集，DOI 10.57967/hf/11526](https://doi.org/10.57967/hf/11526)

## 字段与引用

- 一行是一项 CFD 工况。源运行编号和组合键可能有前导零，读取时应将 `case_id`、`geometry_run_id` 作为字符串。六个设计变量涵盖翼型、中心攻角、翼尖扭转、中心弦长、翼尖弦长和后掠角。
- `SCmy`、`SCx`、`SCy`、`SCz` 及以 `av` 结尾的平均值按作者原字段和符号保留。作者数据描述脚本的一处换算使用 `Cd=SCx`、`Cl=-SCz`。计算下压力时应先确定坐标和符号约定。几何、边界和翼型条件可作为输入，力、力矩和它们的平均值应作为输出或评估信息处理。
- 这是一套固定入口速度、采用 RANS 湍流模型的仿真数据。表中没有逐点表面压力、壁面剪应力、全体积速度场或风洞实验结果。

## 清洗核验

固定版本 `d638fc510531cc1ae56c9adb99788b2dbbdbae01`，来源为 [作者数据文件夹](https://huggingface.co/datasets/andreacenzato/Ground-Wing/tree/d638fc510531cc1ae56c9adb99788b2dbbdbae01/dataset_composition)。作者在 2026-11-04 首发数据，平台快照为 11-05；论文 11-03 首发、11-23 修订。

对源运行表、翼型表和三个划分文件分别计算发布方 Git blob 哈希并验证。从 872 行总表按三个公开划分的 ID 并集选择 770 行，排除 102 行额外运行。保留原始数字文本，规范列名，加入翼型名称和划分标签；每个 ID 恰好匹配一次，数值字段均为有限值。三种训练/验证/测试计数分别为 547/72/71（分层）、547/72/80（插值翼型）、558/68/64（离群工况）。各方案涵盖的案例不同，空标签表示该案例没有进入该方案。勿将三种划分拼成新增样本。

用标准库 Python 3 在本目录运行 `python rebuild.py` 可从固定数据版本重新生成 CSV。若已下载五个源文件，可运行 `python rebuild.py --inputs PATH` 离线重建。输出表 SHA-256 为 `2aeb11767ff9b7cd7c32d845c6471ade8ebff8daace63b3cee59afea9c403b63`。

原始数据及其整理版使用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。署名 Andrea Cenzato、Lukas Karch、Andre Luckow、Yoran Pichon、Francesco Pasqua、Abouzar Ghasemi、Rishikesh Ranade、Ira Shokar、Julia Kowalski。本目录的改动为跨表连接、筛选和字段规范化。
