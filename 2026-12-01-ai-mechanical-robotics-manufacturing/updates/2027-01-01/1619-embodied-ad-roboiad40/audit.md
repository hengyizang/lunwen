# Embodied-AD / RoboIAD-40 — candidate audit
Date: 2027-01-01 16:19 Asia/Shanghai

## Bibliographic record
- Paper: Xi Jiang, Zesheng Yang, Bingzhang Hu, Feng Zheng, “Embodied-AD: Industrial Anomaly Detection through Robotic View Acquisition”.
- First public version: arXiv:2612.24290v1, 2026-12-15 (UTC).
- Later version: v3, 2026-12-29 (third-party index; verify against arXiv version history before treating as definitive).
- DOI: 10.48550/arXiv.2612.24290.
- AAAI 2027 acceptance is reported in an indexed copy; proceedings publication details not yet independently checked.

## Dataset and benchmark
- RoboIAD-40 is newly constructed in SAPIEN simulation, with a Franka Panda 7-DoF arm, wrist RGB camera and co-moving light in a conveyor cell.
- 40 categories, 1,352 object instances, 64,896 images, 48 reachable views per instance, seven defect types.
- 1,192 held-out test objects (480 normal, 712 defective); four normal training instances per category.
- Built from Anomaly-ShapeNet meshes with added materials/defects. It is synthetic, not a real production-line capture.
- Data/code/simulator entry point: https://jam-cc.github.io/Embodied-AD/ and https://github.com/jam-cc/Embodied-AD ; dataset mirror indexed at https://huggingface.co/datasets/jiang-cc/RoboIAD-40.
- Dataset-specific licence/redistribution terms were not verifiable in the sources checked. Do not mirror data or assign a formal D identifier until the provider card/repository licence and inherited asset terms are confirmed.

## Actual AI/robotics experiments
- EAD uses frozen DINOv2 features, a learned reference-conditioned reconstruction decoder, 3D Gaussian normal templates and pose alignment. Active acquisition uses a deterministic/stateful coverage and evidence-guided controller; the paper explicitly says it uses no learned policy for view selection.
- On RoboIAD-40: passive EAD object AUROC 0.899, pixel AP 0.530; active EAD object AUROC 0.919 and pixel AP 0.600, using 15.1 views vs 48 for passive and a modeled 10.9 s vs 26.6 s.
- Online results are simulated, not physical robot trials. The time is modeled from assumed capture/inference/arm speeds; 126 s/category calibration is excluded.
- Cross-instance protocol: four normal training instances/category; test instances are distinct physical objects; 1,192 test objects.
- Sparse-view experiment trains on 12/48 views and reports seen/unseen nominal-view splits. Test poses are jittered, so no test pose exactly repeats a training pose.
- Baselines include SplatPose, SplatPose+, PIAD, PatchCore, UniNet and Dinomaly2. The paper says results are author reproduction runs.
- Important ablations: removing reference conditioning reduces object AUROC 0.899→0.850; removing pose estimation reduces it to 0.637; removing pose-conditioned score calibration reduces active AUROC 0.919→0.788.

## Risks and limits
- Fully simulated benchmark; physical robot validation and dynamic multi-object conveyor tests are future work.
- Object/instance-level split is stronger than same-instance image splitting, but source meshes derive from Anomaly-ShapeNet; check for source-mesh overlap with external pretraining or benchmark assets when making broad claims.
- Four normal training objects per category; development-category tuning and category-level selection should be preserved when reproducing.
- The reported active controller is not a learned policy. Do not describe its view selection as reinforcement learning.
- Licence, exact immutable dataset release/version and full download manifest remain unverified. No P/D identifier assigned; no core index change.

## Reproducibility notes
- Paper reports 3,000 AdamW steps per category, learning rate 1e-3 and weight decay 1e-4.
- RTX A6000 runtime basis: 86 ms per template and 285 ms for four batched templates; full per-view pipeline modeled as 0.3 s.
- Preserve paper version, dataset commit/release, simulator version, split manifests and random seeds in any replication.

## Sources
- arXiv full text: https://arxiv.org/abs/2612.24290
- Paper HTML/full text lines and appendix: https://arxiv.org/html/2612.24290
- Project page: https://jam-cc.github.io/Embodied-AD/
- Code: https://github.com/jam-cc/Embodied-AD
- Dataset index: https://huggingface.co/datasets/jiang-cc/RoboIAD-40
