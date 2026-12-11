# 2026-12-11 08:19 — TacVerse + TouchWAM 增量审计

## 结论

本批新增 P251 / D464（TacVerse：7种视觉触觉传感器跨传感器基准）及 P252 / D465–D468（TouchWAM：四个许可各自独立的公开数据子集）。本批只依据论文、作者项目页、出版方和数据托管页选题；仓库仅用于编号核重与交付。

## P251 / D464 — TacVerse

- 论文：Lan Wei et al., *TacVerse: A Multisensor Dataset and Benchmark for Cross-Sensor Vision-Based Tactile Perception*。
- 首次公开：arXiv:2606.25877 v1，2026-06-24；出版方 Wiley Early View 首次发表 2026-09-25；DOI 10.1002/adrr.70169。两日期分别保留。
- 数据：106,800 tactile images、7种VBTS；shape 30,094、grating 40,509、force 36,197。Mendeley/论文未用于该资源；官方数据入口为 HF Lan-2025/Tactile，24.7 GB，CC BY 4.0。访问需要登录并同意共享联系信息。HF页未显示固定revision/语义版本，故当前数据版本仍待冻结。
- 传感器：GelSightNoMarker 16,917；GelSightMarker 15,487；MagicGripper 16,892；MagicTac 12,496；TacTip 11,000；ViTac 11,000；ViTacTip 23,008。
- AI实验：9-way shape classification、30-way grating classification、三轴力回归；within-sensor、zero-shot cross-sensor、few-shot adaptation；比较ResNet-18、随机/ ImageNet/MAE初始化ViT。Grating从GelSightMarker迁移至MagicGripper仅0.054 accuracy、ViTacTip 0.041；force从GelSightNoMarker迁移至MagicGripper R²=-6.046、ViTacTip R²=-9.058；MAE在多项force regression结果中优于其他初始化。项目页提供训练/评测脚本和固定split说明。
- 泄漏/外推：跨传感器源/目标按sensor隔离是关键单位；同一压入事件可能有连续近邻帧，不能随机按图像拆分。论文主表显示某些跨传感器任务接近机会水平；不能把within-sensor高准确率写成跨传感器通用能力。当前研究使用受控实验台，不等于真实操作泛化。
- 原始数据：HF 24.7GB，CC BY 4.0，但gated contact-info consent；本轮未下载，未镜像，未计算SHA-256。

## P252 / D465–D468 — TouchWAM

- 论文：Jianyi Zhou et al., *TouchWAM: Unification Unlocks Scale for Tactile Dexterous World Action Models*，arXiv:2612.09653 v1，首次提交2026-12-06；arXiv DOI 10.48550/arXiv.2612.09653（arXiv页说明DataCite注册pending）。不将模型数据源发布日期与论文首发混为一谈。
- 方法：跨本体统一触觉latent（触觉图像/形变图/力信号）、统一hand slots、统一arm frame；TouchAnything-v2从无触觉的人类第一视角视频估计接触；视频-动作扩散世界模型预测未来视频、动作、触觉latent，tactile reflex在线纠正并提前重规划。
- 实验：8,048h统一预训练语料；HandsOn Core-50 43.0% vs 29.1%，Bench2Dex 69.3% vs 65.4%，UniVTAC 93.0% vs 90.3%，DexJoCo 80.4% vs 65.3%；10项真实任务平均成功率60.1% vs 45.8%。这些是真实论文报告结果，本批未独立复跑。
- 数据规模边界：论文总训练语料8,048h，不等于全部已公开。公开首批报道约1,106h；论文分解显示4,500h egocentric视频由TouchAnything-v2估计触觉、529h measured touch、3,425h robot actions；不得把estimated touch标为真实触觉测量。论文说明29个异构数据源。
- 已核实四个公开HF数据仓库的固定commit快照与许可/字节量：
  - D465 TouchWAM-DexMulti：commit bfdbb2cda17866a1b42172b81c0d9c88e902c383；CC BY 4.0；1,218,406,309 bytes。
  - D466 TouchWAM-HumanoidEveryday：commit fad70e5c729c9cba1e565211e823916e74f6a98c；Apache-2.0；8,529,681,514 bytes。
  - D467 TouchWAM-SharpaDex：commit b89a1996c25588e1a24b647a59ff775f38e7fc3b；CC BY-NC 4.0；415,046,572,192 bytes。
  - D468 TouchWAM-RoCo：commit 3a0517feeadb342f59c771edc5fc989a2ef043fd；CC BY 4.0；335,521,057,881 bytes。
- 上述数据集分许可记录，不把SharpaDex NC许可误写成可商业使用。四仓库可见数据合计约760.3GB（按Hub索引byte字段求和）；这是当前四仓库快照合计，不等于论文8,048h，也不声称覆盖全部首批1,106h。逐仓库episode总数/时长未从本轮可核验元数据得到，故不猜测。
- 主要风险：estimated tactile占比高，TouchAnything-v2估计标签的质量与贡献需与真实测量触觉分开；不同本体关节符号、槽位、坐标系与单位必须按论文统一映射。跨数据源划分应按原始source/episode/session/物体/场景分组，防止同一源数据变体跨split。
- 本轮未下载四个大仓库数据文件，未提取/清洗子集，未计算SHA-256；保留官方入口。模型与代码另按作者项目资源链接核查。

## 未收录候选

### CADAgentBench
arXiv:2612.06015 v1，2026-12-03首次公开；200个公开任务、601个验证环境中401个隐藏；11个LLM agents，最强整体75.0%。任务包含机械图纸重建和结构设计优化，使用CAD/FEA交互沙盒及隔离规则验证器。研究价值高，但本轮未核实公开任务包、代码的可访问固定版本和明确数据许可（外部报道指出项目页当时标为coming soon），故不入主清单。论文称公开200任务，不代表二进制工件已实际可下载或可再分发。

### 6-DoF BioIn-Tacto uneven-surface dataset
Mendeley v2，DOI 10.17632/yctpcddnm7.2，2026-09-24；CC BY 4.0；12种纹理×25次探索episode=300 episodes，CSV/ROS bags/STL及预处理脚本，Lite6 6-DoF + BioIn-Tacto MARG/barometer。数据论文没有自身可核对的AI训练/测试结果，因此不单独进入主清单；可作为未来与旧4-DoF数据配对的跨本体研究原料。

### Rotating machinery few-shot DRL
Scientific Reports online 2026-11-25，DOI 10.1038/s41598-026-82087-4；论文已公开AI方法，但本轮未确认可下载原始数据的公开入口/许可与固定split，因此不收录。

## 本轮覆盖
- 机械：CADAgentBench候选，尚缺数据工件/许可。
- 机器人：TouchWAM及TacVerse触觉跨传感器基准。
- 机电一体化：TouchWAM的多传感器/多本体触觉力融合。
- 智能制造：本轮未发现满足“可访问原始生产数据+可核对AI实验+明确许可”的新条目，不强行归类。
