# 交付清单

本轮只有一个机器人方向实质新发现：EmbodiVerse-100 v1.0.0。结论为**延期**，原因是公共 release 的许可元数据与包内内部测试条款冲突。

| 路径 | 内容 |
|---|---|
| `README.md` | 纳入判断、实验、范围、许可、划分与泄漏分析 |
| `embodiverse/raw/arxiv_atom.xml` | arXiv 官方 v1 元数据 |
| `embodiverse/raw/arxiv_abs.html` | arXiv 提交历史、DOI 与许可页面快照 |
| `embodiverse/raw/paper.html` | arXiv 官方 HTML 全文 |
| `embodiverse/raw/hf_api.json` | Hugging Face 数据 API 快照 |
| `embodiverse/raw/hf_refs.json` | `v1.0.0` tag 与 main commit 映射 |
| `embodiverse/raw/v1.0.0/` | 固定 tag 的 README、CHANGELOG、manifest、官方 checksums |
| `embodiverse/raw/DATA_LICENSE.txt` | core archive 内实际发现的内部 pilot 条款 |
| `embodiverse/raw/core_filelist.txt` | 已下载 core archive 的成员清单 |
| `embodiverse/raw/E135-T101_filelist.txt` | 已下载最小 task shard 的成员清单 |
| `embodiverse/audit/tasks.csv` | 100 tasks 的固定 URL、版本、规模、哈希、domain 和 embodiment |
| `embodiverse/audit/audit_summary.json` | manifest/checksum/代表 shard 审计摘要 |
| `embodiverse/audit_release.py` | 可复核审计脚本；代表 shard 存在时会做 tar 内部检查 |
| `discovery/arxiv_2026-12-02_03.xml` | 本轮 12 月 2–3 日 cs.RO 官方发现快照 |
| `SHA256SUMS` | 除自身外全部交付文件的 SHA-256 |

受许可约束的两个原始 tar 已在完成哈希和结构审计后删除，没有进入交付。
