# 2026-12-04 07:41（上海）并行复核

本批由机械、机器人、机电一体化、智能制造、数据平台扫描和独立元数据审计并行完成；主线程用论文全文、出版方和作者/机构数据发布页核对后合并。GitHub和本地资料只用于既往交付核重与最终写入。

## 实质交付

- **D160/P154 CADBench**：补入此前漏收的18,000对象、六family、五模态CAD程序生成基准。论文实际比较11个模型并生成超过140万份CAD程序；本批固定HF revision、逻辑下载/解包规模、六split和复合许可，不再分发受限对象原件。
- **D14/P13 PMSM v3纠错**：原核心把“10个类别”误作数据规模。本批核实基础恒速数据为252,126行，v3另覆盖22,500次Monte Carlo故障仿真；补齐完整转速留出、20次独立训练、MC隔离结果和无HIL/实机边界。
- **D141 EgoSteer移动版本修正**：冻结07:51:11观察到的`506f9b3b…`；语义规模仍是3,001,216 episodes/974,544,367 frames，但`egocentric_100k`的RGB MP4已由2,522增至3,478/7,812。此为媒体覆盖上传，不是新语义样本发布。
- **D161/P155 HapticWAM**：补入真实机触觉teacher/student基准；论文855 episodes与公开1,115/1,161 manifest分开，实际解析纠正数据卡split错误，并完整提取15项CC BY逐试验证据。
- **D162/P156 EpicWorldModel**：把10月论文与12月3日首次公开的59,400 episodes、5,249,853 steps及12个权重分开；实际保存完整LabMaze 100-episode eval HDF5。
- 从CC BY 4.0官方恒速ZIP实际提取1,400行代表数据：14个转速 × 10个运行类 × 每类10个等距原始行，保留来源文件和原始行号。

## 划分与泄漏审计

- PMSM论文按完整转速留出：6300/6400 rpm测试、6200/7000 rpm验证，标准化仅在训练侧拟合。公开原始CSV是相邻时间样本；任何行级随机划分都会把同一仿真运行和相邻窗口跨集合泄漏。
- CADBench的六个family是公开evaluation suites，不是训练/验证/隐藏测试。五种模态属于同一CAD对象，统计和bootstrap必须按对象聚合。多个源数据长期公开，预训练污染和公开基准适配不可排除。
- HapticWAM论文validation不进训练，但student另加99条早期rollout；必须按session/episode核重。公开manifest的train/val session交集为0，但不能反向冒充论文855子集。
- EpicWorldModel的公开拆分按文件清楚；PointMaze/CarRacing缺精确scene/seed清单，RoboCasa则是同场景族不同seed，不能表述为严格layout OOD。

## 许可与覆盖

- PMSM v3：CC BY 4.0；官方七文件共1,651,440,334 bytes。本批再分发作者CITATION、完整API记录和1,400行代表子集，未镜像五个大型Monte Carlo分卷。
- CADBench：DeepCAD/ABC/MCB为MIT，Fusion 360仅非商业研究，Objaverse为ODC-By 1.0加逐对象CC。为避免把复合许可简化成单一标签，本批只保留官方入口、固定revision、API规模与许可矩阵。
- HapticWAM数据均为CC BY 4.0；本批保存完整1,915,698-byte evidence和768,000-byte公开manifest，不镜像103GB训练或38GB真机主体。
- EpicWorldModel数据与权重均为Apache-2.0；本批保存1,103,804-byte LabMaze eval原件，RoboCasa依赖的gated DINOv3许可不随权重标签自动转移。

## 本轮暂缓/淘汰

DexUnison项目页仍明确“Code & Data Coming soon”；EmbodiVerse和AerialDojo仍有许可缺口；12月4日新上线的RePatchNet、MSC-YOLO和纳米流ANN分别缺固定划分、代码或公开原始数据，均未进入主清单。TouchWAM-AgiBotWorld-Beta只上传约8.7%的声明字节且模型/划分不可复现；Liaohe-CobotMagic-PnP的表格合计与正文相差150条且只有train；MVSim-SLAM-Bench没有实际AI模型实验，均暂缓。完整判断见 `candidate_review.csv`。
