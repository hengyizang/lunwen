# 2026-12-04 11:27（上海）四方向并行增量

本批新增 7 个核心数据条目（D182–D188）和 7 条研究记录（P176–P182）。选题与事实核验来自出版方全文、学术全文、Zenodo/Mendeley/Hugging Face 固定记录及机构页面；GitHub和本地资料只用于既往交付核重与本次写入。

## 新增与实质修正

- **D182/P176 风机载荷代理（机械）**：保存可直接复算的五涡轮test、四模型和标量器。论文validation有95.4198%行来自train共享SimulationCase；头条指标改用工况/布局独立的735行test，但它仍是同涡轮/控制器/FAST.Farm仿真。
- **D183/P177 生物混合肌环（机电一体化）**：完整保存5.35MB官方原始包。静态NN的sample ID移除后R²由.9346降至.7409；动态五轮中4轮测试文件参与固定scaler范围拟合，不解释为未见执行器泛化。
- **D184/P178 RoboProcessBench（机器人）**：保存57,892条完整QA和全部Qwen预测。episode/recording ID零交叉，但1,372个精确QA元组跨split，视觉为空的prompt-prior lookup覆盖95.20% Eval并达39.90%。
- **D185/P179 MotionDLO（机器人）**：实际远程审计10.81GB ZIP64并提取一组完整同步RGB/GT/mask及校准。54录制序列没有冻结held-out序列，论文的20时间戳/15步不当作独立trial。
- **D186/P180 钢表面缺陷不确定性基准（智能制造）**：v1.1新增group-aware五重划分和106 runs/109逐图记录；109套AP本地复算最大差1.11e-16。研究稿仍处于PLOS ONE in revision，未冒充VoR。
- **D187/P181 LiDAR几何指纹（机器人）**：官方339文件/3.667GB中仅285个唯一SHA/2.543GB。更重要的是释放Map2只有13,231原始/52,924增强样本，而论文写41,477/165,908；公开工件不能逐项复现论文Map2。
- **D188/P182 塔吊路径效率（机械）**：69个episode按5名参与者outer/inner LOSO；5s CatBoost仅比LevelMean MAE改善0.008464，Qwen直接预测更差。v2只新增README；官方ZIP含参与者姓名映射和绝对路径，本批禁止镜像，只交付去PII安全处理表与结果。

## 暂缓

- Weld bead虽有PointCNN 97.75%和机器人磨削实验，但110个公开PLY没有语义标签、处理后标签或训练代码，暂不升主清单。
- Distance-aware IRL CSV缺trajectory ID与冻结split，无法重建README的219/55轨迹拆分。
- IDA挑战需邮件注册且许可/永久公开入口不足。

`datasets_added.csv`、`papers_added.csv`、`candidate_review.csv`记录本批索引变化；各子目录保留版本、来源、许可、原始/代表数据、实验复核与校验和。
