# OPINN：最优性原理约束的低数据量最优控制学习审计

**批次：** 2026-12-17 20:19（Asia/Shanghai）  
**论文编号：** P266  
**方向：** AI × 机器人 / AI × 机电一体化控制  
**状态：** 正式收录；数据记录可访问，但数据包元数据许可与文件清单尚未独立核实，禁止本仓库再分发。

## 论文身份与日期

Han Wang, Yunhan Shi, Di Wu et al., “Unifying optimality principles inspires data-efficient optimal control learning,” *npj Robotics* 4, Article 58 (2026). DOI: [10.1038/s44182-026-00118-8](https://doi.org/10.1038/s44182-026-00118-8). 首次在线及Version of Record：2026-12-15；收到2026-04-10，接受2026-10-28。不得把收到日期或卷期年份当作首次公开日期。

出版方全文：[Nature / npj Robotics](https://www.nature.com/articles/s44182-026-00118-8)。

## 实际AI实验

作者提出 OPINN（Optimality-Principles-Informed Neural Network），将 Pontryagin Minimum Principle (PMP) 与 Hamilton–Jacobi–Bellman (HJB) 方程的九项最优性条件组合到神经网络架构及损失中，联合表示 value function、costate 与 Hamiltonian；通过结构约束、残差约束和数据正则化学习闭环反馈控制策略。

评估包括：
- 线性及非线性演示系统，并与解析最优解比较；
- 非二次代价及状态约束控制；
- 四旋翼悬停控制，与 LQR、MLP/SIREN supervised learning、PPO 比较；
- 真实四旋翼部署，PX4控制栈、运动捕捉状态输入，网络输出总推力与角速度命令。

论文报告在两种四旋翼代价设置下，OPINN训练约74 s / 171 s；监督学习约150 s / 355 s（另需生成200条最优轨迹），PPO约1000 s。此为论文给定硬件、并行配置及停止条件下的实现耗时，不是跨硬件通用速度比。真实部署推理平均约30 ms，控制频率30 Hz。真实飞行对照：相同初始条件重复10次，另有5种不同初始条件；与LQR比较性能代价和相对平衡点MSE。不要把15次物理飞行与仿真轨迹/训练采样点混为一个样本数。

## 数据与代码

论文 Data Availability 与 Code Availability 均指向同一 Zenodo DOI：[10.5281/zenodo.18648018](https://doi.org/10.5281/zenodo.18648018)。论文说明训练实现、数据和源代码可由该记录获取。官方数据/代码入口可访问性以该DOI为准。

- 论文许可：CC BY-NC-ND 4.0（出版方页面）。
- Zenodo独立记录许可、文件逐项许可、版本号、文件字节数及SHA-256：本轮未能从记录页独立读取，标记 **未核实**，不得推定继承论文许可。
- 规模：论文明确的实体四旋翼评估为10次相同初始条件试验 + 5种不同初始条件试验；仿真监督学习每个任务生成200条最优轨迹。完整Zenodo文件清单及其各自样本量尚未核实。
- 本轮未下载原始数据或代码包，未提取/清洗子集，未计算本地SHA-256；不声称已完成镜像或复现。

## 可复现性与泄漏审计

论文给出模型结构、Adam训练、PMP/HJB残差构造、基线和硬件/并行配置，并将实现放在Zenodo。复现仍需固定Zenodo版本、逐文件校验和、代码依赖与飞行日志映射。仿真轨迹由数值最优控制器生成；训练/验证/测试若从同一轨迹切片，可能造成状态邻域泄漏。应按完整轨迹、初始状态区域及动力学参数组隔离，而非随机拆分状态点。真实四旋翼只有15次报告试验，样本规模有限；不同初始条件的5次不能替代多设备、多日期和扰动分布外验证。论文称真实控制器从标称动力学训练后直接部署，不能据此泛化为所有未建模扰动均已覆盖。

## 其他本轮候选处置

### FRAME（不进入主清单，继续追踪）
Guru et al., “FRAME: finite element reasoning and AI-agent model engine for generative physics understanding benchmark and fine-tuning,” *npj Computational Materials*, 首次在线2026-12-15，DOI [10.1038/s41524-026-02387-1](https://doi.org/10.1038/s41524-026-02387-1)。论文报告4,363 datapoints、6个通用多模态模型与3个开放VLM，微调前后比较；Pixtral-12B优化策略judge score 1.986→3.799，专家随机审查90%评分为4或5，Gwet AC2=0.91。文章CC BY 4.0，但本轮没有确认作者/机构可下载的完整基准包、固定版本、逐项数据许可、split manifest和泄漏审计，因此不建P/D编号。不能把论文开放许可自动套用到数据集。

### 连续体机器人多传感器数据（排除主清单）
Gotelli et al., *Scientific Data*, DOI [10.1038/s41597-026-08738-3](https://doi.org/10.1038/s41597-026-08738-3)，2026-12-14发表。figshare官方入口见论文Data Records；包含16个准静态实验、10个动态实验、5个接触实验及参考记录，六类同步传感器；原始及处理数据，处理数据15Hz低通、100Hz重采样。论文许可CC BY-NC-ND 4.0。它是有价值的连续体机器人动力学/状态估计数据，但论文是Data Descriptor，没有作者实际训练AI模型并报告基准性能，因此不符合主清单“实际AI实验”准入门槛。可用于未来独立研究，不能伪装成已发表AI实验。

## 本轮结论

- 新增 P266；不新增D编号。
- OPINN的论文、实际控制实验和数据/代码 DOI 已绑定。
- Zenodo文件许可、版本、字节数和文件哈希待独立核验；在此之前不镜像。
- 没有下载/清洗数据，没有生成SHA-256。
- 没有实际启动独立子智能体；本轮为主流程检索与复核，不宣称并行代理已完成。
