# 2026-12-03 00:45（上海）增量：TrussGraph

本批新增 AI × 机械数据集 D61 与论文 P59。TrussGraph 含 917,098 个平面桁架 JSON 图，论文实际完成节点位移、杆件轴力和图级静力作用三项 GNN/MPNN 实验。数据首次公开于 2026-01-29；当前 Zenodo 记录发布于 2026-08-07、元数据更新于 2026-11-05；论文 2026-10-30 online-first。三个日期分开记录。

本批实际下载当前 Fink.zip（291,356,304 bytes），平台 MD5 与实测一致；其 113,252 个 JSON 与论文计数完全一致。依法按 CC BY 4.0 重分发 30 个代表性原始 JSON（3 个 panel 数 × 10 个 LHS seed），并附逐文件 SHA-256、连通性、边引用、数值有限性与外力平衡审计。完整 15,314,009,847-byte 数据仍从官方入口获取。

关键限制：论文只写使用 test set，未披露划分规模、按图/seed/构型的分组规则，也未给 epoch、batch size、optimizer 或训练随机种子。存储的结构响应是需要按载荷、E、A、屈服强度和密度缩放的无量纲/归一系数，不能因 JSON 中的 SI 形式单位标签而直接解释为工程实值。建议按 LHS seed 留一并增加留一构型评测。

- [数据与清洗审计](trussgraph/)
- [新增数据集行](datasets_added.csv)
- [新增论文行](papers_added.csv)
- [候选筛选记录](candidate_review.csv)
