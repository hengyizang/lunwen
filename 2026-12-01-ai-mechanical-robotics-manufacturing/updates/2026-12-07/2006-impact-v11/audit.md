# IMPACT v1.1 — 数据与实验审计

审计日期：2026-12-07（Asia/Shanghai）

## 收录结论

新增 D230 / P216。数据集版本 v1.1 于 2026-07 发布；论文 arXiv v1 首次公开于 2026-04-12。两者日期分开记录。论文当前项目页仍标注 ACM Multimedia 2026 Dataset Track under review；不宣称已正式录用。

## 数据来源与规模

- 官方项目页：https://diwen.ai/IMPACT/
- Hugging Face：https://huggingface.co/datasets/introvoyz042/IMPACT
- 论文：https://arxiv.org/abs/2604.10409
- 数据版本：IMPACT v1.1（2026-07）
- 数据许可：CC BY-NC-SA 4.0；基准代码 Apache-2.0；third_party 资产另按各自上游条款。
- 112 trials、13 participants、39.5 video hours；1个ego + 4个exo RGB-D视角。原论文记载两款角磨机配置，Model A 92条、Model B 20条。
- v1.1：560个TAS-B标注文件全部重新验证，117/560个RGB视频（20.9%）更新；相关任务资产和部分TAS-S边界重新生成。
- HF当前展示总量约201 GB；Quick-start sample约2.8 GiB。未下载完整包或样本，未在本仓库镜像视频/深度流。

## 可核对的AI实验

论文基准包含：
- 时间分割：LTContext、ASQuery、DiffAct、FACT；
- 跨视角：冻结 I3D、VideoMAE v2、MViTv2 特征，kNN检索/线性探针；
- 短期预测：AVT、ScalAnt、Qwen3-VL-8B；
- 长期预测：ScalAnt、AntGPT、PALM、Qwen3-VL-8B；
- 状态/程序推理：MS-TCN++、VideoMAE v2+Head、Gemini 3.1 Pro。

实验使用4×A100 40GB；多数任务评估所有五视角（560 streams），状态/推理使用front视角（112 videos）。例如 S1 上最佳 TAS-S F1@50 为71.52，而最佳 TAS-BL F1@50 为27.97；FACT 在跨配置S3显著下降。MViTv2跨视角分类Top-1在S1为54.10，但Global CV-TA R@1仅1.40，说明语义相似不等于同一操作实例的视角对齐。Qwen3-VL-8B短期动作预测 act recall 为4.86%，长期预测 AUED为0.827。

## 划分与泄漏审计

官方划分按完整 trial 分组，同一执行的所有视角/模态共同分配，防止跨视角泄漏：
- S1 IID；
- S2 held-out participants；
- S3 held-out grinder configuration；
- S4 exocentric-to-egocentric。
检索候选限制在测试分区；forecasting实例在split之后生成，以避免观察片段与预测目标泄漏。注意：S1仅IID，跨人员/配置泛化应看S2/S3；S3只有20条Model B配置，外推样本量有限。每位参与者有重复装配/拆卸录制，同一人的多条trial在S1可跨集，但S2专门按参与者留出。

## 许可与复现边界

数据集资产和文档为 CC BY-NC-SA 4.0，不能用于商业再分发；代码 Apache-2.0；第三方方法/素材遵循上游许可。官方v1.1页面提供MANIFEST.tsv、SHA256SUMS、VERIFICATION.tsv及下载/校验脚本。因完整数据约201GB、quick-start样本约2.8GiB，本轮未提取或镜像子集；保留官方入口与校验说明。论文补充材料含超参数/训练命令，基准代码公开。项目页仍显示 under review，会议录用状态待官方更新。

## 本轮变更

- 新增 D230：IMPACT v1.1。
- 新增 P216：IMPACT 论文，首次公开日期取 arXiv v1 2026-04-12，不用会议预定日期或未来卷期代替。
- 没有改写既有条目；未把此前D111的材料发现Protocol或其它已有数据重复登记。
