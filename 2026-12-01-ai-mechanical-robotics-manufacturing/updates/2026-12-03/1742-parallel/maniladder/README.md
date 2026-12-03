# ManiLadder evidence package

Audit date: 2026-12-03 (Asia/Shanghai)

## Decision

**Include as a new robotics dataset/paper pair.** ManiLadder has a verifiable AI benchmark experiment, public versioned demonstrations, explicit release dates, a declared dataset license, fixed evaluation units, and a small legally reusable metadata sample. It is not already present in the current core index.

## Identity and dates

- Paper: *ManiLadder: Benchmarking Robot Manipulation Through a Categorized and Multi-Difficulty Level Task Ladder*.
- Authors: Chongkai Gao, Jieao Shi, Zhaoyu Mu, Yudi Lin, Xuanwei Liu, Wei Ken Ng, Baiye Cheng, Anqi Chen, Kerun Liu, Zhuoran Li, Xuchuan Huang, Haoyang Li, Shengjia Zhu, Nga Teng Chan, Yuxuan Zhang, Xingyu Chen, Lin Shao.
- arXiv `2611.16374v1`, first submitted 2026-11-12 06:42:31 UTC; generic DataCite DOI `10.48550/arXiv.2611.16374`.
- Raw dataset `Linslab/ManiLadder_Dataset`: created 2026-04-21, current fixed revision `15001badcd76321cffe2a84d198a50e1eab0da0d`, modified 2026-11-16.
- Preprocessed dataset `ChongkaiGao/ManiLadder_preprocessed_dataset`: created 2026-10-09, current fixed revision `a91a7a9ccf886d8392e8d82de7c6a4bed4b93eb8`, modified 2026-11-16.
- The old data predates the new paper; 2026-11-15/16 layout and wall-release updates are recorded separately and are not presented as a new 112-task collection date.

## Scale and release coverage

- Paper benchmark: 112 simulation tasks in 32 suites and four difficulty levels; 20 demonstrations per task, 2,240 trajectories at 20 Hz. Single-arm tasks use four RGB views and dual-arm tasks five, at 640×480.
- Current raw HF tree: 112 top-level task directories and 9,403 repository objects. The HF UI reports about 2.96 TB current logical file size; the API `usedStorage` field is 4,672,133,147,854 bytes and must not be treated as the same quantity.
- Current preprocessed HF tree: 102 top-level task directories and 11,387 repository objects. The HF UI reports about 3.72 TB; API `usedStorage` is 3,431,174,452,816 bytes.
- Thus the raw release covers all 112 paper tasks, while the current preprocessed repository covers only 102. The ten absent preprocessed task directories are listed in `derived/release_coverage.csv`; users must not call the preprocessed repository a complete 112-task tensor snapshot.
- Delivered representative metadata: `PickPlacePen-v1/metadata.json` has 20 episodes and 5,888 control steps; the fixed preprocessed `norm_stats.json` independently reports count 5,888, four cameras, state dimension 27, and action dimension 7. No video or trajectory payload is redistributed.

## Actual AI experiments

- Reference policy: about 50M trainable parameters, frozen RADIO visual encoder and a flow-matching Transformer policy; one model per task, 20 demonstrations, 40,000 optimization steps, batch size 256, evaluation every 5,000 steps.
- Test unit: exactly 50 evaluation episodes per task, using a fixed task-specific initialization-seed set shared across methods and separate from demonstration seeds. Success is binary per rollout.
- Reproducibility check: demonstrations were recollected and policies retrained for three random seeds across all 112 tasks; task-rank correlation was `0.958±0.006`, mean absolute success-rate change `5.67±0.361` percentage points, and level agreement `96.4±3.1%`.
- Alternative policies: π0.5 and GPT6-Astra. Level agreement with the reference calibration was 73.3% and 60.9%, respectively. GPT6-Astra receives the same 20 demonstrations plus up to 20 online exploration episodes, so it is not a compute/input-matched comparison.
- Multi-task result: a single π0.5 model trained across all 112 tasks reached 8.6% overall success versus 33.5% for per-task training.
- Real-world check: eight xArm tasks, 20 demonstrations and 50 physical trials per task (400 physical trials total). Success rates were 100/40/10/0% for four rigid tasks and 80/40/10/0% for four deformable tasks, broadly preserving the simulation ordering.

## Split, leakage and interpretation risks

- Demonstration seeds and evaluation initialization seeds are stated to be disjoint. There is no conventional train/validation/test split: task design and difficulty were iteratively modified using the reference policy's evaluation success until the target band was reached.
- Consequently the benchmark task definitions are **evaluation-shaped**. The fixed final 50 seeds are not a private holdout, and the same benchmark is used to compare methods after calibration. This is a high task-selection/benchmark-overfitting risk even though demonstration/test seeds are separate.
- Difficulty is operational, not policy-independent: 26.7% of tasks change level under π0.5 and 39.1% under GPT6-Astra.
- The paper reports 50 episodes per task but no confidence intervals for most per-suite and physical results. One success changes a task rate by two percentage points.
- Only eight of 112 tasks have physical counterparts; the released terabyte-scale dataset is predominantly simulation data.

## License and reproducibility boundary

- Both HF dataset cards declare MIT. No standalone `LICENSE` object is present at repository root in the fixed revisions. Treat MIT as the repository-level declaration, and preserve any embedded asset attribution or upstream terms when redistributing task assets.
- The raw HDF5/video and preprocessed payloads are not mirrored here. Use the fixed official revisions above.
- The paper states that task definitions, demonstrations, and evaluation protocol are frozen. This package verifies data revisions and representative metadata, but does not claim to have executed the 112-task Genesis benchmark or reconstructed the fixed seed manifest from the terabyte-scale release.

## Package contents

- `raw/*_hf_api.json`: official HF API snapshots.
- `raw/*_top_tree.json`: complete top-level tree snapshots used to count task directories.
- `raw/raw_README.md`, `raw/preprocessed_README.md`: fixed official dataset cards.
- `raw/PickPlacePen_metadata.json`, `raw/PickPlacePen_norm_stats.json`: complete small representative metadata at the fixed revisions.
- `derived/release_coverage.csv`: raw/preprocessed task coverage audit.
- `derived/paper_results.csv`: machine-readable experiment facts transcribed from the paper.
- `source_manifest.csv` and `SHA256SUMS`: provenance, size, license/status and checksums.

