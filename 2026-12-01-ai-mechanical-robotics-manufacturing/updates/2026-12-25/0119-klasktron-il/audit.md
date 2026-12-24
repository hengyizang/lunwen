# KlaskTron-IL — 审计记录

审计日期：2026-12-25（Asia/Shanghai）  
条目：P266 / D477  
方向：AI × 机器人（对抗式双智能体、接触丰富控制、模仿学习、Sim-to-Real）

## 结论
纳入公开数据集候选主清单。它同时提供真实物理机器人采集的人类轨迹、对称增强轨迹和由硬件验证策略生成的仿真专家轨迹；论文实际训练/评估 BC、GAIL、BC-bootstrapped PPO，并将一个BC策略零样本部署到实体平台。注意：论文为 arXiv 预印本（v1，2026-11-02），页面引用显示在 NeurIPS 2026 under review，不能标为已同行评审录用。

## 一手标识与版本
- 论文：Nicklas Sohm, Aswin Ramachandran, Raffaello D'Andrea, *KlaskTron-IL: A Contact-Rich Adversarial Imitation Learning Benchmark with a Validated Sim-to-Real Bridge*。
- arXiv:2611.03091v1；首次提交 2026-11-02；本次核对的公开版本为 v1。
- 数据入口：Hugging Face `KlaskLab/klasktron-il-benchmark`，当前 main 快照页面提交 `037c9ac`（Croissant元数据上传，2026-05-04）；数据仓库历史显示原始轨迹首批于2026-04-22加入，Parquet分层导出于2026-04-24加入。论文与数据首发时间必须分开。
- 数据集没有 DOI；不得将论文 arXiv DOI 当作数据 DOI。
- 许可：HF数据卡及论文均标 CC BY 4.0。代码仓库 Apache-2.0。第三方游戏/硬件零件许可仍应独立核验。
- 官方数据页：https://huggingface.co/datasets/KlaskLab/klasktron-il-benchmark
- 论文全文：https://arxiv.org/abs/2611.03091

## 数据规模（单位：episode / action timestep）
| Tier | Episodes | Timesteps | 来源 |
|---|---:|---:|---|
| Human | 111 | 80,591 | 实体KlaskTron平台上人类对局，约27分钟 |
| Human augmented | 444 | 322,364 | 上述人类轨迹按x/y轴镜像扩增4倍 |
| Synthetic | 34,649 | 5,000,000 | PPO专家策略在仿真自博弈生成 |
| 合计 | 35,204 | 5,402,955 | 混合真实与仿真，不是5.4M条独立真实硬件示范 |

观测为12维（球、两枚peg的位置与速度），动作4维（两枚peg的二维速度命令）；50 Hz。Hugging Face当前Parquet viewer以transition为行，5,402,955行；整个仓库约838 MB。数据卡当前有3个配置，Parquet便于安全读取；原始human/human_augmented pickle需兼容 `imitation` Python对象，不能对不可信pickle直接反序列化。

## 可核对的AI实验
- BC：两层MLP，每层64单元；熵正则NLL；Optuna调参（lr 6.72e-4、batch 128、20 epochs）。在合成专家轨迹80k/250k/1M/5M四种数据规模上，每个规模5个训练seed。held-out expert-state预测R²随规模从0.44/0.57/0.62升至0.67，但闭环goal differential始终约比专家低0.015/episode，95% CI重叠；显示covariate shift而非数据量瓶颈。
- GAIL：约5M训练步，PPO generator与BasicShapedRewardNet；discriminator可恢复peg-ball proximity排序（Spearman rho=-1），但logit幅度不足以形成有效奖励。
- BC初始化 + PPO：2×2实验（random/BC初始化 × sparse/dense reward），每条件5 seeds，对冻结PPO专家每seed评估1,000 episodes。Sparse reward下peg-in-goal终止率34%降至13%，平均episode长度97.9增至136.3（差值+38.4，95% CI [2.2,74.5]）；dense reward下没有显著可检测收益。
- 真机部署：全5M-step Tier-3训练的BC-5M不微调部署；与PPO专家各在匹配session中对同一人类对手比赛，总计7.3分钟、21,818 steps、50Hz。归一化W1 sim-hardware discrepancy为BC 0.05、PPO 0.15。BC接球次数比专家少31%，失去接触后的再接触90th percentile为5.6s vs 3.4s。仅一个BC checkpoint、一个硬件实例和匹配对局，不能泛化成所有IL算法均已zero-shot验证。
- 物理平台：双CoreXY gantry、无刷直驱电机、顶置相机+EKF，50Hz；硬件成本作者估计低于US$2,500；Isaac Lab GPU仿真，作者报告RTX 4090约12分钟运行20M PPO steps。

## 划分、泄漏和实验单位风险
1. 论文没有提供传统固定train/validation/test split；合成数据规模实验使用单一5M轨迹文件的前缀（80k/250k/1M/5M），不等于独立采集组测试。
2. Human动作标签由位置有限差分重建；若BC输入仍包含相邻状态速度分量，动作可从状态近乎确定性恢复，形成标签泄漏。论文建议BC训练时将速度观测置零；复现应明确执行并报告消融。
3. Human_augmented是Human镜像派生，不可跨tier随机拆分后声称独立泛化。必须按原始human episode分组，再把同一原轨迹的所有镜像放在同一fold。
4. Synthetic数据来自单一PPO专家与同一仿真平台；不能当作多独立专家或多硬件样本。
5. 所有轨迹来自单一实体Klask board；跨板、跨相机、跨电机/驱动器泛化未测试。
6. 数据卡指出不含图像观测，磁性障碍物被省略；不是完整规则Klask或visuomotor数据集。
7. 数据卡说明step reward为全零占位符，不能用于offline-RL return、reward filtering或scoring。
8. GAIL与BC+RL的±1.0 m/s动作上限是执行器识别±0.2 m/s的5倍；这些模型尚未硬件部署。只有命令留在识别范围内才有论文所述transfer证据。
9. 数据卡的5M synthetic行与论文表述的5M timesteps一致；Parquet行是transition，不是episode。不可混淆。

## 复现信息
- 数据加载：HF Datasets配置 `human`、`human_augmented`、`synthetic`，split=train；Parquet schema含tier、episode_id、source_file、episode_in_file、step、obs、act、next_obs、rew、terminal。
- 代码：https://github.com/IDSCETHZurich/klasktron-il （Apache-2.0）；含Isaac Lab环境、BC/GAIL/BC+RL训练管线、评估harness、逐实验配置、继承的actuator model与PPO expert。
- 建议固定HF快照：当前页面commit `037c9ac`；另记录代码commit与Isaac Lab/PhysX/PyTorch版本、GPU、seed。当前论文全文提供主要超参数，但本轮未对每个配置文件做逐项复算。
- 推荐基准协议：以episode为最小单位；human按原始episode分组；augmented按source human episode分组；synthetic按原始source_file/episode分组；独立留出对手/训练seed；对硬件测试报告命令是否全程在±0.2m/s内。

## 本轮数据提取状态
未镜像数据文件或提取子集。虽数据标CC BY 4.0，但本轮下载工具无法获取HF文件的二进制内容；未对pickle做反序列化，未生成清洗样本、SHA-256或本地数据包。官方入口与访问覆盖已保留，不虚报提取完成。
