# 19:34 独立纠错审计（不修改核心）

## 结论

对 D108–D110/P95–P97、D38、D66、D88 重新以出版方、作者项目页、数据仓库和 DOI/arXiv 元数据核对后，发现两项应进入核心的**版本公开日期字段修正**；其余重点字段未发现足以改动核心的事实错误。

## 可执行修正

### D110 SUSU-IMMF

- 保留 `first_release_date=2026-09-29`，但明确这是 Zenodo 的 depositor-supplied `publication_date`。
- 将 `version_release_date` 从 `2026-09-29` 改为 `2026-10-08`：固定 Zenodo 记录的技术元数据 `created=2026-10-08T11:38:59.397794Z`，`updated=2026-10-08T11:39:00.320350Z`。出版日期字段不能证明 Zenodo 对象在 9 月 29 日已可访问。
- 建议 relationship/access 文本补充：“metadata publication_date 2026-09-29；Zenodo record created 2026-10-08；二者分列”。
- MDPI 正文于 2026-11-19 上线，并明确以 `10.5281/zenodo.23046466` 为论文实际使用数据入口；主实验 99.48±0.09%、跨健康电机 false-alarm 37.01% 等口径核对无误。

### D88 Bi³

- 保留 `first_release_date=2026-12-01`，这是 Zenodo landing page 的 `Published December 1, 2026`。
- 将 `version_release_date` 从 `2026-12-01` 改为 `2026-12-02`，因为同一官方页面的 Technical metadata 为 `Created December 2, 2026`。应把作者声明的 publication date 与实际 Zenodo record 创建日期分开。
- 41,664,649,988-byte 主 ZIP、CC BY-SA 4.0、37 experiments/185 trials，以及 27/5/5 experiment split 与 participant-pair 隔离的现行修正均可保留。

## 复核但不改动

- **D38**：Mendeley 页面确认 2026-11-17 v1、2,389 configurations/300 base shops、代码 MIT、`results_full` CC BY 4.0；企业航空案例因 NDA 排除。核心的分层许可和合成范围表述正确。
- **D66/P65**：作者数据卡确认 4,242 benchmark cases 中只有 3,381 条公开带标签 demonstrations，test 的专家动作、成功标签和录像未公开；clear/random 共用同一 861 cases。核心已正确纠正论文摘要把 4,242 统称 demonstrations 的口径。
- **D108/P95**：Mendeley v1 首发 2026-05-18、4,608 CFD cases；ScienceDirect 页面把 2026-12 标为卷期月。以 Crossref DOI 注册时间 2026-09-16 作“元数据最早可核时间”而不称正式出版日的现行写法可保留。
- **D109/P96**：ARMBench 官方页确认 72,652 cycles 与 37.4 GiB 量级，FOREST arXiv v1 为 2026-02-12；旧数据、论文和 2026-10-28 HF 固定 revision 已分开记录。
- **P97**：MDPI Version Notes 确认 HTML 2026-11-19 12:23 CET、PDF 12:17 CET，上线日期正确。

## 官方证据

- D38 Mendeley Data: https://data.mendeley.com/datasets/cfjzswfv8j/1
- D66 RoboInF data card: https://huggingface.co/datasets/JGuo666/RoboInF-4K
- D66 author scoring protocol: https://sjtu-deepvisionlab.github.io/RoboInF/usage/scoring/
- D88 Zenodo record: https://zenodo.org/records/24715011
- D108 Mendeley Data: https://data.mendeley.com/datasets/5b5n3cg32n/7
- P95 ScienceDirect: https://www.sciencedirect.com/science/article/pii/S305058522600025X
- D109 ARMBench: https://huggingface.co/datasets/amazon/armbench-stow-success-prediction
- P96 arXiv: https://arxiv.org/abs/2602.13347v1
- D110 Zenodo: https://zenodo.org/records/23046466
- P97 MDPI: https://www.mdpi.com/2075-1702/14/11/1381
- P97 MDPI Version Notes: https://www.mdpi.com/2075-1702/14/11/1381/notes

## 审计边界

本目录只给主智能体提供纠错建议，不修改核心 CSV、README 或 Git。Zenodo 的 `publication_date` 是提交者元数据，`created` 是仓库记录时间；两者都记录，避免把回填日期误作实际仓库上线时间。
