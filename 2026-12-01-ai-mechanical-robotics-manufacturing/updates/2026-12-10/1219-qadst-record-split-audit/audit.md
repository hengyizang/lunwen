# P113 / QADST：记录级留出与数据可访问性复核

审计日期：2026-12-10（Asia/Shanghai）
对象：Chen et al., “Dynamic Self-Training for Rotating Machinery Fault Diagnosis with Limited Labels: Pseudo-Label Quality and Generalization to Held-Out Records”
DOI：10.3390/pr14233921
出版方首次上线：2026-12-03（MDPI页面明确日期；卷期标识为 Processes 2026, 14(23), 3921，不以卷期推断日期）
正式编号：既有 P113；本轮不新建编号。

## 结论
P113已有条目需要实质补充：论文不仅报告窗口分类，还明确采用整条采集记录留出，并对窗口随机切分作泄漏对照。Paderborn轴承子实验可由大学官方数据中心取得，许可为 CC BY-NC 4.0；齿轮箱子实验的准备信号仅由通讯作者按请求提供，不能称为公开数据。论文补充材料包含分析代码、记录分配、测试预测和伪标签选择记录，改善了可复核性，但没有使作者自采齿轮原始信号自动开放。

## 实验与规模单位
- 方法 QADST：共享1D-CNN编码器、softmax多类头及C个one-vs-rest sigmoid头；候选伪标签需唯一二元输出越阈值且与多类预测一致，再按类内置信、嵌入距离和相关性排序，每轮每类最多接纳10个。
- 轴承：8种状态，6203轴承；每个物理specimen十条记录，每条取前50个连续不重叠窗口；每类500窗口。原始振动64 kHz，每5点保留1点，等效12.8 kHz；窗口1024点。Paderborn官方库总计32个轴承损伤/健康specimens（26 damaged、6 healthy），四种工况；本论文只选其中8种状态/8个specimens，不能把本实验说成覆盖整个库。
- 齿轮箱：健康及C1/C2/C3三种裂纹深度；5个转速×2个负载；每个状态/工况记录50个1000点窗口、stride 1000，合计每类2000窗口。水平驱动端加速度5 kHz。
- 主要划分：70:30按采集记录分组；轴承每类10条记录中的2、5、10号记录留出（所有50个窗口整组留出）；齿轮箱留出三组速度-负载组合：300 rpm/4 N·m、900 rpm/2 N·m、1500 rpm/4 N·m，其余七组训练。每类350 train / 150 test。作者以float32信号行哈希确认train/test窗口互异。
- 对照的随机窗口划分将同一记录窗口拆进train和test，只用于展示乐观偏差，不应作为泛化结果引用。
- 每个标签预算使用10个paired seeds（101–110）；5%预算每类17个初始标注窗口。QADST 5%结果：轴承90.3±2.3% accuracy、齿轮37.6±3.6%；40%时轴承94.6±1.8%、齿轮34.7±2.8%。5%时FixMatch在轴承93.1%、齿轮40.5%，Mean Teacher齿轮40.7%，均高于QADST对应指标；不应把QADST表述为总体最优。
- 5%预算下伪标签接纳精度：轴承96.0%（1255/1307），覆盖4.9%；齿轮93.4%（483/517），覆盖3.9%。齿轮新增标签严重偏向健康/C3，C1/C2只接纳5个，且这两类在留出测试中最常漏检。这是比总体伪标签精度更重要的类别偏置证据。

## 可访问性、许可与复现
- Paderborn原始数据：大学官方KAt DataCenter可下载；CC BY-NC 4.0，非商业学术使用须署名引用；商业使用须联系作者。
- 齿轮箱准备信号：论文Data Availability Statement写明“available from the corresponding author upon request”，不属于匿名公开下载。
- 补充材料：论文页面提供Supplementary Materials，包含分析代码、record assignments、test predictions及pseudo-label selections；可用于检查划分与结果。训练实现可按正文结构/超参数重建，但补充材料应与作者数据访问许可分别处理。
- 可复现超参数：1D CNN两层卷积32/64通道、kernel 7/5、stride 2；512维展平后映射96维；AdamW，初始lr 0.001，weight decay 1e-4；每次fit 4 blocks×48 updates；QADST阈值0.90、每类每轮最多10条、consistency权重1。
- 论文页面为 CC BY；该论文许可不扩张Paderborn的NC限制，也不自动公开齿轮原始数据。

## 风险与解释边界
1. 轴承测试是同一组物理specimens的新记录，不是leave-one-bearing-out；因此不能宣称跨轴承个体泛化。
2. 齿轮测试是同一台架、未见速度-负载组合，不是跨设备/跨台架泛化。
3. 窗口是模型样本单位，物理轴承specimen和独立采集记录才是更高层实验单位；重复窗口和10个训练种子不是独立机器数量。
4. QADST在轴承上的准确率尚可，但并未超过FixMatch；齿轮四分类准确率约37.6%，仅高于随机25%有限幅度，且中间裂纹深度召回低。
5. 该研究是2026-12-03新论文，Paderborn原始数据是旧数据；不得把旧数据发布日期写成论文发布日期，也不得将论文发表误写成数据集新版本。

## 本轮处理
- 更新既有 P113 的实验协议、指标、数据来源和许可边界。
- 不新增数据集编号；不镜像齿轮数据；不下载/再分发Paderborn原始压缩包；未计算新SHA-256。
