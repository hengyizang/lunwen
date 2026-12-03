# 2026-12-04 04:51 四方向并行增量

本批由机械、机器人、机电一体化、智能制造、数据页扫描与独立审计并行完成，主智能体统一核重、交叉复核和固定版本。事实只取自出版方全文、OpenReview、作者/机构项目页及 Zenodo、Mendeley、MVTec、Hugging Face 的官方发布页；GitHub 与本地既有资料只用于核重和交付。

## 交付结果

- 新增 **6 个数据条目**：D146 TANGO、D147 BendingBeam/ROBIN、D148 RMPD、D149 车削颤振、D150 MVTec AD 2、D151 USDCraft。
- 新增 **7 篇研究记录**：P139–P145。
- 修正 D139 SimSure：固定 `76653ef…`，只新增 202 条 visual placement，object/index 不变。
- 修正 D141 EgoSteer：固定 `40ac426d…`，语义仍为 3,001,216 episodes / 974,544,367 frames；`egocentric_100k` 的 RGB 视频固定树仅 1,950/7,812，不能写作上传完成。

## 关键版本边界

1. TANGO 论文的 3,200 网络、R² 0.939 与 Zenodo v1.0 的 2,000 监督网络、R² 0.9330845 不是同一快照。
2. RMPD 论文只验证单机器人 v1；双机器人 v2 及其 conformal 输出不得继承论文分数。
3. 车削数据是 2019 年旧数据，MVTec AD 2 是 2025 年旧数据；2026 论文没有改变数据首次公开日。
4. USDCraft 论文描述 10,000 对象，但官方固定公开仓实际只有 761；DailyAct 60 对象/390 runs 又是另一评测集合。

## 文件导航

- `datasets_added.csv` / `papers_added.csv`：本批新增主条目。
- `corrections.csv`：D139、D141 的固定版本差分。
- `candidate_review.csv`：未过许可、稳定版本或实验闭环门槛的候选。
- `tango/`、`rmpd/`、`turning/`、`usdcraft/`：合法可再分发的小型原件、精确 split 或代表性子集。
- `robin/`、`mvtec_ad2/`：大包/表单数据只保留官方入口、覆盖和泄漏审计。
- `corrections/`：移动仓固定 API、八 config 元数据与后截止点清单。

核心清单现为 **144 个数据集、145 篇研究记录**。所有文件校验见本目录与项目根目录的 `SHA256SUMS`。
