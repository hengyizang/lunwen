# Audit — HandsOn v1.1 / DexCanvas v3 and newly accessible dexterous datasets
Date: 2026-12-31 01:19 Asia/Shanghai

## P267 / D477 — HandsOn: large-scale simulation benchmark for generalizable dexterous manipulation

### Publication and version
- Paper: Tianwei Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*.
- arXiv: 2610.26765 v1, first submitted 2026-10-19; accepted ICLR 2027 on 2026-12-16.
- DOI: 10.48550/arXiv.2610.26765.
- Benchmark evaluator v1.1 released 2026-12-21 (tag v1.1 / package 1.1.0). This is an evaluator/task-semantics revision, not a new demonstration dataset version.
- Seven tasks changed interaction or scoring rules. Examples: laptop hinge now passive with friction; screwdriver placement uses collision geometry. Demonstration data is unchanged.

### Dataset and access
- Official HF dataset: Cyan666/HandsOn-Datasets, dataset card declares MIT; main repository page reports about 111 GB for the paper corpus.
- PhysX/Wuji1 corpus: 18,000 curated trajectories, 6,053,555 timesteps at 30 Hz; 15,178 train / 2,822 validation; three synchronized RGB streams per episode. Separate privileged-state supplement covers the same episodes/frames.
- Newton + Wuji Hand 2: 10,000 raw trajectories / 7,077,577 steps, released 2026-11-08; 200 shortest trajectories per each Core task, no assigned train/validation split.
- Newton + Sharpa Wave W02: 10,000 raw SolverSteel trajectories / 5,439,036 steps / 50.36 hours at 30 Hz, released 2026-12-12; 200 shortest per Core task, no assigned split. Dataset subfolder reports about 299 GB.
- The two Newton additions are separate raw collection releases, not extra samples in the 18,000-episode PhysX paper corpus. Do not combine split counts or claim they are pre-rendered LeRobot episodes.
- Dataset/reader MIT notice applies as declared by the dataset card. Third-party simulator, robot and task assets retain source-specific terms; preserve NOTICE and attribution, and audit asset-specific restrictions before redistribution.

### Actual AI experiments
- Paper evaluates ten methods: five VLA models, three WAM models, single-task Diffusion Policy and a prompted GPT-6 controller.
- Core-50: 50 demonstration-backed tasks; 16 Transfer-16 tasks have no target-task demonstrations and test asset/relation transfer, skill composition and deformable manipulation.
- Best trained multi-task policy OpenWAM: 1,453/5,000 episodes, 29.1% task-macro success (95% task+episode bootstrap CI 22.8–36.0). FastWAM 26.4%; pi0.5 24.9%; DM0.5 21.4%.
- Transfer-16 is substantially harder; three deformable tasks are unsolved by every evaluated checkpoint. GPT-6 zero-shot move_eef paper experiment: 26/500 Core-50 (5.2%) and 3/160 Transfer-16 (1.9%), 29/660 total.
- Later author project update reports GPT-6.3 Astra 110/660 (16.7%) under a 100-call budget. Keep this as a separate later run/model/version, not a replacement for the paper GPT-6 experiment.
- v1.1 paired evaluator sensitivity check: 11 policies × 25 matched accepted initial candidates per task in three examples. Open Laptop 114/275 (41.5%) →109/275 (39.6%); Lift Carton 84/275 (30.5%)→130/275 (47.3%); Pass Screwdriver 156/275 (56.7%)→201/275 (73.1%). These are descriptive paired reruns; different rollouts and simulation variability mean not all outcome changes are caused solely by the scorer.

### Reproducibility and leakage cautions
- Core-50 split is trajectory-level: 46–463 training trajectories/task (median 268); validation is separate. Transfer-16 has no target-task demonstrations. Do not randomly split frames from the same episode.
- Prompt split is separate from episode split: 32 train / 8 held-out paraphrases per 91 task-goal pairs. Use prompt_split=unseen for held-out language testing.
- Paper benchmark trial protocol: 100 episodes/task for trained checkpoints; GPT-6 used ten/task due to API/time budget. Model pretraining and compute differ; architecture-only comparisons are not justified.
- Newton additions have no prescribed train/validation split; shortest-duration selection biases the set toward shorter successful recordings. Collection success labels are not independent physical replay certification.
- Evaluator v1.1 historical scores remain tied to the evaluator versions used at submission time. Use a clean v1.1 checkout for new runs; do not mix evaluator versions in a single result table.

## P268 / D478 — DexCanvas v3 paper revision and public dataset release

### Publication/version chronology
- Paper: Xinyue Xu et al., *DexCanvas: Bridging Human Demonstrations and Robot Learning for Dexterous Manipulation*.
- arXiv: 2510.15786. v1 first submitted 2025-10-17; v2 2025-10-23; v3 materially revised 2026-11-03. DOI 10.48550/arXiv.2510.15786.
- Do not describe this as a paper first published in 2026; the 2026-11-03 event is v3.
- Public HF dataset currently exposes revision snapshot associated with release_manifest commit 6e0e73e (verified). The exact first-publication date of the full dataset is not stated on the accessible card; record it as undisclosed rather than infer it from paper dates.

### Data, scale and license
- HF: Dex-GEM/DexCanvas. ODbL v1.0 database license; NOTICE_ASSETS.md carries third-party hand/object asset attribution and separate rights notes.
- 111,857 complete right-hand trajectories; 55,442,683 frames; 96,484,004 contact records; 894 Parquet shards; 68,258,536,960 bytes of trajectory data.
- 21,079 deduplicated dual-camera captures; 22,212,754 JPEG images; image archive bytes 889,081,047,040. Total repository is roughly 958 GB. Do not mistake the 7,000 simulated hours claimed by the paper pipeline for recorded source hours.
- 70 hours of optical motion capture seeded the hybrid real/synthetic pipeline; 21 manipulation types. 8 MANO hand-shape identities and 22 object categories.
- A 37 MiB sample split contains 56 complete, unmodified trajectories and covers all 22 object categories, 8 hand shapes and 18 canonical action labels. This run did not successfully download it; no extraction or local checksum is claimed.
- The camera streams are capture provenance, not aligned frame-level video-action inputs: all 42,158 streams have timestamps_available=false, and camera intrinsics/extrinsics are not released. Do not claim this is a fully synchronized egocentric vision-action corpus.

### Actual AI experiments
- RL-based real-to-sim force reconstruction reproduces 87.5% of captured demonstrations; succeeds on 80.9% of rollouts from perturbed initial object poses; 72.5% on six YCB objects absent from capture set.
- Diffusion Policy with DexCanvas contact features succeeds 82.2% vs 67.5% without contact features, over 18,522 trials.
- Contact-driven retargeting transfers demonstrations to two dexterous robot hands.
- Dataset card exposes only a train split. The 18,522 policy trials are an experiment-level evaluation, not a published trajectory-level train/test split for the released dataset. A reproducible new study should split by source capture/trajectory and object identity; never split adjacent frames or derived synthetic rollouts across train/test.
- The dataset's integrity reports declare full-row scans and image hash verification; these are publisher-provided checks, not a checksum independently recomputed in this run.

## Candidate-only release notes (not promoted to the formal main list)

### DexJoCo2
- Official project page announces 1,800 human demonstrations across 18 visuotactile tasks, 1,007,526 synchronized frames, 240×240 tactile resolution.
- Two releases cover the same demonstrations: LeRobot v3.0 19.32 GB; raw Zarr 46.85 GB with float32 fingertip deformation depths in mm. CC BY 4.0 is declared for DexJoCo2-Raw; keep views/trajectories from the same demo in the same split and mask privileged object/reset/task state from policy inputs.
- No new paper-level AI experiment on this DexJoCo2 release was verified in this run; therefore it remains a data-release candidate, not a new main-list item.

### Bench2Dex Tactile 2.0
- ModelScope card reports Apache-2.0, 397.96 GB, updated 2026-12-11. Authors state improved tactile coverage and patch alignment across 12 dexterous hands.
- Paper/project benchmark: 26 long-horizon tasks, 12 hands, approximately 1.3K human-teleoperated demonstrations; baselines include ACT, Diffusion Policy, pi0.5 and GR00T N1.5.
- ModelScope default card does not supply a detailed file-level dataset description; the benchmark website says dataset and asset licenses are listed in the release. Do not treat the repository MIT code licence as blanket asset permission. v2.0-specific evaluation delta was not verified, so retain as a version watch rather than a new main-list entry.

## Download / redistribution actions in this run
- No raw dataset files were downloaded or mirrored. A direct attempt to retrieve the 37 MiB DexCanvas sample was blocked by the current runtime's URL-access gate; no local SHA-256 or extraction is claimed.
- No data files are copied into the user repository. Only bibliographic, protocol and provenance audit text is delivered.
