# Robo2Process / RoboProcessBench — 本轮准入审计

审计日期：2026-12-09（Asia/Shanghai）  
新增编号：D244 / P232  
主方向：AI × 机器人（过程理解、VLM critic/reward/failure analysis）

## 结论

纳入核心清单的是作者原创的过程理解QA基准及其SFT/Eval拆分，不是四个上游数据集的原始视频/轨迹再分发。官方Hugging Face当前页面给出57,892行、206 MB；其中48,841行为SFT，9,051行为evaluation，覆盖12个问题族和260项操作任务。论文为Robo2Process，arXiv v1首次提交2026-06-11，v4修订2026-10-15，NeurIPS 2026接收。数据集本身没有单独明确的首次发布日，故不把论文日期写成数据发布日期。

## 实际AI实验

- 模型：Qwen2.5-VL-7B、InternVL-3-8B。
- 训练：ProcessData-SFT监督微调。
- 任务：局部状态、运动、过程进度、primitive-aware cues等过程理解。
- 外部评估：RoboRewardBench，检验OOD过程感知推理。
- 证据：论文摘要明确报告两种VLM在局部状态、运动、进度及primitive-aware线索上改善，并报告外部RoboRewardBench上的OOD过程推理能力。
- 该研究评估VLM过程理解，不是机器人控制策略成功率；不可将QA准确性表述成机械臂任务成功率。

## 数据、划分与许可

四个上游来源：GM-100、RH20T、REASSEMBLE、AIST-Bimanual。官方数据卡声明严格episode / recording / scene isolation。QA原创问题、答案标注、benchmark组织、split manifests和metadata为CC BY 4.0；原始视频、机器人轨迹、传感器测量及其他第三方材料继续受各自上游许可约束。CC BY 4.0不覆盖或替代上游许可。

因此本轮仅登记QA派生基准的许可范围，不下载或再分发上游原始素材。206 MB为平台报告总文件体积，不是原始视频数据量。57,892是QA行数，不是独立机器人episode数；260是操作任务数，也不是独立机器人平台数。

## 风险与复现注意

1. 不可按QA行随机拆分；应保留episode/recording/scene isolation。
2. 上游源数据许可不同，若重建图像或视频必须逐源遵循metadata/asset_licenses.csv。
3. SFT 48,841与Eval 9,051需分别使用，不能将evaluation样本用于训练或提示调优。
4. 外部RoboRewardBench OOD结果是过程理解迁移证据，不等同于跨机器人硬件控制泛化。
5. 本轮只核实公开论文与HF卡，没有下载数据包，未计算SHA-256。

## 其他方向候选审计

### AI × 智能制造：Real-IAD Variety（暂不纳入）
论文DOI 10.1016/j.patcog.2026.113354，2026年10月；198,950张图像、160类、28个行业、24种材料、22种颜色、27种缺陷，含五视角及像素级掩码。官方作者页说明HF申请自动批准；实验覆盖multi-class unsupervised、multi-view、zero-shot与few-shot anomaly detection，类别扩展到160时传统MUAD性能下降约10%–20%，VLM类zero/few-shot更稳健。但HF当前页面显示“无数据卡”，访问需同意条件；数据集本体许可证无法从作者官方页确认。CC BY-SA 4.0仅明确属于项目网站，不可推定为数据许可；第三方目录标注CC BY-NC-SA但非一手许可文件。故暂不进入主清单，也不下载/再分发。官方入口：https://huggingface.co/datasets/Real-IAD/Real-IAD_Variety 。

### AI × 机器人：HuGEM（待发布）
arXiv:2612.05026，2026-12-03首次提交，报告33,365条真实人形机器人示教、四个任务族、成对goal-level/execution-level指令，并进行真实机器人策略评估。但论文写明数据“will be publicly available”，本轮未核实公开可下载数据与明确许可，故不纳入主清单。官方论文：https://arxiv.org/abs/2612.05026 。

### AI × 机电一体化：GD-HDD（继续待实验）
IEEE DOI 10.1109/TMECH.2026.3699839，2026-06-25公开，提供真实谐波减速器多模态数据（12工况、7单故障、3双故障、1三重故障），但论文性质是综述与数据发布；尚未核实与当前公开数据版本绑定的原创AI训练/测试基准，故不新增。

### AI × 机械
本轮没有发现同时满足实际AI实验、可访问原始数据、明确许可和可复现实验划分的新条目。复合材料RUL候选仍主要依赖有限元合成应变数据，未作为真实物理试件数据登记。

## 官方来源

- 论文与版本历史：https://arxiv.org/abs/2606.13040
- 官方HF数据卡：https://huggingface.co/datasets/ProcessBench-2026/RoboProcessBench
- 官方数据卡说明：57,892 QA rows；48,841 SFT + 9,051 Eval；12 task families；260 manipulation tasks；严格episode/recording/scene isolation；原创材料CC BY 4.0且上游数据许可不变。
- NeurIPS 2026接收信息见官方HF数据卡与论文说明。

## 数据处理与子智能体说明

本轮未下载或提取原始数据，未生成SHA-256。未实际启动独立子智能体；当前执行环境没有已验证的并行子智能体执行能力，因此不将分工计划描述为已完成的并行实验。
