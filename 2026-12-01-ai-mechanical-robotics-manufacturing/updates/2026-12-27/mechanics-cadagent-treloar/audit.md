# AI × 机械研究增量审计 — 2026-12-27

## A. CADAgentBench：端到端机械工程工作流代理基准
- 论文：Jiale Liu et al., *CADAgentBench: Benchmarking LLM Agents on End-to-End Mechanical Engineering Workflows*。
- 首次公开：2026-12-03，arXiv:2612.06015 v1；DOI 10.48550/arXiv.2612.06015。
- 规模：200个公开任务，重建100、结构设计100，基于真实工业零件和公开标准并扰动尺寸。
- AI实验：11个LLM agent，最强总体75.0%。交互沙箱包含3D渲染及迭代FEM求解器；独立规则验证器检查真实尺度几何和隐藏载荷。
- 防泄漏：参考实体与留出载荷不进入agent沙箱，最终在隔离容器评测。
- 数据：论文称200项任务公开；本轮未独立确认完整机器可读任务包、数据版本和独立许可，暂不镜像。
- 复现风险：重建与设计两轨不可只看总分；agent与harness应作为组合系统；需留意未来基准污染。
- 来源：https://arxiv.org/abs/2612.06015

## B. Treloar天然橡胶实验数据上的数据驱动本构模型比较
- 论文：Hagen Holthusen, Moritz Flaschel, Denisa Martonová, Ellen Kuhl, *Benchmarking data-driven material models on the classic Treloar dataset*。
- 首次公开：2026-08-14，arXiv:2608.14063 v1。
- 原始数据年代：Treloar经典硫化天然橡胶实验；此论文是2026年新比较研究，不是2026年新采集数据。
- 实验模式：单轴拉伸UT、等双轴拉伸ET、纯剪切PS；UT+ET训练，PS整种变形模式留出测试。
- 方法：EUCLID、Material Fingerprinting、Adaptive Material Fingerprinting、PANN、CANN、GI-CANN。
- 训练/验证R²：EUCLID 0.9973/0.9978；MF 0.9781/0.9899；AMF 0.9991/0.9996；PANN 0.9973/0.9977；CANN 0.9972/0.9975；GI-CANN 0.9996/0.9993。另比较模型复杂度及本构评估耗时。
- 数据与代码：作者声明Zenodo DOI 10.5281/zenodo.21915635含六种方法脚本、结果和数据；本轮Zenodo记录未能直接读取，许可、文件清单、版本号及再分发范围待核。
- 泛化边界：PS是模式外推，不代表跨橡胶配方、批次或温度泛化。
- 来源：https://arxiv.org/abs/2608.14063 ; https://doi.org/10.5281/zenodo.21915635

## C. 双智能体生成并审查物理约束本构模型
- 论文：Marius Tacke et al., *LLM-driven design of physics-constrained constitutive models: two agents are better than one*。
- 首次公开：2026-05-22，arXiv:2605.23754 v1；期刊版本DOI 10.1007/s44379-026-00099-3。
- 方法：Creator agent生成CANN本构模型，Inspector agent审查九项物理约束并要求修订；骨干Claude Opus 4.7、Kimi K2.5。
- 材料：脑组织、实验橡胶、合成橡胶；数据来自既有文献/公开材料集合，不是本论文新采集。
- 结果：加入Inspector后，通过全部物理约束的导出模型比例，Opus由91%升至100%，Kimi由37%升至56%；并报告未见加载路径泛化。
- 复现资产：数据声明提供脑组织/猪皮数据与基线CANN、橡胶数据与基线CANN，以及完整方法代码、提示词和agent对话日志。
- 许可：尚未逐一核对底层数据仓库许可；论文开放获取不代表全部数据均可再分发。数值采样检查也不等于对连续状态的数学证明。
- 来源：https://arxiv.org/abs/2605.23754 ; https://link.springer.com/article/10.1007/s44379-026-00099-3 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13630814/

## 数据处理与交付边界
本轮未下载或再分发原始数据，未生成SHA-256。Treloar Zenodo记录许可/文件版本未能直接核实；其他材料数据须逐库确认。

正式新增P编号：0；正式新增D编号：0；数据镜像：0。三项均为候选审计，不夸大为已取得数据。
