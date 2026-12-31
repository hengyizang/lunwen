# Mini Wheelbot Dataset — primary-source audit

**Audit time:** 2026-12-31 08:19 Asia/Shanghai  
**Disposition:** high-quality mechatronics / robot-learning dataset candidate; not assigned a P/D identifier in this batch because several open PRs reserve overlapping identifier ranges and the paper's benchmark protocol still needs stronger quantitative pinning.

## Research and data identity

- Paper: Henrik Hose, Paul Brunzema, Devdutt Subhasish, Sebastian Trimpe, *The Mini Wheelbot Dataset: High-Fidelity Data for Robot Learning*.
- First public paper version: arXiv v1, 2026-01-16; arXiv identifier 2601.11394; DOI 10.48550/arXiv.2601.11394. This is an arXiv DOI, not a journal DOI.
- Dataset release inspected: Zenodo record 18260659, version v2, DOI 10.5281/zenodo.18260659. The live record says “Published 2026 | Version v2”; technical metadata Created/Modified 2026-01-19. Do not infer a more precise version-publication timestamp than the record exposes.
- Earlier dataset record: Zenodo 18234245 (v1, separate DOI). The current v2 record is the version audited here; do not merge version-specific file hashes.
- Current v2 payload: data.zip, 3.9 GB; Zenodo displays MD5 5865f762b8e48812517036db91800dbf. This is publisher-provided MD5, not a locally computed SHA-256.
- Paper's corpus description: 383 trajectories, 219.7 minutes, approximately 13 million state transitions and 80 crashes; 1 kHz onboard logging. Paper text describes the dataset as approximately 11 GB, whereas the v2 Zenodo downloadable archive is 3.9 GB. Treat these as different size measures (uncompressed corpus vs downloadable archive) unless authors document otherwise.
- Hardware: Mini Wheelbot, a quasi-symmetric balancing reaction-wheel unicycle. Collection spans multiple hardware instances and surfaces.
- Signals include timestamp, four IMU gyroscope streams, accelerometer, estimated yaw/roll/pitch and derivatives, wheel angles/velocities/accelerations, commanded torques, setpoints, Vicon position/orientation ground truth, battery voltage, JSON metadata and third-person videos. Native update rates vary: most onboard channels 1 kHz; accelerometer 200 Hz; commanded torque 167 Hz; Vicon 100 Hz; battery voltage 0.5 Hz. Do not treat all channels as independently sampled at 1 kHz.

## Actual learning experiments reported

1. **Dynamics learning:** an MLP predicts next state from state, action and context. Inputs include body orientation, angular velocity, wheel positions/velocities and commanded torques; data are subsampled to 100 Hz. Training uses autoregressive 50-step rollouts and MSE against measured trajectories. The paper shows a held-out test-trajectory rollout comparison (Fig. 3).
2. **State estimation:** a Python implementation of the Wheelbot orientation estimator is evaluated offline against Vicon motion-capture ground truth (Fig. 4).
3. **Time-series classification:** a small Transformer classifies floor surface, human/geometric reference type and robot instance from accelerometer/gyroscope sequences; Fig. 5 reports accuracy versus sequence length.
4. Collection also includes LQR/PRBS excitation, approximate nonlinear MPC driving, human-commanded driving and an RL racetrack policy. These describe data-generation controllers; they are not evidence that the dataset paper trains an RL policy from scratch.

The paper provides example implementations and a Python package. The examples establish real ML/control evaluation, but the article does not provide a complete machine-readable fixed split manifest or a comprehensive numerical table of the MLP/Transformer metrics in its text. Reproduction should therefore pin the exact Zenodo v2 archive and code revision, then publish trajectory UUID/hardware/surface-level splits and numeric metrics.

## Split and leakage audit

- The MLP example explicitly reports a held-out test trajectory, but the paper does not specify a complete immutable train/validation/test manifest in the inspected text.
- The Transformer task labels include surface, reference type and robot instance. Randomly splitting adjacent windows from the same trajectory would leak temporal and session signatures; random splitting across a hardware instance or surface can also inflate instance/surface classification.
- Recommended evaluation: group by full trajectory UUID first; additionally report leave-one-hardware-instance-out and leave-one-surface-out tests. Keep all windows and video frames derived from a trajectory in the same partition. Fit normalization only on training trajectories.
- Crashes are deliberately retained and may be informative; report crash/non-crash composition per split rather than silently filtering failures.
- Paper table lists trajectory counts for several groups but leaves the Racetrack RL count blank; the visible nonblank group counts sum to 353 while the reported total is 383. This needs a file-manifest reconciliation before claiming a fully reconstructed per-controller count.

## Access and license

- Official dataset: https://zenodo.org/records/18260659
- Dataset license: Creative Commons Attribution 4.0 International (CC BY 4.0), as stated on the Zenodo v2 record.
- Official data/software companion: https://github.com/wheelbot/dataset (used here only as a software/access reference, not as the research discovery source).
- Data is openly downloadable; archive is 3.9 GB. The license permits redistribution with attribution and change notices, but the present batch did not download, extract, clean or mirror the archive. No local checksum is claimed.
- Do not assume third-party footage or external software has a broader license than the Zenodo dataset record; retain the attribution and any embedded notices.

## Decision

Keep as a high-priority candidate for AI × mechatronics / learning-based control. It satisfies public access, dataset-specific license and real learning experiments. Before promoting to a fully reproducible main-list entry, obtain the complete split details and reconcile the 353-versus-383 trajectory table discrepancy; capture a fixed v2 manifest and local SHA-256 if a small, license-compliant sample can be extracted. No dataset files are mirrored in this update.
