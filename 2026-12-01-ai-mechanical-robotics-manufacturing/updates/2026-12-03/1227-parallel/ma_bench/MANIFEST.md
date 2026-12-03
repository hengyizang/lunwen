# 交付清单

候选：MA-Bench / MAWAM。建议状态：**纳入，附评测 seed/evaluator 未冻结公开的复现风险**。

| 路径 | 内容 |
|---|---|
| `README.md` | 事实核验、AI 实验、版本/许可、划分与泄漏判断 |
| `ma_bench/raw/hf_api.json` | 数据集官方 API 快照；revision `998f29cb2ec39904c07f9f3e6bdc9d928ee454e4` |
| `ma_bench/raw/model_api.json` | 模型官方 API 快照；revision `4e7a73521de372adb8fca41a793c3948fb758eba` |
| `ma_bench/raw/arxiv_atom.xml` | arXiv 官方元数据；确认只有 `2611.29501v1`、2026-11-22 |
| `ma_bench/raw/DATASET_README.md` | 固定 revision 数据卡 |
| `ma_bench/audit/audit_summary.json` | 1,400 HDF5 / 700 episode 全量审计摘要 |
| `ma_bench/audit/agent_files.csv` | 文件级 SHA-256、shape、tick/action/video 检查 |
| `ma_bench/audit/episodes.csv` | joint episode 配对检查 |
| `ma_bench/audit/tasks.csv` | 任务级规模与 seed 汇总 |
| `ma_bench/audit/cross_task_seed_reuse.csv` | 跨任务裸 seed 复用表 |
| `ma_bench/representative/` | 7 任务各 episode0 的双 agent 原始 HDF5 与 instructions |
| `ma_bench/representative/source_manifest.csv` | 代表子集固定 URL、revision、bytes、SHA-256、归属 |
| `ma_bench/audit_ma_bench.py` | 可重复的 HDF5 全量审计脚本 |
| `ma_bench/materialize_representative.py` | 代表子集构造和来源 manifest 脚本 |
| `SHA256SUMS` | 本交付除自身以外全部文件的 SHA-256 |

全量 HDF5 临时下载缓存仅用于审计，已在生成审计表和代表子集后清理；没有把 547 MB HDF5 或 5.57 GB 全数据重复塞入交付。
