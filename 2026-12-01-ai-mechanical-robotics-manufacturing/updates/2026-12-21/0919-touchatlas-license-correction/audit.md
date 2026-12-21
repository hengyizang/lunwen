# 2026-12-21 09:19 — TouchAtlas许可与访问状态更正（P260既有条目）

## 更正结论
本次不新建P/D编号。既有P260论文记录有效；对2026-12-12审计中“当前可见发布页没有明确数据许可”的判断作实质修正：作者项目页链接的Hugging Face官方数据卡现在明确标注 **CC BY-NC 4.0**，同时启用申请/审批门控。故TouchAtlas不是“无许可”，而是有明确非商业许可、但下载需登录并申请访问的数据集。

## 一手来源与版本日期
- 论文：Moyang Liu et al., *Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation*，arXiv:2612.13532 v1，首次提交2026-12-08 17:13 UTC；本次核查未发现正式期刊/会议版本。arXiv DOI 10.48550/arXiv.2612.13532页面注明pending registration。
- arXiv：https://arxiv.org/abs/2612.13532
- 作者项目页：https://bl9cksheep.github.io/touch-in-the-loop/
- 作者项目页所链接的官方HF数据卡：https://huggingface.co/datasets/bl9cksheep/TouchAtlas
- 本次核查时间：2026-12-21（上海日期）。HF页面未给出可确认的独立首次上传日期或不可变数据tag/commit；不得以论文日期代替数据首发日期。

## 数据内容、规模与访问
- 32,081条多模态轨迹、105项任务、26类接触行为。
- 每条轨迹含腕部及外部相机视图、两路触觉传感器、语言指令、机器人状态与动作。
- HF页面总文件大小约1.37 TB；这是托管包体积，不是轨迹数或帧数。
- HF官方卡说明：登录并同意共享HF账户信息、填写 affiliation/research interests/use 后申请访问；审批后可下载单条轨迹，较大OXT格式发布在ModelScope。每个HF归档对应单条Zarr v2轨迹；ModelScope ZIP每包最多50条轨迹，manifest记录包与episode ID。
- 流包括原始/差分触觉图像、marker video、mesh、deformation、force/torque、robot joint/TCP pose、gripper、wrist F/T、wrist/external RGB及timestamps；alignment提供共享30Hz时间线与validity masks。原始流保留各自采样率和毫秒时间戳。
- 数据许可：CC BY-NC 4.0（HF数据卡明确声明）。非商业使用须遵守署名与许可条件；不得把该许可表述为CC BY 4.0或Apache。当前下载还受HF申请审批控制。未获授权不得将需门控文件复制到第三方仓库；本项目仓库仅保留元数据与审计。
- 本轮未下载原始文件，未提取/清洗/镜像，未计算SHA-256。

## 可核对的AI实验
TouchCompass采用三时间尺度层级视触觉world-action模型：
1. 慢速WAM联合预测未来视觉、触觉与动作，采用共享Mixture-of-Transformers骨干及非对称注意力；
2. 快速CRAC使用实时触觉纠正当前动作块；
3. 中间SIM汇总触觉和动作修正为Interaction State，调制下一动作块的持续去噪预测。

作者项目页列出8项真机任务：gear assembly、cucumber peeling、vase wiping、fruit grasping、USB insertion、brush writing、bottle uprighting、snap-fit assembly。TouchCompass平均task score 73.75，较列示最强基线N0-TWAM 50.75高23.00；额外TouchAtlas预训练后79.75。分数是0–100 task score，不擅自等同二元成功率。项目页消融：完整SIM+CRAC四项子任务平均70.50；动作块边界跳变1.079mm、RMS jerk 6,411.76 mm/s³；触觉预测MAE 0.02602、SSIM 0.89147。论文摘要报告真实实验平均分73.75、较最强基线高23分，TouchAtlas预训练后79.75。

## 复现、划分与风险
- 必须保留完整episode边界和多模态时间戳；对齐30Hz时使用alignment/valid与indices，不应把异步原始流误当成同频采样。
- 应按episode、对象、任务/场景及采集session分组留出；相邻帧、同一对象接触片段或同一次session不可跨train/test。
- 32,081是轨迹数，不是独立物体数、帧数或独立机器人实验次数；105是任务数，26是接触行为类别数。
- 公开页面未在可见表格中完整披露每项真机任务的重复次数、seed和置信区间；不可补写为每任务20次。
- 论文项目页提供代码、模型和数据链接，但本次未逐一验证模型权重哈希、训练脚本运行环境及冻结数据revision。

## 与既有登记关系
- 对应既有P260（2026-12-12）及原审计：updates/2026-12-12/0919-touchatlas-touchcompass/。
- 本次只修正数据许可/访问门控/体积与结构描述，不新建P编号或D编号，不覆盖原批次。
- 其他本轮观察到的HubEgo-100K Release 3虽于2026-12-08增加约10,007小时、使累计达到30,120小时，但其v1论文明确称后续版本才增加机器人学习benchmark；目前不能仅凭规模和标注把它当作具有可核验AI模型实验的新主清单条目，故本轮不登记。
