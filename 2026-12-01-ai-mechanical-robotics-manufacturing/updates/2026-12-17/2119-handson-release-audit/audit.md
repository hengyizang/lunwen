# HandsOn P211 / D225：2026-12-17数据发布增量审计

**方向：** AI × 机器人（灵巧操作、跨本体泛化）  
**状态：** 既有条目实质更新；不创建重复P/D编号。  
**论文首次公开：** 2026-10-19，arXiv:2610.26765 v1。  
**DOI：** 10.48550/arXiv.2610.26765（arXiv DOI，不是期刊DOI）。

## 一手论文与实际AI实验

Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*，作者预印本：[arXiv全文](https://arxiv.org/abs/2610.26765)。

基准支持5种机械臂、6种灵巧手及约200种刚性/铰接/可变形资产。66项人工验证任务分为Core-50（有示范、训练及执行评测）与Transfer-16（目标任务无训练示范，测试资产/关系迁移、技能组合和可变形操作）。论文比较diffusion policy、VLA、world-action及prompted VLM控制器。作者报告最佳训练多任务策略Core-50 task-macro success为29.1%；无benchmark finetuning的GPT-6 move_eef在Core-50为5.2%、Transfer-16为1.9%，共660 trials。训练策略与prompted VLM的观测接口、调用预算不同，不能简单视作同协议横向排名。论文还报告定性真机rollout，但主体基准是仿真，不能据此宣称真实机器人安全或跨本体物理泛化已充分验证。

## 数据版本与规模（按不同发布单元拆分）

### A. 论文主语料：PhysX / Wuji Hand 1
- 18,000 curated demonstrations（episodes）。
- 6,053,555 frames，30Hz，约56.1小时。
- 54,000个同步视频（每episode三视角）。
- 训练：15,178 episodes，来自895 collection sessions。
- 验证：2,822 episodes，来自155 collection sessions。
- split按collection session隔离；normalization statistics仅由training split计算。
- 三路RGB：front 854×480，左右腕相机各848×480。
- 52维state与52维action；action是对齐的absolute world-palm command，不是关节速度。

### B. 2026-12-12：PhysX/Wuji1 privileged-state supplement
- 覆盖原18,000 episodes和6,053,555 frames。
- 新增逐帧object poses、articulation states、robot joint states/velocities与validity masks。
- 原始LeRobot数据和原split不变；这是同一批示范的状态补充，不可重复计作新增episode。

### C. 2026-11-08起：Newton + Wuji Hand 2
- 10,000条完整raw trajectories，7,077,577 timesteps@30Hz。
- Core-50每任务200条，按记录时长最短选取，episode ID用于平局排序。
- 9,800条Newton v1、200条Newton v2（task 09）。
- 原始Zarr archives及replay assets/metadata；不是10,000条预渲染LeRobot episodes。
- 未分配train/validation split。

### D. 2026-12-12：Newton + Sharpa Wave W02
- ROKAE AR5 + Sharpa Wave W02。
- 10,000条raw SolverSteel trajectories，5,439,036 steps@30Hz。
- Core-50每任务200条，按最短记录时长选取。
- 全部400个分片约298.67GB。
- 未分配train/validation split。

以上A–D是不同发布单元。B是A的状态补充；C/D是其他仿真后端/本体的独立原始轨迹，禁止简单相加并称为统一论文训练集。

## 许可、来源与再分发

作者Hugging Face数据卡：[HandsOn-Datasets](https://huggingface.co/datasets/Cyan666/HandsOn-Datasets)，当前数据卡声明MIT；需保留版权与许可文本。第三方源资产继续适用各自许可，必须同时检查作者NOTICE及上游资产条款；不能仅凭数据卡MIT推断所有第三方素材均可自由再分发。代码仓库的许可证不代替每个第三方资产许可。

数据卡当前为可变main分支；本轮未取得并固定不可变revision，因此将2026-12-12标为卡片明确记载的增量发布日期，不把当前main误称为不可变数据版本。主语料约111GB的下载说明与HF页面目录显示的总大小口径存在差异；W02全量约298.67GB。应下载前核对文件清单、分片和revision。

## 防泄漏与复现建议

- 主语料必须沿用session-level train/validation split；不能随机拆frame、视频帧或同一episode窗口。
- 对跨任务/对象/场景泛化，应另做object identity、asset family、task family或prompt split；数据卡特别指出episode split与prompt split是不同维度。
- Newton/Wuji2和Newton/Sharpa W02未提供train/validation split。任何训练/评测需先按完整source trajectory、collection session、task及asset grouping制定冻结划分。
- observation.state是测量的52维状态；action是对齐的绝对世界坐标掌心命令。不得将其错误解释为关节速度标签。
- 模拟数据与真实机器人结果需分开报告；sim-to-real定性演示不能替代预注册真机成功率评估。
- 训练checkpoint并非全部随数据发布；复现论文完整数字仍依赖对应模型权重、试验输入、模拟器版本和协议。

## 本轮处理边界
- 本轮未下载约111GB主语料或约298.67GB W02数据。
- 未抽取、清洗或再分发数据子集。
- 未计算本地SHA-256；仅记录作者数据卡所述manifest/checksum机制，不伪造本地校验结果。
- 未创建新D编号；保留既有P211/D225。
- 没有实际启动独立子智能体；本轮为主流程检索与交叉核验。
