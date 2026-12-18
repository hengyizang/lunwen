# 2026-12-13 10:19 Asia/Shanghai — FINEST / DaP / SharpaDex audit

## Decision summary
- **P273 / D484: Dataset as Policy (DaP) + SharpaDex v1.0 — accept.** New paper paired with an already public 2026 dataset; keep paper-first-public date and dataset release date separate. The dataset is directly downloadable from the provider's Hugging Face dataset repository, and the provider's own site states CC BY-NC 4.0. It is non-commercial only; do not mirror/repackage the corpus in this repository.
- **FINEST — candidate only, no P/D number.** Strong reproducible benchmark paper and detailed official project documentation, but the official project page explicitly says “Dataset Coming soon”; do not claim the 7,500 trajectories are currently downloadable.
- **DexHOI — candidate only, no P/D number.** 272 sequences / 17 tasks / 11M frames at 8 synchronized 400Hz cameras, with three stated benchmarks. Official immutable release, license, and access terms were not independently confirmed in this run.

## P273 — Dataset as Policy: Generalizing Dexterity through Agentic Composition
- Authors: Jingliang Li, Daoyuan Zhu, Jindou Jia, Jiahua Dong, Tuo An, Yuxuan Hu, Yuman Gao, Jianfei Yang.
- First public version: arXiv:2612.14378v1, submitted 2026-12-09 05:40:24 UTC. arXiv DOI: 10.48550/arXiv.2612.14378 (archive DOI; not a journal DOI).
- Affiliations: Sharpa Robotics; Nanyang Technological University.
- Method: segment teleoperation episodes at fingertip contact changes; build a graph of contact snippets with compatible initial/final hand states; a coding agent retrieves and composes snippets, adapts contact placements using stereo vision and fingertip tactile feedback, and writes motions absent from the snippets. The method does not train a policy for its primary transfer experiments.
- Real hardware: Sharpa North, two 22-DoF SharpaWave hands with tactile sensors on every fingertip. Evaluation robot is same model as the dataset robot but uses a different table, background, lighting, mounting and camera placement.
- Actual experiments: 50 real-robot trials across five cases, 10 per case. DaP 40/50 (80%); RAX coding agent without snippets 9/50 (18%); pi0.5 fine-tuned on all 59 SharpaDex tasks 0/50. Per-case DaP: unseen bottle cap 1 9/10; narrow-neck glass bottle 4/10; bottle 3 9/10; pick/place under flashing colored light 10/10; novel eight-stage salt task 8/10. For a separate data-engine task, 50 verified DaP runs fine-tune pi0.5, which reaches 9/10 on fruit placement; DaP itself reaches 10/10. These are small task-specific trial counts, not broad population estimates.
- Dataset contribution: SharpaDex v1.0, **pre-existing data**, 300 hours real bimanual teleoperation, 28,993 episodes, 59 tasks, two 22-DoF hands, 10 fingertip tactile sensors with 6-axis force/deformation images, four cameras, 65 joint states/actions, 30 fps; 224,087 time-aligned language segments. Formats LeRobot v3.0 and v2.1; these are two exports of the same dataset, not separate samples.
- Dataset date/version: provider cites SharpaDex v1.0 (2026) but does not expose a precise initial publication date on the official landing page. Do not substitute the paper's 2026-12-09 submission date for the dataset's release date. Record reviewed on 2026-12-13.
- License: provider's own site explicitly states **CC BY-NC 4.0**. Non-commercial use only. Third-party assets may retain separate terms. Do not redistribute data in this repository.
- Access: official dataset landing page links to https://huggingface.co/datasets/Sharpa-Robotics/SharpaDex-v1.0 and supports cloning selected tasks or the full dataset via Git LFS. Provider viewer exposes episode-level cameras, touch, joints and language.
- Reproducibility: task-level examples and protocol are on the paper project page; dataset episodes are browsable. No official train/validation/test benchmark split is stated on the provider landing page. For new evaluation, split by complete episode and collection season/session, and preferably task/object/scene; never random-split frames or contact snippets. Dataset and test robot share the same robot model, so this is not cross-embodiment validation.
- Leakage/generalization risks: contact snippets extracted from source demonstrations are the knowledge base, so evaluation episodes must not overlap those demonstrations. Paper states test scenes differ in table/background/light/mount/camera, but robot embodiment is the same. Each of five cases has only 10 trials. Bottle 2 is materially harder (40%). The 80% aggregate is a five-case macro aggregate, not 50 independent task families.
- No raw data downloaded, extracted, cleaned, or re-distributed in this run. No local checksum calculated. No claim of checksum verification.

## Candidate — FINEST
- Paper: Pengwei Zhang et al., *FINEST: A Benchmark for Submillimeter Robotic Insertion with Exploratory Demonstrations and Force Feedback*, arXiv:2612.04960v1, first submitted 2026-12-03 04:27:39 UTC; DOI 10.48550/arXiv.2612.04960.
- Official project page reports 10 insertion tasks (five peg-in-hole geometries, Type-C, USB-A, charger, gear meshing, peg-gear assembly), 7,500 successful trajectories and 5,032,287 trajectory steps. MuJoCo and MJLab support; observation global/wrist RGB, end-effector position/6D rotation, optional six-axis wrist force/torque; actions incremental end-effector poses at 50Hz with 500Hz Cartesian control.
- Five policies: ACT, Diffusion Policy, pi0.5, ViTacFormer, Reactive Diffusion Policy. Ten-task macro success rises from 10.3–15.5% (direct demonstrations) to 68.1–77.7% (exploratory demonstrations); real Flexiv Rizon 4s on three tasks, 20 trials/condition, ACT average rises from 16.7% direct/no F/T to 66.7% exploratory+F/T.
- Critical access status: official page explicitly labels Dataset “Coming soon”. Code/docs appear accessible, but no downloadable demonstration corpus verified. Thus do not assign a D number or claim raw data availability. Real-world tests cover only three tasks, one policy and 20 trials/condition; standard benchmark begins with part already grasped.

## Candidate — DexHOI
- Paper arXiv:2611.39826; first public date needs exact arXiv metadata confirmation before formal registration.
- Abstract states 8 synchronized cameras at 400Hz, 272 sequences, 17 dexterous tasks, about 11 million frames; benchmarks: egocentric hand reconstruction, hand-conditioned object dynamics prediction, dexterous robot learning.
- This is human hand-object interaction capture, not native robot action trajectories. Need official author dataset page, exact release/revision, license, access agreement, file manifest, split protocol and benchmark scores before inclusion. Do not infer these from third-party catalogs.

## Sources and verification
See sources.md. No existing GitHub material was used to identify or substantiate research candidates; GitHub is used only for this delivery.
