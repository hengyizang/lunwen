# 2026-12-16 06:19 — AIRoA YUBI A0 16k / AIRoA-0 审计

## 决策
新增 **P266 / D477**。这是2026-12-14公开的新数据工件，配套技术报告在2026-11-02已首次公开；两日期分开记录。D219（AIRoA MoMa 5k）是不同的公开数据工件，不合并。

## 一手事实
- AIRoA公告日期：2026-12-14；宣布发布 yubi-a0-16k。
- 总量：16,151采集小时；约10.65M子任务segments（平均5.5秒）；约1.74B timesteps@30Hz。
- 双腕相机；双夹爪pose与开口宽度；task和subtask语言指令；LeRobot v3.0，分5个HF dataset parts。
- HF collection显示5部分小时数6,588+2,075+2,013+3,935+1,540=16,151h；页面episode近似计数约8.25M。episode、subtask segment、timestep是不同单位，不能混算。
- HF分片页面显示collection合计约7.74TB。该数据不是robot teleoperation；由人手持YUBI采集。

## 许可与获取
官方数据卡规定AIRoA Dataset Terms of Use D-01 v1（2026-10-07生效）以及Data Sharing Provisions (Philippines) v1（2026-12-11生效）。须同意click-wrap后申请访问。许可对象是签约用户本身；可用于商用/非商用研究和开发，但不得向第三方再分发数据副本或派生数据集，除非取得AIRoA书面事先批准。不是CC或OSI许可。故本轮不下载、不镜像、不提取/上传任何原始数据或派生子集；只登记元数据、官方入口与限制。

## 实际AI实验
AIRoA-0以该语料预训练，采用双腕视觉、双夹爪状态、双层语言条件、视觉证据预算门控、阶段估计/动作记忆与流式动作解码。作者项目页报告：Franka新地点10项双臂任务平均78%，每任务15次trial并给部分完成credit；四个VLA对照模型在同任务post-training后约14–27%。另有6.25%–100%数据规模实验：相同模型设置预训练，取100k-step checkpoint，再以同一16 task sets做post-training；作者报告held-out demonstration action loss随预训练小时增加而下降。
限制：主量化比较仅Franka；TX-G2/OpenArm/UR为跨本体运行展示，不能当作相同统计设计的量化benchmark。每任务15次且partial credit会使结果不等同严格二元成功率。基线各自尝试多个action horizon、频率及更新数后报告最佳值，控制不完全对称。未从公开材料确认完整不可变episode级全局split manifest；复现时须按原始segment/episode、任务、操作者与采集session分组，禁止拆分同步多模态帧。

## 其他候选（不入主清单）
### FINEST
作者页面称10项精密插入任务、7,500成功示范、5,032,287 trajectory steps；ACT、Diffusion Policy、π0.5、ViTacFormer、RDP五种策略，探索式示范将宏平均成功率从10.3–15.5%提高至68.1–77.7%；真机Flexiv Rizon 4S三任务每条件20次，探索示范+F/T平均66.7%，直接示范无F/T为16.7%。但作者项目主页仍标注Dataset “Coming soon”，因此虽代码/文档可用，当前没有可访问的正式原始数据发布包，不建立D编号。
### Learning-augmented robotic automation for real-world manufacturing
Nature Communications 2026-12-12 online article，DOI 10.1038/s41467-026-79488-4。电机生产线双臂机器人以少于20分钟/任务数据运行5h10m、产出108台电机、QC pass 99.4%；ACT-1视觉伺服、模仿学习控制器与Convolutional Occupancy Network 3D安全监控。每子任务150次对照，作者方法成功率约99%。但作者明确训练数据与模型权重不公开；Supplementary Data 1仅提供Fig.5周期时间和盲测偏好结果，不是完整训练/原始传感器数据，故不进主清单，仅候选。
### AI × 机械 / 机电一体化
本轮未发现同时具备新近公开原始数据、明确许可及可核验AI实验的合格增量；不为凑四方向而降低准入标准。

## 本轮数据处理
无合法可再分发的小型原始数据可供提取：YUBI条款明确禁止未经批准再分发；FINEST数据包尚未发布；Nature工厂研究训练数据不公开。没有下载、清洗、镜像或计算SHA-256，不声称已完成。
