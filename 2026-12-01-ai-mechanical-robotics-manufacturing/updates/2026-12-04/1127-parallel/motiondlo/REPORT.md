# MotionDLO / event–frame DLO dataset candidate

## Public primary evidence

- Dataset: <https://zenodo.org/records/20509480>, DOI `10.5281/zenodo.20509480`, version `V1`, publication date `2026-06-02`, record created `2026-06-06` and modified `2026-06-08`, CC BY 4.0.
- Paper: Hartmann et al., *MotionDLO: Hybrid Event- and Frame-Based Tracking of Deformable Linear Objects*, arXiv `2608.22398v1`, first submitted `2026-08-23T12:53:13Z`. No journal/conference DOI is claimed.
- The old data/new paper dates must remain separate: the dataset predates the arXiv paper by about 82 days.

## Actual data audit

- Official ZIP: `Dataset_DLO.zip`, 10,811,392,575 bytes, platform MD5 `76ab2645711944bfba57af4bc8340f7c`.
- ZIP64 central-directory audit (no full 10.8 GB download): 3,576 entries, including 3,520 files; compressed member total 10,810,569,839 bytes and uncompressed total 33,472,502,512 bytes.
- 54 physical recording sequences: 27 multi-DLO and 27 single-DLO. They cover three DLO types × three robot-speed levels × three repetitions for each scenario family.
- Actual archive objects: 1,858 RGB JPG frames (1,070 multi-DLO + 788 single-DLO), 54 event RAW streams, 27 RealSense BAG files, 790 NPY objects (788 single-DLO ground-truth polylines + two homographies), 788 PNG masks and three JSON calibration files.
- Event RAW streams total 6,194,834,368 uncompressed bytes (2,829,208,222 compressed). The paper's 1,858 images / about 6.2 GB events agrees with the archive. The Zenodo prose says 2,300 frames / 5.5 GB; that prose count should not replace the audited physical inventory.
- One complete synchronized sample was extracted by HTTP byte ranges and ZIP CRC checked: 2592×1944 RGB frame, `(20,2)` float32 ground-truth polyline, mask, both 3×3 homographies, and three calibration JSON files. The full 10.8 GB archive remains at the official entry.

## Actual AI experiment

- Method: zero-shot SAM 3 frame segmentation plus event recentness masks and geodesic Coherent Point Drift (CPD); comparisons include TrackDLO, RT-DLO and standalone SAM 3. The released dataset is used for evaluation, not for supervised training.
- Hardware experiment: Fanuc CRX-10iA/L manipulation of three physical industrial DLOs, synchronized Prophesee EVK4/IMX636 event camera, IDS RGB camera and RealSense D415; maximum reported motion is 2,255.1 mm/s.
- Reported metrics: complete event pipeline 12.34 ms/update. At 100% robot speed and 15 evaluated steps per DLO, MotionDLO paired/point-to-curve errors are 1.06/0.55, 1.02/0.43 and 1.92/0.78 mm for DLO 1/2/3. For DLO 2, TrackDLO degrades from 5.65/1.41 mm at 5% speed to 11.16/8.32 mm before failure at 50%; MotionDLO reports 0.91/0.56 and 0.97/0.58 mm. On two manually examined 20-timestamp identity sequences, MotionDLO reports zero switches.

## Split, independence and leakage boundary

- There is no conventional train/validation/test split: SAM 3 is externally pretrained and used zero-shot, while the remaining tracker is algorithmic. Therefore frame-random supervised leakage is not the relevant risk.
- The independent physical unit is a recording sequence (54 sequences), not a frame or timestamp. Paper tables use selected timestamps/steps from these correlated sequences (20 timestamps for identity cases; 15 steps per DLO for the 100%-speed accuracy table), so sample counts must not be reported as independent trials.
- The paper does not document a held-out sequence set for tuning tracker thresholds/hyperparameters. The numerical tables should be treated as same-benchmark evaluation, not evidence of generalization to unseen cable types, cameras or workplaces.
- Ground truth is produced with CVAT, SAM 2 assistance and manual correction. This is acceptable annotation assistance, but is distinct from independent sensor truth.
- Known scope limits reported by the paper: only one active moving DLO is reliably separated; simultaneous/similar motion can merge event evidence; moving background equipment violates the silent-background assumption; output is a 2-D projection.

## Recommendation

Qualifies as a robotics/industrial-automation main-list addition because it has public raw multimodal data, a fixed version and license, physical robot experiments, a concrete AI component and benchmark evidence. Preserve the absence of a held-out split, the sparse correlated evaluation units, preprint status, and the Zenodo prose-versus-archive count mismatch.
