# RoboTrack 增量审计（2026-12-09 08:14 Asia/Shanghai）

## 结论
新增 D248 / P237。RoboTrack 是真实操作点跟踪基准与合成训练数据套件，具备模型训练、标准评测和真机下游试验；不是VLA动作数据。

## 来源与日期
- 论文：Shao et al., RoboTrack: Point Tracking for Real-World Robotic Manipulation，arXiv:2611.35306，首次提交2026-11-25，当前为预印本。
- Ai2官方发布：2026-11-23。
- RoboTrack-Bench标签于2026-11-22定稿，首次公开2026-11-23。
- RoboTrack-15M HF卡：ODC-BY 1.0，当前快照2026-12-09。

## 数据规模与单位
- RoboTrack-15M：300个程序生成ProcTHOR houses、1,500 episodes、3,000 videos（每episode腕部+第三人称各一）、每视频5,000 tracks，总计15,000,000 point tracks；平均70帧（42–177），624×352、15fps，HF页面总文件约18.8GB。HF当前viewer为3,600 rows，行是视频记录，不是15M tracks。
- RoboTrack-Bench：307真实clips、2,522人工标注point tracks，平均223帧，57%点至少被遮挡一次。来源：DROID 167、MolmoAct2 48、EgoVerse 50、Ego-Exo4D 42。
- HF Bench viewer为265 rows、约921MB；42条Ego-Exo4D片段只提供source take ID/时间戳，须从Ego-Exo4D原站按其许可下载。故265是托管记录数，不是论文全部307 clips。

## AI实验与复现
任务为Tracking Any Point：给定首个可见帧的query point，预测后续每帧2D位置与visibility。模型包括CoTracker3、TAPNext、BootsTAPNext、AllTracker、CoWTracker，以及作者发布的RoboTracker/RoboTracker-Warp。
- AllTracker经Kubric+RoboTrack-15M混合数据微调10k steps，RoboTrack-Bench AJ 62.56→63.40。
- CoWTracker微调成RoboTracker-Warp后AJ 63.87→65.98。与相同微调recipe的Kubric-only控制相比，RoboTrack-15M贡献约1.2 AJ；相对原发布模型的2.1 AJ总增益中约0.9来自额外Kubric训练，不能全部归因于新数据。
- wet-lab移液点跟踪伺服：20次试验成功17次；flow/mask alternatives最多8/20。此为小样本下游试验，不是通用机器人任务成功率。
- 评测按TAP-Vid first mode，报告AJ、position accuracy、occlusion accuracy，逐clip平均；作者代码提供复现脚本。AllTracker约需16GB GPU，CoWTracker最长片段可达49GB。

## 许可与覆盖
- RoboTrack-15M合成视频/点轨迹：ODC-BY 1.0，免费无门槛下载；可按ODC-BY署名条件再分发。作者称场景只使用获准商业使用的THOR资产。
- RoboTrack-Bench标注（point_tracks.npz、egoexo4d_clips.csv）：ODC-BY；视频继承各上游许可。HF卡的DROID许可文字存在冲突：Attribution段称MIT，License段称CC-BY-4.0；MolmoAct2 Apache-2.0、EgoVerse CC-BY-SA-4.0、Ego-Exo4D独立许可。保守处理，不镜像任何上游真实视频。
- 本轮尝试下载合成预览二进制文件失败，未提取样本、未计算本地SHA-256，不声称已镜像。

## 泄漏风险与限制
- Bench只有一个test split、307 clips，反复调参容易过拟合；33组同步ego/exo pairs应按source take/scene分组。
- 公开来源视频可能已进入外部预训练语料；作者未穷尽所有模型训练数据重叠。用上游数据训练时应排除对应clips。
- 167/240机器人clips来自DROID Franka；室内桌面操作占主，户外/移动操作、可变形物体和工具使用不足。
- RoboTrack-15M是纯合成点追踪训练集，不含robot state/action，不适用于VLA动作学习、深度、分割或语言任务。
