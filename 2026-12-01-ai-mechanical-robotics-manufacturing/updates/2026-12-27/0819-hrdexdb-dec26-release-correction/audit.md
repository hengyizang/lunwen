# HRDexDB — 2026-12-26 release correction audit

## Decision
Candidate / release-correction audit only. Do not assign a new dataset identifier in this batch. The paper provides an evaluated AI-based reconstruction/tracking pipeline, but explicitly does not yet provide downstream closed-loop policy-learning baselines. Existing paper and data are old; this is a substantive dataset release correction dated 2026-12-26, not a new paper.

## Primary sources
- Paper: https://arxiv.org/abs/2604.14944 (v1 first submitted 2026-04-16; this is not a December paper).
- Current author dataset card: https://huggingface.co/datasets/HRDexDB/HRDexDB/blob/main/README.md
- Current dataset browser: https://huggingface.co/datasets/HRDexDB/HRDexDB
- License declared by dataset card: CC BY-NC 4.0.
- Current repository snapshot observed 2026-12-27; README's visible commit at review time: a8cadaf (verified page commit; main remains mutable).

## 2026-12-26 material correction
The author dataset card announces:
- Restored 152 missing camera videos and 11 arm/hand files for inspire_f1/banana/2.
- Robotiq 2F-85 release now retains only episodes with v2 object poses.
- Removed 95 Robotiq episodes without v2 object pose annotations; original episode IDs unchanged.
- Existing users are instructed to use the updated metadata/episodes.parquet to select the current release.
- Empty Inspire DFTP tactile arrays are now marked unavailable.

This is a genuine release-state correction, not merely a paper revision. Re-download/re-index the affected subset if previously using Robotiq 2F-85 or the named Inspire F1 capture.

## Current scale and units (do not conflate)
- Dataset card: 2,608 published episodes, 101 objects, 58,675 camera streams, five embodiments.
- Study protocol: 3,215 trials recorded (paper Table II); study trials are not identical to published episode count.
- Current Robotiq 2F-85 subset: 504 episodes, 90 objects, 11,355 camera streams, 437 verified human pairings; all 504 have v2 object poses and grasp outcomes (469 success, 35 failure).
- Hugging Face metadata viewer currently exposes 47.3k camera rows; these are camera-stream metadata rows, not episode count.
- Dataset browser reports 1.57 TB total repository size. This is repository storage, not sample count.
- Paper's original abstract reports ~1.4K grasping trials; use the current dataset card's 2,608 published episodes for present release coverage, and keep paper study trials separate.

## Actual AI / computational experiment
The paper uses:
- HaMeR for per-view 2D hand keypoints, RANSAC triangulation and MANO fitting.
- SAM3 masks for subject-specific shape/silhouette optimization and object masks.
- FoundationStereo for dense depth.
- FoundationPose for object 6D pose initialization and temporal tracking.
- PyTorch nonlinear refinement for camera-to-robot hand-eye calibration.

Quantitative evaluation:
- Object pose consistency measured on 20 objects, each with two independent static captures.
- Mean Vertex Distance falls from 1.71 mm with 4 camera views to 0.83 mm using all 21 views.
- This evaluates reconstruction/tracking consistency, not a trained robot policy or manipulation success benchmark.
- The paper explicitly says comprehensive downstream closed-loop policy-learning baselines are future work.

## Split, leakage and reproducibility
- Dataset metadata declares a single `train` catalog; it is the complete published catalog, not a benchmark train split.
- No canonical episode-level train/validation/test manifest is declared.
- Human/robot pairs share object and grasp intent. For evaluation, group by object ID and paired episode, then by capture session/operator; keep every camera stream, tactile stream, pose sequence and derived frame from an episode in one split.
- Do not randomly split camera rows or frames: 58,675 camera streams are nested within 2,608 published episodes.
- The 2026-12-26 Robotiq correction changes release inclusion and must be reflected by re-reading current episodes.parquet; do not rely on a previously cached list of IDs.
- Availability caveats: raw arrays may be missing or empty; timestamps, video and pose lengths can differ. Inspire DFTP has empty tactile arrays and separate raw hand force files. Calibrated Allegro V5 joint mapping must be followed.
- Reproduction of the paper's AI reconstruction pipeline requires camera calibration, object CAD meshes, HaMeR/SAM3/FoundationStereo/FoundationPose model versions and thresholds. A complete immutable environment lock and benchmark split were not identified in the current paper/card.

## License and redistribution
The dataset card declares CC BY-NC 4.0. Treat the data as non-commercial only; do not mirror the full 1.57 TB dataset into the user's public repository. The paper's own license does not override the dataset card. No data files were downloaded, transformed or redistributed in this audit.

## Hashes and extraction
No dataset bytes were downloaded in this run. Therefore no local SHA-256, extracted subset or cleaned derivative is claimed. Use the dataset's current official files and record hashes only after an actual download.

## Classification
Candidate / substantive data correction. Strong multimodal grasping and perception resource; not yet a full manipulation-policy benchmark. No new P/D ID assigned in this batch.
