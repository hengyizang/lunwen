# P265 — LSTM–TOPSIS智能制造预测性维护审计（2026-12-12 19:19 Asia/Shanghai）

## 收录决定
新增论文 P265。未新增原始数据集编号：研究使用的NASA C-MAPSS FD001、CWRU Bearing Fault和CNC Mill Tool Wear均为既有公开数据源，但本仓库当前未找到与这三者逐一对应的规范原始数据条目；本轮不将三个异质源合并伪造为一个数据集，也不将Zenodo代码包误标为原始数据。来源、版本与许可分别保留在本审计中。

## 论文身份、日期与许可
- Md Mohsin Uddin Fahim、Amit J. Lopes, “A deep learning and TOPSIS framework for predictive maintenance scheduling in smart manufacturing: an Industry 4.0 approach”.
- The International Journal of Advanced Manufacturing Technology，Original Article，Open Access。
- DOI：10.1007/s00170-026-19478-4。
- 出版方Version of Record与首次在线发表均为2026-11-17；收到2026-08-01，接受2026-10-30。不得把卷期年份误作其他发布日期。
- 论文许可：CC BY-NC-ND 4.0（出版方rights声明）。不得将论文改编内容作为CC BY数据分发。
- 配套软件/分析包：Fahim & Lopes, Zenodo DOI 10.5281/zenodo.23604927，v1，2026-10-23，1.4 MB，CC BY 4.0；官方文件名LSTM TOPSIS.zip，页面MD5 a7dec1b71b87f2c58c889c759dfa8c15。本轮确认官方页面和下载入口，但未实际下载、解压或计算本地SHA-256。

## 真实AI/决策实验
核心流程为堆叠LSTM预测RUL，再由TOPSIS整合RUL、失败概率及运维优先级指标生成维护排序；BiLSTM、GRU用于架构消融。五个随机种子，LSTM/BiLSTM/GRU在C-MAPSS FD001上的RMSE分别15.369±0.589、15.634±0.478、15.538±0.940 cycles，R²分别0.863、0.858、0.860；Wilcoxon配对检验未发现架构间显著差异。单seed LSTM训练约8–12分钟/CPU core，100台发动机全队列推理约99ms，TOPSIS小于0.1ms。
- C-MAPSS FD001：100台训练发动机、20,631 cycles；另有100台截断测试发动机及每台RUL ground truth。21个传感器通道。按发动机单位分开train/test；训练窗口17,731。测试集25台RUL≤30 cycles。调度AUPRC 0.9923，SER 3.70×；Critical+High覆盖全部25台failure-proximate engines，同时目标约27% fleet。
- CWRU：0.007-inch故障直径、0 HP、1,797 RPM、12kHz drive-end信号；Normal/Inner Race/Outer Race/Ball Fault四状态。10个特征由1,024点窗口、50% overlap提取。论文报告178个测试窗口，五seed准确率100%、F1=1.0、AUC=1.0；TOPSIS AUPRC=1.000、SER=1.68×，severity rank Spearman ρ=0.803。论文称所有数据先按engine/experiment级分割再归一化，但没有在正文给出CWRU原始record ID与固定split manifest；178个窗口仍是窗口单位，不是178个独立轴承。单一转速/负载、固定故障尺寸、极高故障比例和完美结果都要求谨慎，不能当作跨轴承/跨负载泛化证据。
- CNC Mill Tool Wear：18项铣削实验，三种进给率×三种夹紧压力，蜡工件；44个保留通道，100ms采样，25,286 rows；磨损/未磨损标签由实验后目视检查赋予。样本不足以做统计调度评估，论文仅定性展示，不报告量化基准性能。

## 原始数据、日期、版本与许可
1. NASA C-MAPSS FD001：NASA Ames Prognostics Data Repository提供官方Turbofan Engine Degradation Simulation数据ZIP，四个FD子集。该研究使用FD001。NASA官方页面说明来源为NASA Ames PCoE并要求引用原始数据贡献者；NASA Open Data Portal对部分相关条目显示“License not specified”。因此本记录标为公开可访问、正式数据许可未明确，不镜像、不重新许可。原始数据远早于2026论文；本论文首次在线日不等于数据首发日。
2. CWRU Bearing Data Center：作者使用官方0HP drive-end 12kHz seeded-fault数据。机构下载页公开，但该研究未给数据版本/record-level manifest；本轮未核实独立再分发许可，故仅保留官方入口，不镜像。
3. CNC Mill Tool Wear：SMART Lab, University of Michigan数据，论文引用Kaggle公开入口；研究仅18个experiment units。论文未声明独立数据版本/固定snapshot或独立许可文本，保留原入口，不镜像。
4. 软件复现工件：Zenodo v1，2026-10-23，CC BY 4.0，1.4 MB；与原始传感数据分开，不将其视为原始数据集。

## 数据泄漏与有效性风险
- C-MAPSS：按100个训练发动机与100个测试发动机划分，单位隔离是本论文最可信的独立评估部分；仍只有FD001单一操作条件，不能声称跨FD子集/跨工况泛化。RUL截断标签与窗口构造需按发动机重现。
- CWRU：论文称先按experiment-level split，但未提供可复核的record ID manifest。窗口重叠50%，必须先按原始record/物理轴承分组再切窗；178 test windows不能按独立设备数解读。100%结果尤其需要独立record清单复验。
- CNC：18个实验是标签单位，不能将25,286个采样行随机拆分后视为独立样本；作者也承认不足以作统计调度评估。
- TOPSIS有三个criteria（criticality/cost/downtime）来自合成分布，而非真实工厂测量；权重由7位专家三轮Delphi确定。噪声注入是模拟鲁棒性，不是现场传感器验证。
- 作者明确将真实工厂单资产试点列为未来工作；尚无现场部署验证。

## 本轮边界
- 未下载Zenodo ZIP或NASA/CWRU/Kaggle原始数据；未提取/清洗任何子集；未计算SHA-256。
- 未新建D编号；只新增P265并保留三个原始数据官方入口与各自许可状态。
- 本次GitHub更新仅为索引和审计文档交付，不把仓库用作选题或事实来源。
