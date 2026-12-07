# Hoi! 数据集与论文准入审计（2026-12-08 06:34 Asia/Shanghai）

## 决定
新增 D234 / P221。来源为 University of Bonn bonndata 数据存储库、作者项目页与 arXiv v3 全文。不是新近发表的数据：数据仓版本 V1.0 于 2026-05-26 发布；论文 arXiv v1 于 2025-12-04 首发，v3 于 2026-04-15 修订，CVPR 2026 正式发表。日期分开登记。

## 数据身份与规模
- 数据 DOI：10.60507/FK2/QODWTV，bonndata V1.0。
- 官方页面另有 Notes: version 0.1，与Dataverse顶层V1.0不一致；本记录以固定页面版本V1.0为版本标识，同时保留冲突说明，不擅自把0.1解释成文件版本。
- 发布日期/Deposited: 2026-05-26（顶层描述另有2026-03-20，属说明/存档时间，不替代发布日）。
- 3,048 interaction sequences；381 articulated objects；38 environments；4 embodiments：裸手、腕部相机手、UMI gripper、定制Hoi! gripper。论文称约48小时交互。
- bonndata文件目录显示4,769个公开文件；数据太大不能整包一次性ZIP，支持选择文件下载/Data Access API。官方页面未给总字节数，本记录不猜测。
- CC BY 4.0。底层素材/设备流的上游归属仍须按论文和数据说明引用；不镜像全量数据。

## 实际AI实验（论文全文）
1. Articulation estimation：GPT-5从单张RGB图推断关节类型，ego视角在Hoi!上的prismatic/revolute recall为71.9%/89.7%，exo为65.6%/89.7%；另比较ArtGS与ArtiPoint的轴/运动参数误差。
2. Tactile force estimation：Sparsh模型（DINO、DINOv2解码器）用DIGIT触觉图像估计法向/切向力。跨验证环境总体RMSE：DINO切向3.07 N、法向3.45 N、合力3.86 N；DINOv2分别3.18、3.79、4.11 N。作者指出比原始Sparsh实验误差显著增大，存在真实接触几何与载荷分布偏移。
3. Visual force estimation：ForceSight零样本迁移，Hoi!总体运动投影力RMSE 2.23 N、原始力2.57 N；不同环境差异明显。
4. 真机Spot力控：冻结DINOv2特征+MLP预测力先验，叠加至位置-力控制器。Drawer/Oven/Dishwasher各5次；位置控制成功率100/0/0%，位置-力控制100/80/60%。这不是端到端策略学习，试验任务和重复次数很有限。

## 留出与泄漏风险
- 论文报告“validation environments”，但可见全文未给出完整、可复现的固定split manifest及对象级/环境级训练测试隔离表。
- 同一381对象可能跨多种embodiment、环境和视角重复出现；随机按帧或序列切分会产生同物体/同场景泄漏风险。新实验建议按 object ID + environment + recording session 分组，另做跨embodiment留出。
- ForceSight为zero-shot；Sparsh使用预训练表征并对力范围裁剪到其已知范围（法向10 N、切向√32 N），不应将其指标解读为无分布限制的外推。
- 真机Spot每个对象每种条件5次，缺少大样本统计；作者也承认gripper演示由人操作，非真实机械臂完整动力学约束，当前主要是对象理解/感知评估，不是大规模机器人策略学习。

## 文件处理
本轮确认官方manifest.csv为27.9 KB、MD5 5069001f0ebbaeafa697009c2053dfa6；README为11.0 KB、MD5 1cc1905f8ce634e56339eb9465865a0a。虽然许可允许再分发，但本运行环境DNS无法解析bonndata主机，未能实际下载、清洗或计算本地SHA-256；因此没有把文件声称为已提取，也没有镜像未经校验的数据。官方原始入口保留在清单中。

## 官方来源
- 数据集：https://doi.org/10.60507/FK2/QODWTV
- 数据文件/manifest：https://bonndata.uni-bonn.de/dataset.xhtml?persistentId=doi:10.60507/FK2/QODWTV&version=1.0
- 作者项目页：https://hoi-dataset.ethz.ch/
- arXiv v1/v3：https://arxiv.org/abs/2512.04884
- arXiv全文 v3：https://arxiv.org/html/2512.04884v3
- CVPR 2026官方引用信息见作者项目页，页码8880–8890。

## 本轮执行边界
没有可调用的独立Exa接口，也未实际启动独立子智能体；没有重跑论文模型或镜像原始数据。GitHub仅用于核重、交付和回读。
