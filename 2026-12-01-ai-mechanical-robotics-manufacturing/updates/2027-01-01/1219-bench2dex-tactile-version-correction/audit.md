# Bench2Dex tactile-version and evaluation correction
**Audit date:** 2027-01-01 12:19 Asia/Shanghai  
**Disposition:** addendum to the existing Bench2Dex candidate audit; no new P/D identifier; no core-index edit.

## Material correction

The prior candidate note correctly recorded the December 2026 Tactile 2.0 release, but its description of the published baseline results needs an explicit version boundary. The authors' response in the official Bench2Dex issue tracker states that **all tactile results currently shown on the leaderboard were evaluated with the previous tactile data**, and that rerunning on the updated dataset may be considered in the future. Therefore, published tactile-vs-vision comparisons must not be attributed to Tactile 2.0 or presented as validated results on the new tactile alignment.

## Primary-source release status

- The author project site and repository announce Bench2Dex Tactile 2.0 in December 2026, describing improved tactile coverage and patch alignment across all 12 dexterous hands.
- The ModelScope Tactile 2.0 dataset card lists Apache License 2.0, 397.96 GB, and an update date of 2026-12-11. The card is a generic template and does not itself provide a detailed file inventory or split manifest.
- The benchmark paper was first publicly posted on arXiv on 2026-09-14 (arXiv:2609.15726). It describes 26 bimanual tasks, 12 hand embodiments, approximately 1.3K human-teleoperated demonstrations, and simulated visuo-tactile observations. It explicitly cautions that simulated tactile maps are not measurements from physical tactile hardware.

## Official issue evidence and evaluation consequence

In Bench2Dex/Bench2Dex issue #19, a user reported apparently blank tactile maps despite contact. The maintainers responded that tactile sensing surfaces had been improved and aligned across all 12 hand models, and pointed to the Tactile 2.0 ModelScope release. In a follow-up, the user asked whether the existing tactile leaderboard entries should be rerun; the maintainer replied that all tactile leaderboard results had been obtained using the previous tactile data and that reruns might be considered in the future.

Consequences:
1. Keep historical baseline numbers, but label their tactile input as the pre-2.0 revision.
2. Do not infer that the published ACT, Diffusion Policy, pi0.5, or GR00T N1.5 numbers validate the Tactile 2.0 release.
3. Any future Tactile 2.0 comparison must pin the dataset revision, tactile robot-asset revision, evaluator/code commit, policy checkpoint, seed, and episode budget, and report matched tactile/no-tactile runs.
4. The 397.96 GB dataset-card size is not a trajectory count and must not be added to the paper's approximately 1.3K demonstration count.

## Additional split and quality warning (secondary catalogue; not yet provider-confirmed)

The Open-X-Tactile catalogue's Bench2Dex_OXT entry identifies version 1.0.1 and reports 2,600 episodes representing 1,300 motion trajectories with two scene-appearance variants each. It flags 182 all-zero tactile episodes and 734 episodes with a false source success flag, says those flags were not re-evaluated, and warns that paired appearance variants must remain in the same split. It also states the tactile values represent simulated contact/proximity rather than measured force or physical sensor recordings.

These figures come from a community catalogue rather than the dataset provider's own card. Treat them as a high-priority audit lead, not as an independently verified defect count. Before training/evaluation, inspect the exact downloaded manifest and recompute tactile nonzero/contact consistency and task-success labels. Keep each paired appearance variant in the same split to avoid leakage.

## Reproducibility / scope

The author repository documents Isaac Sim 5.1.0, Isaac Lab v2.3.2, Python 3.11, PyTorch 2.7.0 CUDA 12.8, and baseline pipelines for ACT, Diffusion Policy, pi0.5, and GR00T N1.5. These environment pins are useful, but they do not substitute for a Tactile 2.0 benchmark rerun. The benchmark is simulation-based; no physical tactile-sensor generalization claim should be inferred.

## Licence and redistribution

The ModelScope Tactile 2.0 card labels the dataset Apache License 2.0. The author code repository displays MIT. Do not assume that code, robot assets, checkpoints, and all third-party embodiment assets share one licence; preserve component-level notices. No data binaries were downloaded or mirrored in this audit.

## Sources

1. Paper first-public record (2026-09-14): https://arxiv.org/abs/2609.15726
2. Author project site and benchmark summary: https://bench2dex.github.io/
3. Author repository, release notes and environment instructions: https://github.com/Bench2Dex/Bench2Dex
4. Official maintainer issue and response on tactile defect / leaderboard version: https://github.com/Bench2Dex/Bench2Dex/issues/19
5. ModelScope Tactile 2.0 dataset card (Apache-2.0; 397.96 GB; updated 2026-12-11): https://www.modelscope.cn/datasets/Bench2Dex/Bench2Dex_tactile2.0
6. Open-X-Tactile catalogue record (secondary; version 1.0.1 and split/quality warnings): https://open-x-tactile.github.io/

## Verification boundary

No full dataset download, per-episode extraction, checksum, or independent policy rerun was performed. The 182 / 734 counts remain secondary-catalogue claims pending provider-manifest verification. No new P/D identifier is assigned, and no core index is changed.
