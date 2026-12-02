# 2026-12-02 19:48（上海）AI × 智能制造增量

本批新增一个数据集—论文组合：**FORinFPRO-HIMD + MouldIt**。选题和事实只来自 arXiv 全文、Zenodo 官方记录及其文件预览；GitHub 只用于核重与交付。

- 数据：奥格斯堡大学混合注塑单个真实周期，机器信号、压力、温度、超声等多模态；Zenodo v1，2026-06-18 发布、2026-07-30 修改，CC BY 4.0。
- AI：MouldIt 是卷积—注意力时序 VAE，进行已知类分类与未知故障检测，并与 kNN、逻辑回归、随机森林、PCA 和 accept-all 基线比较。
- 划分：九档规模（50–16,000）；每档按类平衡后 60/20/20 训练/验证/测试；未知检测逐个留出故障模式，三随机种子。
- 关键限制：所有合成周期来自**同一个真实周期、一个零件、一个材料**；故障幅度是建模选择，并非真实故障校准。论文还承认在 1,000 周期的一条种子上选择权重、且这些折进入最终 sweep，属于轻度选择偏差。

`mouldit/representative_pt_10_rows.csv` 是从 Zenodo 官方 CSV 预览提取的前 10 行压力—温度代表性子集；完整原件仍从官方入口下载。原件大小及 MD5 使用 Zenodo 提供值，未冒充本地独立复算。

## 文件

- `datasets_added.csv` / `papers_added.csv`：可直接并入核心索引的 D56 / P54。
- `mouldit/source_manifest.csv`：来源、日期、许可和文件级元数据。
- `mouldit/official_file_inventory.csv`：三份官方 CSV 的大小与 Zenodo MD5。
- `mouldit/model_results.csv`：模型、任务和量化结果。
- `mouldit/split_leakage_audit.csv`：留出策略、泄漏/外推风险。
- `candidate_review.csv`：同轮检索候选与处置。

