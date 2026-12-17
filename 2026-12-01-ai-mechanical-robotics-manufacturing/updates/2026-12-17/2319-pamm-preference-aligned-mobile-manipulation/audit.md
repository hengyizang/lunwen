# P266 — PAMM: Preference-Aligned Mobile Manipulation

审计日期：2026-12-17（Asia/Shanghai）

## 论文身份与时间

- Xinshuai Song, Erqi Fang, Qianran Sun, Han Huang, Jianheng Ye, Tao Pu, Yang Liu, Liang Lin.
- *How Should Robots Act? Evaluating Preference-Aligned Mobile Manipulation*.
- arXiv:2612.02116 v1；arXiv记录显示首次提交 2026-12-01 16:04:46 UTC。
- DOI：10.48550/arXiv.2612.02116（arXiv/DataCite DOI，不是期刊DOI）。
- 截至本次审计，按预印本登记；不将项目页后续代码/数据发布日误作论文首发日。

## 实际AI实验

PAMM定义四种过程偏好：Functional、Categorical、Greedy、Safety。它在共享终态目标下评价中间决策、对象排序、暂存、路径效率与风险处理，而不只评价最终物体是否归位。

- 数据/任务：2,284条RoboCasa仿真轨迹、400条Unitree G1D真机VR遥操作示范；另有80次实体机器人评估试验。
- 总项目页统计：2,684条长时轨迹、11.48M控制steps；平均5,026 steps/episode。
- 仿真环境：20个训练厨房及8个额外测试厨房（项目页任务统计为161个seen-kitchen与73个unseen-kitchen test tasks）。
- 物理任务：约10平方米环境、3–4张桌面/抽屉/置物架、五种布局。
- 比较：五种通用动作模型/行为克隆、process-reward RL、language-guided harness，以及Unitree G1D真实策略。
- 项目页报告Flow-SDE PPO从混合偏好π0.5/M起始，将Safety Preference Compliance从8.62%提升至76.04%（+67.42个百分点），ISR达到48.33%–56.50%。
- 真实数据页面报告402条训练示范、1,087,587 frames；四偏好各100/102/100/100 episodes。
- 真实机器人80次rollout是评估，不应混入402条训练示范。

## 原始数据、时间、版本与许可

1. 真实Unitree G1D训练集：
   - 官方HF： https://huggingface.co/datasets/pamm-project/pamm-g1d-realworld
   - 作者项目页称2026-12-09发布；LeRobot v3.0。
   - 402 episodes；1,087,587 robot timesteps/frames；约10.1小时@30Hz；25.07 GB。
   - 三路RGB相机、robot states/actions、preference label；保留原始episode，无时间抽帧、图像缩放或相机删减。
   - HF数据卡声明MIT。
   - 目前仅一个train split；没有该仓库定义的episode级evaluation split。不能把它直接当成独立测试集。

2. RoboCasa仿真示范：
   - 作者项目页于2026-12-08宣布发布2,284 trajectories。
   - 官方项目入口：https://hcplab-sysu.github.io/PAMM/
   - 同页链接到Hugging Face数据集与Franka/Unitree G1D模型。
   - 20个厨房，2,284条经验证轨迹；项目页说明数据收集包括1:4 augmentation、checkpoint rollback与分层恢复（69% autonomous、13% AI recovery、18% human）。
   - 本轮未独立核实所有仿真子包的文件清单、固定revision及各自license；不将真实数据MIT自动套用到仿真资产。

3. 独立评估：
   - 作者项目页记录80次实体Unitree G1D试验；评测任务包含偏好过程指标。
   - 仿真benchmark共有234 evaluated test tasks：161 seen kitchens、73 unseen kitchens。
   - 项目页于2026-12-15发布代码（采集、π0.5 BC/推理、benchmark、agent harness）。代码发布日与论文v1首发日分开。

## 划分、实验单位与泄漏风险

- 真实示范仓库所有402 episodes均标为train；不提供独立held-out split。训练示范不能冒充test。
- 作者另报告80 physical trials与234 simulation test tasks；这些是独立评估口径，不等于训练集中的episodes。
- 仿真评估包含seen/unseen kitchens，但需按厨房布局、物体配置、偏好轨迹和任务实例分组；仅按帧随机拆分会造成同轨迹泄漏。
- 数据页面viewer的Parquet rows是控制帧，不是独立episodes；须使用episode_index/source metadata聚合。
- 论文/项目页称共享终态目标和固定初始/目标位姿，有助于隔离过程偏好与终态难度；但偏好轨迹间仍可能共享厨房、对象、语言模板和规划器。
- 训练示范与80次实体评估之间是否完全按operator/session/object/layout隔离，公开页面未给出完整manifest；复现者应要求或自行记录这些group IDs。
- 234个test tasks不是234次实体机器人试验；161/73是仿真seen/unseen厨房任务统计。

## 结果解释与复现限制

- Safety PC 8.62%→76.04%是仿真中process-reward RL的报告值，不是实体机器人安全率。
- 项目页报告VLM盲评与解析PC指标在同布局轨迹对上的一致率87.4%–97.4%；这是评判一致性，不是机器人成功率。
- 项目页指出learned VLA在语言偏好切换上存在motor controllability gap；以code-as-policy替代VLA动作执行后，Categorical PC由5.57%升至52.65%。这不是纯粹的同模型动作头消融，应按执行系统差异解释。
- 复现需固定π0.5 checkpoint、RoboCasa版本、厨房/对象配置、仿真随机种子、Flow-SDE PPO奖励和rollout预算，并分别报告seen/unseen厨房与真实机器人。
- 真实数据许可MIT只适用于该数据仓库声明范围；第三方资产、机器人模型权重、仿真资源许可分别核验。

## 本轮操作状态

- 新增论文编号：P266。
- 新增数据集编号：D未分配；真实集作为PAMM配套数据资产记录，需进一步确认数据集首发revision与仿真包许可后再决定是否单列。
- 未下载原始数据、未提取/清洗子集、未计算本地SHA-256；未声称完成数据镜像。
- GitHub仅用于审计交付，不作为研究事实来源。
