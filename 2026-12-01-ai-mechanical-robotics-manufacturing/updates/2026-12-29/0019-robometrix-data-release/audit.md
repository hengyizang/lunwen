# RoboMetriX 数据发布更新审计（2026-12-29 00:19 上海）

## 结论
本次是此前 RoboMetriX 候选审计（PR #203、#362）之后的实质数据发布增量：截至本轮，作者组织的 Hugging Face 数据卡已公开 3,600 条 Franka Panda 评估 episode，数据约 57.33 GB，许可证标 MIT。故更新既有候选状态，不重复建立论文或数据编号；此前“没有公开轨迹数据”的结论已过时。

## 论文与实验
- 论文：Yuchen Gong 等，*RoboMetriX: Benchmarking Metric-Constrained Manipulation for Vision-Language Models*。
- arXiv:2612.08560 v1，首次公开 2026-12-05；arXiv DOI 10.48550/arXiv.2612.08560。不是期刊未来卷期日期。
- 20项参数化操作任务，长度、角度、面积、体积等逐episode变化的数值约束。
- 两个配对协议：Embodied Metric QA 与 Metric-Constrained Execution；同一 model/task/seed 配对。
- 九个VLM，3,600条交互轨迹。Franka Panda；框架支持Franka Panda、UR5e、ARX-X5、PiPER、Airbot Play、YAM六种机器人配置，但公开3,600条结果数据卡明确为Franka Panda，不能误写为六本体均有同规模数据。
- QA均值：GPT-6 Astra 83.32、GPT-6.1 Sol 74.29；Execution均值：Astra 53.19、Sol 32.20。Astra在QA与Execution间存在明显落差；五个模型Execution均值低于10。
- 论文结果为0–100连续/离散评分，不等同二元任务成功率。

## 新公开数据
- 官方数据集：RoboMetriX01/RoboMetriX-Data。
- 数据卡当前描述：3,600 evaluation episodes；QA 1,800、Execution 1,800；每个模型20任务、10 seeds（100–109），两协议按model/task/seed配对。
- 约57.33 GB；112,815 interaction rounds；632,169 indexed JPEG images。
- 每episode包含MP4、timeline、poster、frames_index及packed frames.bin；索引可下载。失败尝试也保留。
- 数据卡声明MIT。注意该归档是评估轨迹，不包含raw simulator HDF5、dense RGB-D streams或simulator checkpoints。
- 数据卡未显示不可变revision/commit SHA；本次不宣称已固定数据版本或计算文件哈希。后续复现应记录HF commit hash和各下载文件SHA-256。

## 仿真资产与许可证边界
另有 RoboMetriX01/RoboMetriX-Assets，约26.6 GB：
- 默认Assets约6.13 GB，场景/机器人/物体等，单独有scene license及第三方署名要求；
- Genie Sim Assets约14.10 GB，AgiBot World来源，CC BY-NC-SA 4.0；
- RoboTwin Assets约6.37 GB，RoboTwin 2.0选择，MIT；排除四个带支付二维码纹理的模型。
- 数据卡明确各目录适用独立条款；代码许可证不构成所有资产的总许可。
因此只确认评估轨迹归档MIT，不把资产集合一概称为MIT，不在本轮复制任何资产。

## 留出与泄漏审计
- 3,600条是九个模型在同一20任务、10个seed、两协议上的评估轨迹；不是训练/测试拆分，也不是跨任务held-out泛化实验。
- QA与Execution匹配相同model/task/seed，分析两者差距应按配对单位处理。
- 不能把112,815 rounds或632,169 images当作独立样本做随机划分；同episode内帧与round高度相关。
- 若训练新模型，应先按task/scene/object geometry family隔离，再做seed/session层控制；并明确哪些任务/资产用于提示、调参或训练。
- 论文分析了约6.03B tokens、约US$6,500 API费用；复现实验还需记录模型精确版本、系统提示、工具schema、采样参数和API日期。

## 本轮操作边界
未下载、提取或镜像57.33GB数据，也未计算SHA-256；不虚报原始数据处理。只登记官方入口、规模、许可及复现限制。该更新替代此前PR #203/#362中“未找到公开轨迹包”的状态判断；保留此前论文记录和原始日期，不另立重复P/D编号。
