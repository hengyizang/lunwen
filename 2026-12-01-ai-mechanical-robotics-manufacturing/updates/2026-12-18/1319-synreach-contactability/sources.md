# SynREACH sources and verification log

1. Paper (primary): https://arxiv.org/abs/2612.24500 — v1 first submitted 2026-12-15; abstract reports 385 objects, four embodiments, 1,540 interactions, best mask IoU 0.650 and body-part accuracy 0.710.
2. Full paper sections IV–VI: https://arxiv.org/html/2612.24500 — data generation, object-level held-out split (59 unseen objects / 236 samples), PointRefer-E, PointNet++ Text/Index and URDF baselines, 80-epoch training and metrics.
3. Official dataset card: https://huggingface.co/datasets/ntnu-arl/synreach — BSD-3-Clause, currently describes 386 objects / 22 categories, compressed raw contacts and processed point-cloud labels, train/val/test object-level split instructions.
4. Official code/generation repository: https://github.com/ntnu-arl/synreach — cited only as reproducibility tooling, not as source for research selection or factual claims.

## Cross-source discrepancies / unresolved
- Paper: 385 objects; current HF dataset card: 386 objects. Do not silently normalize.
- Paper sample count: 1,540 (385 × 4); HF card currently describes 386 objects. Need count unique object names in the actual pinned metadata.csv to reconcile.
- Dataset card license: BSD-3-Clause. Paper's arXiv license is not the dataset license. Third-party USD asset provenance still requires audit.
- HF page currently provides the data layout and compressed formats but this audit did not download the corpus or establish a pinned dataset commit/revision, file-level hashes, or total byte size.
- No independent model rerun was performed.
