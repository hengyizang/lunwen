# P266 实验与数据审计

## 文献身份与日期
Fahim, M. M. U.; Siddique, M. A.; Pol, S. M.; Lopes, A. J. “Bearing Fault Diagnosis with Tool-Augmented LLM Agents: A Rule-Verified Multi-Agent System for Collaborative Manufacturing.” Information 2026, 17(12), 1197. DOI: 10.3390/info17121197. Version of Record / article page date: 2026-11-23. MDPI version notes show original HTML/PDF uploaded on 2026-11-23; no later correction was found in the version notes checked on 2026-12-17.

## 研究问题与AI实验
该工作不是“多智能体模型独立诊断轴承”的证据。其设计原则是：规则完成规则能决定的诊断；LLM只通过确定性工具读取信号并生成可追溯报告。频率规则在训练数据校准后核验故障位置，升级规则把证据冲突的案例交给技术人员。比较：
- Peak matcher（规则基线）
- 三分类CNN
- 无工具LLM
- 单agent+相同工具
- 多agent协调器（MAS）
- rules-only pipeline
并做五组消融、三种开源LLM骨干比较。主骨干Qwen3-8B；另有Qwen3-14B、Granite 3.3 8B Instruct。4-bit NF4、greedy decoding、禁用thinking；单张A100 40GB；Python/PyTorch等精确环境在Zenodo归档。最多1024 tokens、8次工具调用、最多两轮repair与debate。

## 数据、单位与划分
- Paderborn Bearing DataCenter：公开实验轴承振动/电流数据；官方许可CC BY-NC 4.0，仅非商业学术用途且需归属；商业用途须联系提供方。
- XJTU-SY：公开run-to-failure轴承数据；原始提供方入口可访问。本次没有在官方数据发布页找到足以确认再分发许可的明确声明，因此仅保留官方入口，不镜像、不再分发；使用前应复核其原始条款。
- 论文冻结测试集360 cases，来自33只轴承；case单位是1秒信号窗+轴承几何、速度、载荷、采样率。每只轴承的多个窗口高度相关，不能把360当作360个独立实验单位。
- 以完整bearing为单位划分，并在抽样测试案例前用hash冻结split；测试分组包括已见工况、未见转速、真实损伤、不同试验台/不同轴承与传感器。
- 有效样本量更接近轴承数：E1 18只、总体33只。健康侧只有2只轴承，因此健康类区间估计特别脆弱。
- 论文从run-to-failure数据中用首次预测时间构造健康/故障标签；故障位置依据最终拆检记录，并假设首次预测点之后发展为该故障。此标签是回溯性标签，不等价于现场实时可知的故障状态。
- action标签由固定规则表映射，不是独立维修专家标注。

## 结果（保留负面结论）
- 360测试案例位置准确率：MAS 0.673；peak matcher与rules-only均0.664；相同规则下单agent（事后探索性补充）0.655。多agent拆分本身没有显示诊断能力优势。
- 相比不带规则的LLM，加入规则的系统提升超过30个百分点；但诊断能力主要来自物理频率规则，而不是agent数量。
- 100份MAS报告的statement-level自动核验中，79%至少包含一条与工具输出矛盾的陈述；数值引用本身95–100%正确。检查器仅覆盖部分陈述类型，报告矛盾率是下界，不能据此称报告已验证。
- 自报置信度识别错误的AUROC仅0.53。
- 升级机制主要捕捉不同证据源之间的不一致，无法发现规则与CNN共同出错的案例；只在未见转速组优于同率随机升级。
- 场景成本分析显示，仅在故障率约2%或更低时，系统才稳定比逐只检查便宜；成本表并非从真实工厂采集。

## 复现工件、版本与许可
论文Data Availability Statement提供Zenodo代码、冻结prompts、case manifest、data split、run logs与分析结果：
- 原始记录：https://doi.org/10.5281/zenodo.23546894
- 本文使用的v1.3：https://doi.org/10.5281/zenodo.24069799
主文明确称公开可用；本轮没有成功独立核实Zenodo记录的逐文件许可字段，因此仓库仅记录入口和元数据，不复制代码/日志。论文为MDPI开放获取文章；数据源许可独立适用，不能用论文许可覆盖原始数据。
版本1.1主测试；1.2修复Granite parser后仅重跑Granite MAS；1.3加入同规则单agent对照。后两项为审稿后探索性补充，非预注册比较。

## 入库判断
符合正式主清单：有可核验的真实AI/LLM实验、明确模型与对照、冻结split、公开复现工件入口和明确可访问的原始数据来源。限制已明确写入：诊断由规则主导、有效单位为轴承、XJTU-SY再分发许可未确认、Zenodo工件许可字段未独立核实。未新建数据集编号；关联既有Paderborn/XJTU-SY数据源时只在论文记录中说明，不把它们伪装成新数据发布。
