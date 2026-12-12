# 2026-12-12 09:19 — TouchAtlas / TouchCompass 审计

## 决定
新增论文 P260；暂不创建数据集编号。TouchAtlas 是论文真实训练数据并有作者官方托管入口，但当前可见发布页没有明确数据许可，且ModelScope实际档案的完整发布清单/不可变版本尚未独立下载核验，因此不满足数据主清单必须记录明确许可的条件。

## 论文与版本
- Moyang Liu et al., “Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation”
- arXiv:2612.13532 v1，首次提交 2026-12-08 17:13 UTC；arXiv页面显示尚未提供正式会议/期刊出版信息。
- arXiv DOI: 10.48550/arXiv.2612.13532（页面标注pending registration）。
- 作者项目主页： https://bl9cksheep.github.io/touch-in-the-loop/

## 数据
- TouchAtlas：论文统计32,081 multimodal trajectories、105 tasks、26 contact behaviors；成功、恢复、部分成功、失败均保留。
- 官方格式：ZIP包，每包最多50个episode；每episode独立Zarr store；manifest published_manifest.json记录已发布包和episode ID；视觉含wrist/global RGB，触觉含两路传感器，另有语言、状态/动作。
- HF卡明确说明：HF仓库目前只提供download pointer，完整数据托管于ModelScope；HF需登录并人工审批后读取download_link.txt。7.35kB是HF pointer仓库大小，不是TouchAtlas数据大小。
- 当前页面未显示明确license字段；不可将论文arXiv非独占许可当作数据许可。故不分发、不建立D编号。
- 时间：数据集首次上传日和ModelScope不可变revision未从当前公开页面核实；不得以论文2026-12-08日期替代数据首发日。

## 实际AI实验
TouchCompass是三时间尺度层级视触觉world-action model：
1. 慢速WAM联合预测未来视觉、触觉和动作；视觉/触觉/动作专家共享Mixture-of-Transformers骨干和非对称注意力。
2. 快速CRAC利用实时触觉纠正正在执行的动作块。
3. 中间SIM将实时触觉与动作修正汇总为Interaction State，调制下一动作块的持续去噪预测。
真机8项任务：gear assembly、cucumber peeling、vase wiping、fruit grasping、USB insertion、brush writing、bottle uprighting、snap-fit assembly。
项目页表格：TouchCompass平均73.75；最强列示基线N0-TWAM 50.75；加TouchAtlas预训练79.75。任务分数分别85/83/85/70/75/52/60/80；预训练后80/90/88/75/85/65/70/85。
SIM+CRAC消融平均70.50（四项子任务均值），无SIM时边界跳变5.391mm、RMS jerk 47,380.54 mm/s³；完整模型分别1.079mm、6,411.76 mm/s³。触觉预测MAE 0.02602、SSIM 0.89147。
注意：8项真机任务的每方法试验次数、随机种子/置信区间未在项目页可见表格中完整披露；不得擅自补写为每任务20次。项目页列出多个接触任务的分数，分数为0–100 task score，不应未经定义等同成功率。

## 复现与泄漏风险
- 作者主页链接代码、模型与数据；数据格式及episode边界说明明确。训练/部署需按原episode保留多模态时间同步，不应把ZIP视为单一轨迹。
- 必须按episode、对象、任务/场景和采集会话做留出；同一接触动作的近邻帧不得跨train/test。
- 32,081为轨迹数，不是帧数或独立对象数；105任务、26接触行为是类别/任务统计。
- 公开结果包含TouchAtlas预训练与未预训练两种设置；不能将79.75误记为从零训练的TouchCompass成绩。
- 未下载原始ModelScope包，未提取、清洗、再分发或计算SHA-256。

## 排除项
- CNC论文“Intelligent sensor-based fault diagnosis and tool wear prediction…”虽有0.991 accuracy，但Springer正文Data availability写“No datasets were generated or analysed during the current study”，而方法使用Kaggle CNC Milling数据；且文中报告使用统计特征文件，数据源和实验可复核性存在矛盾，未列为新增主清单。
- GD-HDD继续作为既有候选复核，不新增编号；本轮未完成可下载文件、版本和完整AI基准的重新核验。
- TacClaw-Infinity规模超过10,000h/1M episodes/1B frames，论文报告π0.5与StarVLA跨Tianji/DM-Sparky/RealMan迁移，训练每任务1,600 episodes、每任务50 trials；但当前未核实原始数据正式下载入口、数据许可与冻结版本，不新增D编号。

## 补充收录 P261 — 机械柔顺性作为零样本本体增强
- You, Pan, Lee & Hughes, “Sim-to-real transfer for manipulation with zero-shot embodiment augmentation via mechanical compliance”, Frontiers in Robotics and AI 13 (2026), DOI 10.3389/frobt.2026.1942059；出版方首次发表2026-12-08，文章CC BY。
- IsaacLab PPO privileged-state MLP teacher；冻结DINOv2 ViT-S/14三视角特征+MLP视觉student行为克隆；视觉domain randomization与performance-gated velocity curriculum。策略训练全程按刚性夹爪建模，部署才换被动柔顺夹爪，策略不变。
- UR3+UMI真实机器人pick-and-lift。+6mm桌面偏移时柔顺夹爪lift 63.3%(19/30) vs刚性36.7%(11/30)，E-stop 16.7%(5/30) vs53.3%(16/30)。每个条件30个评估点覆盖25格；每policy-grid条件仅一次，不是固定条件重复测量。
- +12mm偏移时两者均退化；柔顺会因手指扭转造成抬起后掉落。未见几何测试为small cube/octahedron/tetrapod/half-cylinder，训练只用nominal cube。
- 出版方Data Availability称仿真训练/蒸馏代码、真机部署/评估代码和实验logs公开；未独立下载核验logs规模/许可/哈希。未创建D编号。论文CC BY不自动覆盖第三方资产许可。
