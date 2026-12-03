# D02/P01 RoboFailAtlas 固定发布复核

复核时间：2026-12-04（上海）。事实只取自 arXiv v1 全文、官方 Hugging Face 数据页/API及其固定 revision；既有主清单只用于定位待纠错条目。

## 版本与规模

- HF 数据记录创建：2026-11-28 11:20:34 UTC。
- 1,352 个轨迹归档上传完成提交：`d9cacd03ebb3c5a56223ee200cfdbb548e7e3a12`，2026-12-01 12:41:44 UTC。
- 主清单先前锁定的 `eb4e21f1…` 只是下一秒的“Update dataset transfer progress”，不是最终冻结浏览视图。
- 当前固定 revision：`7e44523d7a2c6f1d8cba2aa7fdd0a67218594b3f`，2026-12-02 11:16:18 UTC，提交信息为“Publish full and structured trajectory views with frozen splits”。
- 原始集合为 124,354 条轨迹、85 个 platform–task 对：RoboTwin 81,972 条/50任务，RoboDojo 42,382条/35任务。原始文件清单为1,170,580个文件，作者卡报告解包原始量5,577,085,629,350 bytes；HF API的仓库`usedStorage`为2,811,512,632,364 bytes。二者分别是解包原始口径与仓库存储口径，不能混写。
- 当前四个浏览/训练Parquet config合计31,006,531 bytes、1,083,568行；它们是索引/评分记录，不是5.577TB原始轨迹本体。
- 固定README文件5008 bytes，SHA-256 `796a715f1d832f34a6d4607179393e5df677bfa056f2a7bc11876d24a12cf6b7`；本批仅记录收据，不复制无统一许可证的原始文件或README。

## 冻结划分纠错

- `full`：118,354 train / 3,000 validation / 3,000 test。6,000个验证/测试ID只从RoboTwin在结构化标注前预留；其余75,972条RoboTwin和**全部42,382条RoboDojo**都进入训练。
- `structured`：23,608 / 2,941 / 2,951，共29,500条；论文奖励模型在2,951条结构化test轨迹上评价。
- `history`与`single`均为371,883 / 46,391 / 46,583个时间点评分记录，同一轨迹的时间点保持在同一split。
- 这避免同一轨迹片段跨集合，但不是按任务或平台留出：50个RoboTwin任务身份可同时出现在train/validation/test，RoboDojo平台甚至没有validation/test。因此旧条目“按任务和平台划分能检验迁移”的表述不成立。

## AI实验与边界

- Qwen3-VL-4B-Instruct联合奖励模型：进度MAE 0.0956、terminal ROC-AUC 0.9949；failure action/type/outcome micro-F1为0.9376/0.9369/0.9682，recovery state为0.7605。
- 五个RoboTwin任务各固定100个场景；结构化奖励PPO平均成功率50.6%，比environment reward高9.8个百分点、比task-only高10.6个百分点。
- failure-guided SFT平均46.2%，random selection为39.6%；真实PiPER两任务每策略各50次，corrective demonstrations比普通成功示范平均高7.0个百分点。
- 这些结果证明同任务、同平台池内的奖励学习与策略改进；不能解释为未见任务、跨平台或跨仿真器泛化。固定场景和单一checkpoint也不是多随机种子重复。

## 许可和可复现性

官方卡明确“不为本次转存赋予新的数据许可证”，上游模拟器、模型和数据组件继续适用各自条款；不能把仓库整体标成MIT、Apache或CC许可。1,352个归档、规范化标注、冻结split和31MB浏览表均可访问，但因无统一再分发许可，本批只保留官方入口与派生审计，不镜像原始轨迹/标注。

一手入口：

- <https://huggingface.co/datasets/LianGroup-NJU/RoboFailAtlas/tree/7e44523d7a2c6f1d8cba2aa7fdd0a67218594b3f>
- <https://arxiv.org/abs/2611.41560v1>
- <https://arxiv.org/html/2611.41560v1>
