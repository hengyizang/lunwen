# PrimeBot X2W / UMI release audit — 2026-12-08 23:42 Asia/Shanghai

## Decision
Substantive snapshot update to existing D222/P208, not a new dataset or paper. No raw files copied or redistributed.

## Primary sources
- Paper: https://arxiv.org/abs/2609.03591v1 (first submitted 2026-09-03; arXiv v1; CC BY-SA 4.0)
- Full paper: https://arxiv.org/html/2609.03591
- Official dataset: https://huggingface.co/datasets/challenge-2026/challenge_data
- Dataset page currently links paper arXiv:2609.03591 and labels dataset CC-BY-SA-4.0.

## Current repository snapshot observed 2026-12-08
Hugging Face dataset page reports:
- 101,562 rows
- total file size 5.24 TB
- viewer preview: train split 97.6k rows
- 883,966 downloads last month (platform metric, not unique users or episodes)
This differs from the previous 2026-12-07 snapshot of 97.6k viewer rows. Do not interpret viewer Parquet rows as episodes, trajectories, or source frame counts. The 5.24 TB value is platform-reported total file size, not independently downloaded/recomputed.

## Release history and provenance
Official change log:
- 2026-08-06: 500+ hours real-robot data released
- 2026-08-10: first 5-hour UMI batch
- 2026-09-08: second 100-hour UMI batch
- 2026-09-23: first 100-hour PrimeUMI batch
The paper's 1,500-hour training corpus is not identical to what can be inferred from the currently itemized public batches: it reports 531.7 hours / 32,518 trajectories / 57.4 million frames of real X2W teleoperation plus approximately 1,000 hours of UMI. Keep these populations and release batches separate.

## Reproducible AI experiment
XR-2 is a 5B VLA, trained on expert demonstrations and then post-trained with human DAgger corrections. State/action: 89D; controllable output: 25D; three synchronized RGB views; 30 Hz capture. In the folding-clothes scaling experiment, effective expert data from 30h to 120h raises reported success 34% to 84%, then 82% at 160h. DAgger post-training initialized from 18,695 expert trajectories and improves 58% to 74%, 82%, 93% over three iterations. Inference: RTX 4090, 10 Hz asynchronous policy, 50x25 action chunks, 30 Hz commands, 1 kHz whole-body controller.

## Split/leakage and evidence limitations
- Four real-robot training batches are stated to be mutually non-overlapping.
- Challenge validation is separately named; state is noise-corrupted and action fields zeroed. The scoring protocol predicts 25D action trajectories and scores selected instruction spans using MSE/MAE; it is not itself a held-out end-to-end success-rate test.
- Never split frames randomly. Group by episode and collection batch; for stronger claims hold out scene, household, operator, object/material, or task.
- Paper reports task success scaling but does not fully disclose per-point independent rollout counts, random seeds, confidence intervals, or whether the same held-out physical evaluation set was reused across DAgger rounds. Treat the 58→93% trend as author-reported, not a statistically established population effect.
- UMI data is co-provided by Crobotia; the HF dataset card's CC BY-SA 4.0 label should not be assumed to override any third-party source rights. Verify each UMI batch's provenance/rights before mirroring.
- Robot URDF is explicitly limited to non-commercial teaching, experiments and research on the official page; distinguish this from the dataset license.

## Reproduction environment
Official paper specifies LeRobot V2.1 and example dependencies: lerobot 0.3.3, mmengine 0.10.7, torch 2.7.0, numpy 1.26.4, torchcodec 0.5, torchvision 0.22.0. XR-2 full training code/checkpoint reproducibility should not be assumed solely from this dataset loader snippet.

## Handling
No files downloaded, cleaned, or re-hosted. No SHA-256 generated. Official entry retained as the canonical access point.
