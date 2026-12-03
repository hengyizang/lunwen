# 2026-12-04 00:35（上海）四方向并行增量

本轮由四个方向检索、数据发布扫描和独立复核六路并行完成；只用论文全文、出版方、作者项目页和机构数据页确定候选与事实，既有仓库只用于核重。纳入 **D136–D138、P123–P127**，核心索引合并后为 **131 个数据集、127 条研究记录**。

| 方向 | 交付 | 实验与边界 |
| --- | --- | --- |
| AI × 机械 | P123 Festo预测维护 | 随机行RF 89.2%在完整run留出后降到62.1%；数据入口无许可证，不复制 |
| AI × 机械 | P124 KPGNet | HUST/CWRU跨速度98.12%/98.45%；源域验证仍是同recording窗口随机拆分，且跨速度不等于跨轴承 |
| AI × 机器人 | D136/P125 ExtremeDrivingIRL | 20个真实记录、119万原始行；漂移识别96.8%，但必须按事件/赛道/driver–vehicle分组 |
| AI × 机器人 | D137/P126 NavOCR | 1,554图；论文v1.0为1,695框，当前v1.0.1为1,682框；15k训练图未公开 |
| AI × 机器人 | D138/P127 RoboSimReady | 224个公开item、8,064个公开唯一session；论文>14,000还含私有部分，日志仅research use |
| AI × 机电一体化 | 本轮无主清单新增 | 发现项或已是P113/P114，或缺公开原始数据、固定划分与实现 |
| AI × 智能制造 | 本轮无主清单新增 | TESISBOT/音板数据有许可冲突；PRESS-AD/SF-DST/SelectIAD缺当前可核验代码或完整复现链 |

## 原始数据与代表性覆盖

- `navocr/` 保存CC BY-NC 4.0官方v1.0和当前v1.0.1的完整COCO标注、304图文本标签、1,682行清洗表及13个删除框的差分。未复制531MB图像；304图是检测集子集。
- `extreme_driving_irl/` 保存CC BY 4.0发布包内的三份特征、事件及处理说明PDF。159,474,550-byte主ZIP保留官方入口，平台MD5为`543b56c61f9f955c989ed25fe45546fe`。
- `robosimready/` 只保存独立审计。混合上游许可和`research use`不支持把96GB agent-runs或实取的`runs.jsonl`再次上传；后者只记录8,064行和SHA-256 `9c152f993131063b8e46627d58cf6518bb42ff1a36e2c34a2aa2e84b45fe3260`。
- `mechanical_papers/` 只保存论文审计和候选表。Festo数据仓未选择许可证；HUST/CWRU数据许可未核清，因此均不复制原始信号。

## 版本、划分与泄漏结论

- NavOCR论文固定在commit `30aa3a81…`的v1.0；当前main `a69694eb…`虽自称v1.0.1，但没有独立tag。两版结果不能混写。
- RoboSimReady的8,064是6 agents×224 items×2 engines×3 budgets，每个cell一次，不是重复随机试验。公开/私有规模也不能相加后声称全部可复现。
- ExtremeDrivingIRL是连续时间序列；随机时间行或重叠窗口拆分会让相邻样本跨集合。事件、赛道和driver–vehicle configuration才是合理留出单位。
- KPGNet目标速度完全留出，但源域early stopping仍见同recording窗口；同一轴承跨速度不能证明跨实体泛化。
- EmbodiVerse固定`v1.0.0`仍是100任务；上海12月4日更新的未正式main只有98个active shard、110.699GiB。数据卡只有`license: other`且无独立许可正文，故继续暂缓主清单和再分发。

`datasets_added.csv`、`papers_added.csv`与`candidate_review.csv`给出机器可读增量；运行`python validate_batch.py`核对ID、行数、双版本差分和核心索引，运行`python make_checksums.py`刷新本批校验和。
