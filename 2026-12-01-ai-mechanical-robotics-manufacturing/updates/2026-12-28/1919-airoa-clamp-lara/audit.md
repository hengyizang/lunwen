# Research audit — 2026-12-28 19:19 Asia/Shanghai

## New high-value release: AIRoA-0 / YUBI A0 16k

### Provenance and release
- AIRoA release announcement dated 2026-12-14: https://airoa.org/updates/20261214/925/
- Dataset collection: Hugging Face collection https://huggingface.co/collections/airoa-org/yubi-a0-16k
- Technical report: https://a-0.airoa.io/ ; arXiv:2611.03815, November 2026.
- This is a new data release, not a new paper claiming a newly collected robot dataset.
- Collection device YUBI records human bimanual manipulation; the dataset explicitly contains no robot teleoperation data.

### Scale and modality
- 16,151 collection hours.
- About 10.65 million subtask segments (5.5 s average).
- About 1.74 billion timesteps at 30 Hz.
- Two wrist cameras; each gripper pose and opening width; task- and subtask-level language.
- LeRobot v3.0, distributed in five parts. Collection page lists 6,588 h / 3.09M episodes; 2,075 h / 1.67M; 2,013 h / 0.961M; 3,935 h / 1.94M; 1,540 h / 0.588M. Segment/episode terminology must be kept distinct; the sum of displayed episode counts is not asserted to equal subtask-segment count.

### Actual AI experiments
- AIRoA-0 is pretrained on the 16,151 h corpus and post-trained on 16 task sets.
- On 10 bimanual Franka tasks at a site where training data were not recorded, reported mean success is 78%; four comparison VLA models range 14–27%.
- Each task result averages 15 trials and allows partial credit.
- Cross-embodiment demonstrations are shown on Franka, TX-G2, OpenArm and UR using the same gripper/camera interface and weights.
- Scaling study pretrains on 6.25%–100% data; held-out demonstration action loss decreases with more pretraining data. The 16 post-training task sets were excluded from pretraining sampling.
- Do not overstate the 78% as 150 independent task successes: trials are nested within ten tasks and partial credit is used.

### License / reproducibility status
- AIRoA announcement explicitly says commercial and research use are allowed.
- The dataset collection is public and described as LeRobot v3.0, five parts. The exact per-repository LICENSE text and immutable dataset commit should be checked before mirroring any subset. Do not assume the YUBI hardware/software license automatically governs dataset files.
- YUBI hardware design and collection software are stated to be open source; device collection is robot-free.
- No dataset file was downloaded in this audit; no local checksum is claimed. Capture the exact HF commit, LICENSE and file manifest before any redistribution.

### Leakage / external validity
- Franka evaluation site is stated to be distinct from data collection site.
- Pretraining scaling uses held-out demonstrations and excludes the 16 downstream task sets from pretraining sampling.
- The report's 10-task robot evaluation is still a small task suite (15 trials/task); partial credit is reported. Treat the site separation as a useful distribution shift, not proof of universal cross-domain generalization.
- Demonstrations are human-held gripper trajectories rather than robot teleoperation; embodiment transfer relies on the common gripper/camera interface.

## Substantive new manufacturing deployment paper

### Learning-augmented robotic automation for real-world manufacturing
- Nature Communications, published online 2026-12-12; DOI https://doi.org/10.1038/s41467-026-79488-4.
- Two 6-DoF arms on an electric-motor line; learned visual servoing and imitation-learning controllers are modularly integrated into a conventional FSM/task scheduler; neural 3D point-cloud safety monitor.
- Less than 20 minutes real-world data per task (reported components: grasp ~8 min, cable insertion ~20 min, soldering ~4 min, PCB-hole mask predictor ~9 min; the paper's abstract shorthand should not be read as every component strictly below 20 min).
- 5 h 10 min continuous factory-floor operation; 108 motors; 324 cable insertion/solder operations, 322 successful (99.4%); product QC included tensile and electrical tests.
- Cable-to-PCB clearance 0.3–0.6 mm. Nominal robot cycle time 159 s vs experienced operator takt ~141 s, excluding safety pauses/slowdowns.
- This is a hybrid deployed system, not a single end-to-end AI policy. No claim of a public raw dataset or training-code release is made here; paper supplements/videos provide evidence but are not a general downloadable training corpus.
- Safety monitor uses raw 3D point clouds; learned controllers use RGB task-specific observations, and insertion also has load-cell force feedback.

## Newly surfaced data resource: CLAMP
- Official HF dataset card: https://huggingface.co/datasets/clamp-benchmark/clamp-benchmark
- NeurIPS 2026 Evaluations & Datasets Track per dataset card.
- CC BY 4.0 applies only to author-licensable images, annotations, kinematic specs and author-created meshes; third-party CAD geometry is excluded/not redistributed.
- Seven equipment types; ~2M+ synthetic training images; real test ~21,000 images from 210 scenes (~100 frames/scene); real archive ~60 GB, synthetic ~1.14 TB, checkpoints ~31 GB.
- Tasks: kinematic pose estimation, assembly-state reasoning, object detection. Synthetic train/validation, real test. Important split unit is scene; frames within a scene share equipment pose annotation, so do not randomly split frames across train/test.
- Real data captured by 4K iPhone orbit video, ~100 frames/scene; author annotations and multi-view constrained optimization; mean RMS reprojection error 11 px.
- Seven equipment include CNC router, 3D printers, hydraulic jack, robot arm, quadruped and table saw. CAD provenance varies; third-party model rights do not transfer under CC BY. Use only author-created mesh assets for redistribution.
- Dataset README lists HoRoPose and CRAVES checkpoints and baseline support. Full benchmark should be assessed by equipment/scene, not treating ~21k frames as independent scenes.

## Disposition
- AIRoA-0 is a high-priority new dataset release candidate; formal master-index inclusion should wait until the per-dataset LICENSE and immutable snapshot are captured.
- Nature Communications paper is a high-value real factory deployment paper; distinguish operation-level 322/324 from product count 108.
- CLAMP is a strong new/previously unregistered dataset candidate, with mixed asset provenance. CC BY 4.0 does not cover third-party CAD.
- No data were mirrored in this run; no checksum was computed.
