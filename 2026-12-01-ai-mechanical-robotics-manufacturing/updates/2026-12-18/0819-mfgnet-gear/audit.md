# MFGNet-Gear：齿轮三维几何缺陷合成数据集审计

审计日期：2026-12-18（Asia/Shanghai）
状态：高质量公开数据候选；本轮不分配P/D编号，等待与仓库并发编号协调后再正式登记。

## 一手书目与日期

- 2026数据描述稿：Ruo-Syuan Mei、Chenhui Shao，*A Synthetic 3D Gear Dataset for Manufacturing Quality Inspection (MFGNet-Gear)*，arXiv:2607.16288 v1，首次提交2026-07-11（arXiv记录时间）；稿件正文署名日期2026-07-10。
- 数据DOI：10.7302/qrdj-n812，University of Michigan Deep Blue Data。
- 数据集描述论文：*Descriptor: A Synthetic 3-D Gear Dataset for Manufacturing Quality Inspection (MFGNet-Gear)*，IEEE Data Descriptions 3，813–821，DOI 10.1109/IEEEDATA.2026.3749527，出版方列出的正式出版日期2026-11-03。不能把期刊卷期/在线索引日期与数据首次创建日期混为一谈。
- 相关旧AI实验：Mei et al., *Deep learning of 3D point clouds for detecting geometric defects in gears*, Manufacturing Letters 41 (2024), 1324–1333，DOI 10.1016/j.mfglet.2024.09.159，2024年10月出版。旧论文实验必须与2026数据扩充/描述版本分开记录。

## 数据规模、结构与许可

2026公开描述版本包含24,000个合成齿轮零件，12种设计 × 4种质量类别，每个设计-类别组合500件。每件有配对PLY多边形网格与TXT点云；每个点云100,000个XYZ点，单位球归一化；PLY为毫米尺度物理几何。总计24,000 PLY + 24,000 TXT。缺陷类别：正常G0、点蚀P0、齿面磨损W0、齿根断裂R0。设计变化覆盖20/30/40齿及不同内径；几何参数施加±0.0254 mm扰动。

许可：作者数据卡/官方发布说明声明数据CC BY 4.0；生成代码MIT。再分发时应保留作者、Deep Blue DOI及许可归属。不得将数据许可与代码许可混淆。

官方入口：
- Deep Blue Data DOI：https://doi.org/10.7302/qrdj-n812
- 作者发布说明及生成代码：https://github.com/AliceRSMei/MFGNet-Gear
- 作者Hugging Face PLY镜像（仅网格，约11GB）：https://huggingface.co/datasets/rsmei/MFGNet-Gear
- 完整点云约30GB，作者指向Deep Blue Data，不应误称HF镜像含完整TXT点云。

## 可核对AI实验（旧数据/旧论文，单独标识）

2024年Manufacturing Letters论文采用PointNet++改造模型：
- 任务A：12种齿轮设计分类，最高准确率100%。
- 任务B：单一设计内四类质量/缺陷检测，最高准确率85%。
- 研究还评估点云测量分辨率/精度对分类性能的影响；相关研究摘要及作者机构页确认了上述指标。
- 2026数据描述稿明确说明2024论文只使用该数据的子集，并非对2026完整24K设计×质量空间的全量benchmark复测。
- 因而不得将100%/85%写成24,000件完整数据集的统一基准成绩。

## 可复现性与质量控制

2026稿件给出SolidWorks 2021参数化CAD、PLY导出、Open3D 0.17.0均匀采样、NumPy 1.21.0处理的生成流程；代码库提供SolidWorks宏、设计表、Python采样脚本与验证脚本。稿件报告：
- 48个设计-质量子目录各500件，网格与点云同名配对；
- 24,000个点云全部通过100,000×3有限、唯一坐标检查；
- 23,990/24,000网格通过封闭表面/非退化面检查，剩余10件均为点蚀类微小网格瑕疵，但对应点云仍成功生成；
- 24,000件平均表面至最近采样点距离0.18 mm；
- 12种设计的外径恢复MAE约0.0067 mm，齿数恢复准确率100%。

## 划分与泄漏风险

公开描述稿没有给出标准train/validation/test manifest，也没有提供完整数据benchmark上的统一模型基线。不能随机拆分同一参数模板或高度相似的合成变体后宣称跨设计泛化。推荐至少报告：
1. 按完整设计（tooth count/inner diameter）留出的design-OOD；
2. 按缺陷参数随机种子/实例ID分组；
3. 训练集与测试集不共享同一CAD母模型或同一参数生成种子；
4. 另设真实扫描齿轮外部测试，评估合成到真实域差。

该数据完全合成，缺乏特定三维扫描仪噪声；缺陷参数分布由工程假设定义，并非真实生产缺陷统计。它适合作为可控几何算法基准，不可直接等同于真实产线缺陷检测性能。

## 本轮访问/提取状态

- 官方Deep Blue DOI记录已由论文指向，但当前运行环境无法直接打开Deep Blue记录详情页。
- Hugging Face作者镜像页面可见，显示PLY网格镜像约11GB；完整点云另在Deep Blue。
- 本轮未下载文件、未提取代表性子集、未清洗或计算SHA-256；没有声称已完成文件级校验。
- Zenodo/其他聚合搜索曾出现与此数据相关的0 Bytes状态并非该数据的正式托管入口，不能用其代替Deep Blue记录。正式下载可用性和文件级校验仍待后续运行时验证。

## 本轮准入结论

科学内容与数据许可信息达到候选质量：有实际PointNet++实验、明确规模、单位、官方DOI、CC BY 4.0数据许可及生成/验证流程。但仓库当前存在多个并发PR重复占用D477及相邻编号（如PMSM、RoboInF、Open-Industry、深拉伸等不同候选），因此本轮只提交候选审计，不擅自分配编号、不改datasets.csv。待主清单编号冲突解决后再决定是否正式纳入。
