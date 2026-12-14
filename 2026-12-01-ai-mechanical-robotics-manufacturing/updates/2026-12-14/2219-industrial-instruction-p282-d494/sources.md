# P282 / D494 — 一手来源与核验记录

1. Elsevier Data in Brief 论文DOI：<https://doi.org/10.1016/j.dib.2026.113445>（出版日期2026-12-04；期刊记录）。
2. arXiv预印本：<https://arxiv.org/abs/2608.22817>（v1首次提交2026-08-24；论文摘要给出906份Panasonic文档/7,525页、两套约13.6k QA、Qwen3-4B微调指标）。
3. Hugging Face数据集：<https://huggingface.co/datasets/Parssky/industrial-instruction-dataset>（DOI 10.57967/hf/10098；revision 7eadea0；39,809 rows；CC BY-NC 4.0；Parquet；约1.15GB）。
4. HF数据卡：<https://huggingface.co/datasets/Parssky/industrial-instruction-dataset/blob/main/README.md>（配置说明：Claude版25,252 train/1,000 test；Qwen版12,557 train/1,000 test；用于工业RAG、证据整合和指令微调）。
5. 作者/论文页：<https://huggingface.co/papers/2608.22817>（作者发布说明、两种生成器成本与各自测试集指标；非出版方证据，仅作补充）。

核验注意：
- 论文首发与期刊出版分开记录：2026-08-24 vs 2026-12-04。
- 39,809为QA行数；906为源PDF数；7,525为源PDF页数，不能混用。
- CC BY-NC 4.0只按HF数据集页面声明记录；不覆盖Panasonic源PDF的独立版权/使用条款。
- 未下载1.15GB数据包，未做本地文件哈希或内容级去重。
- GitHub仓库仅用于本次交付；不作为选题、论文事实或数据事实来源。
