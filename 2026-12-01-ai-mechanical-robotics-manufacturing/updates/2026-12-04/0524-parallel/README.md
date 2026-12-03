# 2026-12-04 05:24 四方向并行增量

本批由机械、机器人、机电一体化、智能制造、官方数据页扫描和独立审计六路并行完成，再由主智能体合并、核重和复核。候选只从出版方全文、PMLR、Zenodo、Hugging Face 和机构/作者发布页发现；GitHub 和既有本地材料仅用于已交付标识核重与写入。

## 交付结果

- 新增 **4 个数据条目 / 4 篇研究**：D152/P146 OLBC、D153/P147 Crash-box AutoGluon、D154/P148 STS2R、D155/P149 ISP-AD。
- D152 固定 18 个 Zenodo 子 DOI、156,672 个完整 FEM realization 和 384,713,964,328 bytes；论文 split 为每集 8,192/256/256。
- D153 实际下载 477,806-byte XLSX；把 7,296 条标准双目标时序与 192 条单目标峰值摘要分开，并保留全量清洗 CSV 与六截面代表子集。
- D154 从官方 ZIP 以 Range 精确提取并 CRC 验证一个 281,939 点真实点云，仓内保存 4,096 点机械代表子集；真实域 67 scans 全部 test-only。
- D155 明确为 2025 旧数据配 2026 新正式论文；18.63 GB 主体不重复镜像，但 8 文件字节数和 MD5 全部固定。
- 修正 D139：固定 `a7249542…`，相对上一版只新增 75 条 visual placement，object/index 不变。
- 修正 D141：固定 `2eb86b58…`，相对上一版增加 264 个 RGB MP4；`egocentric_100k` 覆盖升至 2,214/7,812，episode/frame 总数完全不变。

核心索引现为 **148 个数据集、149 条研究记录**。

## 关键审计边界

1. OLBC 的节点不能随机拆分；同一数据集仍是固定几何/材料内的边界条件分布内测试，跨几何结果包含目标域微调。
2. Crash-box 论文直接在 test 上搜索 context length 15–33 并选择 32；高 R² 是 test-tuned 结果，精确 69/12/15 ID 又未公开。
3. STS2R 的 67 个真实 scan 只来自 3 个物理鞋面；按 scan bootstrap 会产生 prototype-level 伪重复。
4. ISP-AD 的 559,049 是 patch 数，不是工件数；测试窗相互重叠、无 validation，optimal-F1 阈值来源不清。
5. SimSure 的 75 条新增是 placement，EgoSteer 的 264 个新增是媒体文件；两者都没有增加语义对象、episode 或 frame 计数。

## 文件导航

- `datasets_added.csv` / `papers_added.csv`：本批新增主条目。
- `olbc/`：集合 API、18 个子记录的 train/test 字节数与 MD5。
- `crash_box/`：官方 XLSX、全量清洗时序、六截面代表子集和归属。
- `sts2r/`：官方元数据/许可、4,096 点代表子集及完整原件的提取/CRC审计。
- `isp_ad/`：固定 v1.0 API 与 8 文件清单。
- `corrections/`：D139/D141 的固定 revision、实际新增路径/ID和语义不变证据。
- `deferred/`：四方向报告、官方发布页扫描和未达门槛候选。
- `candidate_review.csv` / `corrections.csv`：最终纳入、暂缓和修正判定。

全批及项目根目录 SHA-256 见 `SHA256SUMS`；`validate_batch.py` 会检查行数、ID、清洗结构、固定 revision 和代表数据。
