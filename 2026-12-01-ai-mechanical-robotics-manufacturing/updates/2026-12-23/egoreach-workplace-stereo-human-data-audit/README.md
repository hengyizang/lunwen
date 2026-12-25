# EgoREACH — workplace stereo human-manipulation dataset audit

**Status: candidate only; no P/D identifier and no core-index change.**

- Paper: Jikai Wang et al., *EgoREACH: A Real-World Egocentric Dataset of Actions, Camera Trajectories, and 3D Hand Poses at Work*.
- First public version: arXiv:2612.17667v1, submitted 2026-12-10 21:05 UTC.
- Scope: 433 h calibrated stereo workplace video; 49,967 episodes; 1,243 recordings; 46.7M stereo frame pairs; 8 domains; 37 workplace types; 198 scenes; 9,809 tasks; 558,106 atomic-action descriptions; 79.9M annotated hands.
- AI/robotics evidence: StereoREACH combines Fast-FoundationStereo, DROID-W, RTMDet-m, RTMPose-m, WiLoR and MANO/factor-graph optimization. Independent multi-camera reference: 11 tabletop sequences / 53 min; hand MPJPE 15.7 mm. VITRA-style policy pretraining on 60 h and 100 robot demonstrations per task; six DexJoCo tasks, 38.3% mean success with up to four unseen distractors versus EgoDex 30.5% and VITRA 29.6%.
- Full dataset licence is not stated in the paper/project page. Toolkit code is Apache-2.0; the 254 MB demo episode is CC BY-NC 4.0. Do not infer the full dataset licence from either.
- The project page claims release/public files, but a verified full-dataset download endpoint, immutable dataset version, and full-data terms were not found in this audit. No data was downloaded, mirrored, or checksummed.
- Data split: paper reports site-held-out analysis for job recognition; the policy experiment uses fixed 100 robot demonstrations per task and evaluates simulation tasks. Do not treat the 38.3% as real-robot success or as a held-out real-world dataset test.
- Decision: retain as a high-value candidate pending direct full-data access and explicit dataset licence. No P/D number assigned.
