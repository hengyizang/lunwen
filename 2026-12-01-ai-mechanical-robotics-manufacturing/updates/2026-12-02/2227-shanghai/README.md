# 2026-12-02 22:27（上海）AI × 机器人增量：ME-AD

本批新增 **D58 / P56**。ME-AD 由 Mitsubishi Electric Research Laboratories、三菱电机与帕多瓦大学作者公开，是一台 6-DoF Mitsubishi RV-7FM-D1-S15 机械臂在关节 3 减速器移除润滑脂后，执行循环拾放直至实际机械故障的连续数据。

- 数据：Zenodo v1，2026-06-23；单一 ZIP 10.8 GB，官方解压口径约 10 GB。
- 规模：约 17,000 个拾放循环、3 个运动族、7 个预设异常检测任务；24 路关节变量（6×位置/速度/加速度/力矩），约 280 Hz。
- 许可：CC BY-SA 4.0；ZIP 平台 MD5 为 `c74dedb954931034d1870db8cd13e33b`。
- AI 实验：每关节 GPR 逆动力学 + uncertainty-aware UACE/aUACE，比较 RBF、参数/半参数核以及 RBD、MVT-Flow、LSTM-VAE、Isolation Forest、One-Class SVM 等。论文在 ME-AD 与 voraus-AD 上做异常检测和跨运动条件迁移。
- 日期纠偏：论文 online-first / ePub 为 2026-10-30；卷 104 页面标示 2027-04，后者不是首次公开日期。

## 复现与泄漏边界

官方包内给出原始 CSV、清洗 PKL、低通版本、处理脚本以及 7 组 train/healthy/faulty 任务。约 17,000 个循环来自 **同一台机器人、同一种故障、同一次连续 run-to-failure**，不能计作 17,000 次独立物理试验。跨运动轨迹/速度留出比随机循环划分更严格；任何自行重划分都应按时间块、运动族和退化阶段成组，禁止相邻循环跨训练/测试。RUL 研究还应使用严格时间前推，且需要另一台机器人或另一条失效寿命做外部验证。

## 数据重分发范围

Zenodo 仅提供一个 10.8 GB 单体 ZIP，网页预览明确显示文件过多而无法逐文件预览。本批未下载或截取该巨型压缩包，也未伪造内部文件校验和；保留官方 DOI、完整包 MD5、结构与覆盖说明。原始数据请从 [Zenodo](https://zenodo.org/records/20817531) 获取。

## 文件

- `datasets_added.csv` / `papers_added.csv`：本批主清单增量。
- `me_ad/official_metadata_clean.json`：官方日期、版本、规模、许可与文件校验和。
- `me_ad/source_manifest.csv`：出版方、机构与数据入口。
- `me_ad/model_results.csv`：模型、任务和论文报告的关键证据。
- `me_ad/split_leakage_audit.csv`：划分、实验单位与泄漏风险。
- `candidate_review.csv`：本轮其他候选的处置。
