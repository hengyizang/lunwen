# ForgeNet：开模锻造点云形变代理模型候选审计

审计日期：2026-12-28（Asia/Shanghai）
决定：高价值候选；不进入正式P/D主清单，不分配编号。

## 论文与时间
Joshua Groves, Tianhong Tan, Joel Paulson, et al., “ForgeNet: A Point Cloud Autoencoder for Predicting Plastic Deformation in Open-die Forging Processes.”
*Integrating Materials and Manufacturing Innovation* (2026).
DOI: 10.1007/s40192-026-00481-2
Received 2026-04-17; accepted 2026-09-28; published online / Version of Record 2026-11-04.
出版方页面：https://link.springer.com/article/10.1007/s40192-026-00481-2

## 实际AI实验
- 模型：PointNet-inspired conditional point-cloud autoencoder；输入为当前工件表面点云与锻造action，输出2048个点的逐点三维位移场。
- 输入点云固定N=2048；state-action pair由几何状态和边界条件动作组成。
- 训练数据：JAX-Forge有限元仿真合成100,000个state-action pairs；结合手工cogging策略（矩形/六边形等轴对称目标）及完全随机轨迹，前者对动作加入高斯扰动。
- 目标：学习塑性变形状态转移；比较MSE训练与Chamfer训练。作者指出Chamfer单步重建可达MED<0.05英寸，但递归rollout误差累积较快，约5步后劣于MSE模型；MSE模型更能保留点到点对应与物理位移场。
- 下游规划：将ForgeNet作为状态转移模型嵌入policy-gradient/RL规划器；PPO训练2,000,000 timesteps，约90分钟，演示将矩形坯料变形成变截面目标。作者明确将此结果作为定性示例，而非有ground-truth最优策略的定量对比。
- 计算收益：作者称前向推理较传统FEM快数个数量级；本轮不报告未从论文中核对的精确倍数。

## 数据与复现状态
- 作者论文称完整100,000对合成训练集因体量未直接托管。
- 数据生成策略、启发式/随机动作采样范围及噪声过程在论文中说明；JAX-Forge与ForgeNet训练/预处理代码由作者公开。
- 因完整点云数据没有独立公开下载包，本项目仅记录可复现生成流程和代码入口，不把“可生成”误称为“已有原始数据包”。
- 论文CC BY 4.0是论文许可；本轮未独立确认作者代码仓库的文件级许可，不将论文许可套用到代码或任何上游依赖。
- 生成数据的仿真单位为state-action pair/单次变形步骤，不是100,000件真实锻造工件或独立物理试验。

## 关键物理外推限制
1. 仿真使用固定通用小应变、各向同性线弹性-J2理想塑性本构；参数主要为保证FEM收敛，并非针对具体工程合金标定。
2. 模型输入只有表面几何与动作，不包含材料参数，不能声称跨合金泛化。
3. 作者指出所用泊松比不能表现大塑性应变下的近不可压缩性，预测位移场不严格体积守恒。
4. 当前只研究平砧开模cogging；不能直接推广到其他模具几何、闭式模锻或复杂工艺。
5. 训练/评估划分的几何族与轨迹级隔离需要结合代码复核；相同初始坯料的相邻变形状态不得随机拆入训练与测试。
6. RL规划演示缺少最优策略ground truth，因此只可视作可行性展示，不可宣称已证明最优锻造规划。

## 许可与准入决定
论文为CC BY 4.0开放获取；完整100,000对训练数据并未直接发布，生成数据代码可访问但代码/依赖许可需分别核对。因此不满足“原始数据已可访问且许可清晰”的主清单条件。保留为候选，待作者发布可固定版本的数据包、明确代码许可和跨几何/材料验证后再评估正式登记。

## 一手来源
- Springer Nature出版方论文：https://link.springer.com/article/10.1007/s40192-026-00481-2
- 作者数据与代码可用性说明：同上论文Data Availability段落，指向https://github.com/OSU-SIMCenter/forge-net及https://github.com/OSU-SIMCenter/JAX-Forge
