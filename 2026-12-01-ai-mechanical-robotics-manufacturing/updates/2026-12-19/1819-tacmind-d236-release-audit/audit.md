# TacMind-Bench / D236 发布覆盖与复现审计

**审计时间：** 2026-12-19 18:19（Asia/Shanghai）  
**既有编号：** P223 / D236（不重复建档）  
**本轮结论：** 对既有条目作实质补充；没有新增P/D编号，也没有再分发数据。

## 一手证据与时间线

- 论文：*TacMind: Benchmarking and Modeling Tactile Interaction for Robotic Manipulation*，arXiv:2611.00455。v1首次提交于2026-10-30；v2于2026-11-27修订。arXiv DOI：10.48550/arXiv.2611.00455。
- 作者项目页/HF数据卡新闻：2026-10-30宣布分阶段开源计划；2026-11-24修复采集、训练、评估和仿真穿插问题；2026-12-01更新论文与leaderboard。12-01不是论文首次公开日，也没有证据表明它是数据版本日期。
- 当前HF数据卡显示MIT许可、总文件体积352GB、近月下载1,601次。页面有Standard任务HDF5分片、collection.json、LeRobot转换、训练与评估指引。页面未提供可确认的不可变数据revision；352GB是平台当前统计，不是本地下载核验结果。

## 数据组成与单位

- 28 Standard任务：正式评估任务；另有100 Extra任务用于示教/表示学习扩展。
- 287个对象资产、11类接触行为；两类触觉配置为GelSight Mini与Daimon。
- 12种受控OOD扰动：4种照明、6种相机视角、2种物体尺度。
- 论文称Tac-LeWM预训练使用超过3M帧、40小时真实与仿真多传感器示范。这是多来源预训练语料，不能当作TacMind-Bench单一数据包的规模。
- 当前HF总文件体积352GB；未从页面推断实际episode总数或将viewer行数当作轨迹数。

## 实际AI实验

Tac-LeWM是动作条件的触觉潜在世界模型，学习预测未来触觉embedding；TacMind-0将流式触觉状态与视觉、语言输入结合，先生成动作chunk，再以预测触觉后果进行flow-reversal反射修正。动作专家采用Gemma 3多模态编码及π0.5风格flow-matching结构。

arXiv v2 Table 2的28项Standard任务平均成功率：

| 模型 | InD | OOD |
|---|---:|---:|
| ACT | 19.1% | 5.6% |
| OpenPi0.5 | 22.5% | 17.7% |
| OpenDM | 27.7% | 18.1% |
| N0-VTLA | 11.8% | 8.2% |
| TacMind-0 | **34.1%** | **20.2%** |

消融显示流式触觉条件将InD成功率从27.7%提高至31.3%；预测反射进一步提高OOD从18.7%至20.2%，OOD precision从6.7%至8.1%。作者项目页另报告RealMan-ISF六项真机子任务平均77.5%；真机结果与仿真28-task平均分必须分开呈现。

## 复现与泄漏风险

HF卡给出Ubuntu 22.04、CUDA 12.8、Isaac Lab 2.3.2、Isaac Sim 5.1.0、PyTorch 2.10.0、LeRobot 0.4.4等环境版本，并说明评估使用20 episodes/任务、held-out seeds；12种扰动可使用相同seed集合进行配对比较。README给出IsaacLab与cuRobo的固定commit，且要求保持训练配置、权重、归一化文件一致。

仍有三项限制：

1. HF数据卡未提供可核验的完整episode级train/validation/test manifest或不可变数据revision。
2. 287个对象资产跨任务复用的可能性意味着随机episode划分不足以证明对象泛化；应额外按object asset ID、完整episode及任务模板分组留出。
3. 数据仓库MIT字段不覆盖第三方仿真资产和多来源预训练语料；各上游组件需继续遵守各自许可。

## 本轮操作边界

仅更新D236元数据与主README审计说明。没有下载原始HDF5、没有提取或清洗子集、没有镜像数据、没有计算本地SHA-256，也没有声称独立复现实验。未创建新数据编号。
