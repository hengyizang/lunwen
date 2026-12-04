# 2026-12-04 08:48（上海）四方向并行增量

本批新增 7 个核心数据条目（D169–D175）和 7 条研究记录（P163–P169）。选题与事实核验来自出版方全文、作者/机构项目页和正式数据平台；既有仓库只用于核重与交付。上一批 D163–D168 的固定版本、文件规模及 arXiv 版本均未变化。

## 新增

- **D169/P163 AMVOS（智能制造）**：Harvard Dataverse CC0 原始视频分割数据与 Springer SAM2-LoRA 正式论文闭环。实际核验 31,684,071-byte 官方 ZIP，并保存五工艺、train/test 各一个完整十帧片段的 200 个原始 JPG/PNG。
- **D170/P164 Robot40（机器人）**：旧正式论文配 2026 Mendeley Data。v1/v2 的 29 个文件内容完全相同；实际保存 100k 版本的 70k/10k/20k 官方划分。实包并非严格 1:1，且只是同一 UR5/FCL 生成器内随机行留出。
- **D171/P165 噪声感知裂纹代理（机械）**：完整保存 3.05 MB v2 实验包、代码、标签、预测和 nested GroupKFold 日志；v3 只含 485.9 MB 场文件。P165 明确标为 research artifact，未冒充期刊论文。
- **D172/P166 PerSiVal（机械）**：正式 Springer 论文与 Stuttgart DaRUS MIT 数据闭环。实际核验 1743×8432 主数组并保存 64 行完整列子集；公开脚本的五折连续训练未重置模型，不能当无偏 CV。
- **D173/P167 OpenNeoData / N0-Foundation（机器人）**：固定 9.406 TB、26,096-file 数据树和 NeoForce 模型版本。数据为 manual gated，本批未代用户接受条件或镜像主体；精确 split、权重许可和完整 NeoData 依赖缺口均保留。
- **D174/P168 RAM（机器人）**：30B 样本、30,000 个训练形态，验证/测试按未见形态隔离。论文有 10-seed 结果，但 random/boundary FPR 为 25%/49%，不把 84% balanced accuracy 描述为安全碰撞判定。
- **D175/P169 Stretch 3 操作者认证（机器人）**：真实单机、8 人、5 天、320 recordings 的 CC BY 数据与独立评估工件。实际从 2.37 GB SQL 提取一条 4,389×84 完整 recording；P169 明确为匿名 research artifact。

## 暂缓与排除

- ALETHEIA 缺独立固定数据版本、字节规模和明确许可；MetroAT 没有实际 AI 基准且数据许可不明。
- Prompt-Free Metal Crack 的连续视频私有、代码不公开；Open-Industry/Open3D-AD 的 15/20 类、2400/3200 点云及许可口径冲突。
- Motor fusion fragility 只有 8 页 Zenodo PDF、无代码和结果工件，且仅 6 个实体 bearing、identity 与类别强共线，暂不进主清单。

## 文件说明

- `datasets_added.csv`、`papers_added.csv`：本批正式新增。
- `candidate_review.csv`：纳入、暂缓与排除理由。
- 各候选目录中的 `PROVENANCE.md`、固定 API/数据卡、原始或代表数据、提取脚本和审计收据：来源、许可、版本、规模、划分与哈希证据。
- `SHA256SUMS`：本批全部文件校验和。
