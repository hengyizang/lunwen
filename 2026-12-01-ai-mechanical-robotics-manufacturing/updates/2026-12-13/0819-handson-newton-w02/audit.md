# HandsOn 2026-12-12 Newton/W02 and privileged-state update

## Classification
Substantive release update to existing **P211 / D225**; not a new paper or dataset identity. Original paper: Luo et al., *HandsOn: A Large-Scale Simulation Benchmark for Generalizable Dexterous Manipulation*, arXiv:2610.26765 v1, first submitted 2026-10-19, DOI https://doi.org/10.48550/arXiv.2610.26765.

## Newly published data (official Hugging Face dataset card, 2026-12-12)
1. **PhysX/Wuji1 privileged-state supplement:** per-frame object poses, articulation states, robot joints, velocities and validity masks for the existing 18,000 episodes / 6,053,555 frames. The card says original LeRobot files and splits are unchanged. This is additional state annotation/reconstruction material, not 18,000 new episodes.
2. **Newton + ROKAE AR5 / Sharpa Wave W02:** 10,000 raw SolverSteel trajectories, 5,439,036 timesteps at 30 Hz. The selection is the shortest 200 recordings per each of the 50 Core tasks, ties by episode ID. The release is raw Newton/Zarr trajectories with replay assets, not pre-rendered LeRobot episodes. It has **no assigned train/validation split**. The complete listed download is 298.67 GB (400 shards); one shard may be downloaded separately.
3. Existing Newton/Wuji Hand 2 release remains a separate 10,000-trajectory source collection (7,077,577 timesteps); do not merge counts across embodiments/backends without preserving provenance.

## Existing benchmark and AI evidence
The paper reports 18,000 curated PhysX/Wuji1 episodes, 6,053,555 frames at 30 Hz (~56.1 h), 15,178 train episodes from 895 collection sessions and 2,822 validation episodes from 155 sessions. Three synchronized camera videos per episode; 52-dimensional measured state and 52-dimensional absolute world-palm action. Session-level train/validation isolation is specified. The benchmark has Core-50 and evaluation-only Transfer-16.

The paper compares diffusion, VLA, world-action and prompted VLM/controller methods. Best trained multi-task policy reaches 29.1% Core-50 task-macro success. Zero-shot GPT-6 move_eef baseline reported 5.2% Core-50 and 1.9% Transfer-16 over 660 trials. The project page also lists later prompted-controller evaluations, but this audit excludes those later scores from the evidence set because the accessible record was the code-hosted project changelog rather than an independently verified publisher/author data release. The paper's own trained-policy and zero-shot results above are retained.

## Leakage / evaluation cautions
- PhysX/Wuji1 split is session-level; retain it. The dataset card explicitly warns validation is not necessarily unseen to models pretrained on source recordings.
- Newton/W02 has no provided train/validation split. Any new training/evaluation must split by full trajectory and preferably source collection session/task/object, not frames or adjacent windows.
- 10,000 is trajectory count; 5,439,036 is timestep count. Do not conflate with 18,000 episodes or 6,053,555 frames from PhysX/Wuji1.
- Dataset card's MIT license applies to dataset/reader as stated there; third-party source assets retain their own licenses. Preserve notices and verify each asset's provenance before redistribution.
- Simulation data does not establish real-robot safety. The paper includes qualitative real-robot rollouts, not a large statistical real-world benchmark.

## Reproducibility and access
Official dataset card documents LeRobot v2.1 reader, split metadata, normalization statistics, source manifests, per-file SHA256 manifests, and a download workflow. The PhysX/Wuji1 corpus is ~111 GB per card's download note; the overall HF repository reports 609 GB total across supplements and Newton releases. Do not treat these different scopes as contradictory single-package sizes. No binary data was downloaded or locally hashed in this audit; SHA256 values are publisher-provided manifests only.

## Sources
- Paper: https://arxiv.org/abs/2610.26765
- Official dataset card and dated release notes: https://huggingface.co/datasets/Cyan666/HandsOn-Datasets
- Author project/release documentation: https://github.com/TsinghuaC3I/HandsOn
