# UOEMD-VAFCVS v2 × MFC² — 审计记录

日期：2026-12-09 09:17（Asia/Shanghai）  
登记：D249 / P238  

## 结论

纳入：新论文P238在公开的UOEMD-VAFCVS数据上完成了可核对的多模态AI实验；数据本身是旧数据的v2更新，不能误写成2026年11月新采集数据。

## 数据版本与来源

- 官方版本比较页：<https://data.mendeley.com/datasets/compare/msxs4vj48g>
- v1：2023-12-15，DOI <https://doi.org/10.17632/msxs4vj48g.1>
- v2：2026-02-09，DOI <https://doi.org/10.17632/msxs4vj48g.2>
- 许可：CC BY 4.0。
- 数据描述：8台D396 Marathon三相电机；三加速度计、麦克风及温度；恒速15/30/45/60 Hz及四种升降速profile；空载/负载；每文件10秒、42kHz、420,000采样点；CSV与MAT。
- MFC²论文报告使用128个数据文件、8类状态。注意128是文件数，不是128台电机或独立物理试验实体。

## 新论文与实际AI实验

- 论文：Chan et al., “Induction motor fault classification using multimodal fusion and contrastive learning”, Discover Electronics 3, 156 (2026)。
- DOI：<https://doi.org/10.1007/s44291-026-00309-5>
- 首次在线发表：2026-11-09（Springer页面明确日期）。
- 模型：MFC²；ResNet-18监督对比预训练，之后下游8类分类；STFT图像级多模态融合。
- 对照：1D-CNN原始时序、单模态STFT、特征级融合、图像级融合、直接监督训练。
- 最佳MFC²测试准确率84.31%；直接监督的图像级融合Set G为80.33%；每种配置独立训练10次，报告均值与标准差。

## 留出与泄漏审计

论文按原始recording分配split，而非先切窗再随机拆窗；Acc1与Acc2来自同一物理记录时共同分配，降低同源窗口跨集合泄漏。15Hz与60Hz恒速条件被完整留出为验证/测试速度；每类两条文件分别进入验证和测试（各含空载、负载），训练动态速度记录在相应边界裁剪1秒以降低与held-out速度重叠。切窗50% overlap。

限制：测试准确率的预测单位是窗口；同一台电机可能通过不同记录出现在训练和测试，因此不是leave-one-motor-out。两加速度计仍是同一原始记录的相关观测。不可将84.31%解释为跨电机、跨厂商或现场泛化。

## 复现

需要从Mendeley v2下载CSV/MAT，按论文记录级清单建立split，保留原始记录ID；再按论文窗口与边界裁剪规则生成样本。作者代码链接只作复现辅助，不作为数据或实验事实来源。论文报告PyTorch、RTX 4090、CUDA 12.6、BF16/TF32及ResNet-18结构；超参数在正文表格中给出。

## 本轮文件处理

没有下载原始CSV/MAT，未提取或再分发任何信号数据；因此不报告本地SHA-256。仅登记官方入口、数据版本、许可和实验协议。