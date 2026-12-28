# P266 / D477 — ForceBand: sEMG-to-fingertip-force learning and force-aware robot policy

**审计日期：** 2026-12-29 01:19 Asia/Shanghai  
**方向：** AI × 机电一体化 / 机器人力控 / 人机协作  
**结论：** 纳入主清单。论文有可核验模型与真机策略实验；官方Hugging Face数据集当前公开可下载，数据卡声明Apache-2.0。论文声称约10小时，当前数据卡公开版本为8.61小时，必须分开记账。

## 论文与版本
- Botao He et al., *ForceBand: Learning Forceful Manipulation with sEMG*.
- arXiv:2606.26093，v1首次提交2026-06-24；arXiv DOI 10.48550/arXiv.2606.26093。
- 作者机构：Amazon FAR、University of Maryland、Johns Hopkins University。
- 论文项目页：https://forceband-emg.github.io/
- 全文：https://arxiv.org/abs/2606.26093

## AI实验
- EMG2Force将8通道腕部sEMG与10维IMU融合，预测五指指尖力。论文描述为频谱增强Transformer；模型代码给出DINOv2 ViT-S spectrogram encoder + Transformer，约28.5M参数。
- 论文说明训练原始同步信号；模型窗口为5秒，输入重采样到250Hz（公开数据存储为1kHz）。
- 力估计相对视觉基线降低超过50%的误差；环指接触PR-AUC 0.763 vs 视觉FEEL 0.398，尾指0.590 vs 0.314。腕部力回归MAE低于1N。
- 真机策略：UR5（论文写UR-5），第三人称ZED 2i RGB-D；人类每物体15条示范，Flow Matching策略同时预测运动和抓取力。9种物体，43–650g、夹爪宽度1–72mm；pick/squeeze/place组合任务，论文摘要报告87%成功率。该数值是策略结果，不是EMG2Force力回归准确率。
- 评估单位为对象/任务rollout；论文表格每物体分别列10次pick-place和10次squeeze试验。小规模物体集，不等同大规模跨工厂验证。

## 官方数据发布
- Hugging Face: https://huggingface.co/datasets/boootaooo/forceband-emg2force
- 当前卡声明Apache-2.0。
- 数据卡当前公开快照报告：53 recordings，2025-10至2026-04采集；8.61h清洗后sEMG+IMU+force，8.39h有效；40条录音含RGB视频，合计6.37h；页面总文件大小8.24GB，卡片分项约0.55GB时序+7.2GB视频（分项合计与页面总量有轻微舍入差异）。
- 1kHz HDF5：timestamps (N,), emg (N,8), imu (N,10), force (N,5)，另有valid masks、trial表、task index；视频MP4及独立帧时间戳。Manifest当前Viewer显示76 rows，这是segment索引行数，不是53个recordings以外的新独立实验数，更不是帧数。
- 论文的“约10小时”是研究采集口径；公开数据卡当前仅8.61h清洗后时序、8.39h有效。不得把两者相加或把10h全称为公开可下载量。
- 当前项目网页仍写“Public release planned”，但HF作者数据卡现已公开；这是发布状态差异。数据首次上传日/不可变HF revision本轮未能从数据卡确认，记录为未披露，不以论文日期代替数据发布日期。

## 划分、复现与泄漏风险
- 官方模型代码README报告7个held-out sessions用于teacher-forced validation；deploy demo使用demos 0–35校准、36–93验证。它们不是同一个评估协议。
- 公开manifest覆盖Oct 2025–Apr 2026的多个录制批次。必须以完整participant/session/recording为组做划分；连续片段、窗口和视频帧不得随机拆分。用户特定15分钟校准必须与最终测试对象/轨迹分开。
- 两条录音IMU缺失；部分力传感器存在漂移并使用force_tared基线校正；EMG仍可能有未被valid标记的大尖峰（滤波边缘/电极伪影）。两条视频可能显示参与者面部，涉及生物信号与可识别影像，二次发布/展示前需检查隐私与数据使用条件。
- 复现入口：数据卡给出Hugging Face snapshot_download、HDF5字段与帧时间戳对齐方法；作者项目页提供论文/代码/BOM入口。当前没有在本轮独立运行训练。
- 公开数据卡声明Apache-2.0；该许可不消除参与者影像隐私与伦理限制。不要把视频片段未经审查重新分发。

## 本轮处理
- 仅核验官方数据卡与论文；没有下载原始视频/HDF5，没有提取/清洗再分发子集，没有生成SHA-256。
- 不将项目页仍写“release planned”误作数据尚未开放；以当前HF数据卡可访问内容为准，同时记录项目页状态不一致。
- 不将论文约10小时误作公开包的精确规模；公开卡片的8.61/8.39/6.37小时分别记录。
