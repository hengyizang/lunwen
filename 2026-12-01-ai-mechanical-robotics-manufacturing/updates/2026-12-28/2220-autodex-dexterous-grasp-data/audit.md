# AutoDex：真实灵巧抓取试验数据与自动采集系统审计

审计日期：2026-12-28（Asia/Shanghai）
主清单建议：P266（新增论文）；暂不分配D编号（数据专属许可未在官方数据卡明确显示）。

## 结论

AutoDex满足“真实机器人实验 + 可访问原始试验记录 + 可核验基准结果”的研究准入要求。它将候选抓取生成、真实硬件执行、lift-and-hold成败标注、对象重置与多视角记录组成无人值守数据采集闭环。它不是端到端抓取策略模型；主要AI部件是用于碰撞监测的MLP残差力矩模型，抓取候选由BODex生成，后续使用经物理验证的抓取库做检索和可行性过滤。

## 论文身份与日期

- Mingi Choi et al., *AutoDex: An Automated Real-World System for Dexterous Grasping Data Collection*.
- arXiv:2606.23689，v1首次提交2026-06-22；v2修订2026-11-04。
- CoRL 2026录用（arXiv v2注释）。
- DOI：10.48550/arXiv.2606.23689（arXiv发行DOI，不是期刊DOI）。
- 论文页：[https://arxiv.org/abs/2606.23689](https://arxiv.org/abs/2606.23689)
- HTML全文：[https://arxiv.org/html/2606.23689v2](https://arxiv.org/html/2606.23689v2)

不要把CoRL会议年份或HF当前页面检查日期误作论文首次公开日期。

## AI与机器人实验

- 采集平台：6-DoF xArm；可换装Allegro 16-DoF或Inspire 6-DoF手；20台同步RGB相机，30 FPS、2048×1536；机械臂/手控制器120Hz。
- 安全监测：MLP以关节位置和速度预测自由空间名义力矩，与电机电流推算力矩计算残差；接触关键区段残差超过阈值即停止并恢复。
- 候选生成：BODex；场景约束含wall、shelf、box。真实成败按抬起后物体在3秒保持期内始终高于初始高度至少5cm判定。
- 论文总库：3,593条自动标注真实抓取试验，100件物体；1,912成功、1,681失败。Allegro 2,226条、Inspire 1,367条。
- 500条采集吞吐对比：AutoDex墙钟10.3h、人力0.2h；遥操作28.4h、人力9.3h。注意这不是说机器人执行本身更快：AutoDex机器人时间10.1h，遥操作机器人时间8.3h。
- 物理验证价值：20件物体、515次真实执行，验证过的抓取库在新摆放/障碍配置中成功率76%，只经仿真筛选的候选为34%。
- 论文另报告AutoDex采集期成功率50.7%，遥操作71.7%；不可把它与检索测试的76%/34%混为一谈。
- 20相机参考下相机子集姿态误差：2相机ADD-S 14.3mm，16相机0.5mm。

## 数据入口、版本、覆盖与许可

官方项目页：[https://snuvclab.github.io/AutoDex/](https://snuvclab.github.io/AutoDex/)
官方数据卡：[https://huggingface.co/datasets/willi19/autodex-gallery](https://huggingface.co/datasets/willi19/autodex-gallery)

HF数据卡当前公开可访问的trial子集为2,610条：
- Allegro：2,226条；
- Inspire：384条；
- 总页面容量3.56TB；
- 记录包括执行抓取、机械臂/手轨迹、多视角视频、相机内外参、物体位姿、时间与成败标签。
论文完整采集库为3,593条；不可将论文总库数字写成HF当前开放子集数量。论文与当前公开子集的Inspire差额为983条，官方页面未说明未公开原因。

版本审计：HF页面未提供清晰的语义版本号或可验证首发日期；本审计只记录2026-12-28可见的页面状态。Viewer当前因camera intrinsics schema类型不匹配报错，不能将Viewer不可用理解为数据不可下载。应固定HF commit SHA后再做可复现下载。

许可：当前HF数据卡页面未显示明确dataset license字段。arXiv论文的授权不自动覆盖数据。故本轮不下载、不镜像、不制作可再分发子集，也不分配D编号。须向作者确认trial数据、物体模型、第三方对象资产及视频分别适用的许可。

## 留出与泄漏风险

HF数据按hand/object/recording timestamp组织，没有固定benchmark split。论文检索评测的范围是已收录对象在新摆放位置和障碍配置下执行，并非未见对象泛化。建议复现：
1. 按完整trial/session划分，绝不可随机拆视频帧或轨迹时间窗；
2. 新物体泛化需按object identity留出，不能只按trial随机划分；
3. 相同物体的连续录制、不同手版本及近重复摆放要按对象/采集session聚类；
4. 明确区分采集数据成败标签、检索库筛选集与515次真实检索评测，防止将数据库构建试验泄漏进测试集。

## 复现边界

论文给出相机、控制频率、lift-and-hold判据、MLP残差监测与BODex候选来源。数据卡提供单物体下载模式及文件结构。仍需确认当前HF commit SHA、数据许可、完整公开子集manifest、采集trial与论文总库的对应关系、各评估trial的object/session隔离表。未下载二进制，因此没有本地SHA-256、清洗记录或可再分发文件。

## 既有条目去重

- Dataset as Policy / SharpaDex已在主清单P246/D460中；本轮不重复。
- ISP-AD已在主索引中；本轮不重复。
- ME-AD已在2026-12-25候选审计中；本轮不重复建档。继续追踪其MERL页面DOI 10.5281/zenodo.20817530与当前可见Zenodo记录10.5281/zenodo.20817531的差异。

