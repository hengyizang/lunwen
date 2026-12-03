# AI × 智能制造独立增量核验（2026-12-04 02:45 上海）

## 结论

- **建议直接纳入 1 组历史高质量漏收（D + P）**：FactoryNet v4 / *FactoryNet: A Large-Scale Dataset toward Industrial Time-Series Foundation Models* v5。它不是本轮时窗后的新发，必须标为“2026-03创建、2026-10实质扩充/论文v5、2026-12回补”，不能冒充12月新数据。
- **本轮优先时窗后无满足全部门槛的新发智能制造条目**。MPW-AD虽是近期公开、CC BY 4.0且数据结构完整，但配套论文仍是匿名“manuscript in preparation”，公开页没有可核验模型结果，故暂缓。
- FactoryNet 的核心价值不在“高分”，而在真实负结果与跨域边界：S-E-F-C角色选择可使同一MLP在voraus-AD上从61.3到94.8 AUROC；但未校准sim→real故障检测全部置信区间包含0.5，跨真实机器人也接近机会水平。

候选只由 arXiv v5全文、作者/机构Hugging Face数据页及固定提交发现；候选成立后才对本地核心清单核重。`FactoryNet`、`2605.09081`均未命中主清单、论文表、阅读笔记或既有更新报告。

## 建议纳入：FactoryNet v4 / 论文v5

### 一手入口与时间

- 论文：https://arxiv.org/abs/2605.09081
- v5全文：https://arxiv.org/html/2605.09081v5
- 数据：https://huggingface.co/datasets/Forgis/FactoryNet
- 固定数据提交：https://huggingface.co/datasets/Forgis/FactoryNet/commit/3bea3cfc10545d898604f93170108576fd46d518
- arXiv v1：2026-05-09 17:45:36 UTC；v5：2026-10-08 21:18:53 UTC。
- 数据仓创建：2026-03-03 17:48:12 UTC；当前固定revision `3bea3cfc10545d898604f93170108576fd46d518`，最后修改2026-10-08 21:23:10 UTC。
- DOI：`10.48550/arXiv.2605.09081`（arXiv/DataCite DOI）；无独立出版商论文DOI。ICML 2026两个workshop接收不应反推为另一首次公开日。

### 当前数据规模、单位与版本差异

- FactoryNet v4 headline：**56,591个端到端task execution episodes**、**113M logged timesteps**、7种embodiment、4种任务、27类异常。
- v5 datasheet细分：
  - 作者真实实验室：UR3 8,863 episodes；KUKA KR10 1,799；合计10,662。
  - 公开源重整：voraus-AD 2,122；AURSAD 2,045；UMich CNC 18；合计4,185。
  - Isaac Sim五种机械臂：41,744 synthetic episodes。
  - 三者相加正好56,591。另有1,553个real counterfactual pairs作为附加验证工件；不要把它们随意加成新的headline episode总数。
- 当前官方API：`usedStorage=26,215,447,506 bytes`，6,668个sibling路径；其中120个Parquet、4,232个CSV、1,155个JSON、1,156个Markdown、3个TXT和1个JSONL。数据卡称核心`data/`为13.7GB Parquet，其余空间含配对sim-to-real工件与版本/存储开销；两者不可混写。
- HF viewer只有技术`train` split并显示40.6M行，这不是论文113M全部时步的冻结评测split，也不是所有source的样本数。
- v1论文只有51M datapoints/约23k executions/6 embodiments；v5扩为113M/56,591/7 embodiments。结果与规模必须绑定v5，不能用v1 HTML或旧摘要解释当前数据。

### 许可与访问

- 数据卡整体标识为 `per-subset` / API `license:other`，不是统一MIT。
- 作者新采UR3/KR10与synthetic数据：MIT。
- voraus-AD：CC BY-NC-SA 4.0。
- AURSAD：CC BY 4.0。
- UMich CNC：沿用源条款，数据卡没有把它提升为统一宽松许可。
- 因混合许可，本轮只保存官方API元数据快照与派生库存，不复制26.2GB主体或UMich小文件；不能使用匿名镜像`FactoryNet4/factorynet`的错误`MIT`顶层标签替代作者仓的逐子集条款。

### 可核对AI实验

#### 1. voraus-AD异常检测与S-E-F-C角色消融

- 官方协议：948个healthy episodes训练，1,174个labelled episodes测试（419 healthy、755 anomalous），12个fault categories。
- 模型：三层MLP（512/256/128，ReLU），Adam，batch 4096，最多500 epochs，patience 30；输入/预测角色组合做5 seeds，随机通道基线做10 draws。
- 固定架构只改变角色：
  - Setpoint→torque-sensor Feedback，18→6：**94.8 ± 0.3 mean AUROC**；
  - Feedback+Context→Effort：89.5 ± 0.7；
  - Setpoint→Effort：82.8 ± 0.6；
  - Setpoint→position/velocity Feedback：61.3 ± 0.2。
- 强established baseline MVT-Flow为93.6。结果说明角色选择比通道总量重要，但只在一个benchmark/一个架构族验证，不能宣称所有机器都遵循同一排序。

#### 2. sim→real phase与故障迁移

- 模型：MiniRocket固定卷积核变换 + ridge classifier；任务为阶段识别和二元故障检测，报告shuffled-label null与bootstrap interval。
- 无真实phase标签的simulation模型达到真实ceiling的76%（UR3）/67%（KR10）；pool全部session后为68%/66%。真实robot→另一真实robot更差。
- **关键负结果**：未校准sim→real故障AUROC的每个95%区间都包含0.5；例如多sim臂→真实UR3为0.583 [0.487, 0.685]，同臂sim UR3→真实UR3为0.491 [0.388, 0.597]。
- 单一UR3 payload故障校准案例把motor-current AUROC从0.61升到0.91–0.98，tracking-error在加入logger timing模型后为0.76–0.79；但它使用该真实故障校准且不能迁移到KR10，只是case study。

### split、实验单位与泄漏/混杂风险

- voraus-AD实验使用其官方episode级训练/测试协议，优于随机time-row拆分；不过公开viewer的`train`不能用来重建这个实验split，需按源数据和官方manifest处理。
- sim→real与real→real测试刻意限制在单session，因为recording program、day和speed override能预测fault label；这避免跨session confound直接进入同一测试，但把证据限制为session内泛化。
- KR10四种fault中只有两种没有speed confound；speed alone在目标session上AUROC 0.73/0.78，fault 10达到0.96。因此部分高分不能解释为纯故障物理信号。
- UR3与KR10的task program、cycle time、pick-to-place distance及阶段速度同时不同，cross-robot失败不能分离manufacturer、任务程序与节奏三种效应。
- UR5/UR10/UR30只有仿真；“7 embodiments”不等于7台真实机器。
- within-session ceiling的样本是同一recording session内episode halves，不是独立工厂、日期或部署域；论文已经披露这一边界，核心清单应保留。
- 当前数据仓没有面向整个56,591 episode corpus的冻结统一train/val/test；不同论文实验各有自己的源/episode/session协议。随机按time row或重叠窗口切分会产生严重邻接泄漏。

### 可复现性

- 优点：固定公开数据revision、S-E-F-C列映射、per-source适配器、模型超参数、5 seeds、bootstrap及逐session结果均公开；voraus-AD主结果绑定官方split。
- 缺口：数据卡无全corpus统一split；raw作者记录只在请求时提供，公开的是S-E-F-C Parquet；current HF tree没有语义tag对象，仅以固定commit锁定；真实transfer测试集小且受session/confound限制。
- 建议主清单：新增D（FactoryNet v4）与P（论文v5），把v1/v5规模、作者真实/公开重整/synthetic三类来源、逐子集许可、`data/` 13.7GB与仓库26.215GB分别记录。

## 暂缓：MPW-AD / MPF-AD

- 数据：https://huggingface.co/datasets/vpan1226/MPW-AD
- 549个真实焊缝深度scan、541 anomalous；五种确定性photometric rendering；714/153/153 normal patches + 541 anomalous test；7.92GB，CC BY 4.0，gated但公开可申请。
- 泄漏警告：714个train_good patch来自异常source scans的clean regions；如果同一source scan或邻近region同时贡献test anomaly/patch，需source-scan级manifest才能排除近邻泄漏。
- 暂缓原因：配套`MPF-AD`仍是匿名`manuscript in preparation`，公开数据卡没有模型成绩、运行日志或可核对结果表；“兼容PointAD/M3DM等”不等于已实际执行AI实验。不满足主清单的实际AI评估门槛。

## 本轮时窗结论

以12月新arXiv、Zenodo与HF工业/制造数据页为入口复查，未发现上海2026-12-04 01:45以后首次公开或实质更新且同时满足“公开原始数据+版本许可+实际AI实验+可核split”的智能制造候选。FactoryNet是2026-10完成v4/v5实质扩充的高质量历史漏收，纳入时必须如实标旧。
