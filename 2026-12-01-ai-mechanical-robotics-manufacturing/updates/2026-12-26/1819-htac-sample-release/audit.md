# H-Tac / TTP — sample-release audit (candidate only)

Audit date: 2026-12-26 18:19 Asia/Shanghai

## Decision
Candidate-only; do not assign a P/D identifier or modify the core index yet. This is a substantive public-access update: the author project page links a downloadable Hugging Face sample package that was not present in the prior index. The sample is useful for schema inspection and small-scale experiments, but it is not the full H-Tac corpus and does not establish that all source components may be redistributed.

## Paper chronology and experiment
- Chi Zhang et al., *Human-Centric Transferable Tactile Pre-Training for Dexterous Robotic Manipulation*, arXiv:2607.01067 v1. The arXiv record says first submitted 2026-07-01 15:26 UTC; the author project page labels the preprint 2026-07-02. Preserve both time conventions; do not treat the July project-page label as a second paper version.
- DOI: 10.48550/arXiv.2607.01067 (arXiv DOI, not a journal DOI).
- TTP adds a tactile prediction expert alongside an action expert; both use flow matching. A Tactile-Action Manifold-Preserving Gating (MPG) mechanism stabilizes the shared action/tactile representation.
- Full H-Tac corpus described by authors: 160 h, 300+ tasks, 135k+ episodes. Three components: HOI-Tac (106 h, contact projected from public human interaction datasets to 351-taxel UniTacHand), DeskTask-Tac (37.2 h, human desktop tasks with tactile gloves and multi-view RGB), InternData-Tac (17.8 h, robot interaction data with MANO-projected contact).
- Simulation results (author project table): LIBERO average 97.4 without H-Tac pretraining vs 98.1 TTP; LIBERO-plus 73.4 vs 75.7; RoboCasa 52.3 vs 55.1.
- Real-robot normalized task progress (different task metrics normalized and aggregated by category): fine-grained 71.0% TTP without pretraining vs 96.7% TTP; contact-rich/fragile 49.7% vs 79.2%; visually ambiguous/occluded 26.7% vs 37.8%. Baselines include pi0.5, pi0.5+tactile, BeingH-0.5.
- Real-world platforms listed by authors: Franka, Realman, Inspire tactile hands, DM-Tac tactile grippers, DexBotic hands. OOD settings include new objects, object locations, visual appearances and materials.
- Important distinction: paper results use the full H-Tac training pipeline; the newly surfaced sample package has not been shown to be the exact corpus/version used in those reported experiments.

## Newly verified sample release
Official author-linked dataset: https://huggingface.co/datasets/BeingBeyond/H-Tac_Sample
- Repository commit snapshot visible in HF history: initial commit `738be75`; subsequent upload `dfdf7ab`, shown as Jul 6 (HF history page). Use commit `dfdf7ab` as the inspected revision, not the mutable `main` label.
- HF card reports 1.61 GB; the viewer reports 36,080 rows. The package README explicitly totals 98 complete episodes, 35,982 frames and 98 top-view videos. Preserve the 98-row discrepancy between the card's 36,080 viewer rows and README's 35,982 actual episode-frame total; do not silently reconcile.
- Included subsets:
  - DeskTaskTac/RawHandPip: 10 episodes, 10,974 frames, 10 videos.
  - DeskTaskTac/AprilTagPip: 4 episodes, 11,104 frames, 4 videos.
  - InternDataTac/curated__genie1_mano_tactile: 49 episodes, 7,553 frames, 49 videos.
  - InternDataTac/curated__lift2_mano_tactile: 35 episodes, 6,351 frames, 35 videos.
- Sample is LeRobot v2.1-style. DeskTaskTac carries 137-D TacGlove fields; InternDataTac carries MANO-based 351-D tactile pressure fields. It includes Parquet frame data, episode metadata, task records, schemas, per-episode JSON metadata and top-view MP4s. Loading code is not included; README says use a Parquet reader and metadata contract.
- It does NOT include the HOI-Tac 106-hour component of the full paper corpus.

## License and redistribution boundary
- The package contains a 1.08 kB LICENSE whose text is MIT License, copyright 2026 H-Tac dataset authors. However, the text is framed as permission for the “Software” and associated files; it does not clearly enumerate rights in third-party-derived HOI/interaction content or independently establish the rights of every source recording embedded in the sample. The sample itself contains DeskTaskTac and InternDataTac, while the paper's HOI-Tac component is absent.
- Do not mirror or redistribute the 1.61 GB sample until the authors confirm that the MIT notice applies to all data/media in the package and that no upstream source restrictions survive. Public download access is not itself proof of unrestricted data rights.
- Citation file requests citation of the TTP paper and the sample package.

## Reproducibility and leakage audit
- The visible sample is a single `train` split; no validation/test split or fixed held-out manifest is supplied. It is a sample release, not a benchmark split.
- Episode metadata contains episode_index, frame_index, timestamp, task_index/task, session_name/session_dir, episode_done, state/action, tactile and tactile_pred fields, plus video paths. These identifiers make it possible to group correctly, but no canonical split is supplied.
- For any independent experiment, split by complete episode and, where applicable, session, task family, source dataset and object; keep all derived frames, video frames and tactile predictions from an episode together. Avoid random frame/row splitting because adjacent frames are highly correlated and duplicate episode/video lineage would leak.
- Keep human DeskTaskTac and robot InternDataTac domain partitions explicit; do not claim cross-embodiment transfer from a random mixed-frame split.
- The 160 h / 135k+ episodes full-corpus statistics, 98 sample episodes, 35,982 sample frames, and HF viewer rows are different units and must not be added or conflated.
- The paper's public project page provides benchmark aggregates but this audit did not independently rerun training, verify the full-data training manifest, or download the 1.61 GB sample. No local extraction, cleaning, mirror, or local SHA-256 is claimed.

## Next gate for promotion
1. Obtain explicit author confirmation that MIT covers the sample's data and videos, including any third-party-derived content.
2. Capture a stable dataset commit and file manifest; download the sample and compute local SHA-256 for the exact package files.
3. Obtain the full experiment split manifest/configs or document that the paper results are not exactly reproducible from this sample.
4. Only then decide whether to assign a D identifier and promote to the core index.
