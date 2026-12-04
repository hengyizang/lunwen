# RoboProcessBench / ProcessData evidence and audit

## Primary evidence

- Paper: *Robo2Process: Benchmarking and Learning Process-Aware Understanding in Vision-Language Robotic Manipulation*, arXiv `2606.13040`. First public 2026-06-11; current v4 2026-10-15. arXiv-issued DOI: <https://doi.org/10.48550/arXiv.2606.13040>. The v4 paper identifies the work as a NeurIPS 2026 benchmark/dataset-track paper; official conference page: <https://neurips.cc/virtual/2026/poster/139684>; OpenReview: <https://openreview.net/forum?id=AhIHRE60PK>.
- Official dataset: <https://huggingface.co/datasets/ProcessBench-2026/RoboProcessBench>, fixed revision `e1ef9c39b8e4311120e3d9b5033c33a80d1abc92` (2026-11-03). The repository was created 2026-05-03, before the paper's first public version.
- Current fixed tree: 45 API entries and 206,155,230 logical bytes. The full current repository includes a 95,262,680-byte LoRA adapter; the two exact QA Parquets retained here total 3,640,207 bytes.

## Dataset and experiment

- 57,892 QA rows from four upstream robot-manipulation sources and 260 tasks: 48,841 SFT rows and 9,051 Eval rows. The public tables expose 12 diagnostic task families.
- Paper protocol: Qwen2.5-VL-7B and InternVL-3-8B are LoRA-fine-tuned with rank 8 / alpha 16, frozen vision encoder, four H200 GPUs; evaluation uses one H200, temperature 0.01 and 512-token maximum output.
- Released Qwen prediction summary gives 64.6779% overall accuracy on all 9,051 Eval rows. In the paper, SFT-Qwen reaches 77.2% static monitoring and 68.9% dynamic reasoning. T8 remains 17.0%, close to its 16.67% random baseline; T5 is 45.4% versus 33.33% random.
- External RoboRewardBench MAE changes from 0.845/0.847/1.089 to 0.457/0.431/1.046 for the 4B model (Group/OXE/RoboArena), and 0.665/0.768/0.996 to 0.426/0.399/1.018 for the 8B model. RoboArena worsens slightly in both cases, so the external claim is not uniformly positive.

## Split, unit and leakage audit

- Authors use seed 42 and an 85/15 target. Actual independent units are source episodes for GM-100 and recordings for RH20T, REASSEMBLE and AIST-Bimanual.
- Direct audit confirms zero overlap between SFT and Eval for `item_id`, `split_group_id`, `source_episode_ref`, `source_unit_id`, and `visual_ref`: 4,266 SFT groups versus 753 Eval groups. This supports the claimed episode/recording isolation.
- However, 1,372 exact `(source, task, question, choices, answer)` tuples occur in both splits because prompts are highly templated. A visual-free majority-answer lookup built only from the released SFT question+choices covers 95.20% of Eval and attains 39.90% accuracy on covered rows. It reaches 61.8% on T2 and 61.9% on T7, versus released majority baselines 51.14% and 50.19%; the T7 shortcut is close to SFT-Qwen's 63.4%. This is a prompt/answer-prior shortcut risk, not episode leakage.
- A substantial T4 subset has an empty `question` field (1,275 of 2,956 SFT T4 rows; 225 of 533 Eval T4 rows). The standard public prompt template inserts `{question}`, so exact public prompt reconstruction is incomplete for those rows unless the evaluator supplies unstated task text.
- `splits/eval_manifest.json` still names `processbench_eval.*`, while the current files are `processdata_eval.*`. Counts are correct, but the manifest paths are stale.

## Access and license boundary

- The authors' QA annotations, split manifests, metadata and benchmark organization are CC BY 4.0.
- Visual frames and trajectories are not redistributed. Reconstruction requires separately obtaining GM-100 (MIT), RH20T (mixed CC BY-SA 4.0 / CC BY-NC 4.0), REASSEMBLE (CC BY 4.0) and AIST-Bimanual (CC BY 4.0) under their own terms. Therefore the retained Parquets are complete for the released QA layer but not a self-contained visual benchmark.
- Files retained here are the fixed-revision Parquets, manifests, metadata, official Qwen prediction summary/predictions, HF API/tree/commit records, an arXiv API record, a deterministic 12-row representative CSV, and reproducible audit/checksums. The arXiv PDF is only a temporary verification input and should not be redistributed in the delivery package.
