# 2026-12-12 04:19 上海时间｜增量筛选与准入审计

## 结论
本轮没有新增正式P/D编号，也没有修改核心CSV。两项近期研究具备真实AI实验，但其原始实验数据没有公开下载许可/入口，故不满足用户主清单的开放原始数据准入条件。另对DaP/SharpaDex进行官方来源复核，确认其已登记为P246/D460，不重复新增。

## 候选A：Adaptive in-position compensation process for ultra-precision CNC machine tools based on PINN
- 出版方：Scientific Reports，首次在线2026-12-11；DOI 10.1038/s41598-026-83344-2。
- 模型/任务：PINN预测金刚石切削力；对照GPR、传统NN、Naive Bayes。
- 结果：相对传统NN，Fx、Fy的RMSE分别降低约49.4%、9.1%；R²分别0.5982、0.3905；训练约10,000迭代收敛。
- 数据：出版方未给开放原始数据包；需向通讯作者合理申请。文章许可CC BY-NC-ND 4.0，不应据此推定数据可再分发。
- 准入结论：仅候选，不进入主清单。论文早期在线日期为12月11日，不使用卷期/未来排期替代首发日期。
- 复现风险：公开摘要未足以确认按独立加工批次/工件留出；需全文进一步核实切分单位。

## 候选B：Multi-objective optimisation and explainable machine learning for ... biodiesel common-rail direct-injection engine
- 出版方：Scientific Reports，首次在线2026-12-10；DOI 10.1038/s41598-026-83534-y。
- 实验规模：108个因素组合（单缸CRDI发动机，燃料混合比例、CeO₂剂量、轨压、负载）；每个条件仅测量一次。
- 模型：XGBoost、CatBoost、TabPFN；SHAP；NSGA-II + TOPSIS。
- 结果：五折CV R²约0.988–0.996；XGBoost对六响应平均R²约0.992。严格留出400 bar压力水平时，XGBoost对HC/NOx/烟度R²仅0.48/0.61/0.82，显示随机五折主要测量已见因素网格内插值。优化所得折中点尚未上机验证。
- 数据：Data Availability为向通讯作者合理申请；文章CC BY 4.0不等于原始数据公开。
- 准入结论：仅候选，不进入主清单。
- 复现风险：每个条件单次测量，无法估计run-to-run变异；五折随机切分共享邻近因子水平，不能声称外推泛化。

## 已有条目复核：Dataset as Policy / SharpaDex
- 新论文arXiv 2612.14378首次公开2026-12-09，真实机器人50次试验：DaP 80%、RAX 18%、在同数据微调的π0.5为0%；八阶段未见任务8/10。
- 论文使用既有SharpaDex v1.0，未产生新数据集版本。作者官方项目页确认211,647 contact snippets；官方HF卡确认28,993 episodes、32,396,172 frames、约300小时、59任务、495 seasons、30 FPS、6路同步视觉/触觉流。
- 官方许可CC BY-NC 4.0；LeRobot v3.0与v2.1是同一批演示的双格式导出，不能重复计数。
- 仓库已存在P246/D460，且已有按495 collection seasons/episode分组的泄漏风险说明。本轮仅复核，不新增或改写。

## 执行边界
本轮未下载原始二进制数据，未提取/清洗子集，未计算SHA-256；没有调用到可验证的Exa专用接口，也未实际启动独立子智能体。没有将网页检索冒充Exa或多智能体执行。
