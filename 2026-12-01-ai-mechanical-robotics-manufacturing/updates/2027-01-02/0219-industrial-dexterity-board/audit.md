# Industrial Dexterity Benchmark (IDB) — candidate audit
Date checked: 2027-01-02 02:19 Asia/Shanghai

## Decision
Candidate-only; do not assign P/D identifiers and do not add to the formal main list yet. The work has a verifiable real-robot AI experiment and the physical benchmark-board fabrication assets are now accessible from the authors' institutional/industry-maintained repository. However, the original teleoperation demonstration trajectories, sensor recordings, calibration artifacts, and a dataset-specific immutable release/version are not established as publicly downloadable. Open board CAD/fabrication files are not equivalent to an open ML dataset.

## Paper identity and chronology
- Honglu He et al., “Industrial Dexterity Benchmark: A Hardware–Software Benchmarking Platform for Industrial Dexterous Manipulation.”
- arXiv:2607.14021, DOI 10.48550/arXiv.2607.14021.
- First submitted 2026-07-15; v2 2026-07-24; v3 2026-09-21. Do not treat the later version as first publication.
- The paper is a preprint; no journal/conference peer-review status is asserted here.

## Tasks, model and experiment
The work contributes three physical benchmark boards: datacenter cable manipulation, automotive cable harness routing, and planetary gearbox assembly; DAG-ROS for ROS 2 teleoperation/time-aligned multimodal capture/impedance control; and AG-iDP3, a multimodal diffusion policy.

AG-iDP3 fuses wrist RGB, scene RGB, scene point clouds, robot proprioception and wrist wrench. The reported diffusion U-Net has approximately 83M parameters and predicts 15-step joint-space action chunks at 50 Hz. RGB uses R3M/ResNet18 encoders; point clouds use PointNet-style encoding.

The reported quantitative ablation focuses on the datacenter cable board's cable-cleaning task, not all three boards. Six sensor configurations were each evaluated for 48 trials. The best wrist+scene RGB configuration reports 94% grasp, 62% insertion and 78% combined success; the single-camera RGB baseline reports 48% grasp, 52% insertion and 36% combined success. The article states roughly 100 teleoperation demonstrations per task phase. The 48 trials are evaluation trials per configuration, not demonstration count and not 48 independent datasets.

The automotive harness and gearbox boards are described as reproducible physical tasks, but the 78% result must not be generalized to those boards. The gearbox rubric includes ordered fastening, gear mesh and free-spin verification.

## Data, release and licensing
- Public board repository: https://github.com/analogdevicesinc/ag-industrial-dexterity-benchmarks
- Repository README describes BOMs, instructions, scoring rubrics, fabrication files (.3mf/.dxf), CAD/source files (.SLDPRT/.SLDASM/.SLDDRW and STEP export), media, and Git LFS for large assets.
- Repository root advertises CC BY-SA 4.0; README explicitly says each board has its own LICENSE file. Check the per-board license before reuse; do not assume the root badge overrides subfolder terms.
- The repository is a physical benchmark-design release. It does not establish release of the approximately 100-per-phase teleoperation demonstrations or the synchronized RGB/point-cloud/joint/wrench data used for policy training.
- No dataset-specific DOI, immutable data revision, downloadable raw demonstration archive, complete episode manifest, or dataset license for those recordings was verified in this audit.
- Therefore no data volume in GB, episode count, or raw trajectory count is claimed. “~100 demonstrations per task phase” is a paper statement about the experiment, not evidence that these demonstrations are publicly accessible.

## Reproducibility and leakage cautions
The board designs and scoring rubrics improve physical reproducibility. Reproducing the learned-policy result additionally requires the original demonstration trajectories, calibration and synchronization metadata, exact train/validation/test episode membership, policy configuration/checkpoint, random seeds, robot/controller versions, and trial logs. The public article reports 48 trials per sensor configuration, but the accessible summary does not establish an independent held-out board/site/operator split. Repeated trials on one board and one task should not be interpreted as cross-site or cross-board generalization. Split by complete teleoperation episode, task phase, operator/session and physical board instance; keep all frames and sensor streams from an episode in one partition.

## Conclusion
Track IDB as a strong real-hardware industrial manipulation benchmark candidate. Promote only after the authors publish the actual multimodal demonstrations (or a clearly defined subset), a stable version/revision, dataset-specific license, episode-level split metadata, and reproducible training/evaluation artifacts. No raw data were downloaded, extracted, cleaned, mirrored or hashed in this run.
