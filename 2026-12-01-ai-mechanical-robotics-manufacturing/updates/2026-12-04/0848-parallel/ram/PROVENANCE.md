# RAM provenance

- 论文：[arXiv:2606.09108v2](https://arxiv.org/abs/2606.09108v2)，v1 2026-06-08、v2 2026-10-12，CoRL 2026；[作者/TUM项目页](https://timwalter.github.io/ram/)。
- 数据：[TimWalter/RAM](https://huggingface.co/datasets/TimWalter/RAM)，固定 revision `da9d297dd95706400cc779f04c036b47477b62ed`，MIT。
- 固定树 445 files、220,358,653,607 logical bytes / 220,356,570,625 usedStorage bytes。30 个 train shards 各 1B samples、1,000 morphologies；常规 val/test 各 3×10M samples、100 morphologies，另有 boundary split。
- 主体约 220 GB，本批保存官方固定 API、全文件清单和 README，不重复镜像 shards。
