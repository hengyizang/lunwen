# ManyWorlds-81K — primary source register

Audit date: 2026-12-30 (Asia/Shanghai)

1. arXiv record: https://arxiv.org/abs/2612.43752 — v1 first submitted 2026-12-27 16:21:49 UTC; arXiv DOI 10.48550/arXiv.2612.43752.
2. Full paper and appendices (indexed HTML): https://rt.cindy.cat/index.php?q=aHR0cHM6Ly9hcnhpdi5vcmcvaHRtbC8yNjEyLjQzNzUydjE — dataset section, source-frame alignment, experiment protocols, real-robot evaluation and limitations.
3. Author project page: https://suchenl.github.io/ManyWorlds/
4. Author code: https://github.com/Suchenl/ManyWorlds
5. Official Hugging Face dataset: https://huggingface.co/datasets/Suchenl/ManyWorlds-81K
6. Official ModelScope dataset: https://modelscope.cn/datasets/suchenl/ManyWorlds-81K
7. Indexed mirror of the HF card with shard layout, source-license table, alignment mapping and verifier caveats: https://hf.m.daocloud.io/datasets/Suchenl/ManyWorlds-81K

Evidence notes:
- Paper: 80,894 pairs / 162 hours / 6,414 records / 25 embodiments; 2 byte-identical records leave 6,413 distinct sources.
- Real/sim pairs: 60,864 / 20,030. HF card mirror reports 235 PAX shards and 461.3 GB total.
- Domain-level upstream terms apply; derived videos inherit source terms. Original source RGB videos are excluded.
- No data downloaded; no local SHA-256 claimed. The published SHA256SUMS is not a locally verified checksum.
- No immutable dataset revision pinned in this audit; pin the HF/ModelScope revision before experiments.
