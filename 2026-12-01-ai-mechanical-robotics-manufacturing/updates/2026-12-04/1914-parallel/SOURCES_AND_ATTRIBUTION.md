# Sources, attribution and redistribution

## D216 / P204 RoboColosseum-25K

- Paper: Nguyen et al., *RoboColosseum: Evaluating Physical Intelligence at Scale In-The-Wild*, arXiv:2611.02497v1, first submitted 2026-11-02. <https://arxiv.org/abs/2611.02497v1>
- Official project / dataset organization: <https://huggingface.co/RoboColosseum>
- Official dataset: <https://huggingface.co/datasets/RoboColosseum/RoboColosseum-25K>
- Fixed dataset revision used here: `92ce78c1e34068547a8a7759736671081373316b`, API `lastModified=2026-12-03T14:49:40Z`.
- License: Apache License 2.0 as stated by the official dataset card. Attribution remains with the RoboColosseum authors and contributors.

The upstream dataset is 276 GB. This batch redistributes only the official 632,672-byte SO-101 Open-track score Parquet, the official dataset card and a 120-row privacy-minimized derivative. The derivative removes free-text instructions, evaluator notes, scene strings, run IDs and pseudonymous evaluator IDs. Video and the remaining trajectories stay at the official entry point.

The paper snapshot and the current dataset release are not the same experimental unit. The paper reports 5,699 matched Open-track comparisons collected through 2026-10-28. The current 25K release contains 26,472 trials recorded through 2026-12-01, including 23,996 Open-track trials and 2,476 Fine-tune trials. Paper rankings must not be projected onto all newly released rows without rerunning the analysis.
