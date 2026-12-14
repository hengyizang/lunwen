# RoboTrack：真实操作视频点跟踪基准与合成训练数据审计

审计日期：2026-12-14 13:19 Asia/Shanghai
新增编号：P280 / D491 / D492
方向：AI × 机器人视觉 / 操作感知

## 论文身份
- 题名：RoboTrack: Point Tracking for Real-World Robotic Manipulation
- 作者：Vincent Shao, Max Argus, Winson Han, Eli VanderBilt, Carissa Schoenick, Ali Farhadi, Ranjay Krishna, Zhongzheng Ren, Jae Sung Park。
- arXiv:2611.35306 v1，首次提交2026-11-25；DOI 10.48550/arXiv.2611.35306。
- Ai2官方发布文章及RoboTrack-Bench数据卡首发2026-11-23，标签于11-22定稿；数据发布早于论文预印本提交，日期分开记录。
- 论文：https://arxiv.org/abs/2611.35306
- Ai2官方文章：https://allenai.org/blog/robotrack

## D491：RoboTrack-Bench
- 官方数据卡：https://huggingface.co/datasets/allenai/RoboTrack-Bench
- 307个视频clips、2,522条人工标注点轨迹；平均每clip 223帧；57%的点至少被遮挡一次。
- 来源：DROID 167 clips/1,300 tracks；MolmoAct2 48/520；EgoVerse 50/506；Ego-Exo4D 42/196。
- 覆盖Franka、双臂YAM、SO-100、EVA及人手；33对同步双视角。
- HF viewer 265 rows不等于307 clips或2,522 tracks；文件体积约921MB。
- 作者标注文件point_tracks.npz及egoexo4d_clips.csv为ODC-BY 1.0。视频分别继承DROID CC BY 4.0、MolmoAct2 Apache-2.0、EgoVerse CC BY-SA 4.0及Ego-Exo4D原许可。Ego-Exo4D片段不随包再分发，须从源头按许可下载重建。

## D492：RoboTrack-15M
- 官方数据卡：https://huggingface.co/datasets/allenai/RoboTrack-15M
- 300个程序生成ProcTHOR房屋、1,500个Franka拾取episodes、双相机共3,000个视频，每视频5,000 tracks，合计15,000,000条点轨迹。
- 624×352、15fps，平均70帧（42–177）；字段含2D轨迹、可见性、查询帧、3D点、body IDs和相机内参。
- 单一train split，无validation/test；18.8GB；ODC-BY 1.0。作者称THOR资产经过商业使用许可筛选。
- 每个房屋5个episodes、每个episode双相机两条视频共享同一场景；自建验证集须按house分组。

## 实际AI实验
- 比较CoTracker3 offline/online、TAPNext、BootsTAPNext、AllTracker、CoWTracker及RoboTracker/RoboTracker-Warp。
- TAP-Vid first协议：点在首个可见帧查询，预测后续位置与可见性；指标AJ、position accuracy、occlusion accuracy，按clip平均。
- 全307 clips AJ：CoTracker3 offline/Kubric 59.77；BootsTAPNext/Kubric+15M 60.15；AllTracker/Kubric 61.37；CoWTracker/Kubric 63.87；RoboTracker-Warp/Kubric+RoboTrack-15M 65.98。
- 合成数据增量：AllTracker由Kubric+mix的62.56提升至RoboTracker 63.40；CoWTracker由63.87提升至RoboTracker-Warp 65.98。
- 湿实验室移液任务中，基于微调tracker的机器人在遮挡条件下20次试验成功17次；flow/mask对照最多8/20。
- 复现：AllTracker/CoTracker3 384×512，CoWTracker 336×560，TAPNext 256×256；单张NVIDIA GPU，AllTracker约16GB、CoWTracker最长clip最高约49GB。托管视频上结果约可复现至0.01 AJ；重建Ego-Exo4D重新编码后整体分数约高0.1 AJ。

## 泄漏与有效性风险
- D491只有公开test split，无隐藏测试；307 clips小，反复调参容易过拟合。
- 源视频来自公开数据集，其他模型可能已见过；作者未检查大型真实视频预训练模型的源视频重叠。
- 33对同步视角属于同一交互，不能跨split；D492应按house分组，不能随机拆视频或帧。
- 167/240机器人视频来自DROID Franka，embodiment不均衡；短clip平均223帧，不代表分钟级跟踪。
- 只标注运动点，静态背景不在目标范围；D491是2D点跟踪，不是3D跟踪、策略成功率或安全认证。
- D492仅保留成功拾取，缺少失败、碰撞和恢复；未保存深度/分割、机器人状态及动作。模拟遮挡标签不完整，不宜单独训练后宣称真机可靠。

## 下载与准入
本轮未下载921MB D491或18.8GB D492，未提取、清洗、镜像任何二进制文件，未计算本地SHA-256。两项分别保留官方入口和许可。P280/D491/D492满足实际AI实验、公开数据入口、日期/版本及许可门槛。