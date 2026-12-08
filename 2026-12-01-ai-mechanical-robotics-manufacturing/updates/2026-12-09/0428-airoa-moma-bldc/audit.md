# 2026-12-09 04:28 Asia/Shanghai — AIRoA MoMa 5k / BLDC_LSEC / PCB-EDL 审计

## 新增 D245 / P233：AIRoA MoMa 5k

一手来源：
- arXiv论文：https://arxiv.org/abs/2611.40310
- 作者论文v1首次提交：2026-11-30；论文称已提交IEEE审稿，尚非IEEE正式录用/出版。
- 官方数据集：https://huggingface.co/datasets/airoa-org/airoa-moma-5k
- AIRoA官方发布说明：https://airoa.org/updates/20260803/487/
- 日本经济产业省/GENIAC成果页：https://geniac.meti.go.jp/selection_data_3/result/result_detail/index.html

### 数据身份、版本与规模
- 公开release identifier：airoa-moma-5k；HF卡当前标注LeRobot v3.0，原始per-episode v2.1仍在配套bucket。
- 数据公开：AIRoA官方公告2026-07-31/08-03；论文2026-11-30首次公开，分开记录。
- 1,184,259个成功Primitive-Action (PA) episodes；180,905,084 frames；5,025.1小时，10 Hz。
- 425,518个由uuid重建的Short-Horizon Task (SHT) instances；93个SHT模板；定义PA标签531、观察到358；1,985种PA序列。
- 44台Toyota HSR实体机器人、5个采集站点；两路相机；多模态含RGB、robot state、mobile-base actions、wrist force-torque、end-effector pose及servo telemetry。
- 约4.0 TiB，13,318个文件；LeRobot v3.0 Parquet + AV1；公开版本仅成功episode，train-only，无公开validation/test split。
- 收集时间2025-04至2026-01。内部80,809小时原始池、15,952小时训练collection、公开5,025小时不可混为一谈。

### AI实验
- π0.5 VLA在独立内部15,952小时数据上continual pretraining，vision encoder使用LoRA；该checkpoint及训练代码公开。
- 从该checkpoint微调的策略在5个真实机器人任务、14个PA steps的70次真机trial中成功60次（85.7%）；论文称每项测试从指定初始状态开始。
- 公开5,025小时数据不是论文所述15,952小时CPT数据；不可声称checkpoint直接在公开5k上预训练。公开5k是成功样本，失败占比0%，有success-only selection bias。70次试验规模有限，未见充分跨站点/跨机器人独立统计与置信区间。

### 许可、访问和再分发
- HF front matter: license=other，license_name=airoa-public-dataset-terms；需填写affiliation/intended use并同意条款。
- 官方条款授予可撤销、不可转让、免版税的研究开发用途；允许在自身研究开发目的下训练派生模型和加工数据，但禁止第三方再分发原数据、派生数据集及复制件；派生模型也仅供使用者自身研发且不得再分发。不是CC或Apache开放许可，不得镜像/上传原始数据或衍生样本。
- 公开申请/同意条款后可下载；官方页面约4 TiB。仓库只保存元数据和链接。

### 复现与泄漏风险
- 使用LeRobot v3.0；v2.1旧文件另在bucket。记录release ID、revision和manifest。
- PA episode并非独立完整任务；按uuid重建SHT，再按SHT execution / robot / site / task template分组，不能随机frame或PA拆分，避免同一任务执行链泄漏。
- train-only意味着研究者必须自行构建执行级/站点级holdout；训练/测试机器人和场地重叠需明确报告。
- 只含成功PA，不适合单独研究失败恢复、异常检测或完整成功率分布。
- 内部训练集15,952h与公开5,025h不是同一release；不能仅靠公开5k重现全部CPT。

## 候选但不入主清单

### BLDC_LSEC_Dataset_v1
- Mendeley v1，2026-12-01，DOI 10.17632/gphc6wy6p5.1，CC BY 4.0。
- 192 runs，7.61 GB；trapezoidal BLDC sensorless back-EMF zero-crossing commutation；覆盖uncoupled duty-command、generator-coupled duty-command、PI speed-control campaigns。
- 含控制器遥测、独立quadrature encoder、gate/Hall/fault digital transitions和质量元数据；README、run_index、data dictionary、SHA256 manifest及Python分析/验证脚本可复现发布统计。
- companion scripts Zenodo DOI 10.5281/zenodo.24649878。
- 不入主清单原因：本轮未找到与v1原始数据直接绑定、已执行并报告量化指标的AI训练/测试实验；统计分析和checksum验证不等于AI实验。

### PCB-EDL-9350 / EA-CNN
- Wang et al., “Evidential deep learning for ambiguity-aware PCB defect recognition with out-of-distribution detection”, DOI 10.1007/s42452-026-09983-2，2026-12-03在线发表。
- ResNet-50 + evidential output / Dirichlet uncertainty；8,450张ID图像、7类；报告accuracy 95.8%、ECE 0.029、OOD AUROC 97.0%，与MC Dropout、Deep Ensembles、SNGP、DUQ比较；选择性预测85% coverage时risk 0.8%。
- 论文CC BY-NC-ND 4.0，不等于数据许可。未在一手出版方页面找到PCB-EDL-9350原始图像包独立下载地址、版本和数据许可；不入主清单、不镜像。

### RDDAC
- DaRUS v2.0，DOI 10.18419/DARUS-5589，CC BY 4.0；约9,000个DP600真实深拉/切割实验、HDF5多模态测量，推荐train/val/test split；sample.zip为18个类别各1个实验。
- 目前关联论文主要做仿真-实物偏差统计，尚未核实与该版本绑定的AI训练/测试结果，故不入主清单。

## 本轮结论
- 新增D245/P233：AIRoA MoMa 5k，真实机器人数据+真实VLA实验+可申请访问+明确研究使用/禁止再分发条款，满足主清单要求；不下载或镜像4 TiB数据。
- BLDC_LSEC、PCB-EDL-9350、RDDAC保留候选审计，不分配主清单编号。
- 未实际启动独立子智能体；当前执行环境未提供可验证的子智能体委派接口。未使用专用Exa接口；使用公开arXiv全文、官方AIRoA/HF/政府数据页、Mendeley和Springer/DaRUS页面交叉核验。
