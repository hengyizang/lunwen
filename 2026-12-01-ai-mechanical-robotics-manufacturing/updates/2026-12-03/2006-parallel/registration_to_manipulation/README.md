# From Registration to Manipulation：机器人点云注册证据包

## 结论

建议作为 **AI × 机器人数据集条目** 收录，但暂不建立论文条目。固定Zenodo记录公开了完整离线注册结果与96次实体UR10e抓取—放置试验，满足“可访问原始结果+实际AI实验”门槛；记录同时明确写着论文DOI **not published yet**，因此不能把尚未核得的ASME文章或未来卷期当作已公开论文。

## 身份、日期、许可与规模

- 固定数据DOI：[10.5281/zenodo.22874375](https://doi.org/10.5281/zenodo.22874375)，概念DOI `10.5281/zenodo.22874374`。
- Zenodo `created=2026-09-22T07:57:00Z`、`modified=2026-09-22T07:57:00Z`、depositor `publication_date=2026-09-22`；API没有显式version字符串，故应写“fixed record 22874375 / 无显式version”，不能擅写v1。
- 单一官方`Dataset.zip`为 **1,832,626,159 bytes**，平台MD5 `fae13173021d835fb8e938df0996df41`；归档共4,601个成员。
- Zenodo记录许可为 **CC BY 4.0**。但原始GraspClutter6D输入、外部方法软件和未随包发布的网络权重仍按各自上游条款处理，不能把整个依赖链笼统改成CC BY。
- 离线评估：5种方法各 **758,940** 个object-instance attempts，即3,794,700个“方法×输入”结果行。真正输入层级是1,000场景、13视角、4种RGB-D传感器和200个对象模型的组合，不应把379万行当成独立场景。
- 实体评估：UR10e、吸盘末端、眼在手RealSense D435；8对象×2方法×2位姿自由度设置×3次试验=**96次物理trial**。

## 实际AI实验

离线统一比较：

1. PPF；
2. FPFH + TEASER++；
3. 3DSmoothNet + TEASER++；
4. GMCNet；
5. OMNet。

五种方法均使用可见/modal mask并经过相同多阶段point-to-point ICP。归档参数文件公开体素、点数、阈值、迭代与计时边界；3DSmoothNet/GMCNet/OMNet的权重文件名被记录，但权重本身未发布。

实体试验只比较PPF与GMCNet。发布页汇总的“Completed / No feasible grasp / Grasp-execution failure”为：

|方法|发布页Completed|无可行抓取|抓取执行失败|总计|
|---|---:|---:|---:|---:|
|PPF|25|8|15|48|
|GMCNet|10|22|16|48|

本包逐个重算96份`trial_results.json`，上述三类严格对应`grasp_success=True/None/False`。但若用文件自己的端到端字段`placement_success=True`，PPF只有 **18/48**，GMCNet只有 **8/48**；差额分别是7和2个`placement_retreat_failed`。因此“Completed 25/10”不能直接写成完整pick-and-place成功率。全部96次都`pose_success=True`，失败主要发生在可行吸取姿态、吸取执行或放置后退阶段。

## 划分、实验单位与泄漏风险

- 归档没有train/validation/test划分；它是完全公开的评估结果集。未来模型可针对公开场景调参，不能视为隐藏测试集。
- 离线379万行是同一758,940输入集合在五种方法上的重复评估。独立性上限应按1,000场景及其对象实例理解，不能按行做置信区间或随机拆分。
- 3DSmoothNet、GMCNet、OMNet的训练语料/权重没有随包发布，无法审计其训练集与GraspClutter6D的对象、CAD或场景是否重合，也无法端到端重训。
- 参数中GMCNet/OMNet含随机点采样但未冻结seed；权重只给文件名。离线表可复算统计，模型推理难以字节级重放。
- 96个实体trial来自单一UR10e、单一相机与同一实验室，仅8个对象；每个对象/方法/4D或6D组合只有3次，没有独立站点、机器人或置信区间。
- 8个实体对象来自同一公开对象集合并且实体实验在离线评估之后选择；不能解释为未知对象泛化。

## 实际抽取与校验

- `audit_extract.py`通过官方HTTP Range读取EOCD和904,658-byte中央目录，解析全部4,601成员；不下载1.83GB整包。
- 选出的README、五组参数/计时文件、场景分组及96份trial结果共108个成员、421,686 uncompressed bytes，均按中央目录CRC32验证。
- 完整重分发96个CC BY trial结果；`derived/robot_trials.csv`统一为一行一trial。
- 对五个数百MB离线`results.csv`各从Deflate流头部抽取100个完整记录，共500行代表性子集；保留源成员大小和CRC，但不声称对未下载的整张表做本地CRC重算。
- `derived/zip_inventory.csv.gz`无损保存全部成员名、压缩/解压大小、CRC和local offset；官方整包MD5只按平台元数据引用，未伪造本地整包校验。

## 可复现边界

可以复现：结果表统计、96 trial结果汇总、场景分组、方法参数和计时边界。不能完整复现：外部GraspClutter6D原始输入下载、三种网络权重/训练、软件环境、随机采样seed和实体机器人硬件流水线。实体照片/点云仍从1.83GB官方包获取，本紧凑包只重分发结果元数据与离线代表行。
