# RoboARC：空间约束机器人操作基准 — 候选审计

审计日期：2026-12-20（Asia/Shanghai）

## 决定

候选级新增，暂不分配正式 P/D 编号，也不改核心索引。研究本身有清楚的真实 AI 评估和公开运行日志，但运行日志数据集（MIT）与完整任务/模拟资产不是同一发布物；完整基准的任务容器还要求用户接受相关资产许可。当前仓库存在并发 PR 的 P266、D477–D479 编号冲突，待主分支与开放 PR 合并协调后再分配编号。

## 论文身份与时间

Qineng Wang、Jianwen Lyu、Pingyue Zhang、Reuben Tan、Xiaoyu Huang、Tonghe Zhang、Kangrui Wang、Yelong Shen、Jianfeng Gao、Guanya Shi、Ruohan Zhang、Manling Li，*RoboARC: Physical Puzzles for Robotic Manipulation under Spatial Constraints*，arXiv:2611.33390 v1，首次提交 2026-11-24。DOI：10.48550/arXiv.2611.33390。此次是对2026-11论文及其公开基准运行日志发布的审计，不把数据托管时间冒充论文首发时间。

## 实际 AI 实验

- 90个物理约束任务：78个来自19个谜题家族，另有12个IKEA家具装配场景；覆盖互锁、窄通道、装配、解缠、穿线、形状控制六类。
- MuJoCo中覆盖三种机器人配置；每个任务有可重放、经验证的参考解和基于物理状态的grader。
- 两种协议：Standard仅给相机/本体感知输入、单次尝试且不可重置；Privileged额外给完整仿真状态并允许重置。
- 7种coding agents在90个任务、两种协议下各运行3次；作者报告GPT-6 Astra/Codex在Privileged为86%、Standard为43%，其余专有agent在Standard为29%–43%，开源权重agent为4.1%–7.0%。
- 四种在DROID上微调的公开VLA（π0.5、MolmoAct2、GR00T N1.7、Cosmos3-Nano-Policy）在18个单臂谜题上zero-shot均为0%成功；触碰物体比例约31%–61%，说明接触不等于完成。
- 真实机器人验证不是90项任务的全套复现：单YAM机械臂、三台RealSense相机，仅在buzz-wire任务上比较GPT-6 Astra与Claude Opus 5.5，各连续8次。Astra前4次覆盖65%线路、后4次94%；Opus分别35%和63%。该小规模真机结果不应外推到全部空间约束任务。

## 数据、版本与许可

1. **基准任务/模拟环境**：作者项目页与代码仓库提供90项任务、两协议、评估入口和容器镜像拉取说明。执行 `roboarc images pull --accept-licences` 表明任务镜像存在需要用户接受的资产许可；代码仓库根目录 MIT 仅能证明代码许可，不能自动推定所有任务模型、第三方资产或镜像内容均为MIT。
2. **公开运行日志数据集**：Hugging Face `RoboARC/RoboARC-runs`，Dataset card声明MIT，页面显示14.9 GB。含3,780条run：7个coding agents × 90任务 × 2协议 × 每槽3次；提供逐步JSON、图像字节片段、replay MP4及运行元数据。该数据集是实验日志/轨迹证据，不是完整任务几何资产包。
3. 运行日志选择规则为每个agent/task/regime/seed slot最后完成且有官方交付结果的trial；没有结果的trial不计入。字段含task、agent、regime、seed、verdict、success、wall time、steps及token数。清理了机器名、用户名、私人地址、邮箱、home path及疑似凭据；图片最长边缩至640px，replay为540p。
4. 运行日志有明确可复用许可（MIT）；完整模拟资产许可需逐项接受/核对。未下载14.9GB日志，也未镜像任务资产、提取子集或计算本地SHA-256。

## 划分、独立单位与泄漏/有效性风险

- 这是zero-shot benchmark，不是监督训练集的随机train/test划分。每任务固定场景；三次run使用三个domain-randomization seeds，报告均值与标准差。
- 90是任务数；3,780是coding-agent run数；不是3,780个独立任务。VLA结果仅覆盖18个单臂谜题、3次/谜题，另有216次运行；不得与90任务agent结果混为一个分母。
- 任务/谜题家族、机器人配置和随机化seed是分层分析单位；同一任务不同seed不等于跨任务泛化。任何后续训练或调参都必须另建任务家族级留出集，不能在90项公开测试任务上调参后仍称zero-shot。
- Privileged与Standard共享任务、物理环境和grader，但输入信息及reset权限不同；两者成功率不可当作同协议横向分数。
- 真实YAM实验只有一个buzz-wire任务、两个agent、每agent连续8次；需将连续试验视为同一设备/任务上的相关观测，不能声称跨设备或多任务统计显著性。
- 公开run logs是经过筛选的官方结果trial，而非所有中间失败尝试的无损全量记录；dataset card明确说明每slot取最后完成的trial。

## 可复现信息与限制

项目页给出安装、容器镜像拉取、评估命令及结果汇总入口；论文提供协议、三seed统计和VLA基线。完整复现仍依赖用户接受任务镜像许可、模型API/权重可用性、相应harness版本和算力。闭源agent结果依赖特定模型/工具版本，不能仅凭日志重建其内部推理。论文的主要结果是agent系统级benchmark，不是训练一个新VLA模型后的泛化结论。

## 排重说明

- IMPACT 已有 P216/D230 记录（PR #264等）；不重复。
- DataForgeVLA 已有 P270/D481（PR #209）；不重复。
- RoboBuilder agentic co-design 是不同论文/任务，已有候选审计PR #283；不与本条混同。
- RCT 数据集页面虽然列CC BY 4.0，但Figshare下载项当前显示“shared privately”，不能当作任何用户都可访问的公开数据，不纳入本轮主清单。
- 本轮未使用既有GitHub内容作为选题或实验事实来源；GitHub仅用于交付/排重。

## 本轮数据处理

未下载或提取运行日志、未再分发任何数据、未计算本地SHA-256。公开托管方给出的文件总量14.9GB为页面值，不声称本地已核验。

## 结论

RoboARC是具有较强评估设计的新机器人空间约束基准，公开MIT运行日志使结果可审计；但完整任务资产的再分发边界与P/D编号并发冲突尚未解决。因此先保留候选审计，不把日志数据集误写成完整任务资产开放包，也不修改核心索引。
