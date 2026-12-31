# 2027-01-01 07:19 Asia/Shanghai — CLAMP / IMPACT / RoboBuilder precision audit

## Decisions

- **Add D476 / P265: CLAMP** to the formal dataset index. The current official Hugging Face dataset card exposes a CC BY 4.0 dataset, full train/validation/test layout, baseline checkpoints and evaluation code. It is an unusually relevant mechanical-assembly/mechatronics perception benchmark.
- **Correct existing D230 / P216: IMPACT** bibliographic record. The dataset remains the already indexed IMPACT v1.1; this is not a duplicate dataset entry. The KIT institutional publication record now confirms the ACM Multimedia 2026 proceedings DOI and publisher-version date.
- **Do not add a new ID for RoboBuilder precision assembly (arXiv:2611.41336)** yet. The paper reports strong actual model evaluation, but the paper says tasks/metrics will be released; the author project page/data package and license were not independently confirmed in this pass.
- **Do not duplicate D101 RoboBuilder agentic co-design (arXiv:2611.23855)**. It is a different project and is already recorded as D101. The similar name is a collision, not a version relationship.

## D476 / P265 — CLAMP

**Title:** *CLAMP: A Sim-to-Real Benchmark for Closed-Loop Kinematic Pose Estimation and Assembly Reasoning*  
**Authors:** Kevin Murray, Randolph Beauregard Robert III, Petar Z. Duric, Zoran Duric.  
**Venue:** NeurIPS 2026, Evaluations & Datasets Track (official dataset card says accepted).  
**Paper DOI:** no DOI independently confirmed in the official card; do not invent one.  
**Dataset version:** no semantic release number shown; record as the official Hugging Face `main` snapshot observed 2027-01-01, not as a dated v1 release.

### Data inventory and units

- Seven equipment types: Cartesian 3D printer, CNC router, delta 3D printer, hydraulic jack, 6-DOF robot arm + gripper, robot quadruped, table saw.
- More than 2 million synthetic train images; synthetic validation is per-equipment.
- About 21,000 real test images from 210 scenes, approximately 100 frames per scene.
- Real test data approximately 60 GB; synthetic train/validation approximately 1.14 TB; baseline checkpoints approximately 31 GB.
- Curated preview sample approximately 1.4 GB. It contains one randomly sampled real frame from each of 15 scenes per equipment/configuration and five randomly selected synthetic training scenes per equipment/configuration (one frame each), plus overlays and visualizations.
- The official dataset card size category is 1M<n<10M; the image counts above are the useful unit-level description, not independent robot trials.

### AI experiments / evaluation evidence

Tasks:
1. Single-RGB-image kinematic pose estimation given a known kinematic model.
2. Per-bone/per-mesh assembly-state reasoning (present/absent).
3. Equipment object detection.

The released checkpoint inventory includes RoboPEPP, HoRoPose and CRAVES baselines, with approximately 19 GB, 11 GB and 0.7 GB respectively. The paper/official NeurIPS summary reports a RoboPEPP baseline and states that constrained pose sampling is important for closed-loop equipment, while kinematic estimation under part-removal/assembly perturbation remains weak. Do not convert that qualitative conclusion into an invented numerical score.

### Split and leakage audit

- Train and validation are synthetic; test is real (approximately 21,000 frames / 210 scenes).
- Each scene has a shared `equipment_pose.json` ground-truth state for all frames in that scene. Frames within one scene are therefore not independent experimental units. Any re-split or statistical uncertainty estimate must group by scene.
- The published split is domain-separated (synthetic to real), but it is not evidence of held-out equipment-family generalization: all seven equipment types occur in the benchmark.
- Real labels were recovered through multi-view constrained optimization and have a reported mean RMS reprojection error of 11 px on 4K images (<0.3% image width); residual CAD-to-physical mismatch and calibration error remain.
- The generator uses constrained pose sampling and stochastic part removal. Distractors and ground plane were disabled in the released synthetic data, a limitation for deployment robustness.

### License and redistribution boundaries

Dataset card: CC BY 4.0. This applies only to material the authors have rights to license: images, annotations, author-written kinematic specifications, and author-created meshes for CNC router, hydraulic jack and robot arm. Third-party CAD models are not redistributed; third-party trademarks, product designs and patents are not licensed. The other four equipment types provide rendered images/annotations but not third-party meshes. Do not mirror or reconstruct third-party CAD assets under this dataset license.

No raw sample was downloaded or mirrored in this pass. The official preview sample is 1.4 GB, so it is not a small representative extract for this run. No local checksum is claimed.

## P216 / D230 — IMPACT bibliographic correction (existing entry)

The KIT institutional record confirms:
- ACM Multimedia 2026 Dataset Track proceedings DOI: **10.1145/3767308.3838649**.
- Online since 2026-11-09; KIT publication date 2026-11-10.
- KIT publisher-version repository record says publisher version published 2026-12-16, with a separate institutional DOI 10.5445/IR/1000200691.

This publication metadata must not be confused with dataset version timing: IMPACT v1.1 was released in July 2026, and the preprint first appeared 2026-04-12. Keep D230's data version/date unchanged; populate its paper DOI field and retain the preprint URL as AI-evidence URL.

The author dataset repo's README still contains an older “under review” citation sentence, but the KIT institutional publication record is later and authoritative for the proceedings DOI. The author repository separately confirms v1.1, CC BY-NC-SA 4.0 data, Apache-2.0 code, 560 revalidated TAS-B annotation files and 117/560 RGB videos updated.

## Separate-name candidate: RoboBuilder precision assembly

*RoboBuilder: A Precision Assembly Benchmark for Robot Foundation Models*, arXiv:2611.41336, first submitted 2026-11-30. This is distinct from D101 *RoboBuilder: Agentic Robot Co-Design with Real-world Video Feedback in the Loop* (arXiv:2611.23855).

Precision paper: 295 tasks (280 short single-step + 15 long multi-step), Franka robot, up to four cameras; evaluates centroid positional success at 1/2/5/10 mm and 3D IoU. GPT-6 Astra direct language-goal result: 48.2% at 10 mm, 1.8% at 1 mm. CAD goals raise 1/2 mm to 4.6/14.3%; language goals plus Codex harness reach 5.7/15.7%. On 15 long assemblies, CAD + harness gets every part within 10 mm in only one assembly. A qualitative real-world study on two 3D-printed assemblies is reported. However, public task/data package, fixed release and license were not verified; candidate-only.

## Source hierarchy

Primary evidence used: KIT institutional publication record; official Hugging Face dataset card and its file inventory; official IMPACT author repository / benchmark protocol; arXiv full text for RoboBuilder precision. GitHub in the user's repository was used only for duplicate checking and delivery, not as a research source.
