**P261（2026-12-12 09:19）：** 新增You等 *Sim-to-real transfer for manipulation with zero-shot embodiment augmentation via mechanical compliance*，Frontiers in Robotics and AI，首次发表2026-12-08，DOI 10.3389/frobt.2026.1942059，文章CC BY。IsaacLab PPO privileged-state MLP teacher，经冻结DINOv2 ViT-S/14多视角视觉student行为克隆、视觉domain randomization及速度惩罚课程训练；策略始终按刚性夹爪训练，部署时仅更换为被动柔顺夹爪。UR3+UMI真机pick-and-lift在+6mm桌面偏移下，柔顺夹爪lift 63.3%(19/30) vs刚性36.7%(11/30)，安全停机16.7%(5/30) vs53.3%(16/30)。每条件30评估点覆盖25格，但每policy-grid条件仅一次，不是固定条件重复试验；+12mm偏移两者均明显退化，柔顺还存在抬起后掉落风险。出版方数据声明指向公开训练/部署代码及实验logs；本轮未下载核对日志规模、哈希及独立许可，不建D编号。详见0919批次审计与来源。\n\n**P260（2026-12-12 09:19）：** 新增Liu等 *Touch in the Loop: Hierarchical Visuo-Tactile World Action Models for Contact-Rich Manipulation*，arXiv:2612.13532 v1，首次提交2026-12-08。TouchCompass以慢速视触觉WAM联合预测未来视觉/触觉/动作，快速CRAC用实时触觉修正执行动作块，中间SIM聚合交互状态并调制下一动作块去噪。TouchAtlas论文统计32,081条轨迹、105任务、26类接触行为；8项真机任务平均分73.75，较最强列示基线N0-TWAM 50.75高23分，加入TouchAtlas预训练后79.75。项目页消融显示完整SIM+CRAC平均70.50、动作块边界跳变1.079mm、RMS jerk 6,411.76 mm/s³。数据官方HF卡说明完整包托管ModelScope，HF目前仅提供需人工审批的下载指针；ZIP每包最多50个独立episode Zarr store，manifest列发布包与episode ID。当前未见明确数据许可字段，ModelScope发布清单/不可变revision未独立核验，因此新增P260但不建D编号、不再分发；32,081为轨迹数，不是帧数。必须按episode/对象/任务/会话分组留出。详见[审计](updates/2026-12-12/0919-touchatlas-touchcompass/audit.md)与[一手来源](updates/2026-12-12/0919-touchatlas-touchcompass/sources.md)。

**P259（2026-12-12 07:19）：** 新增Kiangala与Wang的 *Explainable LLM-assisted fault diagnosis for smart manufacturing using multi-trace diagnostic rationales and verification*，Springer，首次在线2026-09-17，DOI 10.1007/s00170-026-19043-z。CoT-FD6以GPT-4.1-mini-2025-04-14、五次独立结构化诊断采样、训练集专用k=3类比检索、独立原型验证和拒判/人工复核，与LR/SVM-RBF/RF比较。合成电机故障数据250个完整run（5类×50，每run 600样本），构造1000个120-sample窗口；NASA C-MAPSS FD001为100台发动机、21传感器，构造1617窗口。按完整simulation run/engine unit做75/25分组划分，训练专用预处理与检索，避免相邻窗口泄漏。NASA全测试393窗口，LR/SVM/RF准确率0.92/0.92/0.93；LLM固定100窗口子集raw accuracy 0.618±0.018，retrieval-only 0.86，选择性接受子集0.900±0.008但coverage仅0.660±0.020。合成0.998±0.004来自研究者设计的可分故障模式，不代表真实设备泛化。论文称代码、notebooks、合成生成程序和结果公开，Zenodo DOI 10.5281/zenodo.22061950；NASA FD001由NASA官方公开。Zenodo文件许可/完整清单本轮未独立确认，未再分发或新建D编号。无实机、前瞻故障起点或维护人员研究，定位应为解释/验证/治理层而非替代分类器。详见[审计](updates/2026-12-12/0719-cot-fd6-rct-iiot-screening/audit.md)与[一手来源](updates/2026-12-12/0719-cot-fd6-rct-iiot-screening/sources.md)。

**P19 外部基准更新（2026-12-12 06:19）：** λ₀官方项目页于2026-12-07公布其在HUMANO Joint上的后续评测：单一joint policy覆盖八套任务，ID成功率38.1%、OOD成功率22.6%。这不是原论文六模型基线的同协议复测：HUMANO原论文的GR00T N1.7 28.5%来自各suite独立训练/评估，不能直接与λ₀联合训练聚合分数排名。原论文v1于2026-11-30提交；100任务/8套/90场景/>2K资产，5K ID demos与30K由同轨迹派生的OOD demos，17.5K OOD评估episodes；每任务25 rollouts。λ₀公开公告未给出逐任务rollout数、seed、置信区间和完整日志；HUMANO实机验证仍仅覆盖少数任务。D25无新数据版本，本轮不新增编号、不下载或再分发数据。详见[审计](updates/2026-12-12/0619-humano-lambda0-external-eval/audit.md)与[来源](updates/2026-12-12/0619-humano-lambda0-external-eval/sources.md)。

**P258 / D474（2026-12-12 05:19）：** 新增RSS 2026触觉成像论文 *More with LESS – Local Scene Representations for Tactile Imaging* 与其多组件Zenodo原始数据。P258：arXiv v1首次提交2026-06-12，v2于2026-12-06修订；RSS正式论文DOI 10.15607/RSS.2026.XXII.167。LESS用局部共享GRU网格编码pose-force序列，自监督预测未来力，再以局部转置卷积重建2D/3D MRI内部结构。Franka Panda、3套升降台、Xela uSCu ALHA 100Hz；约800h触觉数据、40 inserts/8 shells。3D F1 83.5±0.7%；单inclusion训练后未见multiple phantom F1 71.1±0.0%（GLOBAL 44.6±1.3%），4×面积large phantom 71.3±3.6%（GLOBAL 1.1±0.5%）；handheld F1 41.3±2.9%、CoM误差8.4mm，仍弱于机器人设置。D474合并记录但保留三个原始Zenodo组件：Poke-Orientation v1（2026-05-03，48.6GB，页面提示有更新版本）、Primitives v2（2026-05-24，19.3GB）、OOD v1（2026-05-24，6.4GB；含handheld/big/multi）；三记录均显示CC BY 4.0。数据日期与论文日期分开；论文v2修订不等于数据更新。下载14MB handheld包尝试因运行环境DNS失败，未解压/清洗/镜像/计算SHA-256。详见[审计](updates/2026-12-12/0519-less-tactile-imaging/audit.md)与[一手来源](updates/2026-12-12/0519-less-tactile-imaging/sources.md)。\n\n**P257 / D473（2026-12-12 03:19）：** 新增DECO / DECO-50双臂灵巧操作视触觉研究。论文arXiv v1于2026-02-05首次提交，ICML 2026 / PMLR 306正式出版；DECO-50报告50小时、5M+帧、4场景/28子任务，Apache-2.0（HF数据卡声明），约1.61TB。多模态Diffusion Transformer将视觉、本体感觉、触觉解耦，插件adapter注入触觉；论文报告2,000+真实机器人rollouts、平均成功率72.25%，触觉adapter额外+10.25个百分点。公开数据卡未提供固定episode级train/val/test manifest，按完整episode/对象/子任务/session分组是必要复现条件；HF rows、图像帧与真实rollouts是不同统计单位。数据独立首发日未披露，本轮未下载二进制、未提取子集或计算SHA-256。审计：updates/2026-12-12/0319-deco50-bimanual-tactile/。

**P256（2026-12-11 18:19）：** 新增Mahazani等 *Machine learning condition monitoring systems for rotating machinery fault detection*，Frontiers in Mechanical Engineering，2026-11-12首次发表，DOI 10.3389/fmech.2026.1979480。0.37kW三相感应电机台架、约1300rpm无负载；电机壳压电+轴承座三轴MEMS，25.6kHz；10种状态×3次装配重复=30条独立记录，切为3570个重叠1s窗口。60描述符筛至18；比较KNN/MLP/RBF-SVM/RF/GBDT/1D CNN。外层三折leave-one-replication-out，先按完整记录分割再切窗；GBDT 98.9% acc、macro-F1 .988、MCC .985，CNN 99.1%，未作显著性检验。数据仅由作者按请求提供，无直接公开下载/固定数据版本/独立数据许可，因此不建D编号、不镜像；单台架单转速无负载，内层两replication划分仍可能受replication特征影响。详见[审计](updates/2026-12-11/1819-rotating-machinery-condition-monitoring/audit.md)与[来源](updates/2026-12-11/1819-rotating-machinery-condition-monitoring/sources.md)。

**P255 / D472（2026-12-11 14:19）：** 新增DOMINO动态操作基准与PUMA动态感知VLA。P255：Fang等，arXiv:2603.15620 v1首次提交2026-03-16、v3于2026-06-30修订；作者项目页称ECCV 2026录用。PUMA以Qwen3-VL-4B、历史Farneback光流和未来对象中心DINOv2特征辅助预测进行行为克隆；Level 1 / DOMINO@0.1 / 35任务 / 每任务100闭环episodes，PUMA SR/MS=17.20/34.97，同骨干OpenVLA-OFT*=10.86/30.49；五项Piper真机任务各20次，PUMA平均42%、π0.5 24%。D472：H-EmbodVis/DOMINO，HF声明Apache-2.0，117,000条仿真专家轨迹、35任务、5本体、约771GB；HF当前main元数据快照8da54aa2e08b5b4d691ba79822c92f669144de83，示例文件页提交7e4d5e0。仅train split，论文评估任务与训练任务集合重叠，未公布episode级held-out任务划分或测试seed；五本体覆盖不等于策略跨本体评估。数据生成基于SAPIEN/RoboTwin2.0，资产上游许可需另核。102MB示例ZIP含pickle对象，托管页公布SHA256但本轮下载失败，未提取/清洗/本地核验。另修正D230/P216：IMPACT作者项目页当前链接至KratosWen/IMPACT作为规范HF入口，旧introvoyz042不再作为规范入口；v1.1与CC BY-NC-SA 4.0不变。详见[审计](updates/2026-12-11/1419-domino-dynamic-manipulation/audit.md)与[来源](updates/2026-12-11/1419-domino-dynamic-manipulation/sources.md)。

**P250 / D463（2026-12-11 07:19）：** 新增AnyTouch 2与ToucHD动态触觉数据。论文arXiv:2602.09617v1首次提交2026-02-10（旧论文日期，不标成12月新论文）；视频MAE原帧/帧差重建、跨传感器/多模态对齐、动作匹配、3D力与delta-force预测。离线TAG/Cloth准确率76.97/42.31，Sparsh滑移F1 86.66/97.96，力RMSE 87.80/80.83mN，ToucHD Bench力RMSE 894.32/1051.03mN；4项真机任务每项20次。D463由Sim/Mani/Force三部分组成，共2,426,174 contact samples，分别1,118,896/584,842/722,436；HF数据卡显示MIT，但需要登录并同意共享账户/联系信息。三个子集页面显示548/352/366GB，总计约1.266TB；collection显示Updated 2026-10-11，但无不可变版本tag/commit、数据DOI或已验证首发日。Sim使用ObjectFolder/OmniObject3D资产，重分发前须核对上游许可。本轮未下载、未镜像、未计算SHA-256。ToucHD Bench以10个未见压头、其中3个测试；不得把逐帧随机拆分当作独立泛化。详见[审计](updates/2026-12-11/0719-touchd-anytouch2/audit.md)与[一手来源](updates/2026-12-11/0719-touchd-anytouch2/sources.md)。

**P249 / D462（2026-12-11 02:19）：** 新增焊道点云语义分割与机器人研磨研究。P249：Chung & Wu，Measurement 284 (2026), 122250，DOI 10.1016/j.measurement.2026.122250；NCKU机构记录标Published 2026-08-15。PointNet/PointCNN在未见焊道几何上的识别准确率89.60%/97.75%；形态学+B样条生成研磨轨迹，真实机器人测试残余高度低于0.5 mm。D462为Mendeley v1，2026-10-06发布，DOI 10.17632/5ptjcc8fws.1，CC BY 4.0；原始RGB-D PLY，10个工件样本ID A–J，A–E训练、F–J未见几何测试。精确PLY扫描数、每云点数及包体字节数未在官方索引元数据披露，不猜测。数据与论文日期分列。未下载/镜像原始文件、未计算SHA-256；完整训练脚本、权重、随机种子和scan级split manifest未核实。详见[审计](updates/2026-12-11/0219-weldbead-pointcloud-robot-grinding/audit.md)与[来源](updates/2026-12-11/0219-weldbead-pointcloud-robot-grinding/sources.md)。

**P248 / D461（2026-12-11 00:19）：** 新增BEACON轴承故障诊断论文及其使用的AITHE原始数据关联。P248：Ji等，Scientific Reports Article in Press，出版方明确online 2026-12-03（收到2026-08-06、接受2026-11-27），DOI 10.1038/s41598-026-83237-4。三层NODEBlockConv1D（32/64/128）+ Neural ODE/Dormand–Prince 5(4) + DSNA（逐样本cosine噪声尺度、Gaussian、uniform jitter、point masking）；Adam 1e-3、batch16、50 epochs。CWRU 1741×2048非重叠窗口、10类、30条源记录，按record/load隔离；normal files 98/99重复、load2剔除。AITHE 178×1×3571、9类、17.85kHz/1900rpm，三次重复分层5-fold；无采集ID，无法认证record-level独立。10dB Gaussian下ODE+DSNA对比无增强ODE：CWRU 33.67→75.41%、AITHE 47.01→90.49%；但clean accuracy下降（CWRU 84.47→77.54；AITHE 95.30→92.17）。D461为旧数据：AITHE Mendeley v1，2021-11-24首发，CC BY 4.0，官方包Data.mat 1.98MB、Targets.mat 204B、setup JPG；论文使用178×3571张量。论文Data Availability为向通讯作者合理请求；CWRU/AITHE原始源另由官方入口提供。代码声明Zenodo DOI 10.5281/zenodo.22907746，但landing/download本轮未独立验证。未下载/提取/镜像数据，无新SHA-256。详见[审计](updates/2026-12-11/0019-beacon-aithe-bearing-robustness/audit.md)与[来源](updates/2026-12-11/0019-beacon-aithe-bearing-robustness/sources.md)。\n\n**P246 / D460（2026-12-10 21:19）：** 新增DaP灵巧手操作研究及其所用SharpaDex v1.0数据集。P246为Li等，arXiv:2612.14378 v1，首次提交2026-12-09；DaP按指尖接触变化切分contact snippets并建立图，coding agent以双目视觉/触觉适配动作，在Sharpa North双22-DoF手真机50次试验中成功率80%，对照RAX 18%、π0.5 0%；8阶段未见任务8/10，三种未见瓶盖9/10、4/10、9/10，闪烁灯抓放10/10。每方法每case 10次，样本较小。D460为SharpaDex v1.0：28,993 episodes、32,396,172 frames、约300h、59 tasks、495 collection seasons、224,087语言片段；LeRobot v3.0/v2.1为同一数据双导出。官方许可CC BY-NC 4.0（非商业），约7.69TB；仅train，无固定benchmark split，官方建议按collection season隔离。数据卡未标独立首次上传日期，不以论文日期代替；本轮未下载/镜像/计算SHA-256。详见[审计](updates/2026-12-10/2119-dap-sharpadex-dexterity/audit.md)与[来源](updates/2026-12-10/2119-dap-sharpadex-dexterity/sources.md)。

**P245 / D459（2026-12-10 19:19）：** 新纳入ABC-130K开放双臂YAM遥操作资源。P245为Allshire等，arXiv:2606.27375 v1，首次提交2026-06-25；作者项目页报告ABC-DiT（DINOv3+DiT）与ABC-VLA（Gemma 3 4.3B+45M action head），1K/3K/10K小时数据规模实验、300k-step DiT-xL loss .040 vs DiT-S .059；12 checkpoints×3 matched tasks的sim-real相关r=.85（strict success）/r=.91（progress）；>100h真机评估、每任务50 trials；box-folding经两轮DAgger mean progress 24%→85%。D459官方HF当前卡为Apache-2.0，YAM 130,703 episodes/3,590.7h/42,980 annotated，MCAP格式，train+val；作者论文页另报134,806 episodes/195 tasks/3,553h，统计口径冲突不合并。数据卡没有独立test，且split是否按task/session/operator/scene分组未说明；流时间戳各自独立，视频-状态须按时间戳对齐。未下载/镜像超大数据，无本地SHA-256。详见[审计](updates/2026-12-10/1919-abc-130k-bimanual-behavior-cloning/audit.md)与[来源](updates/2026-12-10/1919-abc-130k-bimanual-behavior-cloning/sources.md)。

**P244 / D456–D458（2026-12-10 15:19）：** 新增PrototypeBench真实机器人—仿真配对基准。P244为arXiv 2612.13404 v1，首次提交2026-12-08；作者官方页与HF数据卡核验。D456 PBench-Real：SO-101实体操作1,326 episodes/703,291帧/3,978三视角视频/48语言任务，Apache-2.0，26.8GB页面总量与分场景表约24.4GB不一致。D457 PBench-Sim：MuJoCo 3.5.0、1,326 episodes/706,290帧/3,978视频，Apache-2.0，8.25GB。两域均用于5种VLA微调50k steps，评估9任务；真实135 trials、仿真675 trials，Pearson sim-real r=.81但细粒度排序反转。D458 PBench-VLM：217 annotated episodes（215有效）、651三视角视频、749事件段、2,247 clips、1,302 keyframes，CC BY 4.0/21.4GB；固定证据137隔离test episodes/595问，Qwen3.8-27B one-shot action-joint 72.68%、prerequisite 77.34%，危险事件recall 0%；215全视频episode tIoU=.5 localization recall 25.09%、joint recall 17.31%。三包本轮均未镜像；VLM viewer单split不能替代137/215评测协议。详见[审计](updates/2026-12-10/1519-prototypebench-real-sim-vlm-audit/audit.md)与[来源](updates/2026-12-10/1519-prototypebench-real-sim-vlm-audit/sources.md)。

**P243（2026-12-10 14:19）：** 新增Sensors 2026-12-03论文 *Effectiveness of Physics-Informed Representations and Sample Relation Modeling in Few-Label Machinery Fault Diagnosis*（DOI 10.3390/s26237643）。1D residual CNN比较时域窗口与5–10 kHz包络阶次谱；PU每类4个标注bearing，按bearing identity先划分再切窗；CWRU/MFPT按原始记录隔离，另测JNU跨速与SEU复合工况。PU验证Macro-F1 0.5241→0.7693，CWRU 0.6095→0.9086，但MFPT反向下降1.0000→0.9477；五split×五seed，冻结PU holdout仅5 bearings。候选样本关系没有增益，错误关系会负迁移，最终模型关闭relation loss。PU工况可跨split共享，CWRU/MFPT不等于物理bearing独立测试；底层数据许可证按来源分别核验。本批仅新增P243，关联已登记D242，不复制旧数据、不镜像原始信号。详见[审计](updates/2026-12-10/1419-physics-informed-bearing-diagnosis/audit.md)与[来源](updates/2026-12-10/1419-physics-informed-bearing-diagnosis/sources.md)。

**P242 / D251（2026-12-10 13:19）：** 新增数字孪生感应电机合成到真实故障诊断审计。P242为Zhao & Ji，Measurement Science and Technology，DOI 10.1088/1361-6501/aea0f5；采用63维加速度特征+Logistic Regression/nearest-centroid等，按原始采集文件划分，DT-UOIMSD rep01训练、rep02验证、UOEMD真实文件测试，排除speed-code 3/load-code 0异常网格。零样本macro-F1 0.087、ECE 0.738；K=5加权source+support LR达0.234，但相对最强target-only nearest centroid仅+0.047，condition-cell cluster CI跨零、p=.469，合成源增益有限且不稳健。K=5是同一真实采集文件中的重叠窗口，不是5次独立采集。D251为旧数据：Mendeley v1 2026-05-13，128 CSV×420,000样本/文件、42kHz、10秒、8状态×4速度×2负载×2 replicate，CC BY 4.0；关联既有真实数据D249。未下载/镜像（官方未显示精确文件字节数），无SHA-256。详见[审计](updates/2026-12-10/1319-digital-twin-motor-transfer-audit/audit.md)与[来源](updates/2026-12-10/1319-digital-twin-motor-transfer-audit/sources.md)。

**D14 版本链补证（2026-12-10 11:19）：** 对P13配套PMSM Drive Fault Dataset补齐Zenodo版本可访问性时间线：v1 record 22744390于2026-09-14发布但文件受限；v2 record 23367145于2026-10-14发布，17.1 MB恒速训练ZIP公开下载，Zenodo标CC BY 4.0；论文同日发表并在Data Availability Statement引用v1 DOI，形成“论文引用的v1受限、后续v2开放”的访问状态变化。D14既有正式条目已经覆盖v3 record 24275093及Monte Carlo扩展，本次不新建编号、不复制重复数据。论文实际实验为6输入/75隐藏单层前馈NN、10分类，按完整参考转速留出：6300/6400 rpm测试、6200/7000 rpm验证；20次训练测试准确率94.86±0.33/95.12±0.33/95.01±0.27%。另有14个初始速度×9故障的MIL瞬态测试及50×50=2,500组R/L参数Monte Carlo鲁棒性评估。重要边界：这些是MATLAB/Simulink仿真，不是实体PMSM/HIL；公开v2恒速包不等于论文全部瞬态/MIL测试产物，论文原始训练/测试split manifest与完整训练脚本未见独立发布。详见[版本审计](updates/2026-12-10/1119-pmsm-v2-access-lineage/audit.md)和[来源](updates/2026-12-10/1119-pmsm-v2-access-lineage/sources.md)。

**D220 / P206（2026-12-10 07:19）：** RoboPRO官方发布状态复核。Hugging Face训练数据卡现可直接访问，明确CC BY 4.0，Viewer显示单一train split共2.91M Parquet observation-action rows；官方项目页提供per-task baseline evaluation记录入口。项目数据规模仍按16,000条示范、80项任务、4个仿真场景记录，2.91M是行数而非episode数。π0.5/π0/X-VLA clean SR/HSR分别70.3/65.7%、60.1/55.9%、49.5/46.7%。训练数据许可不自动覆盖独立96.2GB baseline包或第三方仿真资产；其许可未核清，不复制。无标准test split，评估主要是在同一80任务/4场景内做视觉、语言、物体及障碍扰动；不代表held-out task/scene或真实机器人泛化。详见[审计](updates/2026-12-10/0719-robopro-release-audit/audit.md)与[来源](updates/2026-12-10/0719-robopro-release-audit/sources.md)。\n\n**P241 / D250（2026-12-10 02:19）：** 新增Politecnico di Torino公开滚动轴承数据与DDSC-T-HRC-LSTM-HAA新论文关联。论文2026-11-20 online-first，DOI 10.21595/jve.2026.26567；D250原始数据早在2019-12-02发布，Zenodo v1，CC BY 4.0，约3.2GB。论文T1使用六通道同步加速度、51.2kHz、七类轴承状态；同工况准确率99.7%，但100/0N内100训练/400测试窗口未证明按连续时间块隔离。更有意义的跨工况实验只用100Hz/0N训练，直接测300Hz/0N、100Hz/1400N、300Hz/1400N，平均Accuracy/Macro-F1 95.2/94.7%，组合偏移Accuracy 91.5%；目标工况未参与训练、调参或标准化。限制：同一台架/传感配置，不是跨设备或跨轴承泛化；T2 QPZZ-II不公开；无公开训练代码、冻结逐窗索引。本批未下载3.2GB原始数据、未提取/镜像、未计算SHA-256。详见[审计](updates/2026-12-10/0219-polito-ddsc-gearbox/audit.md)与[来源](updates/2026-12-10/0219-polito-ddsc-gearbox/sources.md)。

**P112 / D55（2026-12-10 01:19）：** 对2026-12-01上线的MS-VibMambaNet完成全文与split深审，补充了D55原始数据许可和采集单位限制。Acc/F1/ROC-AUC/PR-AUC=0.981/0.982/0.997/0.997，但相对强CNN–BiLSTM–GRU基线仅有0.003/0.002绝对提升。20个文件是单台架健康/断齿×10负载，不等于20个独立设备；LOLO只测台架内负载迁移。缺source-indexed预测ledger、权重、完整分段/校准成员与阈值日志，窗口级统计未按记录聚类，不能宣称跨机器泛化。OEDI原始数据2018-06-02首发、2025-10-08元数据更新；Data.gov明确CC BY 4.0。官方35.05MB ZIP本轮下载失败，未提取/镜像/计算SHA-256。保留P112/D55，不新增编号。详见[审计](updates/2026-12-10/0119-vibmamba-reaudit/audit.md)。

**P240（2026-12-09 23:19）：** 新增轴承故障诊断数据泄漏方法学研究。论文2026-08-15由Elsevier正式发表，DOI 10.1016/j.ymssp.2026.114640；在CWRU、Paderborn、UORED-VAFCLS、HUST四个既有公开数据集上比较WDCNN与浅层模型、时域/频域/包络谱，并以固定模型仅改变测试集构成的控制实验隔离泄漏。UORED-VAFCLS的Macro-AUROC：无泄漏87.25/90.21/87.34%，bearing-level泄漏90.23/94.15/93.79%，segmentation-level泄漏99.88/100/99.88%。建议按物理轴承互斥划分；随机重叠窗口拆分会造成严重虚高。没有新数据集、未复制任何原始数据；D242仅关联Paderborn，其他原始数据继续遵循上游许可。详见[审计](updates/2026-12-09/2319-bearing-wise-leakage/audit.md)与[来源](updates/2026-12-09/2319-bearing-wise-leakage/sources.md)。



**D249 / P238（2026-12-09 09:17）：** 新增UOEMD-VAFCVS v2与MFC²多模态电机故障诊断研究。数据是旧版升级：v1于2023-12-15发布，v2于2026-02-09发布，CC BY 4.0；8台D396三相电机、128个CSV/MAT记录文件、每文件10秒×42kHz=420,000点，三加速度计/麦克风/温度、8种健康/故障状态及恒速/变速、空载/负载条件。P238于2026-11-09首次在线发表，ResNet-18监督对比预训练+STFT图像级融合，测试准确率84.31%，优于直接监督融合80.33%；10次独立训练。按原始记录分配split，15/60Hz完整留出并对动态训练记录边界裁剪1秒；同记录两加速度计同split，降低窗口泄漏。但未按8台物理电机留出，窗口不是独立电机试验，不能宣称跨电机/现场泛化。本轮未下载或镜像CSV/MAT原始信号。详见[审计](updates/2026-12-09/0917-mfc2-motor-fault/audit.md)与[sources](updates/2026-12-09/0917-mfc2-motor-fault/sources.md)。



**D248 / P237（2026-12-09 08:14）：** 新增Ai2 RoboTrack点跟踪套件。数据首发2026-11-23，论文arXiv v1首发2026-11-25。RoboTrack-Bench为307真实操作clips/2,522人工点轨迹；HF托管265行/921MB，42条Ego-Exo4D片段仅提供源take与时间戳，须从原站按其许可下载。RoboTrack-15M为300个ProcTHOR houses、1,500 episodes、3,000合成视频、15M point tracks，18.8GB，ODC-BY 1.0。AllTracker微调后Bench AJ 62.56→63.40；CoWTracker→RoboTracker-Warp为63.87→65.98，但与同recipe Kubric-only控制相比，RoboTrack-15M贡献约1.2 AJ，不能把发布模型2.1 AJ差值全归因于新数据。wet-lab移液点跟踪伺服17/20成功，flow/mask最多8/20。Bench标注ODC-BY，视频保留上游许可；DROID许可在HF卡中MIT与CC-BY-4.0两处冲突，保守不镜像视频。单test split、33组同步视角对及公开视频预训练污染是主要泄漏风险；按source take/scene/house/episode分组。15M无robot state/action，不是VLA训练集。本轮未成功下载二进制样本，未镜像或计算本地SHA-256。详见[审计](updates/2026-12-09/0814-robotrack/audit.md)与[sources](updates/2026-12-09/0814-robotrack/sources.md)。
最新文献增量：[12 月 9 日 08:10 多轴疲劳寿命物理特征工程（D247/P236）](updates/2026-12-09/0810-multiaxial-fatigue/audit.md)。P236为2026-06-24 Springer正式在线论文，使用LSBoost/XGBoost/Deep Forest及36项疲劳力学特征；589条最终试验、25种材料，XGBoost测试R²=0.9357、RMSE=0.2351 log10 cycles。数据不是新采集：引用Chen等2024 Materials Cloud v2（1167条），当前归档v3为1195条，版本分开记录。80/20按材料×加载类型分层随机切分，非leave-one-material-out，不能宣称未见材料泛化；未按36篇来源论文分组，仍有同源相关性风险。runout是试验后信息，前瞻预测须去除。底层数据页未见明确CC许可证，保留官方入口、不镜像。详见[审计](updates/2026-12-09/0810-multiaxial-fatigue/audit.md)。

最新文献增量：[12 月 9 日 06:29 3D-ADAM × RAD（D140/P235）：新增ICML 2026同行评审研究P235。RAD以多层正常特征记忆检索实现training-free MUAD，在3D-ADAM、MVTec-AD、VisA、Real-IAD标准与few-shot设置评测；PMLR摘要确认四基准SOTA，但未给3D-ADAM专属数值/精确split，未以MVTec分数代替。D140已存在，仅补关联论文与证据，不重复新增数据集。数据为CC BY-NC-SA 4.0，669GB，不镜像。详见[审计](updates/2026-12-09/0629-3dadam-rad/audit.md)。\n\n最新增量：[12 月 9 日 04:46 RPX（D246/P234）：100个真实场景、133,121帧、70物体、六任务65项模型评测；CC BY 4.0。场景阶段分层防泄漏，工具包按task/tier manifest复现；完整238GB不镜像。同期FINEST虽有7,500示范与五策略实验，但Dataset Coming soon，暂不纳入；RoboMetriX同样待开源。详见[审计](updates/2026-12-09/0446-rpx/audit.md)。



最新审计补充：[12月8日 18:25 DataForgeVLA-340 / P07 复核](updates/2026-12-08/1825-dataforgevla-audit/)：确认既有D08/P07，不新增编号。105条真实种子→170个重组条件帧×2生成340条合成轨迹；300接受/40拒绝；46D双侧与13D右侧策略导出不可混计，官方仅train split。GR00T N1.6合成策略Oreo单物体真机16/20，真实示教对照18/20；每策略仅20次且无生成消融，不能推断广泛泛化。补充了episode 0 state/action相同的标签风险及完整生成管线复现限制。详见[audit](updates/2026-12-08/1825-dataforgevla-audit/audit.md)。

最新增量：[12 月 8 日 16:22 Spa-Bench：4,092条SO-101真实机器人空间语言评测episode、五种VLA策略与withheld-cell组合OOD](updates/2026-12-08/1622-spabench/)。训练1,200 episodes、评测2,892 rollouts；三种策略完成900-rollout完整协议，另两种为部分基线。数据卡标记Apache-2.0，按episode计数，勿把帧当独立样本。
最新增量：[12 月 8 日 14:46 SoftVTBench 可变形物体视触觉与FEM安全评测（D239/P226）：论文口径4,000示教/40任务/50+资产；当前代码README明确公开1,628示教/33资产，HF卡又称4,000 videos，覆盖量存在冲突。Diffusion Policy、π0.5、FastWAM比较TSR/DSR，任务成功但超过变形阈值的轨迹在12个ID配置均出现；全部为仿真。HF当前卡Apache-2.0与历史归档卡许可保留要求冲突，未镜像数据。详见[审计](updates/2026-12-08/1446-softvtbench/audit.md)与[sources](updates/2026-12-08/1446-softvtbench/sources.md)。

最新增量：[12 月 8 日 12:27 Minute-scale microrobot navigation（D238/P225）：Zenodo v1含14,753个去重人工血管通道几何，CC BY 4.0；PPO+TSR在>10,000并行环境中约190k transitions/s、训练<10分钟。该数据是仿真几何而非实测血管；无固定split，必须按通道ID留出。Zenodo文件表42.9MB与Data volume 1.8GB字段不一致；本轮DNS失败未下载/提取，未重算SHA-256。](updates/2026-12-08/1227-microrobot-navigation/)

最新增量：[12 月 8 日 11:15 混凝土材料LLM抽取人工基准（D237/P224）：3,015条人工标注记录、58篇来源论文、17种LLM实测F1；修正两组正文与Zenodo官方DOI不一致](updates/2026-12-08/1115-concrete-materials/)。基准v1于2026-08-27发布，CC BY-NC 4.0；官方CSV 303.4 kB，平台MD5 bbcc28cafc366a2e283f49a75a880076。本轮未成功下载文件字节，未镜像。配套8,979条数据库的许可字段未确认，暂不加入主清单。

最新增量：[12 月 8 日 06:34 Hoi! 多视角、跨具身关节物体操作数据（D234/P221）](updates/2026-12-08/0634-shanghai/hoi_dataset/)。bonndata V1.0于2026-05-26发布：3,048序列、381物体、38环境、4种具身，CC BY 4.0。CVPR 2026论文评测GPT-5、ArtGS/ArtiPoint、Sparsh、ForceSight及Spot力控；真机三任务各5次，位置-力控制成功率100/80/60%。页面版本字段有V1.0与Notes v0.1不一致；未发现完整object/environment分组split清单，本轮网络DNS限制未能下载小样本，未镜像数据。

最新增量：[12 月 8 日 04:31 MM-CAD 多模态CAD检索语料（D233/P220）：A 33,816模型、B 192,626记录，五模态检索实验](updates/2026-12-08/0431-mmcad/)。公开约203GB；项目衍生资产CC BY-NC 4.0，底层CAD几何依来源许可逐项适用，本轮不镜像。B验证集N=19,263，文本+草图+图像对B-Rep检索R@1=45.91；d=128 R@1=45.50。数据独立首次上传日/语义版本未标，论文Wiley First published为2026-08-13。

最新增量：[12 月 8 日 04:25 工业AI Agent跨设备故障诊断研究 P219：CWRU跨负载、Paderborn跨轴承身份、CNC主轴跨电机评测](updates/2026-12-08/0425-industrial-ai-agent/)。只新增论文记录；CNC原始数据仅按请求提供，不登记为开放数据。

最新增量：[12 月 7 日 21:27 TacClaw-Infinity / Daimon-Infinity 大规模视触觉示教与三形态真机迁移实验](updates/2026-12-07/2127-tacclaw-infinity/)。公开批次约 1,000 小时（数据卡统计约 1,209 小时），CC BY-NC-SA 4.0；论文完整项目规模不可当作全部已开放数据。

最新增量：[12 月 7 日 18:09 Tacinf/UMI+ 真实触觉示教（483 episodes、66,838 frames）及VTLA真机力控实验](updates/2026-12-07/1809-tacinf-umi-plus/)。注意：数据卡未声明数据许可，本轮只保留官方入口，不再分发数据文件。

最新增量：[12 月 7 日 14:04 MechVQA机械工程图VQA数据与MechVL实验（13,515条公开SFT记录；完整论文集20,778 QA）](updates/2026-12-07/1404-mechvqa/)。

上一轮：[12 月 7 日 13:10 HandsOn灵巧操作基准18k轨迹、Newton/Wuji2新增10k轨迹及GigaWorld新实验](updates/2026-12-07/1310-handson-dexterous/)。

最新增量：[12 月 7 日 11:39 REBOOT 双臂精密装配失败恢复基准（2,160条轨迹）](updates/2026-12-07/1139-reboot-assembly/)。

最新审计：[12 月 8 日 23:42 PrimeBot X2W / UMI 当前快照与XR-2实验协议复核（既有D222/P208实质更新）](updates/2026-12-08/2342-primebot-xr2/audit.md)。HF页面当前报告101,562 rows、5.24TB总文件体积、上月883,966 downloads；这些是平台指标，不等于轨迹/episode数量。再次区分论文1,500h训练语料与官方分批开放数据，并明确validation的动作MSE/MAE不等于真机任务成功率。未镜像第三方UMI数据。

# AI × 机械、机器人、机电一体化与智能制造

最新增量：[12 月 8 日 08:27 ToolBook / HumanoidToolBench：3,094条仿真与真实G1工具使用示教、18条件/55工具基准](updates/2026-12-08/0827-humanoidtoolbook/)。数据许可CC BY-NC 4.0；L0为L1/L2源轨迹截断前缀，必须按source trajectory分组防泄漏。


最新审计：[12 月 10 日 06:19 FineART / FineART-VLA 官方3,400次真实评估与数据/模型许可边界补充（既有D241/P228，不重复编号）](updates/2026-12-10/0619-fineart-eval-audit/audit.md)。

**核心清单含 263 个数据集记录，文献表含 255 条研究记录（按当前CSV实际数据行计数；历史README计数与CSV行数不一致，已按实数更正）。** 本目录从上海时间 2026 年 12 月 1 日开始维护。每个核心数据集都列出具体模型、在数据上执行的任务与评测证据。论文首发、修订、数据版本和平台快照使用独立列。

最新增量：[12 月 7 日 09:17 CADWorld 200项FreeCAD长流程基准与任务包](updates/2026-12-07/0917-cadworld/)。

上一轮：[12 月 7 日 06:50 PrimeBot X2W双臂真实操作与UMI分批公开数据审计](updates/2026-12-07/0650-primebot-bimanual/)。

上一轮：[12 月 7 日 04:29 LayerWatch层级FFF缺陷检测基准](updates/2026-12-07/0429-layerwatch/)。

上一轮：[12 月 7 日 02:47 RoboPRO双臂操作安全与扰动鲁棒性基准](updates/2026-12-07/0247-robopro/)。\n\n上一轮：[12 月 7 日 02:15 AIRoA MoMa 5k正式数据登记、论文训练数据与公开工件分离](updates/2026-12-07/0215-airoa-moma/)。

上一轮：[12 月 4 日 19:38 VLA-REPLICA v2、EV牵引故障分组基线与Bi3问卷同意范围修正](updates/2026-12-04/1938-parallel/)。

上一轮：[12 月 4 日 19:14 RoboColosseum-25K真实机器人原始评测发布、论文快照与当前26472 trials版本边界](updates/2026-12-04/1914-parallel/)。

再上一轮：[12 月 4 日 18:19 三项数据、GADS根因排序、微电网故障软件与复合梁公式泄漏审计](updates/2026-12-04/1819-parallel/)。

上一轮：[12 月 4 日 16:31 两项数据、触觉压缩表示、船舶短路域偏移与RoboTrack实质修正](updates/2026-12-04/1631-parallel/)。

上一轮：[12 月 4 日 16:14 五项数据、RoboWild、DexSuite、Gearbox补链、触觉数据与MFGNet新实验](updates/2026-12-04/1614-parallel/)。

上一轮：[12 月 4 日 14:58 六项数据、BWB v3实质纠错、RPM-GPT、TacFiLM与L-PBF独立试件评估](updates/2026-12-04/1458-parallel/)。

上一轮：[12 月 4 日 13:39 五项并行增量、Humanoid执行性、ORNL WAAM、LaplaceDiag、SeeingTouch与螺旋桨代理](updates/2026-12-04/1339-parallel/)。

上一轮：[12 月 4 日 12:19 六项并行增量、轴承迁移、BLDC、ShapeGen3DCP、RedPhys、cryo-FIB与WET-OP](updates/2026-12-04/1219-parallel/)。

上一轮：最新增量：[12 月 4 日 11:27 七项并行增量、风机载荷、生物肌环、RoboProcessBench、MotionDLO、钢缺陷、LiDAR与塔吊隐私修正](updates/2026-12-04/1127-parallel/)。

上一轮：最新增量：[12 月 4 日 09:54 六项新增与D01实质补证、HVI、Transonic Wing、PINO、TiROD、DCASE和铣削监测](updates/2026-12-04/0954-parallel/)。

上一轮：[12 月 4 日 08:48 七项并行增量、AMVOS、Robot40、RAM与机械代理审计](updates/2026-12-04/0848-parallel/)。

上一轮：[12 月 4 日 08:13 四方向并行增量、GeoPINONet、CONFORM‑MV、SMART‑Data、HandUMI与两项传感器研究](updates/2026-12-04/0813-parallel/)。

更早轮次：[12 月 4 日 07:41 CADBench、HapticWAM、EpicWorldModel、PMSM补证与移动仓修正](updates/2026-12-04/0741-parallel/)。

早前轮次：最新增量：[12 月 4 日 05:57 四方向并行增量、RCT与InspecSafe‑V1、两项移动仓修正](updates/2026-12-04/0557-parallel/)。

上一轮：[12 月 4 日 05:24 四方向并行增量、四项数据、四篇研究与两项移动仓修正](updates/2026-12-04/0524-parallel/)。

上一轮：[12 月 4 日 04:51 四方向并行增量、六项数据、七篇研究与两项移动仓修正](updates/2026-12-04/0451-parallel/)。

上一轮：[12 月 4 日 04:28 四方向并行增量、机电跨速基准、ArmnetBench与SimSure实质修正](updates/2026-12-04/0428-parallel/)。

上一轮：最新增量：[12 月 4 日 02:45 四方向并行增量、三项数据、三篇研究与EgoSteer版本修正](updates/2026-12-04/0245-parallel/)。

上一轮：[12 月 4 日 01:33 四方向并行增量、三项数据、六篇研究与RoboFailAtlas实质纠错](updates/2026-12-04/0133-parallel/)。

上一轮：[12 月 4 日 00:35 四方向并行增量、三项数据、五篇研究与版本边界复核](updates/2026-12-04/0035-parallel/)。

上一轮：[12 月 3 日 23:42 四方向并行增量、四项数据、五篇研究与一项实质纠错](updates/2026-12-03/2342-parallel/)。

再上一轮：[12 月 3 日 22:32 四方向并行增量、六项数据工件与七篇研究](updates/2026-12-03/2232-parallel/)。

再上一轮：[12 月 3 日 21:59 四方向并行增量、五项新增、三篇新研究与D119版本纠错](updates/2026-12-03/2159-parallel/)。

上一批：[12 月 3 日 20:06 四方向并行增量、五项新增、五篇新研究与五项核心纠错](updates/2026-12-03/2006-parallel/)。

上一批：[12 月 3 日 19:34 四方向并行增量、五项新增与三项核心纠错](updates/2026-12-03/1934-parallel/)。

上一批：[12 月 3 日 18:27 四方向并行增量、原始数据抽取与九项核心纠错](updates/2026-12-03/1827-parallel/)。

上一批：[12 月 3 日 16:27 四方向并行增量与 UMFDD 实质补证](updates/2026-12-03/1627-parallel/)。

早前批次：[12 月 3 日 15:10 四方向并行增量与核心修正](updates/2026-12-03/1510-parallel/)。

[更早批次：12 月 3 日 13:56 四方向并行增量](updates/2026-12-03/1356-parallel/)。

[数据集主清单](datasets.csv) · [12 月 3 日 05:02 PADL 载荷识别增量](updates/2026-12-03/0502-shanghai/) · [12 月 3 日 03:36 跨显微镜微组织增量](updates/2026-12-03/0336-shanghai/) · [12 月 3 日 03:25 电机随机/块划分复核](updates/2026-12-03/0325-shanghai/) · [12 月 3 日 01:39 THUD++ 动态移动机器人增量](updates/2026-12-03/0139-shanghai/) · [12 月 3 日 00:45 TrussGraph 桁架图增量](updates/2026-12-03/0045-shanghai/) · [12 月 2 日 23:50 PCB-IND 批次与标注审计](updates/2026-12-02/2350-shanghai/) · [12 月 2 日 22:58 变速感应电机增量](updates/2026-12-02/2258-shanghai/) · [12 月 2 日 22:27 ME-AD 机器人退化增量](updates/2026-12-02/2227-shanghai/) · [12 月 2 日 21:24 HiTopAI 结构逆设计增量](updates/2026-12-02/2124-shanghai/) · [12 月 2 日 19:48 MouldIt 注塑增量](updates/2026-12-02/1948-shanghai/) · [12 月 2 日 19:38 齿轮箱 U-Net 审计](updates/2026-12-02/1938-shanghai/) · [12 月 2 日 19:02 RoboUniverse-10K 增量](updates/2026-12-02/1902-shanghai/) · [12 月 2 日 17:37 MFGNet-Gear 增量](updates/2026-12-02/1737-shanghai/) · [12 月 2 日 16:40 LUSITANOv2 增量](updates/2026-12-02/1640-shanghai/) · [12 月 2 日 16:01 NeuralActuator/NAD 增量](updates/2026-12-02/1601-shanghai/) · [12 月 2 日 14:39 RoboTrack 版本校正](updates/2026-12-02/1439-shanghai/) · [12 月 2 日 14:16 增量](updates/2026-12-02/1416-shanghai/) · [12 月 2 日 12:56 增量](updates/2026-12-02/1256-shanghai/) · [12 月 2 日 06:44 增量](updates/2026-12-02/0644-shanghai/) · [12 月 2 日 06:17 增量](updates/2026-12-02/0617-shanghai/) · [12 月 2 日 04:44 增量](updates/2026-12-02/0444-shanghai/) · [12 月 2 日 04:24 增量](updates/2026-12-02/0424-shanghai/) · [12 月 2 日 02:46 增量](updates/2026-12-02/0246-shanghai/) · [12 月 2 日 02:28 增量](updates/2026-12-02/0228-shanghai/) · [12 月 2 日 01:13 增量](updates/2026-12-02/0113-shanghai/) · [12 月 2 日数据、清洗表与 AI 验证](updates/2026-12-02/benchmarks/) · [12 月 1 日增量与 AI 实验](updates/2026-12-01/ai-evidence/) · [文献表](papers/papers.csv) · [中文阅读笔记](papers/reading_notes_zh.md) · [BibTeX](papers/references.bib)

| 方向 | 核心数据集 | 示例及所测问题 |
|---|---:|---|
| AI × 机械 | 48 | [D215复合梁](updates/2026-12-04/1819-parallel/composite_beam/)的同分布physics-SVR达R² 0.99977，但标签由输入中的闭式公式项决定；10根真实梁上RF MAPE 13.66%，不优于FEA 11.01%。 |
| AI × 机器人 | 74 | [D217/P205 VLA-REPLICA v2](updates/2026-12-04/1938-parallel/vla_replica/)扩至九策略、每策略150 ID+120 OOD实体试验并跨站复现；公开包实际501 episodes而论文名义500。 |
| AI × 机电一体化 | 42 | [D218 EV牵引故障](updates/2026-12-04/1938-parallel/ev_traction/)对382个仿真场景复算固定与工况分组RF/SVC；双信号RF macro-F1约0.959，但只证明同一Simulink模型内泛化。 |
| AI × 智能制造 | 47 | [D213/P203 GADS](updates/2026-12-04/1819-parallel/gads_secom/)在SECOM半合成机制上MRR 0.739，但总体优势CI含0，且预处理存在轻度传导式协变量泄漏。 |

**如何使用。** 在主清单筛选 `domain_zh`，按 `data_origin_zh` 区分实测与仿真。最后四列说明模型、实验证据、证据类型与出处。`included_directory` 指向已归档表格；对只收录索引或论文评测结果的条目，完整图像、视频和信号从发布方获取。公开访问条件和许可逐项列出。数据及文章沿用各自的引用要求。

**如何判断新旧。** 12 月 1 日的 KV950 台架数据同时公开了预测与验证流程。11 月 30 日有 HUMANO、EoL3D 等新论文。LangFabric 的论文 11 月发表，数据 v2 则在 4 月公开。模型或实验与所列版本的关系见 `tested_protocol_or_result_zh`。PULSE 数据 v1.0/v1.1 分别发布于 2026-05/10，配套论文于 2026-11-29 首发，三者没有混作同一日期。WorldOlympiad 2.0 的论文首发日为 2026-11-30；数据按 2026-12-02 核验时的完整提交固定，未把网页“5 days ago”反推成精确发布日期。D45 经官方 live 页复核后把 v1 首发日实质修正为 2026-12-01，未把本轮发现日或早先误读的12-02保留为发布日期；Holosoma-Tracker 只列论文，因为其五源组合语料没有统一数据版本与许可。D46 数据实际发布于 2026-07-24，本轮因完成原始数据重跑和泄漏审计才补入，没有把本次发现日误写成数据发布日期。D47 的论文于 2026-01-16 首发，Zenodo v2 当前记录的 Created/Modified 为 2026-01-19；本轮仅是补收高质量遗漏，不把 12 月发现日或页面的年份级 “Published 2026” 冒充首次发布日期。D48 预印本 2026-06-24 首发、期刊 2026-09-25 上线；数据仓未标版本与发布日期，故只记录 2026-12-02 平台快照，不把期刊日当成数据发布日期。D49 数据页标示 v1.0.0 于 2026-11-02 发布，而技术元数据 Created/Modified 为 11-04/11-05；三者分别记录。配套论文 11-10 首发，不把论文日当成数据日。D50 数据 v1 于 2026-01-05 公开，论文于 2026-09-14 以已接受、同行评审 early-access 版本上线；PDF 的 2026-05-19 技术元数据只作为文件生成日。论文表的 20,300 是由 7,000 次采集按同步传感器位置展开的模型样本，未冒充独立试验次数。D06/D07/P06 已存在，本轮没有重复计数；D06 固定 revision 不变但把 307 段总基准与 265 条重分发 metadata、42 条 Ego-Exo4D 索引分开，D07 从旧 revision 更新到 2026-12-02 核验的 `b2d8d241…`。Ai2 项目 11 月 23 日与 arXiv v1 11 月 25 日分开记录，数据卡相对时间不反推为未公开的精确 UTC 时刻。D51 固定 2026-07-13 的官方 revision；当前 485 个轨迹分配因 20 条 OMX 复用而对应 465 条独立轨迹，且“430 of 450”是数据卡在加入 Franka 后未更新的旧视频口径。Franka 结果因使用 q(t+5) 被明确标为未来状态条件离线基准。D52 数据v1于2026-09-23公开、论文次日上线；数据采自2024年6–12月，采集日未冒充公开日。官方标签包18,557行中84行使用未声明的类别1/2、3行零面积；分区还存在大量亚秒级时间邻接，因此论文原split与更严格的时间/布卷分组外推应分开解释。D53 数据 DOI 记录创建于2026-04-24、作者镜像当前revision为2026-05-17、预印本7月首发、IEEE正式描述11月上线；实际PointNet++实验来自2024年论文，五个日期分别记录。完整12设计×4质量空间无固定公开划分，2024年的85%仅是单设计四类缺陷结果。

第一次筛选中的 6 个条目保留出处和复核原因，其中包括公开版 AIRoA MoMa 5k、变速齿轮箱、圆柱滚子轴承、Ti–Ta 铣削、Paddy 理线和激光光束整形。UMFDD 已在 12 月 3 日 16:27 批次完成版本、文件库存、论文实验快照、划分和许可链审计并正式提升为 D28；早期待验证记录作为审计轨迹保留。[待验证清单](updates/2026-12-01/ai-evidence/review.csv) · [第一次筛选的 22 条原始记录](archive/2026-12-01-first-pass-datasets.csv)

[初次检索与数据清洗方法](search_and_cleaning.md) · [出版方原件下载清单](verified_downloads.csv) · [全目录文件 SHA-256](SHA256SUMS) D54 的论文于 2026-11-23 首发，数据 revision `0775b483…` 于 2026-11-26 以 10,807 个任务环境发布；18.6 GB 环境包不含约 17K 条 SFT 教师轨迹，且 Apache-2.0 只覆盖原创代码与任务内容，第三方材料仍按上游条款处理。 D55 原始数据于 2018-06-02 首发、机构元数据于 2025-10-08 更新，P53 于 2026-06-22 正式发表；论文的 5,000 张图是从原始行随机拼成的人工图像，80/20 划分没有按文件、负载、时间段或设备隔离。机构 ZIP 为 CC BY 4.0，但本轮下载域受执行环境网络策略阻断，未伪造校验和或把 Kaggle 镜像当成机构原件。 D56 数据 v1 于 2026-06-18 发布、技术元数据 2026-07-30 修改，P54 于 2026-11-10 首发；所有合成周期只来自一个真实周期、一个零件和一个材料，60/20/20 及逐故障模式留出并未形成独立物理试验留出。完整三份 CSV 约 5.0 MB、CC BY 4.0；本批重分发官方预览中的 10 行代表性压力—温度子集，原件 MD5 只引用 Zenodo 平台值。 D57 数据 DOI 于 2026-09-09 发布、正式论文于 2026-11-10 上线，而研究 arXiv v1 早在 2026-01-15 首发；三者分开记录。109,722 是约 18,287 个基础拓扑的六种几何变体对数，不是独立结构数。论文未说明随机 70/10/20 是否按源拓扑分组，故测试 IoU 0.58/0.45 标为 critical 近重复泄漏风险。DataCite rights 为 CC BY 4.0，但记录描述另有限学术/教育/研究的用途文字；本轮 Figshare 文件页 403，未伪造原始文件清单、校验和或代表性样本。 D58 数据v1于2026-06-23发布，论文online-first于2026-10-30上线，卷104的2027-04仅是卷期日期。约17,000是同一台机器人、同一关节缺润滑故障、同一次寿命中的循环数，不是独立失效重复；官方10.8 GB单体ZIP含原始CSV、清洗PKL和七个任务，平台MD5为`c74dedb954931034d1870db8cd13e33b`，本轮未伪造内部文件校验和。

D59 数据 v1 于 2026-08-07 发布，论文于 2026-09-14 以已接受同行评审 Article in Press 上线；两者分开记录。Figshare 官方条目四文件为 56,019,938 bytes，两份原始 ZIP 解压后的 60 个 CSV 为 136,668,734 bytes、2,383,824 个六通道行，并非论文所写 1.72 GB/七列含标签。一个 10 Hz 文件有 78,684 行。100 点滚窗后随机分层 80:20 让同源相邻窗口跨分区，故 RF 99.79% 标为 critical 泄漏风险；本批另给整文件跨转速划分与覆盖全部 60 文件的 6,000 行 CC BY 4.0 子集。 D60 数据首次公开于2025-12-19，当前v4于2026-04-24发布，论文于2026-06-27上线；三者分开记录。官方v4 ZIP实测101,336,845 bytes，MD5与Zenodo一致。4,789张图在YOLO/VOC/COCO三份副本中逐字节一致，但YOLO/VOC有一个零高度框、VOC另有一个249字节NUL损坏XML，故有效框为5,931且“标注语义严格一致”不成立。官方8:1:1 split没有逐字节跨集合重复，却有54个批次跨train/val、63个跨train/test；论文的11模型结果只说明图像级官方划分。出版正文只披露RTX4090、PyTorch2.3.1和统一配置，未给epoch、batch、optimizer或seed。 D61 首次数据记录于2026-01-29公开，当前第二个记录于2026-08-07发布并在11-05更新，论文10-30上线；三者分开记录。917,098是五种二维线弹性桁架的独立JSON图。当前11文件共15,314,009,847 bytes；本批实下载Fink.zip并确认113,252个JSON与论文一致，30个CC BY 4.0代表图通过连通性、边引用、有限数值和力平衡检查。论文仅称使用test set，未披露split大小/分组和训练超参数；响应还是需物理缩放的名义系数，不能直接解释为实际工程量。

D62 的 THUD++ 预印本于2024-12-11首发，当前Zenodo数据记录于2026-02-04发布，Scientific Data论文于2026-08-06首发、当前Version of Record标示2026-11-23；四个日期分开。Zenodo四文件共34,635,165,949 bytes，但官方README明确20GB RGB-D.zip只是demo，完整RGB-D另在作者Google Drive且没有Zenodo文件校验和。本批实下载完整419,423-byte轨迹ZIP，MD5与平台一致；三场景实包为37,549行、6,343个场景内唯一帧和1,259个场景内轨迹ID，不同于论文6,363帧/1,257 tracks及摘要的“over 6000 trajectories”。轨迹70/15/15未说明按行人、时间块或源窗口分组，重定位随机序列和导航500案例也无固定manifest/seed；轨迹与导航结果均来自Unity合成环境。

D63 的 Figshare v1 于2025-06-03首发，Scientific Data数据论文于2025-08-22成为Version of Record，Machines复核论文于2026-08-07上线；三者分开。官方22文件合计5,539,105,703 bytes，CC BY 4.0；本批完整实下载160,112-byte标签MAT并验证19,982个标签、13类，另从官方FILE 1取得262,144-byte原始前缀并重分发1,000行代表子集。代表子集只有201个唯一行，999个相邻对中799对逐值相同。2025论文1000点窗/500点步长的RF 99.82%未给分组切分；2026复核中RF Macro-F1从随机80:20的0.9682降至按类时间70:30块划分的0.5856。该块划分仍在同一文件/会话内，不是跨设备或真实电梯验证。


D64 数据页标示 v1 于2026-04-28发布，技术元数据 Created/Modified 为2026-05-26，论文于2026-09-25成为 Version of Record；三种日期分开。官方ZIP为301,907,090 bytes、MD5 `4fc9b0567c218e9e5290985da4d62a74`、CC BY 4.0。本批通过官方byte range取得完整310,843-byte元数据XLSX和14张CRC验证代表图，并解析5,558项中心目录。5,327张图只对应20个钢样和228个材料–相–物理补丁组，每组18–57个跨显微镜/倍率/采集配置的配准变体；论文所谓without leakage仅排除完全相同训练文件，不是按钢样/ROI/物理补丁成组。因此全数据随机80/20的F1 99.91%标为critical泄漏风险；配准对仍适合控制形貌研究成像域偏移，但必须与未见钢样/未见形貌的泛化测试分开。


D65 的EWSHM论文DOI元数据只给2026-08月精度、会议为2026-07-07至07-10；Mendeley Data v1于2026-10-20补公开，日期分别记录。官方7个CC BY 4.0 CSV共6,130,008 bytes，本批全部下载且平台/本地SHA-256逐项一致。论文以Trial 4训练、其余5条完整Trial测试，PADL/DL/FEM平均R²为0.99/0.89/0.85，避免同一时序窗口直接混拆；但没有validation Trial，并逐epoch发布test R²，故停止轮数/配置存在high test-as-validation风险。三个矩阵原件无header，正确维度为216×216；R² CSV表头引号损坏已在派生表修复，原件保留。实际时间网格999.8756 Hz，六条载荷绝对峰值10.8339–4.6858 N，与正文约1000 Hz、9.6–3.7 N的概述分开。


D42/D72–D75 于 2026-12-03 并行复核。09:52 批次把既有 D42 换热器歧管数据误作 D71 新增；本轮已将更完整审计并回 D42 并从核心移除重复 D71，历史批次文件不改写。D42 的冻结时间顺序只有作者存档声明；D72 场景哈希零重合不消除基础轨迹相关性；D73 只公开控制器特征窗口而无原始波形或int8部署产物；D74 的完整2.79GB包MD5仅引用Zenodo，本轮实际核验中央目录和全部493张掩码；D75 的任务可执行性不等于公平性或真实机器人行为正确性。完整证据、失败结果和校验和见本轮目录。

D76–D80 于 2026-12-03 10:43 并行复核。D76 的数据 v1（2026-08-07）、预印本（10-01）与重算标签 v2（11-20）分别记录；D77 v2 为 5,837,201,827 bytes，闭环百分比来自不对称重复且预测包无法核验未见树 seed；D78 的 32,328 个窗只来自 36 条单次连续记录，随机测试窗中 84.69% 有相邻重叠训练窗；D79 v1.0.0 于 2025-10-22 首发，论文 v1.0.1 与当前 v1.1.2 的正常/异常计数不同；D80 页面所称 93 行/89 唯一组合与实包 88 行/40 唯一组合冲突，且整 44 行块重复。完整证据、原始/代表数据、失败结果和校验和见 10:43 批次。

D81–D84 于 2026-12-03 12:27 并行复核。D81的54条铣削记录按进给组留出且35,316条折外决策全部重算一致，但Table 11窗口为外层结果后选；D82把2021–2023的316个GFRP物理试件整理为2026年新数据包，91配置零跨折而非新试验；D83的24个泵工况均只有单条记录，重叠随机窗100%不能视为跨采集证据；D84论文只有11月22日arXiv v1，11月24日是数据提交日，700对joint episode已与1,400个agent HDF5严格对齐，但评测seed/evaluator未冻结公开。完整证据、原始/代表数据、失败结果和校验和见12:27批次。

D85–D88 于 2026-12-03 13:18 并行复核。D85的55,296例耦合仿真使用严格年份留出，但站点、patch和设计跨分区，不能冒充实地未见设施验证；D86把同打印条件三复制件锁在同一外折，仍只有单设备与材料批次，且六模型共享OOF作选择、90%区间明显过覆盖；D87当前16序列/93.1GB记录相较上一记录8个站点ZIP全部改变，旧11序列论文结果未移植；D88数据于12月1日正式公开，TRACER虽有185录制的学习实验，但没有冻结manifest证明参与者或站点隔离。EmbodiVerse因限制性试用条款、风机中文记录因标识符和开放全文缺口暂缓。完整证据、代表子集、版本链和校验和见13:18批次。

D89–D94 于 2026-12-03 13:56 并行复核。D89的560个模型—关卡cell全部唯一但没有重复rollout或置信区间，且执行框架、reasoning设置和模型混杂；D90明确把2020旧AI4I数据与2026新论文分开，人工client和UID相邻行泄漏风险不代表真实多设备联邦；D91的论文结果属于v1，当前v2只有本轮独立随机/时间/lot组三划分基线；D92的官方数据只有train split，速度观测近乎泄漏有限差分动作，代表子集保留原列并提供置零派生列；D93全部来自同一解析模拟器和16个既有拓扑，fresh2不是现场或新拓扑验证；D94论文引用旧v1而当前v2才含三速度结构，类别与单台设备身份完全混杂。RoboBuilder等因原始任务尚未发布暂缓。完整证据、代表子集和校验和见13:56批次。

D95–D98 于 2026-12-03 15:10 并行复核。D95论文首次上线12-02但成绩仅绑定4月v1，11月v2内容已变且无changelog；D96论文v1/v2、数据正式发布和榜单更新分别记录，混合许可与34/100完整任务边界没有隐藏；D97把实验v1与后发未审计v2严格分开，98.4375%重叠窗虽不跨原始offline/online集合仍不能视为独立物理重复；D98明确是2022/2024旧数据配2026新论文，同块重建和每块一次LLM生成不冒充held-out泛化。D45发布日纠正为12-01并补完整原件、公式循环和铺层组泄漏审计；P03/P22暂时解绑未满足主清单证据门槛的D04/D28，避免把未完成版本与泄漏审计的数据误作论文实验绑定。完整证据、原始/代表数据和校验和见15:10批次。

D28/D99–D102 于 2026-12-03 16:27 并行复核。D28 的 v1/v2 原始 ZIP 字节相同，论文实验实际是其812个CSV再加KAGB 32文件；P22首次公开日纠正为2026-11-20，2027仅是卷期。D99把论文评分集合1,163条与发布包1,180条唯一物理路径分开，内部随机行划分和完整第四钢外测也分开解释。D100的209GB平台量包含同轨迹双布局，OOD仍是已见任务的域变换。D101把论文与当前HF规模冲突显式记录，实体结论限定为57/86个sim-pass设计的单次build结果。D102固定仓库、NV100 payload与evaluator三个版本，公开参考、无私有留出、0实体制造和分层许可均未隐藏。两项智能制造候选因数据—论文工件不一致暂缓，完整证据、代表原件和校验和见16:27批次。

D103–D107 于 2026-12-03 17:42 并行复核。D103 的v2派生包完整公开，但1170个原始疲劳文件仍从Materials Cloud官方DOI取得；随机80/20与跨材料LOMO、跨来源LOSO及五种外部合金严格分开。D104的raw固定revision覆盖112任务，而preprocessed只覆盖102任务；难度分层曾使用参考策略结果塑形，公开50 seed不是private holdout。D105的CC BY小包为代表子集，874MB全包同为CC BY 4.0但未在仓库重复镜像，且十种子proposed总体未胜SASEN。D106虽保留500条LLM原始响应，但P01约束矛盾会使验证器产生假阴性。D107的GR00T 2结果属于11月新报告配10月旧数据，公开权重边界与G1实体缺口均保留。同期将BiDex‑100更新到arXiv v2正式标题并修正UMFDD的ScienceDirect PII；完整原件、逐字段纠错和暂缓理由见17:42批次。

D108–D110 于 2026-12-03 18:27 并行复核。D108是5月旧数据的11月v7更新；随机80/20几乎满分，但留一Re的Nuavg/压降R²分别降至-0.4092/-2.9070。D109把2025年ARMBench数据、2026年FOREST论文和10/11月官方HF迁移分开；论文只用成功stow做未来布局世界模型，不是success分类器，且GT post-stow新物体mask属于部署捷径。D110主实验99.48%，但健康电机互换暴露37.01%误报，论文五状态与当前数据七状态编号也没有完整交叉表。本轮还完成D38完整ZIP/49,232指标行、D66原始HDF5、D88真实轨迹的实质补证，并修正P80题名、P83首次出版日、D103对象覆盖、D105许可及D106发布日；完整纠错证据见18:27批次。

D116–D120 于 2026-12-03 20:06 并行复核。D116公开CSV共2,030,016行，但Gross精确划分sheet实际为空，Fine边界表只有49个完整装配且没有显式第二IMU/RFID列；D117的v1.2.0实包为873个评估cell/59,646个episode outcome，首确认block与探索状态范围部分重叠，联合配置在部分独立block未通过−5pp界限；D118按50条记录分组时BAcc约0.76，motor-held-out仅0.500/0.554，且电气状态与电机群完全混杂；D119逐条重算96次实体trial，纠正官方Completed语义，真正placement success为18/48和8/48；D120把MSM的未声明v1日期、2026-03-13 v2、4月数据论文与10月新AI实验分开，HBAF跨机MCC/PR-AUC降到0.1040/0.2809。P105另以旧CWRU/PU/SEU数据做2026-12-01新跨台架实验，不冒充新数据。D111的草稿创建、公开v1与元数据修改日期已纠正，P100/P101修订日和正式题名也已补齐；完整证据见20:06批次。


D121–D125 于 2026-12-03 21:59 并行复核。D121纠正P33的作者数据入口拼写并区分5.69GB代表包与>15TB请求式完整数据；D122的NOMAD有88/100 actor跨train/val，且当前validation同时用于选模与报告；D123把摘要0.673限定为220-case E1，全360独立复算仅0.5694；D124虽用blocked guard避免重叠窗泄漏，但九类各一session且温度捷径明显；D125的参与者LOSO代码逐值复现，但持出记录筛选/对齐仍使用OMC参考。D119同步从v1更新至12月2日v3；新增GT的官方Completed/grasp为48/48，真正placement仅38/48。完整原始/代表数据、版本链、失败结果和校验和见21:59批次。


D126–D131 于 2026-12-03 22:32 并行复核。D126 的LLM证据遵循从0.30–0.39升至0.98–1.00，但独立3hp轴承macro-F1仅0.515；D127的93站PreDist v2有11930730行和真实故障报告，仍无独立事件test且人为50:50事件比例偏乐观；D128的18个run严格成组但均来自同一仿真器，UCI外部任务也不是车辆故障；D129因无设备ID、重复文本和时间漂移只保留结构子集，并报告四种拆分基线；D130的官方test虽无字节重复，却有46/47原始拍摄ID跨train/test；D131明确是多模态服务回放而非真实机器人运动闭环。P113/P114均于12月3日首次上线：前者保留伪标签严重类别偏置与window-random高估，后者保留常规高分之外的跨速、未见严重度和CWRU退化。完整原件/代表子集、许可边界、负结果和校验和见22:32批次。


D132–D135 于 2026-12-03 23:42 并行复核。D132把2020 IEEE DataPort旧电机数据与2026新TSFM/LLM论文分开，按recording分组后跨负载插值可达0.82，但高到低负载仅0.22–0.40；D133固定APRO并标明公开答案、无隐藏split、纯仿真与R3仅模型子集；D134固定Neso-18K的45.228GB树、权重修订和无损代表轨迹，并将成功轨迹选择偏差与同scene/state近邻泄漏单列；D135保留Phone+ToF的固定session、许可、代码与2732项数值校验，同时明确联合位姿精化造成的transductive边界。P118另以三套旧轴承档案完成实体轴承/记录文件级评估。D29/P23经完整归档复核后纠正D1–D12映射会错545/590的实质问题。完整证据见23:42批次。

D136–D138 于 2026-12-04 00:35 并行复核。D136把2022–2025的旧极限驾驶记录与2026-12-03开放包、2026论文分开，连续时间行必须按事件/赛道/driver–vehicle configuration留出；D137明确NavOCR论文使用1695框的v1.0，而当前移动主分支删去13个重复框后为1682，304图文本选择集是1554图检测集的子集；D138把224个公开item、8,064个唯一session与论文含私有部分的>14,000 sessions分开，混合许可和research-use日志不再分发。P123/P124另保留随机行与run-wise差异、跨速度不等于跨轴承两项机械边界。EmbodiVerse固定v1.0.0仍为100任务，但当前未正式main只有98个active shard；因缺独立数据许可正文继续暂缓。完整证据见00:35批次。


D139–D141 于 2026-12-04 01:33 批次并行复核。D139 将SimSure论文104,904对象/26,076 articulated与公开双仓106,687/24,652分列，并保留对象级许可及未公开精确split manifest的边界；D140把2025数据、2025预印本和2026 ICRA终版分开，随批保留CC BY-NC-SA代表RGB/XYZ/mask，同时警示prepared目录不能透明复建论文工件级验证划分；D141固定01:35仍在扩充的EgoSteer移动main，公开8源/9,023.56小时不冒充论文12源/9,606小时。P128/P131/P132分别补入部件级气动误差、新的transductive标准化审计和可生成合成本构基准。D02/P01同步撤回任务/平台迁移表述：验证/测试只从RoboTwin同任务池预留，RoboDojo全部进入训练；5.577TB原始归档、2.811TB仓库存储和31MB浏览视图三种规模不再混写。完整证据、代表原件和校验和见01:33批次。


D142–D144 于 2026-12-04 02:45 批次并行复核。D142固定C-PHAST的6条Spot实机记录、leave-one-recording-out划分、5×2×5检查点与预测，同时把82个重叠候选/4152个相关比较和retrospective replay边界单列；D143把FactoryNet的14,847条final real、论文41,744条synthetic与1,553条附加counterfactual分开，并明确官方当前synthetic快照尚未完整达到v5；D144把两个2025 JHU旧数据集与2026新基准论文分开，且把用test MSE停止/选checkpoint标为严重偏差。D141只更新移动main的固定revision、9,284文件和1.543TB API存储，语义episode/frame总数未变。完整证据、代表原件和校验和见02:45批次。


D12/D139/D145 于 2026-12-04 04:28 批次并行复核。D12从50条ring_insert先行示教升级为ArmnetBench完整3,718 episodes，并把核心3,118与额外600严格分开；D139固定04:23后新revision，纠正API历史usedStorage与当前head树混写而不虚增对象；D145把2025 CORA旧数据、论文使用的v2.0、当前v3.0与2026新IEEE AI实验分开，随机segment近满分只作为acquisition泄漏证据。P137/P138分别补入七策略真实上机榜和1,500单元跨速传感器鲁棒性实验。完整代表数据、版本链、split与校验和见04:28批次。


D146–D151 于 2026-12-04 04:51 批次并行复核。D146把TANGO论文的3,200网络/R² 0.939与Zenodo v1.0公开包的2,000监督网络、20,000候选、21条MD验证及R² 0.9330845严格分开；D147保留BendingBeam完整simulation单位、五种子结果和未定义additional 100；D148把RMPD v1论文单机器人实验与v2双机器人扩容/自带conformal输出分开；D149明确2019车削旧数据配2026新CNN-AE，并按machining run留出；D150把2025 MVTec AD 2、2026 IJCV与VAND4隐藏测试分开；D151把USDCraft论文10,000对象、当前公开761资产和DailyAct 60对象/390 runs分开。D139仅增加202条visual placement，D141虽增加文件覆盖但egocentric_100k固定树仍只有1,950/7,812 RGB视频分片；对象或episode/frame语义计数均未虚增。完整代表数据、版本链、split、许可和校验和见04:51批次。


D152–D155 于 2026-12-04 05:24 批次并行复核。D152固定OLBC的18个子DOI、384.714GB和每集8192/256/256完整realization划分；D153实际清洗Crash-box工作簿，分出7,296条双目标时序与192条峰值摘要，并把直接用test选择context length 32标为严重偏差；D154把STS2R v1、论文绑定的v2和Scientific Data首次公开日分开，实际Range提取并CRC验证281,939点真实原件，仓内保存4,096点代表子集；D155明确是2025旧数据配2026新论文，559,049是重叠patch而非工件。D139只增加75条visual placement，D141固定到`2eb86b…`并把RGB覆盖更新为2,214/7,812，二者语义对象/episode总量均未虚增。完整证据、清洗数据、版本链、split、许可和校验和见05:24批次。


D156–D157 于 2026-12-04 05:57 批次并行复核。D156把RCT的29,279帧还原为1,832次独立机器人按压，并以sequence/material/sensor留出揭示frame-random的17.7个百分点高估；Figshare shared-link无正式数据DOI或语义版本，故只按file ID和平台修改日固定。D157固定InspecSafe‑V1 v1.0.1的41台机器人、2,239点位、5,013实例和24.09GB原件；15个VLM结果真实可核，但3763/1250未证明point/robot/site互斥，闭源API和SemSim权重也未完全冻结。两项均实际提取CC BY 4.0代表原件；AdditiveLLM2因许可链、Peregrine公开覆盖和训练污染问题经独立审计暂缓。D139只增加113条placement，D141只增加308个RGB视频；语义对象/episode总数均未虚增。完整证据、代表数据、split、许可和校验和见05:57批次。


D158–D159 于 2026-12-04 07:20 批次并行复核。D158补齐HABIT的10,563个真实有人共域双臂episode、两类VLA真机对照和OOD/匿名化复核，同时明确full仅train、六个测试任务已见及sample的60 episode/58 instruction差异；D159把2026-07 RoboArena旧快照与12-01新VLM裁判论文分开，公开树3,883 sessions不冒充论文3,884/3,879口径，代表metadata已去除邮箱PII。P79/D88正式题名与IEEE DOI同步纠正；EmbodiVerse、AerialDojo及当日制造/机械候选因许可或原始数据固定版本不足继续暂缓。完整证据、原始代表数据、split与校验和见07:20批次。


D160/P154 与 D14/P13 于 2026-12-04 07:41 批次并行复核。D160补入18,000对象、六family、五模态和超过140万次模型生成的CADBench，并把复合许可、对象级实验单位、公开evaluation suite污染风险单列；不镜像受Fusion 360非商业条款和Objaverse逐对象CC约束的原件。D14原先以“10运行状态”代替规模，本轮纠正为252,126恒速时间行及v3的22,500次Monte Carlo故障仿真，实际抽取覆盖14转速×10类的1,400行CC BY代表子集，并补齐完整转速留出、20次重复训练及无HIL/实机限制。D141固定到`506f9b3b…`，RGB覆盖更新为3,478/7,812；语义episode/frame不变，且README与实际MP4树不一致。完整证据和校验和见07:41批次。


同一07:41批次再补入D161/P155 HapticWAM与D162/P156 EpicWorldModel。D161把论文855=761/94与公开1,115/1,161 manifest严格分开，实测纠正数据卡split错误，并完整提取CC BY逐试验证据；D162把2026-10论文与12月3日首次公开的59,400 episodes和12权重分开，保存完整LabMaze eval原件，同时标明缺精确scene manifest及RoboCasa同场景族风险。


D163–D168 于 2026-12-04 08:13 批次并行复核。D163把160个几何与320个载荷FEM解分开，保存完整小型结果包，同时明确物理单位恢复需要几何专属尺度；D164把Real-IAD的30,210个五视角物理样本与151,050张图分开，以100次重划分和污染负结果核验FDR保证边界；D165固定2.03TB SMART-Data与公开4.44B模型，真机76.7%属于每任务500条合成示范后的无真实示范sim-to-real，不是未见任务零样本；D166完整保存CC BY研究工件，并把robust k8未在reserved test复现的负结果作为主结论；D167固定HandUMI raw/PiPER数据和两套权重，真实20-trial结果与同session episode holdout风险分列；D168从DLR官方v1.1实际抽取28个故障族完整测试轨迹，并保留36.9%检测率及重构选择性分母。同期纠正D141移动head、D161 manifest-of-record口径及P155/P156 v1修订字段。完整证据、代表数据、版本、split和校验和见08:13批次。


D176–D181/P170–P175 于 2026-12-04 09:54 批次并行复核。HVI公开配置与H5不一致、PINO v1/v1.2和小样本归一化边界、TiROD时间邻帧依赖、DCASE blind结果证据链、Transonic Wing定性OOD与铣削三刀统计边界均未隐藏；同期以完整官方包实质补正D01。


D182–D188/P176–P182 于 2026-12-04 11:27 批次并行复核。D182把泄漏的行随机validation与真正工况/布局独立的五涡轮test分开；D183量化sample-ID依赖和scaler接触测试文件；D184确认episode隔离但发现强prompt prior；D185以54录制序列为独立单位；D186保留group-aware仍有残余图像重叠及in-revision状态；D187揭示Map2公开数组只有论文规模约31.9%且训练代码缺失；D188禁止镜像含姓名映射的官方ZIP，并保留仅5名参与者与弱基线改善。完整原件/代表数据、版本、许可、split和校验和见11:27批次。


D211–D212/P201–P202 于 2026-12-04 16:31 批次并行复核。D211把2023年3,600次触觉探索与2026年只使用30 mm/s的1,200次trial实验分开；trial级五折防止同trial segment跨折，但同一CV仍兼作配置选择/报告，且没有跨速度、跨装置或新材料测试。D212完整核验正式补充包的2,200条fresh模拟记录，并保存可复算预测工件；原352条target已参与开发、四fold预测相关、六grid处理复用base record，且所有结果均来自简化模拟器。D06/D07/P06同步固定到12月更新并把RoboTrack-15M相对同训练控制的净增从表面2.1 AJ拆为1.2 AJ；307 clips中的同步视角和同源切段也不再冒充307个独立interaction。完整证据、代表数据、版本、许可和校验和见16:31批次。

D213–D215/P203 于 2026-12-04 18:19 批次并行复核。D213把2008 SECOM原始数据与2026 GADS新论文分开，并把20 scenario seeds、传导式预处理和半合成设备机制写入主索引；D214固定数据v1.0与软件v1.0.0，公开965,202个100 ms仿真事件及RF实验流程，但关联稿仍未发表、没有权重/全量结果，且不能代表EMT/HIL/实网；D215完整保存Mendeley v1，泄漏消融证明同分布R²接近1主要是闭式公式重建，10根真实梁上RF仍不优于FEA。RoboInF经核重为既有D66/P65，未重复新增。完整证据、原始/清洗数据、版本、许可和校验和见18:19批次。


D227 于 2026-12-07 17:09 批次新增 CADFEM-Bench v1.9：217项active CAD-to-FEM任务，覆盖静力、屈曲、模态、断裂、塑性、热传导与接触；发布页提供GPT-6 Astra无工具单次代码生成诊断，已评分79项中失败51项。该基准为mixed-per-source许可，基准自制内容CC BY 4.0但上游资产逐项受限；64个primary参考仅17项独立复现，多数容差暂定，公开evaluator/reference存在训练污染风险，故不镜像原始包。Hugging Face页面快照日为12月7日，未确认首次发布日或独立DOI。完整审计与来源见updates/2026-12-07/1709-cadfem-v19/。


最新增量：[12 月 7 日 18:44 KU Leuven Motor-Bearing 真实振动数据与LSDD+边缘漂移检测复现实验（D229/P215）](updates/2026-12-07/1844-motor-bearing-drift/)。该数据v1于2026-10-02发布（CC BY-SA 4.0，24 CSV、14,400,023样本行）；配套期刊论文DOI 10.1016/j.future.2026.108872于2026年10月在线发表。没有官方固定split，必须按完整采集CSV/速度/传感器位置留出，避免重叠窗口时间泄漏。

最新增量：[12 月 7 日 20:06 IMPACT v1.1 工业角磨机装配程序理解基准（D230/P216）](updates/2026-12-07/2006-impact-v11/)。数据v1.1于2026年7月更新：112 trials、13人、39.5小时、五视角同步RGB-D；560个TAS-B标注重验、117段视频更新。论文预印本首发2026-04-12；按trial分组的S1–S4划分防止跨视角泄漏。数据CC BY-NC-SA 4.0，约201GB，未镜像。

最新增量：[12月8日 T-Rex 触觉反应式双手灵巧操作数据与真机评测（D232/P218）](updates/2026-12-08/0122-trex/)。公开数据约50小时、5,464 episodes、5,473,459 frames、1.53TB，LeRobotDataset v3.0，MIT；论文摘要100小时为项目规模口径，不等于公开下载规模。12项真机任务、每项每策略16次rollout，T-Rex宏平均65%，EgoScale 35%。公开数据无固定split，建议episode/object/primitive分组留出；本轮未下载或镜像1.53TB数据。完整审计与来源见updates/2026-12-08/0122-trex/。


最新增量：[12 月 8 日 09:52 TacMind-Bench 触觉操作基准与TacMind-0预测触觉策略（D236/P223）](updates/2026-12-08/0952-tacmind/)。28 Standard评估任务、100 Extra示教任务、287对象资产、11类接触行为、12种OOD扰动；MIT数据仓库许可。TacMind-0在仿真InD/OOD成功率34.1/20.2%，RealMan-ISF六项真机子任务平均77.5%（每方法每任务20次）。论文v1 2026-10-30、v2 2026-11-27；README于12-01更新leaderboard。跨任务对象资产可能重叠，外推评估应按object ID留出；本轮保留官方HDF5入口，未下载或镜像数据。审计与来源见updates/2026-12-08/0952-tacmind/。


**D156/P150 实质评估修正（2026-12-08 13:46）：** [RCT作者项目页](https://faerber-lab.github.io/RCT/)现公开更完整的TVL/HCT split泄漏审计：279/279测试contact sequence均出现在训练集，raw-pixel最近邻无需训练即可98.3% top-1恢复序列；frame-random到固定encoder的sequence-disjoint测试下降17.7个百分点。K=20材料留出R@1为25.1±6.1%（三次抽样），d3传感器留出text/vision R@1为21.51/13.00%。已更新D156/P150，未重复新增数据或论文ID；原始数据、CC BY 4.0许可及29,279帧/1,832次press规模不变。完整审计与来源见[updates/2026-12-08/1346-rct-split-audit/](updates/2026-12-08/1346-rct-split-audit/)。


**D241/P228（2026-12-08 16:36）：** 新增FineART双臂机器人数据与FineART-VLA论文。官方LeRobot v3.0数据卡：40,543 episodes、185,534,500 frames、1,718小时、533,913个人工子任务标签、151任务、四路RGB/30fps、14D状态动作、约1.86TB，数据CC BY 4.0。arXiv v1于2026-09-29首次公开。模型空间指令消歧成功率32.0→100.0%；未见长时程任务在逐步人工子任务引导下16.0→76.0%；YAM跨具身固定5k-step预算下约10倍数据效率。官方数据仅train split，无固定holdout，必须按episode/task/object分组，禁止随机frame切分；约77%时长为常规pick-and-place/sorting。模型权重继承Gemma条款，不等同于数据CC BY许可。本轮未下载1.86TB数据或提取子集。审计与来源见[updates/2026-12-08/1636-fineart/](updates/2026-12-08/1636-fineart/)。


**D242 / P229–P230（2026-12-08 19:07）：** 新增Paderborn University Bearing DataCenter官方原始基准索引D242，以及两篇2026年新研究。D242是长期公开的旧数据，不将新论文日期冒充数据发布日期：32个6203轴承（6健康、12人工损伤、14加速寿命真实损伤）、4工况、每轴承-工况名义20条4秒记录、64kHz同步电流/振动及工况元数据；官方许可CC BY-NC 4.0，仅非商业学术使用并署名。P229（2026-11-02，DOI 10.3390/en19215226）以三种实体轴承级split×3 seeds比较ART/AGED/MIX故障来源；CWT–EfficientNetB0的ART-only→AGED平衡准确率0.6618±0.1646，加入AGED训练样本后0.7490±0.2201，但MIX仅3个实体且效应随探针/划分变化。P230（2026-11-27，DOI 10.5755/j02.mech.45697）用2,560条官方振动记录比较bearing-disjoint、condition-held-out和严格H/I/O分配，模型排序随实体轴承分配改变；先按物理轴承分组再切窗。两篇均不证明跨设备部署泛化；P229原始数据许可与论文CC BY许可分开，P230论文CC BY 4.0但原始数据仍CC BY-NC 4.0。本轮未下载或再分发原始MAT文件。审计见[updates/2026-12-08/1907-paderborn-bearing-protocols/](updates/2026-12-08/1907-paderborn-bearing-protocols/)。

**D243 / P231（2026-12-09 00:29）：** 新增XJTU-SY原始轴承全寿命数据索引及LLM RUL研究。P231（Applied Sciences，2026-11-02，DOI 10.3390/app162110864）使用DeepSeek-R1-0528-Qwen3-8B 4-bit QLoRA/SFT，比较token与regression-head RUL读出，并与ExtraTrees/GBDT/MLP/LSTM/GRU/TCN/Transformer对照。数据为15只LDK UER204轴承、3工况、9,216条一分钟观测、双通道25.6kHz；五折按轴承互斥，每折9/3/3，三工况均参与训练，故是跨轴承而非未见工况迁移。Seed42测试中LSTM pooled MAE 0.134，LLM token的bearing-equal MAE 0.174；单调时间投影降低危险过估比例，但LLM没有稳定胜过紧凑模型。RUL是归一化寿命比例，不是绝对分钟。原始作者页更新于2021-06-29，未标数据DOI或明确CC许可；公开供研究验证不等于允许再分发，本轮未下载/镜像。另登记其2026-11-10的Mendeley分析复算工件为关联证据，不当作原始信号或新AI基准。详见[审计](updates/2026-12-09/0029-xjtu-sy-llm-rul/audit.md)。


**D244 / P232（2026-12-09 01:29）：** 新增RoboProcessBench / ProcessData过程理解QA基准。官方HF快照57,892 QA行（48,841 SFT、9,051 Eval）、12类问题、260个操作任务，源自GM-100、RH20T、REASSEMBLE、AIST-Bimanual；严格episode/recording/scene isolation。Robo2Process论文arXiv v1于2026-06-11首发、v4于2026-10-15修订，使用ProcessData-SFT改善Qwen2.5-VL-7B与InternVL-3-8B的局部状态、运动、进度和primitive-aware过程理解，并在RoboRewardBench评估OOD推理。CC BY 4.0仅覆盖作者原创QA、答案、基准组织及split/metadata；上游视频、轨迹和传感器仍按各自许可，不可借此再分发。本轮仅登记元数据，未下载原始包或计算SHA-256。Real-IAD Variety（198,950图像、160类）因HF无数据卡且数据集许可无法由一手页面确认，暂不纳入；HuGEM（33,365人形示教）尚未实际公开下载；GD-HDD尚缺绑定公开数据版本的原创AI基准实验。详见[审计](updates/2026-12-09/0129-roboprocessbench/audit.md)。


**D245 / P233（2026-12-09 04:28）：** 新增AIRoA MoMa 5k真实移动操作机器人数据及配套VLA论文。官方公开release为1,184,259个成功PA episodes、180,905,084帧、5,025.1小时@10Hz、425,518个由uuid重建SHT instances，来自44台HSR/5站点；LeRobot v3.0、约4.0TiB。数据公告2026-07-31/08-03，论文arXiv v1于2026-11-30首次提交，日期分开。论文π0.5 CPT使用15,952小时内部collection（不是公开5k）；微调后5项任务14个PA steps共70次真机trial成功60次（85.7%）。HF条款为airoa-public-dataset-terms而非CC/Apache：仅自身研究开发用途，禁止再分发原始/派生数据集和派生模型；公开集train-only、success-only。需按uuid/SHT、robot、site、task template分组holdout，避免PA/frame泄漏。未下载/镜像4TiB数据。BLDC_LSEC（Mendeley v1，2026-12-01，192 runs、7.61GB、CC BY 4.0）因未找到绑定版本的AI训练测试实验暂不新增；PCB-EDL-9350因原始数据下载与许可未核实不新增；RDDAC v2虽CC BY 4.0且约9,000真实DP600实验，当前关联论文未证实AI训练测试，暂缓。详见[审计](updates/2026-12-09/0428-airoa-moma-bldc/audit.md)。


**P113复核补充（2026-12-10 12:19）：** 对QADST论文补齐按完整采集记录留出的实验协议、窗口/物理specimen层级、类别级伪标签覆盖及底层许可。Paderborn轴承子实验8状态/8 specimens、每类500窗口，64kHz→12.8kHz、1024点窗；70:30整记录留出，齿轮另留出三组速度-负载组合。5%标注下QADST轴承90.3±2.3%、齿轮37.6±3.6%，并非全面优于FixMatch/Mean Teacher；齿轮伪标签93.4%精度但仅3.9%覆盖，且C1/C2仅获5条。Paderborn官方原始数据CC BY-NC 4.0可下载；齿轮准备信号仅作者按请求提供。禁止将同specimen记录留出解释为跨bearing泛化。详见[审计](updates/2026-12-10/1219-qadst-record-split-audit/audit.md)与[来源](updates/2026-12-10/1219-qadst-record-split-audit/sources.md)。


**P07复现材料版本补充（2026-12-10 17:19）：** DataForgeVLA配套Zenodo复现工件现可确认v3（DOI 10.5281/zenodo.24503848；2026-11-24创建、12-06修改），含source nested-group CV、record-level predictions、Ottawa target分数/校准、group bootstrap、checksums与环境复核说明；59 source/32 target recordings、11模型、5种配置、4决策规则。工件许可CC BY 4.0，但文件本身Restricted，不能据公开元数据声称已下载或独立复核；原始信号仍需从MCC5–THU/UOEMD官方源取得。此为P07既有研究的复现工件版本补充，不新增论文或数据集编号。详见[审计](updates/2026-12-10/1719-dataforgevla-repro-v3/audit.md)与[来源](updates/2026-12-10/1719-dataforgevla-repro-v3/sources.md)。

**P247（2026-12-10 23:19）：** 新增工具增强LLM轴承故障诊断研究（Information，2026-11-23，DOI 10.3390/info17121197）。五智能体系统在360个冻结测试case、33只Paderborn/XJTU-SY轴承上位置准确率0.673，rules-only/peak matcher约0.664，同规则单智能体0.655；未显示明确多智能体诊断增益，主要贡献是组织工具分析和报告。79%报告仍有与工具输出矛盾陈述，自报置信度AUROC .53。按bearing分组，测试包含已见、未见速度、真实损伤及XJTU-SY另一台架。复现工件Zenodo v1.3 DOI 10.5281/zenodo.24069799；本轮未独立下载归档。Paderborn源数据CC BY-NC 4.0，XJTU-SY上游再分发许可未核实，不镜像原始数据。详见[审计](updates/2026-12-10/2319-tool-verified-bearing-agents/audit.md)与[来源](updates/2026-12-10/2319-tool-verified-bearing-agents/sources.md)。

**TouchAtlas / Touch in the Loop（2026-12-11 06:19审计）：** 新发现arXiv:2612.13532 v1（首次提交2026-12-08），TouchCompass将触觉反馈接入当前执行动作修正及下一动作块去噪；论文报告八项真机任务平均分73.75，强基线50.75，TouchAtlas预训练后79.75。TouchAtlas报告32,081条多模态轨迹、105任务、26类接触行为，保留成功/恢复/部分成功/失败。发现作者关联HF入口 `bl9cksheep/TouchAtlas`，hub metadata观测到commit `bd0f668a70aaf5b08ff9f553f647404afa366d06`（2026-12-09 08:21 metadata timestamp），但未核实独立license、正式版本、完整文件清单/字节数及固定split；因此本轮仅作高优先级候选审计，不新增P/D编号、不镜像、不计算SHA-256。复现时须按session/episode、task family、object/scene分组，避免同源恢复轨迹泄漏。详见[审计](updates/2026-12-11/0619-touchatlas-audit/audit.md)与[来源](updates/2026-12-11/0619-touchatlas-audit/sources.md)。


**P251 / D464（2026-12-11 08:19）：** 新增TacVerse跨传感器视觉触觉基准。论文arXiv v1首次公开2026-06-24，Wiley首次在线2026-09-25，DOI 10.1002/adrr.70169；106,800张图像、7种VBTS、shape/grating/force三任务；within/zero-shot cross-sensor/few-shot protocols。HF数据24.7GB、CC BY 4.0但需登录并同意共享联系信息。跨传感器差距显著：GelSightMarker→MagicGripper grating acc .054；GelSightNoMarker→MagicGripper force R²=-6.046。数据页未显示固定revision；未下载/镜像/计算SHA-256。按接触事件/序列分组，防连续帧泄漏。详见[审计](updates/2026-12-11/0819-touchwam-tacverse/audit.md)与[来源](updates/2026-12-11/0819-touchwam-tacverse/sources.md)。

**P252 / D465–D468（2026-12-11 08:19）：** 新增TouchWAM跨本体触觉灵巧操作模型及四个许可独立的数据子集。arXiv:2612.09653 v1首次提交2026-12-06；8,048h统一训练语料，四项仿真基准HandsOn Core-50/Bench2Dex/UniVTAC/DexJoCo分别43.0/69.3/93.0/80.4%，10项真机任务60.1% vs 45.8%。公开四仓库固定commit快照合计约760.3GB：DexMulti CC BY 4.0、HumanoidEveryday Apache-2.0、SharpaDex CC BY-NC 4.0、RoCo CC BY 4.0；逐项见datasets.csv。论文总语料8,048h不等于公开数据量，首批发布约1,106h；4,500h人类egocentric视频的触觉由模型估计，不是实测触觉。未下载大数据、未镜像、未计算SHA-256。详见[审计](updates/2026-12-11/0819-touchwam-tacverse/audit.md)。

**P253 / D469–D470（2026-12-11 09:19）：** 新增Scientific Reports论文 *Industrial anomaly detection via hierarchical distillation*，DOI 10.1038/s41598-026-81558-y，出版方首次在线2026-12-08（收到5/31、接受11/16，Article in Press）。非对称CNN teacher + Transformer student、层级解码和pixel-wise hard-negative mining；MVTec AD image/pixel AUROC均97.8%，BTAD摘要未给数值。D469为MVTec AD旧数据（2019，5,354图、15类、像素掩码，CC BY-NC-SA 4.0）；D470为BTAD旧数据（2021-04-20，2,830图、3类，像素掩码，作者关联页声明CC BY-SA，正式再分发前核验随包条款）。论文许可CC BY-NC-ND 4.0不覆盖数据。固定产品类别划分不代表跨工厂泛化；本轮未下载/镜像/计算SHA-256。详见[审计](updates/2026-12-11/0919-industrial-hierarchical-distillation/audit.md)与[一手来源](updates/2026-12-11/0919-industrial-hierarchical-distillation/sources.md)。

**P254 / D471（2026-12-11 12:19）：** 新增PRISM工业接触式机器人操作数据集与真机模仿学习基准。论文arXiv v1首次公开2026-08-18，IROS 2026 DOI 10.1109/IROS61738.2026.11777370；ModelScope数据页Apache-2.0、53.02GB、页面updated 2026-09-29（非首发日，固定revision未确认）。25+工业任务、5,000+机器人轨迹、5,000+配对人类示范、45+h、约27M图像；Franka/Realman/LEJU，多视角RGB-D、6DoF F/T、部分episode视触觉。ACT、DP、π0在Realman双臂对插拔/卡尺包装/传送带分拣真机各20次评估；200条任务示范时成功率ACT 10/45/25%、DP 5/50/25%、π0 20/80/75%。论文表V预训练并非每项改善，正文“consistently”与表格不一致。未发布可核验固定episode split；需按episode/session/对象/操作者/场景分组，27M图像不是独立实验数。未证明跨本体策略泛化。本轮未下载53GB、未提取/清洗/计算SHA-256。详见[审计](updates/2026-12-11/1219-prism-industrial/audit.md)与[来源](updates/2026-12-11/1219-prism-industrial/sources.md)。


**P217 / D231 实质修正（2026-12-11 13:19）：** 重新核对TacClaw-Infinity / Daimon-Infinity官方托管页。保留既有编号，不重复新增：HF数据卡当前报告38.9TB、4,929 viewer rows；ModelScope报告38.88TB、Gated、页面更新时间2026-10-30。数据许可CC BY-NC-SA 4.0。数据卡称2026-04-15首发首批约1,000小时，统计约1,209小时；论文arXiv v1于2026-10-14首次公开，完整项目10,000+小时/1M+ episodes/1B+ frames不可误作已开放量。补充核实论文π₀.₅/StarVLA训练设置（每任务1,600 episodes、50真机trial、8/4 A100、5 epochs）及137示教接触分割测试（15 held-out双臂示教拆为30 per-arm sequences）。HF的4,929 viewer rows不是episode数；无不可变语义版本或完整split manifest。按episode/collector/site/task/object分组，禁止随机帧划分。本轮未下载、镜像、清洗或计算SHA-256。详见[审计](updates/2026-12-11/1319-tacclaw-release-correction/audit.md)与[来源](updates/2026-12-11/1319-tacclaw-release-correction/sources.md)。


**P251 / D464 实质实验协议补充（2026-12-11 15:19）：** 重新逐段核查Wiley全文与官方Hugging Face仓库。确认数据规模分项：7种VBTS共106,800张（shape 30,094；grating 40,509；force 36,197），各传感器分别16,917/15,487/16,892/12,496/11,000/11,000/23,008。Wiley首次在线2026-09-25，DOI 10.1002/adrr.70169；arXiv v1首次公开2026-06-24。论文的关键防泄漏协议此前主索引未完整记录：SSIM≥0.99近邻帧先去重；shape按完整contact trial分组，按采集时间连续60/20/20；grating与force按完整trial/trajectory分组并按时间60/20/20；所有MAE预训练仅使用训练partition，排除validation/test。实验固定seed=42、4×H200，ViT/ResNet-18对照，MAE预训练200 epochs。跨传感器差距很大：GelSightMarker→MagicGripper/ViTacTip grating accuracy 0.054/0.041；GelSightNoMarker→MagicGripper/ViTacTip force R² -6.046/-9.058。官方HF仓库24.7GB，仓库元数据标CC BY 4.0，但文件访问要求登录并同意共享账户联系信息；页面未提供不可变revision。本轮未下载/提取/镜像/计算SHA-256。论文明确研究为受控实验室交互，不能等同于动态机器人操作泛化。详见[审计](updates/2026-12-11/1519-tacverse-benchmark-audit/audit.md)与[来源](updates/2026-12-11/1519-tacverse-benchmark-audit/sources.md)。


**P150 / D156 方法学与数据发布状态补证（2026-12-11 22:19）：** RCT作者官方项目页现提供29,279个DIGIT触觉帧、1,832次完整press序列、122种工业材料、7类、3个DIGIT传感器；CC BY 4.0，并附六类物理留出split、split生成与评估脚本。重要更正：作者审计发现旧TVL/HCT公开split中279/279个测试contact sequences均已出现在训练集，训练无关的raw-pixel nearest neighbor也能以98.3% top-1恢复序列；因此旧frame-random/旧split分数不能代表触觉泛化。新protocol按press/material/category/sensor/position留出；held-out-material K=20的Tac→text R@1为25.1±6.1%（3次draw），sensor-disjoint亦明显困难。作者说明一个材料ID格式错误已在发布元数据中修正。arXiv 2606.31694仍为2026-06-30 v1、CoRL 2026 under review；Figshare share入口未显示稳定数据DOI或语义版本号。D156不重复登记；详见[审计](updates/2026-12-11/2219-rct-touch-split-correction/audit.md)与[一手来源](updates/2026-12-11/2219-rct-touch-split-correction/sources.md)。

**P252 / D465–D468 发布覆盖范围补证（2026-12-11 22:19）：** TouchWAM论文报告8,048小时/29个来源/718,314 episodes的总预训练语料，但作者HF collection当前标明首批公开发布仅1,100+小时；公开子集至少包含SharpaDex 296h（CC BY-NC 4.0）、RoCo 104h（CC BY 4.0）、HumanoidEveryday 32h（Apache-2.0）、RoboCOIN 139h（Apache-2.0）、Dexora 41h（MIT）、Dex3 2.5h（Apache-2.0）、DexMulti 1.2h（CC BY 4.0）、RW-RL 178h（CC BY 4.0）、DROID 163h（CC BY 4.0）、HABIT 149h（CC BY 4.0）。不得将8,048h论文训练总量或单一CC许可等同于可公开再分发总量；每个来源须遵守各自许可证与上游权利。论文AI实验本身保持P252，不重复登记。

**P262（2026-12-12 10:19）：** 新增机电一体化/轴承诊断论文 *Effectiveness of Physics-Informed Representations and Sample Relation Modeling in Few-Label Machinery Fault Diagnosis*（Sensors，2026-12-03首次在线，DOI 10.3390/s26237643）。核心贡献是将共振带通+Hilbert包络+转速阶次归一化与样本关系学习分开检验。PU少标签主实验先按完整物理轴承划分：每split 12 train bearings（每类4只标注、7只无标签）、5 validation、5 test；每个非重叠窗口65,536 samples。25 runs中Macro-F1由时域0.5241±0.1662升至包络阶次0.7693±0.1886（+0.2453）；冻结checkpoint回顾性PU holdout +0.2418（21胜/4平/0负）。CWRU全标签边界实验+0.2990，MFPT反而-0.0523；候选关系无额外增益，打乱关系令PU Macro-F1下降0.1086；未见机器关系预测ROC-AUC仅0.6577。严格区分：PU是少标签主实验；CWRU/MFPT是全标签边界实验；JNU/SEU是外部表示评估；PU跨bearing但共享工况，不是condition-held-out。数据：PU官方入口CC BY-NC 4.0；CWRU官方下载页可访问但未确认明确再分发许可；MFPT原始下载页当前重定向；论文数据声明还列JNU/SEU的GitHub镜像，本轮未以其作为证据或来源。论文CC BY 4.0不覆盖上游数据。补充材料公开split/record/group统计及敏感性表，但未见作者公开完整训练代码与固定split文件。本轮未下载原始振动文件、未清洗或计算SHA-256。审计与来源见[updates/2026-12-12/1019-physics-informed-bearing-representation/](updates/2026-12-12/1019-physics-informed-bearing-representation/)。


**P213 / D226 实质发布与去污染审计（2026-12-12 11:19）：** 复核MechVQA作者项目主页、ICML/PMLR论文、arXiv版本记录与作者Hugging Face数据卡。论文首次提交2026-05-29（v1），v3于2026-12-04提交，标注metadata update；不将v3误作论文首次公开。正式出版为ICML 2026 / PMLR 306:60495–60522。完整研究集20,778 QA/3,281 drawings；按drawing-group做8:1:1划分。公开SFT包为13,515 QA、3,371张content-addressed图像（12,749 train/766 val），1.65GB，2026-08-03发布，作者数据卡声明Apache-2.0；另有独立公开评测包1,185 QA/562 drawings。MechVL以Qwen3-VL-4B-Instruct为底座，先SFT再两阶段DAPO self-play；完整论文测试总分84.85，对照GLM-4.6V 78.91、Gemini-3-Pro-Preview 77.28、GPT-5 75.44；总分含LLM-as-judge，非工程师验收。公开SFT release audit记录4,160 exclusions（1,134质量过滤、2,555与官方benchmark图像重叠、465 train侧跨split图像重叠、6精确payload重复），train/val无图像SHA-256重叠；2026-10作者另报告严格zero-overlap子集440 drawings/732 QA，MechVL-RL 649/732正确、GLM-4.6V 631/732。需区分完整研究集、公开SFT子集和独立eval包。底层图纸来自教材、手册及设计平台；尽管数据卡声明Apache-2.0，第三方图纸权利与基础模型预训练污染仍有风险。本轮未下载1.65GB包，未镜像或计算本地SHA-256；官方数据卡提供train/val JSONL哈希及audit/lineage/exclusions文件。P213保留原编号，D226不重复创建。详见[审计](updates/2026-12-12/1119-mechvqa-release-audit/audit.md)与[一手来源](updates/2026-12-12/1119-mechvqa-release-audit/sources.md)。

**P246 / D460 官方数据卡补充审计（2026-12-12 12:19）：** 对Li等 *Dataset as Policy: Generalizing Dexterity through Agentic Composition*（arXiv:2612.14378 v1，2026-12-09首次提交）及SharpaDex v1.0进行官方发布页复核；不重复编号。论文实验：Sharpa North双22-DoF SharpaWave手，SharpaDex 28,993 episodes/59 tasks/300h；按指尖法向力1 N阈值切contact snippets，56,904 grasp、99,320 manipulation、55,423 release，共211,647。DaP在50次真机试验中40/50成功（80%），RAX 9/50（18%），π0.5在这些测试为0/50；三瓶盖分别9/10、4/10、9/10，闪烁灯抓放10/10，八阶段盐任务8/10。RAX与DaP使用同一Claude Opus 5.5及机器人接口，DaP额外使用接触片段。50条DaP自动生成示教另用于π0.5微调，新任务测试9/10；这是独立数据引擎实验，不应并入前述50次比较。官方HF数据卡进一步明确：D460 v1.0为28,993 episodes、32,396,172 frames、约300h@30fps、59 tasks、495 collection seasons、224,087 temporal segments、45 skill labels、6路同步视频、7.69TB；LeRobot v3.0/v2.1是同一批示范的双格式导出，不得加总。许可CC BY-NC 4.0，禁止商业使用；可非商业分享/改编并须署名。官方没有固定benchmark split，要求使用者记录task/season划分；复现建议按完整collection season/task分组，不能随机拆帧/窗口。数据卡当前main是可变分支，任务与标注曾有修订；论文实验与当前卡统计须分开记录。原始数据总量7.69TB，本轮未下载、未抽取、未再分发、未计算SHA-256；不以元数据页的185,855 rows误当episode数。详见[审计](updates/2026-12-12/1219-dap-sharpadex-release-audit/audit.md)与[官方来源记录](updates/2026-12-12/1219-dap-sharpadex-release-audit/sources.md)。


**P211 / D225 实质更新（2026-12-12 13:19）：** HandsOn论文首次公开日期仍为2026-10-19（arXiv:2610.26765 v1，DOI 10.48550/arXiv.2610.26765），本轮不是新论文。补入作者官方数据卡后续发布：2026-11-08新增Newton + Wuji Hand 2的10,000条raw trajectories，7,077,577 timesteps@30Hz，50个Core任务各200条，按记录时长最短选择（episode ID破同长），其中9,800条Newton v1、200条Newton v2（task09）；此增量没有train/validation split，也不是10,000条预渲染LeRobot episodes，不能并入论文18,000条PhysX/Wuji1训练语料。原18,000条主语料为6,053,555 timesteps、约56.1h、54,000三视角视频；train 15,178 episodes/895 sessions、validation 2,822/155 sessions，session级隔离，归一化仅用train。官方HF数据卡标MIT，但第三方资产许可独立保留；HF页面总文件体积304GB与卡片“full download约111GB”不一致，须在实际下载时核对。实验基准：Core-50 50任务，OpenWAM 29.1% task-macro success，每训练checkpoint每任务100 episodes；精密配合组仅2.2%、工具操作2.9%。Transfer-16为16个无目标任务示范的泛化任务。GPT-6 move_eef Core-50 26/500=5.2%、Transfer-16 3/160=1.9%，每任务10次，与训练策略预算和接口不同。主语料应按session分组；新增Newton/Wuji2数据必须按source trajectory/session/task分组，禁止逐帧随机拆分。本轮未下载原始数据、未提取/清洗子集、未计算本地SHA-256。详见[审计](updates/2026-12-12/1319-handson-d225-release-addendum/audit.md)与[来源](updates/2026-12-12/1319-handson-d225-release-addendum/sources.md)。


**P263 / D475（2026-12-12 14:19）：** 新增CADAgentBench机械工程端到端agent基准及当前5任务公开预览。论文arXiv:2612.06015v1于2026-12-03 16:26:33 UTC首次提交，DOI 10.48550/arXiv.2612.06015（arXiv DOI，非期刊DOI）。论文构建601个验证容器，200公开任务（100工程图重建+100结构设计）及401私有任务，比较11种LLM agent配置；Gemini 4 Argon总体75.0%/重建89.0%，GPT-6.1 Sol总体73.0%/设计可行率70.0%，DeepSeek V4.1 Flash设计48.0%但重建仅20.0%。隔离离线verifier与未见10%过载使GPT-6.1 Sol可见检查98.0%降至最终70.0%；50+尺寸密集图纸GPT-6.1 Sol/Claude Opus仅32.3/29.0%。结果每任务仅一次，且不同Harness不可视作纯模型对照。D475严格只登记当前HF可访问的5任务preview（3重建+2设计，11.6MB，CC BY 4.0）；官方GitHub README明确完整200任务尚待上传。评测代码Apache-2.0，捆绑CalculiX GPL-2.0。HF标记train且含canary，官方禁止用于训练，不能当测试集。数据首次发布日和不可变revision未核实。本轮DNS失败未下载数据，未提取/清洗/镜像/计算SHA-256。详见[审计](updates/2026-12-12/1419-cadagentbench-public-preview/audit.md)和[来源](updates/2026-12-12/1419-cadagentbench-public-preview/sources.md)。

**P264 / D476（2026-12-12 15:19）：** 新增PHMForge工业PHM agent benchmark。论文arXiv:2604.01532 v1于2026-04-02首次公开，v3于2026-08-24修订；NeurIPS 2026 Evaluations & Datasets Track会议日期2026-12-06（不得将会议日期误作首次公开）。DOI 10.48550/arXiv.2604.01532。99个SME场景、8类资产、39个MCP工具；3种agent框架×6种LLM骨干，最佳配置pass@1 80.8%。电池RUL MCP执行pass-all-3为5/5，等价证据文本RAG为1/5。D476仅为场景文件：HF标CC BY 4.0；底层传感器数据各自沿用原许可且不随包提供。75 rotating/aero +24 lithium-ion；123 Harbor任务是24电池场景双措辞封装，不是123个独立场景。HF数据卡明确61/99场景有known_issue，33条ground truth为泛化范围/占位，且论文结果按全部发布场景评分；复现必须报告全量与剔除问题场景两套结果。MCP服务器和完整评测harness未随HF数据发布，需按论文/Harbor封装补足执行环境。数据卡页面显示99场景viewer但底部198 rows/1.95GB，口径未解释；本索引按datasheet的99场景计，不把Parquet转换行数当独立场景。本轮未下载/提取原始文件、未计算SHA-256。详见[审计](updates/2026-12-12/1519-phmforge-industrial-phm/audit.md)与[一手来源](updates/2026-12-12/1519-phmforge-industrial-phm/sources.md)。

**候选追踪（不进入主清单）：** *Open Industrial IoT Datasets for Smart Manufacturing Systems*，arXiv:2612.16578于2026-12-10首次提交、12-11更新，DOI 10.1016/j.iot.2026.102189。作者称发布6个全厂IIoT数据集，覆盖设备消息、空间位置、运行状态、生产活动与AGV故障的24小时周期，并随附数字模型及消息生成/日志扩展；但当前论文摘要只报告通信模式复现和因果关系分析，没有可核验的具体AI模型训练/测试基准与量化AI结果。因此虽是很好的智能制造原始数据资源，本轮不满足主清单“实际AI实验”门槛。数据集规模单位、各情景文件大小及独立许可仍需从作者/出版方数据页确认。论文预印本CC BY-NC-ND 4.0不自动等于数据许可。

**既有ISP-AD数据补充核查（不新增编号）：** Springer论文明确首次在线2026-01-31，卷期标注December 2026只是issue date。数据集总计312,674个fault-free patches及246,375个defective patches（其中245,664 synthetic、711 real），三种光学模态；Zenodo DOI 10.5281/zenodo.14911042，数据许可CC BY-NC-SA 4.0（与论文CC BY 4.0不同）。实验包括EfficientAD、U-Flow、GLASS、DDAD及ResNet/EfficientNet/ConvNeXt监督混合训练；LSM-1仅注入10个真实缺陷时ConvNeXt-Tiny MCC 0.96，全部172真实缺陷时ResNet-18 MCC 0.96；ASM注入9个area defects后MCC升至0.91。无validation split，作者以test set做模型选择/阈值确定，存在测试集调参风险；同一缺陷可能出现在不同patch位置，ASM边缘遮罩可能引发假阳性。数据首发日期与论文日期需分开，Zenodo原始文件清单/版本本轮未下载核实，不在本批新增数据编号。

**P264（2026-12-12 16:19）：** 新增Liu等 *FACET: An Efficient Toolkit for Robotics Dataset Filtering and Multimodal Annotation*，arXiv:2612.08839 v1，首次提交2026-12-05（PDF首页日期12-08），DOI 10.48550/arXiv.2612.08839。FACET分离DFP过滤与DAP多模态标注，10种过滤/10种标注节点；在ABC-130K 3,586h/387.33M帧中过滤22.46%，6,400 episodes两级并行过滤16.8×（不含准备/排队/上传），AgiBotWorld CLIP 3.43×。Depth Anything 3、TransNormal-2、FreeFlow、DINOv2、CLIP、Qwen3-VL+SAM 3.1、FLORA等标注模块；Fast-WAM/RoboTwin单seed实验中光流辅助目标C2C 70.56→73.08%、C2R 4.24→5.32%，每变体仅一次训练，不能据此宣称稳健增益。主数据源ABC-130K已登记D459；AgiBotWorld/RoboTwin/ABC-Sim仍按上游版本与许可分别管理，本轮不新增D编号、不镜像数据。源episode的全部派生帧/标注必须继承同一split；全语料标注准确率未做独立人工真值抽样。详见[审计](updates/2026-12-12/1619-facet-robotics-data-pipeline/audit.md)与[一手来源](updates/2026-12-12/1619-facet-robotics-data-pipeline/sources.md)。

**P265（2026-12-12 19:19）：** 新增Fahim & Lopes的智能制造预测性维护调度论文，Springer首次在线/Version of Record 2026-11-17，DOI 10.1007/s00170-026-19478-4。堆叠LSTM预测RUL，TOPSIS整合健康与维护优先级；LSTM/BiLSTM/GRU五seed消融，C-MAPSS FD001 LSTM RMSE 15.369±0.589 cycles、R² .863；TOPSIS AUPRC .9923、SER 3.70×，目标约27% fleet覆盖全部25台RUL≤30发动机。C-MAPSS train/test按100台发动机隔离；CWRU 178个测试窗口报告100%准确率，但论文未公开record-ID split manifest，50%重叠窗口与单工况使结果需谨慎；CNC仅18项实验，只作定性展示。三个TOPSIS运维指标来自合成分布，尚无现场部署。原始数据保留NASA/CWRU/University of Michigan官方入口及各自许可状态；NASA目录未明确部分数据license，故不镜像。Zenodo代码/分析工件10.5281/zenodo.23604927，v1、2026-10-23、1.4MB、CC BY 4.0。论文CC BY-NC-ND 4.0。未下载原始数据或工件、未提取子集、未计算SHA-256。详见[审计](updates/2026-12-12/1919-lstm-topsis-smart-maintenance/audit.md)与[一手来源](updates/2026-12-12/1919-lstm-topsis-smart-maintenance/sources.md)。


**P277 / D487（2026-12-14 07:19）：** 新增RoboPRO双臂操作鲁棒性与安全基准。P277：Li等，arXiv:2611.26971 v1，首次提交2026-11-20 01:47:52 UTC；arXiv DOI 10.48550/arXiv.2611.26971。80项任务、4个家具化室内场景、16,000条CuRobo规划示范（每任务100 clean+100 clutter）、5.6K语言指令。π0/π0.5/X-VLA联合微调；80任务×每任务20 clean+20 clutter episodes，每种方法每聚合1,600 trials。clean SR/HSR分别0.60/0.56、0.70/0.66、0.50/0.47；clutter SR/HSR分别0.47/0.33、0.61/0.48、0.40/0.28。定义OCR非目标物体位移>1cm或姿态变化>0.1rad，FCR为固定家具持续接触力>10N；clutter下π0.5 CR 0.32（OCR .27/FCR .08），π0 CR .45，X-VLA .39。D487：官方HF RoboPRO/RoboPRO_data，CC BY 4.0，LeRobot Parquet，单一train split 2.91M rows，HF仓库大小228MB；论文实验单位是16,000 episodes，不可把Parquet rows当episode。根页面快照commit d91d1ea，lerobot数据目录commit 2bbe712；应按固定commit下载。另有96.2GB基线结果仓库，许可证未核验，不纳入D487再分发。评估种子从40000起，clean每任务20个、clutter每密度2个；同任务身份参与训练和测试，不是held-out-task泛化，禁止随机按帧/行划分。代码MIT，但OpenPI子模块、资产和CuRobo各自许可；SAPIEN 3.0.0b1与CuRobo v0.7.8版本影响可比性。执行容器DNS无法解析huggingface.co，本轮仅核验官方元数据，未下载/提取/清洗数据、未计算SHA-256、未镜像。详见[审计](updates/2026-12-14/0719-robopro-bimanual-safety/audit.md)与[一手来源](updates/2026-12-14/0719-robopro-bimanual-safety/sources.md)。

**P278 / D488（2026-12-14 09:19）：** 新增Bi³双平台、双文化、双人群社会机器人导航数据与真实机器人HMP控制实验。P278：Stratton等，arXiv:2605.06863 v1，首次提交2026-05-07 19:05:37 UTC，ICRA 2026；arXiv DOI 10.48550/arXiv.2605.06863。注意论文首发日期与数据发布日不同。研究在Hello Robot Stretch（UM）和Willow Garage PR2（LAAS）上，将五种人运动预测/导航条件接入MPC：NP、Static、Constant Velocity、Human Scene Transformer（HST）和CoHAN。HST为在ETH/UCY ZARA1训练的Transformer，不是用Bi³训练；8步历史、12步预测、0.4s时间步，20个预测模态取最可能模态；MPPI 2,000轨迹样本、机器人限速0.3m/s。比较真实机器人最小人机距离、加速度、速度、路径效率及参与者印象。D488：Zenodo v1，2026-12-01发布，DOI 10.5281/zenodo.24715011，41.7GB Bi3.zip + 368.8kB README，CC BY-SA 4.0；37个实验（UM 17、LAAS 20）、74名参与者、约10.5小时轨迹/视频、两种机器人平台、285份问卷及78条评论（57名参与者）。37个实验是独立实验单位，不能把120Hz轨迹点或视频帧当独立样本。每对参与者经历五条件，Latin-square平衡顺序；按participant pair/experiment分组统计。站点、机器人平台（PR2显著更大更重）与文化背景部分混杂；系统假设完美观测人体状态，非端到端机载感知。无标准ML train/test split，HST使用外部ETH/UCY预训练。Zenodo MD5仅记录为发布方元数据，本轮README下载失败，未下载41.7GB归档、未提取/清洗/镜像、未计算本地SHA-256。详见[审计](updates/2026-12-14/0919-bi3-social-robot-navigation/audit.md)与[一手来源](updates/2026-12-14/0919-bi3-social-robot-navigation/sources.md)。


**D489（2026-12-14 09:19）：** 新增半导体晶圆厂LLM动态重排程实验数据集（仅数据集编号，无可核实关联论文编号）。Mendeley Data V1，2026-11-23发布，DOI 10.17632/z26spf23z4.1，CC BY 4.0；主文件Dynamic rescheduling for wafer manufacturing.xlsx，17个工作表，官方元数据未显示文件字节数，不猜测。三阶段re-entrant fab：M1薄膜沉积（15台）、M2光刻（14台）、M3刻蚀（10台），含并行设备及产品资格约束。五种扰动：M1-10停机60/360/720min、100个紧急A1 wafer lots、120min工程借用/维护窗口。真实LLM API实验共500次：claude-opus-5 adaptive-high与gpt-5.6 high，各5场景×50独立重复；记录配置、token/latency/retry、原始响应、解析排程及推理摘要。传统基线265次：FCFS/SPT/LWR/Simulated Annealing；另含500次硬约束自动审计（工序完整性、已完成工序不变、设备不重叠、工艺先后、停机窗口、机台资格）。实验单位是完整schedule/API trial，不是operation row或token。五个场景不是train/test split，重复调用嵌套于同一场景，不能当作50个独立工厂实例；模型别名与服务端可能变化，复现需保存实际provider snapshot/日期。自动可行性验证不等于最优性或现场可执行性；目前是构造fab实例，非真实晶圆厂部署。Mendeley页面已核验版本、许可、文件名和实验协议，但本轮未下载工作簿、未提取/清洗、未计算SHA-256。详见[审计](updates/2026-12-14/0919-wafer-llm-dynamic-rescheduling/audit.md)与[一手来源](updates/2026-12-14/0919-wafer-llm-dynamic-rescheduling/sources.md)。


**P279 / D490（2026-12-14 10:19）：** 新增DexSuite跨机体灵巧操作仿真基准。P279：Houssaini等，arXiv:2610.37799 v1，首次公开2026-10-27 18:21:34 UTC，arXiv DOI 10.48550/arXiv.2610.37799。作者基于Genesis，提供30项任务框架、16个实际benchmark task–embodiment pairs；论文基准含11项任务，五项在平行夹爪与Allegro hand间配对，另六项为灵巧手任务。六种模仿学习基线：BC-G、BC-GMM、BC-T、Diffusion Policy(state)、ACT(image)、Diffusion Policy(image)。标准训练每pair使用50条人类示范（Spray Graffiti/Toast Bread使用200条scripted），每50 epochs用50 episodes选最佳checkpoint，再用三个新seed、每seed 50 episodes评估。代表结果：Reach gripper/Allegro state-Diffusion 100±0/97±1%；Push 63±2/68±5%；Allegro Rack Mug 82±2%；Move Pan image-ACT 89±3%；Stack仅16±2/9±5%，Toast Bread所有基线0%。作者明确警告ACT训练中最高成功率较新seed复测平均高7个百分点；50 episodes的SE可达7点，150 episodes约4点。D490：作者HF命名空间dexsuite的LeRobot公开演示数据，合计4,700成功episodes@20Hz，front+wrist camera、robot/task state、action；700 human teleop、1,200 scripted expert、2,800 machine-generated。单个HF数据卡示例显示Apache-2.0（reach_franka_robotiq及lift_franka_franka_umi_tacticle）；第三方资产许可另行处理。论文首发日2026-10-27；数据单独发布日未在已核验官方卡片披露，HF当前仓库无语义版本标签，必须在复现时固定commit SHA。部分任务repo的metadata将所有episodes标为train，不能误称统一benchmark held-out split；标准基线用50人类演示/200指定scripted示范，机器生成2,800条是独立数据层。按完整episode和collection tier分组，禁止逐帧随机划分；16 pairs含重复任务跨机体配对，不是16个独立任务家族。Genesis模拟实验，不等于真机验证。本轮未下载原始数据、未提取/清洗/镜像、未固定HF commit SHA、未计算本地SHA-256。详见[审计](updates/2026-12-14/1019-dexsuite-cross-embodiment/audit.md)与[一手来源](updates/2026-12-14/1019-dexsuite-cross-embodiment/sources.md)。

**P264 / D476 实质发布审计补充（2026-12-14 12:19）：** 对PHMForge NeurIPS 2026版本、IBM Research出版页、作者Hugging Face数据卡及Harbor不可变revision进行交叉核验。论文首次公开仍为arXiv:2604.01532 v1（2026-04-02）；NeurIPS论文/发布页日期2026-12-06，不应写成论文首发日。作者IBM Research出版页报告99个SME场景、8类资产、39个MCP工具、3种agent框架×6种LLM骨干，最佳完整集pass@1为80.8%；将可执行MCP算法工具替换为等价遥测文本RAG后，锂电RUL pass-all-3由5/5降至1/5（100%→20%）。数据集HF当前明确为单一test split、99 scenarios：rotating_aero 75、lithium_ion 24；5类任务分别39 Health、20 RUL、20 Fault、13 Safety/Policy、7 Cost-Benefit。场景文件CC BY 4.0；原始传感器数据不随包分发，分别沿用NASA C-MAPSS、NASA PCoE、CWRU、FEMTO、IMS、XJTU-SY、HUST、MFPT、Paderborn等上游许可。重要质量限制：61/99场景有known_issue，其中33条ground truth为泛化/占位范围，另有问题问句/数据集名不匹配、矛盾ground truth及电池重算错误；原论文结果按发布时全99场景评分。建议复现同时报告全量99与排除known_issue后的敏感性结果，且按任务类别/资产来源分层，不把99个专家场景误称为99条独立传感器记录。HF当前数据卡称完整MCP服务器与评测harness不包含在数据发布中；因此仅凭场景文件不能完整复现论文工具执行。Harbor v1.0.2 / revision 3，2026-11-07发布，123个任务（24电池场景各有explicit/operator两种措辞，另75个原始场景），内容hash前缀86a2a13…a210；123不等于123个独立场景。旧v1.0.0 / revision 1于2026-11-05发布，内容hash前缀53ec9d0…0c3f。D476为场景数据，不重复创建D编号；原始传感器数据许可不继承场景包CC BY 4.0。未下载1.95GB完整HF Parquet/Harbor包，未提取、清洗或计算本地SHA-256；数据卡报告viewer/Parquet行数与99场景数不同，不能把198/467等转换行数当作场景数。详见[本轮审计](updates/2026-12-14/1219-phmforge-release-audit/audit.md)与[一手来源](updates/2026-12-14/1219-phmforge-release-audit/sources.md)。
