# Fracture-Bench — audit

审计日期：2026-12-21（Asia/Shanghai）
分类：AI × 机械 / 断裂力学 / 相场断裂代理模型
状态：纳入主清单；不分发原始大文件

## 新研究（与旧数据分开）

- Meenu Krishnan U., Maryam Hakimzadeh, Indrashish Saha, Meer Mehran Rashid, Lori Graham-Brady, Somdatta Goswami.
- *Fracture-Bench: A Controlled Benchmark Suite for Machine Learning Surrogates in Phase-Field Fracture Mechanics*.
- arXiv:2611.03473 v1，首次提交 2026-11-02。arXiv 页面标注期刊 Engineering Fracture Mechanics；本审计不把期刊未来卷期当作首次发表日，也不声称已核实正式期刊版本。
- DOI：10.48550/arXiv.2611.03473。

## 实际AI实验

同一数据集/任务上比较 FNO、DeepONet、Latent DeepONet、UNet、conditional DDPM（cDDPM），报告测试误差、训练时间、推理时间、参数量，并检查时间插值与裂纹局部化。

### Dataset 1：超弹性板中心孔、多裂纹时空演化
- 1,000个独立边界载荷实现；每个44个载荷步；位移场与双通道向量相场，128×128网格。
- 2D有限变形Neo-Hookean；非均匀双轴边界位移由随机场生成。
- 训练/测试文件：JHU V2分别标注900/100个边界条件实现；但同一JHU V2页面的较早 `simulation_results.zip` 文件说明写的是100 distinct realizations（41.6 GB），与后续标准化train/test NPZ的1,000实现口径不完全一致。保留两种官方文件描述，不把旧ZIP的100条误作NPZ总量，也不假定两者逐条映射已完全核实。
- FNO与Latent DeepONet报告最低测试MSE量级约10^-6；FNO达到阈值速度更快。
- 22步训练、44步评估的时间插值：FNO MSE约6.1e-5→1.3e-4；Latent DeepONet约1.1e-6→2.1e-6。

### Dataset 2：含双圆形夹杂的功能梯度板
- 4,000个PF-CZM模拟；4种夹杂刚度配置×1,000个初始裂纹位置；每个31载荷步；128×256网格。
- 训练/测试：每种配置900/100，共3,600/400。
- cDDPM测试MSE 0.45×10^-4；UNet 2.93×10^-4，推理时间约5.9 ms；cDDPM约706 s/样本。UNet训练约0.87 h。
- 模型排序随任务变化；没有一个架构在两个任务均最佳。

## 数据来源、版本、许可

### Dataset 1（旧数据）
- JHU Research Data Repository DOI：10.7281/T1XFF19O，V2。
- 版本/发布日期：V2文件于2025-04-24公开；原始模拟结果归档文件于2025-01-29公开。
- train.npz：900个边界条件实现，19.3 GB；test.npz：100个实现，2.1 GB。
- 原始 simulation_results.zip：41.6 GB，描述为100个实现的有限元结果与节点坐标；与后续标准化900/100学习文件不是同一文件口径。
- inputs.zip：1.0 MB。
- 数据许可：CC BY 4.0。关联生成代码另为GPL-3.0，勿将代码许可误作数据许可。

### Dataset 2（旧数据）
- JHU Research Data Repository DOI：10.7281/T1RZFI3I，V1。
- 发布日期：2025-11-03。
- train_test_data.zip：39.7 GB；每个case有train_case{n}.npz 900样本和test_case{n}.npz 100样本；每个NPZ含128×256网格位移与相场张量。
- 数据许可：CC BY 4.0；生成/处理脚本另为MIT。
- 两个数据集均由Johns Hopkins Research Data Repository托管，论文称公开可下载。

## 划分与泄漏审计

- Dataset 2按四种夹杂配置分别900/100，所有架构使用同一划分；四种配置复用同一组1,000个初始裂纹候选位置。论文没有在正文明确说明四个case的train/test seed ID是否完全对齐，因此跨配置评估前应核查NPZ清单，排除同一裂纹位置跨train/test配置出现的相关性。近邻裂纹尖端可相距小于一个网格单元，却产生不同裂纹路径。应按初始裂纹种子/配置审计近邻相关性，并额外报告留一配置泛化；作者明确说明随机划分主要测试密集低维输入域内插值，不等同于新配置泛化。
- Dataset 1以独立随机边界场实现为单位，不能把44个载荷步或网格点当独立样本。论文展示时间插值时明确保留未见中间载荷步。
- 重要测试集使用风险：Dataset 1训练过程按测试误差阈值/最低测试误差延续训练；Dataset 2明确保留最低测试误差checkpoint，且无独立validation set。故论文报告的test error存在测试集参与模型选择的乐观偏差，不应视为完全未触碰的最终盲测成绩。复现应从train再划validation，冻结模型后只评test。
- 模拟数据不是实验室/实物疲劳数据；不应将其泛化结论直接等同于真实材料、三维或循环疲劳断裂。

## 可复现性与交付边界

- 论文公开训练/评估代码与交互式held-out dashboard；报告模型架构、共同数据划分、网格、指标、训练/推理时间及参数量。
- Dataset 1数据代码环境资料列出FEniCS 2019.2.0.13.dev0、Python 3.8.10、NumPy 1.24.4、SciPy 1.10.1、Gmsh 4.13.1、MATLAB R2024a/Chebfun 5.7.0；Dataset 2生成/处理脚本资料列Python 3.9及NumPy 1.26.4、Matplotlib 3.9.4、SciPy 1.13.1。
- 本轮未下载原始二进制：核心训练数据包约19.3GB、2.1GB、39.7GB；未提取、清洗、镜像或计算本地SHA-256。JHU页面提供的MD5仅是服务器元数据，不能冒充本地SHA-256。
- 由于没有实际提取合法可再分发的轻量原始子集，本轮仅保留官方入口，不声称已制作数据镜像。

## 收录决定

纳入主清单：这是2026-11-02首次公开的新AI基准论文，提供可核对的模型对比和明确公开数据入口/CC BY 4.0数据许可。数据本身是2025年发布的既有模拟资源，必须与2026年论文日期分开。将其标为“模拟数据基准；测试集参与模型选择风险”，不将结果描述为实物实验验证。
