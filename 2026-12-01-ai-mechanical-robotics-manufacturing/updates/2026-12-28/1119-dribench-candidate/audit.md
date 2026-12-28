# DRIBench / DRIData — candidate audit
Date: 2026-12-28 (Asia/Shanghai)
Status: candidate only; not admitted to the formal paper/dataset main lists.

## Primary identity and dates
- Title: DRIBench: A Benchmark for Distributed Robot Interaction in Manipulation
- Authors: Xinheng Zhang, Pengxin Xu, Xinyu Guo, Haoyu Xiong, Xiaohan Zhang, Linshan Li, Liang Xu, Xingyu Chen.
- First public version: arXiv:2612.34176v1, submitted 2026-12-21 07:06:47 UTC.
- DOI: 10.48550/arXiv.2612.34176 (arXiv/DataCite identifier; not a journal DOI).
- Domain: simulation benchmark for two dual-arm robots in a shared tabletop workspace.
- Official project: https://zgca-hmi-lab.github.io/DRIBench/
- Paper: https://arxiv.org/abs/2612.34176
- Dataset endpoint named by the paper: https://huggingface.co/datasets/CapyPig/DRIData
- Code endpoint named by the paper: https://github.com/ZGCA-HMI-Lab/DRIBench

## Resource scale and composition
- DRIData: 3,000 expert demonstration episodes; 920,872 frames.
- Two scene settings: Easy (1,500 demos) and Hard (1,500 demos).
- 30 tasks across independent, sequential, and collaborative interaction categories.
- Each category contains 500 Easy and 500 Hard demonstrations.
- Mean episode length 306.96 frames; range 74–755 frames.
- This is simulation data, not 3,000 physical-robot runs.
- Dataset endpoint was discoverable from the paper, but this audit did not independently retrieve its file manifest, immutable revision, archive size, or dataset card license. Do not infer a dataset license from the paper's arXiv license or code repository license.

## Actual AI experiments
Easy2Hard protocol:
- Six trained configurations: OpenVLA-OFT, pi_0.5 (base), pi_0.5 (PaliGemma), FastWAM, OpenWAM-Alpha, OpenWAM (Wan).
- All six train on the same 1,500 Easy demonstrations across all 30 tasks; the same checkpoint is evaluated on Easy and Hard scenes.
- Two FastRUA variants (9B, 27B) are evaluated zero-shot.
- Training table reports 5 epochs, generally 8×A100; global batch 256 for OpenVLA-OFT/pi_0.5 and 64 for WAMs, with per-model optimizer/LR disclosed.
- Metrics include task success, early/on-time/delayed start, and interaction-failure diagnostics.

Reported overall success (Easy / Hard / mean):
- pi_0.5 base: 64.56 / 50.11 / 57.33%.
- OpenVLA-OFT: 20.89 / 12.22 / 16.56%.
- FastWAM: 53.33 / 5.22 / 29.28%.
- OpenWAM-Alpha: 32.33 / 15.22 / 23.78%.
- OpenWAM (Wan): 47.44 / 6.22 / 26.83%.
- FastRUA 9B zero-shot: 18.33 / 17.33 / 17.83%.
- FastRUA 27B zero-shot: 33.33 / 38.00 / 35.67%.

The paper's diagnostics expose coordination failures hidden by aggregate SR. Example: pi_0.5 base has 49.67% Easy collaborative SR but 68.21% interaction-failure rate among failed collaborative episodes. The on-time-success rate for Put Phone is 0% for all three policies analyzed in the detailed example despite some on-time starts and some task successes occurring in different episodes.

## Split, unit, and leakage review
- The Easy2Hard training/evaluation distinction is scene-distribution based: Easy uses default table/wall appearance and fixed lighting; Hard randomizes textures and lighting. The task logic, robot/camera setup remain the same.
- Training is limited to the 1,500 Easy demonstrations. The same checkpoints are evaluated separately on Easy and Hard.
- Evaluation seeds are selected by first running both expert controllers and retaining only scenes in which expert execution succeeds. This creates an expert-feasible evaluation subset; reported performance should not be generalized to arbitrary initial states without qualification.
- Hard changes visual appearance but does not establish generalization to unseen task logic, robot embodiment, or partner policy.
- The paper describes 30 evaluation episodes per task in the task-specific diagnostics; do not treat frames as independent statistical samples. Primary unit is episode/task, with task-level aggregation.
- No claim of real-hardware validation: DRIBench is a controlled simulation benchmark.

## Licensing and reproducibility gate
- arXiv identifier is not evidence that DRIData is CC-licensed.
- Code and dataset are separately linked; their terms must be checked independently.
- Dataset page was not retrievable through the current research access path, so exact license, immutable dataset revision, file inventory, and checksum remain unverified.
- No raw data downloaded, extracted, redistributed, or checksummed in this audit.
- Reproduction requires the exact environment/robot assets, task scene definitions, fixed partner expert controllers, retained evaluation seeds, and policy training settings. The paper gives key model/training settings, but dataset version/manifest and full seed package still need verification.

## Admission decision
High-value new candidate for distributed multi-robot manipulation and coordination. Not admitted to formal P/D main lists and no core-index change because dataset-specific license, immutable version, downloadable file inventory, and checksums were not verified. Revisit when the official dataset card and pinned release can be inspected.
