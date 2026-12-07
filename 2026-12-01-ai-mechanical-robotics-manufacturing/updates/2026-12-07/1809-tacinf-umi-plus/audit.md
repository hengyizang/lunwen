# Tacinf / UMI+ 数据与论文审计

审计日期：2026-12-07（上海时间）

## 收录结论
新增 D228：UMI Plus Manipulation Tasks（Tacinf 配套真实手持示教数据），以及 P214：Tacinf: A Unified Tactile Infrastructure for Robot Manipulation。数据与论文配套关系明确；论文给出真实机器人策略实验、仿真基准、数据混合消融和可复现实验协议。

## 原始研究与实验
- 论文 arXiv 首次提交：2026-11-22，v1；页面记录最后更新 2026-11-24。arXiv:2611.29240。未发现已正式注册的独立出版 DOI；不把 arXiv 标识冒充期刊 DOI。
- 官方数据页：https://huggingface.co/datasets/xiangxin0923/taco_supplemental_umi_current
- 数据格式：LeRobot v2.1，483 demonstrations、66,838 frames、8 tasks、20 Hz；页面当前总存储 8.59 GB。
- 传感模态：head RGB、wrist RGB、tactile RGB、state、actions、bilateral fingertip force、tactile marker motion。图像嵌入 Parquet，不依赖外部视频。
- 任务包括电源插头插入、USB插入、孔板定位、毛巾折叠（两种）、盒盖压合、瓶盖旋开、试管刷插入。各任务轨迹数为 67、56、58、59、60、57、59、67。
- state 为 7 个 float32；actions 为 13 个 float32（下一步状态及双侧 XYZ 力）；tactile_gripper_force 为 (8,6)；tactile_marker_motion 为 (9,440,2)。

## AI 实验核验
Tacinf 将 Tabero 仿真触觉基准、VTLA策略、Tacumi手持采集和Taco sim-to-real数据混合整合。论文的基准协议为18个Tabero基础任务（两种力级作为不同要求）及Taco 6个基础任务、6个位置随机任务、6个位置与物体实例均随机任务；每个基础任务30条示范。仿真每模型每任务50次，真机力跟随任务每模型20次、特殊任务10次。策略在20 Hz运行，力觉闭环控制同为20 Hz。
- 仅由触觉仿真数据微调的策略可零样本迁移到不同真实机器人任务；LIBERO-like任务成功率至少98%（作者定义的该组任务，不应外推至所有真实任务）。
- 八种策略变体的仿真/真机成功率排序高度一致：Pearson r=0.998，MMRV=0.010。
- 在对象位置与对象实例均随机的留出真机任务上，teleoperation-only平均成功率20%；混合teleoperation、simulation和Tacumi数据后为60%。
- 语言力级消融中，连续力目标与闭环执行是关键；没有力监督的Img/Field/Force-encoder变体在gentle条件下仅约1%成功率，而有force supervision的对应配置显著改善。

## 数据处理、许可与边界
- 官方HF页面公开可访问；但当前数据卡未显示明确的 dataset license 字段，论文的开放基础设施声明不能自动替代数据集许可。
- 因许可未明确，本轮不下载、镜像或再分发 Parquet、视频、图像或示范轨迹；不制作可下载子集。官方入口完整保留，等待发布者明确授权。
- 数据页说明10段存在轨迹中断、缺失起点或明显位置跳变的录制在转换前排除；剩余录制按episode裁切，所有模态以同一第三相机截止时间同步到固定20 Hz时钟。成功解析/转换不等于逐episode成功标签。
- 手持UMI重建的pose不是独立测量的机器人关节/末端状态；pose来源与机器人实测值不可混为一谈。
- 没有作者公布的标准train/validation/test split；不应随机按帧划分。若开展新实验，应按完整原始录制/episode分组，并将物体实例或位置作为外层泛化留出；同一episode内20 Hz相邻帧高度相关。
- 数据页总行数66,838是帧/时间步规模，不是483条独立episode之外的额外轨迹数。

## 与既有数据的关系
这是 Tacinf 论文所用 UMI+ 真实手持示教数据的独立数据发布，不与论文中的Tabero仿真合成数据、原始LIBERO数据、Taskumi（另一组175条episode）混并。D228只记录可直接核验的483条UMI+示教。论文P214与D228关联；没有把论文中的所有训练来源都归为D228。

## 交付限制
未执行数据提取：数据集许可字段缺失，不能据“可下载”推定可再分发。已保留官方原始入口、数据模式、规模、任务清单、同步/过滤规则和可复现实验协议。