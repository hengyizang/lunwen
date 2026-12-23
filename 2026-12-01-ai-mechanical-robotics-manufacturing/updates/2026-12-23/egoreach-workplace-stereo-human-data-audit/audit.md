# Technical and reproducibility audit

## Identity and chronology
- Exact title: *EgoREACH: A Real-World Egocentric Dataset of Actions, Camera Trajectories, and 3D Hand Poses at Work*.
- Authors: Jikai Wang, Tianrui Wang, Justin Yue, Bowen Wen, Ziqian Wang, Kuan Fang, Hang Qiu, Xiaochen Liu, Yu Xiang.
- arXiv:2612.17667v1, submitted 2026-12-10 21:05 UTC. The arXiv-issued DOI is 10.48550/arXiv.2612.17667 (registration described as pending on the arXiv page). No journal publication date is asserted.

## Data
- 433 h, 49,967 episodes, 1,243 recordings, 46.7M stereo frame pairs.
- 8 domains, 37 workplace types, 198 scenes; manufacturing/logistics contributes 133 h.
- 9,809 tasks / 3,703 task types / 18 categories; 558,106 time-aligned descriptions; 79.9M annotated hands.
- Recordings were collected June–September 2026 on 129 devices. 609 h were collected before filtering to 433 h.
- All released episodes pass human QA; selection requires gyroscope-consistent camera rotation, no walking/rapid head turns, and a wearer hand annotation at least every 2 s.
- The full dataset's licence and stable version identifier are not stated in the sources examined. Toolkit code is Apache-2.0, and only its 254 MB demo episode is explicitly CC BY-NC 4.0. These terms must not be conflated.

## Actual AI experiments
1. StereoREACH annotation pipeline: Fast-FoundationStereo metric stereo depth; DROID-W camera tracking; RTMDet-m and RTMPose-m hand detection/keypoints; WiLoR MANO estimates; factor-graph shape/pose fitting and temporal refinement.
2. Independent reference: 11 tabletop sequences, 53 min, multi-camera reference; StereoREACH hand camera-frame MPJPE 15.7 mm versus EgoHand 21.6 mm. Camera ATE 4.4 mm.
3. Hand-pose transfer: HaMeR/WiLoR fine-tuning with equal added-data budgets, evaluated on HOT3D, ARCTIC and H2O; the paper reports improvements on several unseen datasets, but gains are not uniform for every model/metric.
4. Robot policy: VITRA-style model pretrained on 60 h EgoREACH and fine-tuned on 100 teleoperated demonstrations per task; six DexJoCo simulation tasks. With up to four unseen distractor objects, mean success is 38.3% vs EgoDex 30.5% and VITRA 29.6%; standard-condition mean 62.8%. This is simulation, not physical-robot validation.

## Leakage and limitations
- The 11-sequence reference evaluation is a separate laboratory capture, not a random split of the 433 h corpus.
- Job recognition explicitly holds collection sites out, with 20 motion features, 26.4% balanced accuracy vs 7.1% chance.
- Robot-policy evaluation uses DexJoCo tasks and 100 robot demonstrations per task; the article does not claim a real-robot rollout for this result.
- Human-video pretraining and policy fine-tuning protocols are detailed in the supplementary sections; do not compare across papers without matching data and demonstration budgets.
- The dataset is curated: excludes walking and rapid head turns, so it is not an unbiased sample of all workplace motion.
- Worker consent and face/license-plate blurring are described; this does not substitute for a data licence or resolve redistribution rights.

## Decision
Candidate only. No P/D ID, no core index update, no dataset mirror, and no SHA-256 claimed until the full dataset artefact and terms are directly verifiable.
