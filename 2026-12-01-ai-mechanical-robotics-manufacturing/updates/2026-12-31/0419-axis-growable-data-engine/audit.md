# AXIS: A Growable Community-Driven Data Engine — evidence audit

Audit date: 2026-12-31 04:19 Asia/Shanghai  
Status: new research record; dataset access is gated and redistribution prohibited under the published access flow.

## Bibliographic identity
- Mengfei Zhao et al., “AXIS: A Growable Community-Driven Data Engine for Scalable Robot Manipulation”.
- arXiv:2607.21588v1; first submitted 2026-07-23. DOI: 10.48550/arXiv.2607.21588.
- This is a July paper, not a December first publication. The currently described AXIS data platform is continuously expandable; the paper snapshot and later platform catalogue must not be merged as if they were the same dated release.

## Dataset and access
- Paper snapshot: 207 tabletop manipulation tasks, 50K+ human demonstration trajectories, 60K+ task/scene variants; Franka Research 3 + parallel-jaw gripper.
- Each trajectory can include two-view RGB-D, robot/object state, action, task metadata and success labels. Processing includes success validation, filtering, static-segment removal, Savitzky–Golay smoothing, resampling, then Isaac Sim visual/physics augmentation.
- Current Hugging Face page for axisrobotics/Franka-Dataset reports 2.36 TB and a gated access flow. Its terms permit non-commercial academic research and education only; prohibit commercial use and redistribution, sublicensing, mirroring or making the dataset available to third parties. Access requires a request/login and agreement.
- A separate HF repository axisrobotics/Franka-Datasets-v2 reports 11 TB, but currently has no dataset card. Do not assume its exact contents, license, release date or episode count are identical to the paper snapshot.
- AXIS Skills Atlas is a separate 2026-11-06 snapshot of 11,199 task IDs / six main robot embodiments, with links to source datasets. It is a task catalogue, not 11,199 motion datasets or 11,199 episodes.
- A public sample is documented by AXIS Skills Atlas: Task 1001, 252 episodes, fixed-camera version about 1 GB. The complete corpus is not publicly redistributable.

## Actual AI experiments
- Main policy: π₀.₅ continual pretraining on AXIS-25% / 50% / 100%, followed by identical LIBERO fine-tuning and LIBERO-Plus evaluation.
- Overall LIBERO-Plus success: vanilla π₀.₅ 83.9%; AXIS-25% 84.7%; AXIS-50% 85.7%; AXIS-100% 88.8%; volume-matched RoboCasa365 pretraining 57.5%.
- Paper reports +5.8% relative improvement for AXIS-100% vs vanilla (88.8 vs 83.9, i.e. +4.9 percentage points) and +31.3 percentage points vs matched RoboCasa control (88.8 vs 57.5). The abstract's 5.8% is consistent with the relative gain, not a percentage-point gain.
- Perturbation results for AXIS-100%: camera 83.8%, sensor noise 96.2%, layout 85.5%, robot pose 78.2%. Same LIBERO-Plus task/perturbation rollout protocol is used across conditions.
- AXIS internal held-out task split is also used as a sanity check. The paper does not provide enough details in the surfaced text to certify every split at contributor/session level.

## Reproducibility and caveats
- Snapshot scaling is controlled at task level; the same π₀.₅ starting checkpoint, optimizer settings, gradient-step budget, LIBERO fine-tuning recipe and evaluation protocol are used across pretraining conditions.
- Do not claim sim-to-real transfer: the paper explicitly says the current dataset focuses on simulated Franka tabletop manipulation and sim-to-real remains open.
- The 50K+ trajectory figure is the paper snapshot, not a count verified by the later HF file inventory. HF repository byte totals are storage size, not episode counts.
- No data files were downloaded, extracted or redistributed in this audit. No local SHA-256 is claimed. Dataset terms expressly bar mirroring.

## Decision
Add as a research entry with a gated official data access route and explicit non-redistribution restriction. Do not mirror any raw data. Treat the 11 TB v2 repository and 11,199-task Skills Atlas as related but separately versioned resources pending a card/manifest audit.
