# Primary sources — FactoryNet v4/v5 audit

1. Paper v5 (HTML full text): https://arxiv.org/html/2605.09081v5
   - Header gives arXiv:2605.09081v5, 2026-10-08.
   - Abstract and datasheet report 56,591 episodes / 113M logged time steps / 7 embodiments.
   - Sections 3.3–3.5 cover synthetic pipeline, faults, access and licensing.
   - Sections 4.1–4.3 and Appendix I cover AI baselines, role ablation, transfer protocol and caveats.
2. arXiv abstract and version history: https://arxiv.org/abs/2605.09081
   - v1 first submitted 2026-05-09; do not mistake v5 revision date for first-public date.
3. Official dataset: https://huggingface.co/datasets/Forgis/FactoryNet
   - Viewer: 40.6M rows; format Parquet; page indicates per-subset licensing.
4. Official dataset commit history: https://huggingface.co/datasets/Forgis/FactoryNet/commits/main
   - 2026-10-08 21:23 data-card commit 3bea3cf, “FactoryNet v4: 56,591 episodes, 7 embodiments, per-subset licenses”.
   - Upload commits precede it; pin 3bea3cf when citing this data-card snapshot.
5. Official code/adapters: https://github.com/Forgis-Labs/FactoryNet
6. Existing project record: D143 in the user's repository. This audit preserves D143 and does not use GitHub as a research discovery source.