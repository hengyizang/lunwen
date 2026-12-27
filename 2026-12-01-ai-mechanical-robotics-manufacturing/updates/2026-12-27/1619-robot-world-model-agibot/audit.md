# 2026-12-27 16:19 — robot world-model and physical-reasoning release audit

## Executive decision

No new P/D identifier assigned. Two research/data updates were verified, but neither meets every current main-list gate:
- Pre-trained Image Generators for Adaptive Robot Simulation has a concrete AI experiment and unusually reproducible online MuJoCo data generation, but the paper does not publish a static raw dataset package with an independently stated dataset licence.
- AGIBOT WORLD 2026 Release 4 is a substantial public data release with an explicit dataset licence and a sample package, but the release announcement/data card does not provide a completed, quantitatively reported AI benchmark experiment specific to Release 4. Keep it as a dataset candidate, not a main-list item.

THUD++ was rechecked as a possible addition and rejected as a duplicate: it is already recorded as D62 in the core index and has a 2026 dated audit. No duplicate entry is created.

## Candidate A — Pre-trained Image Generators for Adaptive Robot Simulation

- Paper: Jiong Lin, Yihong Liu, Judah Goldfeder, Hod Lipson, “Pre-trained Image Generators for Adaptive Robot Simulation”.
- First arXiv submission: 2026-11-28, arXiv:2611.38420 (v1). This is the paper date, not a dataset release date.
- Primary full text: https://arxiv.org/abs/2611.38420
- Author project: https://jl6017.github.io/psrs/
- Method: LoRA fine-tuning of FLUX.2 Klein 4B with end-effector pose, camera pose, Plücker ray coordinates and end-effector ray heatmaps. Training pairs are streamed online from MuJoCo.
- Robot setups: 5-DoF Trossen WidowX 200 in two render styles and 7-DoF Franka FR3.
- Scale / experiment units: three training runs, 7.9M pairs / 30.8k steps / 11 h (colored WX200); 4.1M / 16k / 6 h (realistic WX200); 4.8M / 18.65k / 7 h (FR3), each on 8 RTX 5090 GPUs, batch 256. Each test setting has 192 held-out pairs (64 per mode); primary method comparison uses 48 pairs (16 per mode) and four sampling seeds.
- Result: body IoU 0.531 (colored WX200), 0.346 (realistic WX200), 0.268 (FR3), compared with best listed language-model code-rendering baseline 0.187 / 0.165 / 0.116 and 25M-frame nearest-neighbour baseline 0.053 / 0.025 / 0.079. Adapting to a bent robot body reaches >0.36 link IoU within 250 steps; from-scratch training reaches 0.24 after 3 h.
- Split/leakage: test scene units are generated from disjoint random seeds. A unit is an 8-configuration trajectory rendered from four cameras; units are sampled into pairs. The paper says each unit contributes about 7 pairs (20 for colored WX200) before replacement. This is stronger than random image-pair splitting, but still synthetic within the same robot design family; it is not physical robot-camera validation or cross-embodiment policy transfer.
- Raw data/access: generated online from MuJoCo; paper describes the generator and training configuration, but no immutable pre-generated raw data archive or data release version was verified. Author project is available; model/data assets and independent data licence need separate verification.
- Reproducibility: FLUX.2 Klein 4B, LoRA rank/alpha 64, AdamW, 20 Euler sampling steps, guidance 2, 8 RTX 5090 GPUs; exact run steps and compute reported above.
- Decision: strong P-candidate, not main-list qualified until a retrievable, versioned raw-data artifact and licence are verified.

## Candidate B — AGIBOT WORLD 2026, Release 4: Physical Reasoning

- Official announcement date: 2026-10-23 (announcement describes Shanghai, 2026-10-22 release).
- Official announcement: https://agibot.com/news/newsroom/post-129
- Official dataset: https://huggingface.co/datasets/agibot-world/AgiBotWorld2026
- Current HF repository snapshot observed 2026-12-27: 26.9 TB total repository; PhysicalReasoning/opensourcev4-20261001 folder shows 3.35 TB. This is repository/folder storage size, not a count of episodes or usable uncompressed sensor payload. Do not sum folder sizes across overlapping or versioned directories without manifest analysis.
- Sample: dataset card identifies task3777/380098_380609.tar.gz, approximately 7 GB.
- Format: LeRobot v2.1; Parquet episode records and per-camera MP4; metadata includes state/action, task frames, 2D boxes, instruction segments, success/error/intervention frames.
- License: dataset card says CC BY-NC-SA 4.0 for data and code. Non-commercial and share-alike; not suitable for commercial redistribution.
- Release 4 content: same task goal under differing object quantities, occlusion, spatial occupancy, progress and action preconditions; nine named reasoning abilities; Easy/Medium/Hard; successful and erroneous samples.
- AI experiment status: official Release 4 announcement and card explain intended use but do not provide a Release-4-specific trained model, quantitative held-out benchmark, baseline table, or reproducible evaluation protocol. Thus fails the user's actual-AI-experiment main-list gate.
- Leakage controls for future experiments: split by original long-horizon episode, collection session, physical scene and task family before creating subtask segments, paraphrases, clips or image crops. All derived segments from one source episode must remain in one split. Avoid treating split_episode outputs as independent episodes.
- Decision: substantial dataset release update/candidate, not a formal D record or main-list P/D pair in this audit.

## Duplicate / version check — THUD++

- THUD++ is already registered as D62 in the repository's core index and has a dated 2026-12-03 audit. Do not create a duplicate.
- Scientific Data Version of Record first published 2026-08-06; arXiv preprint first submitted 2024-12-11; Zenodo dataset v1 published 2026-02-04. These are separate dates.
- Zenodo v1: DOI 10.5281/zenodo.18459791, 34.6 GB, CC BY 4.0; files include 20.0 GB RGB-D demo, 14.6 GB Unity emulator and 419.4 kB trajectory archive. Existing audit records the full RGB-D component is separately hosted and the trajectory archive was previously retrieved and checksum-verified. No new copy or identifier.

## Sources

1. https://arxiv.org/abs/2611.38420
2. https://jl6017.github.io/psrs/
3. https://agibot.com/news/newsroom/post-129
4. https://huggingface.co/datasets/agibot-world/AgiBotWorld2026
5. https://huggingface.co/datasets/agibot-world/AgiBotWorld2026/tree/main/PhysicalReasoning/opensourcev4-20261001
6. https://www.nature.com/articles/s41597-026-07993-8
7. https://zenodo.org/records/18459791
8. https://pmc.ncbi.nlm.nih.gov/articles/PMC13789845/

No raw data downloaded, extracted, cleaned, mirrored or hashed in this run. No local SHA-256 is claimed.
