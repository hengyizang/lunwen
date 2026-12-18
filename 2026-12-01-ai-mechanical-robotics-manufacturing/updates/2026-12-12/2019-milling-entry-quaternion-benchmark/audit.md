# D477 — Milling-entry force and vibration recordings

**本轮观察日期：** 2026-12-12（上海时间）  
**官方版本：** Mendeley Data V1  
**数据 DOI：** 10.17632/y93db8mvhm.1  
**发布日期：** 2026-12-02  
**作者：** Michal Wydra, Marcin Płodzień, Rafał Rusinek  
**官方入口：** https://data.mendeley.com/datasets/y93db8mvhm/1

## 为什么纳入
该记录不是单纯的原始波形集合。官方数据页明确说明它支持论文 *Quaternion networks for recognising milling-tool geometry and radial engagement from cutting forces with and without vibration measurements* 的固定窗口实验（Table 11），并附带训练/测试记录分配、冻结配置、实现代码、out-of-fold结果和逐记录预测。因此具有可核对的实际机器学习评估证据。

## 数据规模与物理单位
- 54条CNC铣削切入记录。
- 设计覆盖：6种刀具几何 × 3种径向啮合量 × 3种每齿进给组。
- 每条CSV包含1,440个采样点，取自归档的milling-entry onset。
- 六通道：三轴去空闲偏置后的切削力（N）及三轴同步振动通道电压（V）。
- 共同参考采样网格：12 kHz。
- 力-only与力+振动实验使用相同的观测区间，具备模态公平对照基础。
- 数据ZIP约3 MB。

## 实验与可复现性证据
官方数据卡说明：
- 七种模型在64–96 ms每个整数窗口时长上有保存的out-of-fold结果；另有四种模型扩展至120 ms。
- 存档结果包含654个aggregate scores。
- 附带35,316条record-level decisions。
- 脚本可复核Table 11所报告的首个交点与峰值。
- 复现命令：解压 `Milling_Table11_Data_and_Code.zip`，在README目录运行 `python verify_files.py`；随后运行 `python results/reproduce_table11.py --verify-decisions`。要求Python 3.11或更新版本。
- 可单独重拟合模型，环境和冻结训练设置见包内code/README。

**重要限制：** 当前Mendeley页面未列出各模型的逐项数值，也未提供可核验的期刊/会议书目信息或论文DOI。本轮只记录页面直接披露的实验数量和可复现工件，不推断各模型排名、准确率或窗口阈值。论文题名可由数据页核对，但未为其创建P编号。

## 划分与泄漏风险
数据页明确提供recording-level train/test assignments，这是优于随机窗口划分的设计。复现时必须把整条原始recording作为不可拆分分组，所有重叠窗口、力/振动同步通道和派生特征继承同一split。不得把35,316条decision视为独立样本，也不得把654个聚合分数当作654个独立实验。54条记录覆盖设计组合但每个组合重复结构有限；不支持跨机床、跨材料、跨工厂或新刀具族泛化声明。

## 许可
- 测量数据、元数据、存档配置、结果和研究文档：CC BY 4.0。
- 作者原始Python代码：MIT。
- 第三方组件：各自原许可，须检查包内LICENSE-DATA.txt、LICENSE-CODE.txt、THIRD-PARTY-NOTICES.txt及FILE_INDEX.csv。

## 本轮实际处理
- 核对Mendeley官方数据页、DOI、版本、日期、文件规模、通道单位、许可和复现命令。
- 未取得稳定文件下载直链，故未下载/解压。
- 未提取或清洗任何波形子集。
- 未计算本地SHA-256；官方页虽说明包内含SHA-256文件清单，不能将其冒充本地校验。
- 不再分发第三方原始数据。
