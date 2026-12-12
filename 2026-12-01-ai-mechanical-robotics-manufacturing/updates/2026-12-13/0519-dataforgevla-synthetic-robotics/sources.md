# P270 / D481 — primary sources

1. arXiv paper, full text and version history: https://arxiv.org/abs/2611.34287
   - v1 submitted 2026-11-25.
   - Dataset composition, model pipeline, RoboHaMeR metrics, quality filtering, GR00T N1.6 fine-tuning and real-robot trial protocol/results are reported in Sections 3–6.
2. Official Hugging Face dataset named by the paper: https://huggingface.co/datasets/mws-physical-ai/dataforgevla-340
   - Paper states archive includes 46D and 13D exports, metadata, MIT license, accepted/rejected quality manifests, converter, training configuration and accepted episode IDs.
3. arXiv DOI: https://doi.org/10.48550/arXiv.2611.34287

Evidence excerpts / exact facts:
- Paper lines 0–5: title/authors/date; 340 demonstrations, 32,340 frames; 300 accepted; real robot 16/20 synthetic versus 18/20 real.
- Paper Section 3.2–3.4: 105 real seed episodes, Cosmos-3 video generation, RoboHaMeR action extraction, 300/340 quality filter.
- Paper Section 4: archive schema, 46D/13D distinction, 340 episodes, 32,340 frames, 15 Hz, MIT licence, train-only split.
- Paper Section 5–6: GR00T N1.6 20k-step policies, 20 physical trials per policy, limitations and missing full generation/extraction configuration.

No GitHub repository was used as a scientific fact or licence source. No dataset binary was downloaded in this batch.

4. Official Hugging Face dataset card (opened 2026-12-13): https://huggingface.co/datasets/mws-physical-ai/dataforgevla-340
   - Reports archive file `dataset_340_complete_13d.zip`, total archive size 228 MB, published SHA-256 `08519b93c44e19e085ae22a68e0d4074158a6bca8b70c2ad15b5cdc73ba90c3d`.
   - Reports 32,000 rows in 13D export and 28,192 rows for the 300 accepted episodes. The SHA-256 is publisher-declared; this run did not download the ZIP to verify it locally.
   - Dataset viewer currently fails to parse the Parquet split (Parquet footer / split-name error); the official archive remains linked for direct download.
