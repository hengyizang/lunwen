# 2026-12-02 14:39 上海增量：RoboTrack 版本校正

本轮轮转到 **AI × 机器人**，没有虚构新条目；发现既有 D06/D07/P06 已收录，但训练集版本、数据覆盖、许可矩阵和泄漏审计已经过时，因此作为实质修正交付。

- D06 RoboTrack-Bench：固定 `e2553502951f3844a05e11bc217843844fc3d5ed`；307 段/2,522 轨迹，拆分 265 条重分发元数据与 42 条 Ego-Exo4D 索引。
- D07 RoboTrack-15M：固定 `b2d8d2417b70c4ed87e76c8d7e682e491548dbb7`；18.8 GB、3,000 视频、15M 轨迹；主清单从旧 revision 更新。
- P06：保持 arXiv v1 日期 2026-11-25；补入两套微调的 AJ 增益和 17/20 实机移液证据。
- 实际清洗：解析 265 行官方 JSONL，保存 9 行代表子集和 4 来源覆盖汇总；视频不在本库再分发。

详见 [RoboTrack 审计](robotrack/README.md)、[数据修正](datasets_corrected.csv)、[论文核验](papers_checked.csv)、[候选复核](candidate_review.csv)。
