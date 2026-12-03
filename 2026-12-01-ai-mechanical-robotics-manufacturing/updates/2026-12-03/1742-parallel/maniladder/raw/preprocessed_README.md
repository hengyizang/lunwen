---
license: mit
pretty_name: ManiLadder Preprocessed Dataset
---

# ManiLadder Preprocessed Dataset

Preprocessed robotic manipulation demonstrations, normalization statistics, and
camera videos from ManiLadder.

This repository contains the complete `preprocessed/` snapshot from
[Linslab/ManiLadder_Dataset](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset),
revision `8526d8017bdc87a7ec97cc715928792cfd4b5107`, migrated on 2026-10-09.
The migrated snapshot contains **99 task directories** and **12,473 data files**,
with a total logical file size of approximately **3.69 TB**.

## Layout

Task directories are at the repository root:

```text
<task>/
  norm_stats.json
  traj_0.h5
  traj_1.h5
  ...
  traj_0_front_camera.mp4
  ...
```

Camera names and trajectory counts vary by task. The source directory contents
are preserved, including any existing additional statistics files and nested
directories. The outer `preprocessed/` prefix is omitted in this repository.
(The nested duplicate directories were removed later; see
"Duplicate nested copies removed" below.)

All 12,360 binary files were checked against the original SHA-256
hashes and sizes; the 113 other files were checked against
their original Git blob hashes. HDF5 and video downloads were sampled for every task.

## Download a task

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="ChongkaiGao/ManiLadder_preprocessed_dataset",
    repo_type="dataset",
    allow_patterns="BuildTent-v1/*",
    local_dir="./dataset",
)
```

Replace `BuildTent-v1` with the task directory you need. For an individual file,
use a path such as `BuildTent-v1/traj_0.h5`.

## Related artifacts

- [Raw scripted demonstrations](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset/tree/main) (one `<task>/` folder per task at the repository root)
- [Trained checkpoints](https://huggingface.co/Linslab/ManiLadder_Models)

The original dataset's MIT license is retained.


## Additional dataset: DualArmSandShovel-v1

The revised SandShovel dataset is published under `DualArmSandShovel-v1/`.
It contains the exact 20 demonstrations used to train the 40,000-step checkpoint:
20 HDF5 trajectories, 100 camera videos, and `norm_stats.json` with the floored
normalization statistics used during training. The experiment is
`sandshovel_v2/run_20261005_a`.

- [Raw demonstrations and metadata](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset/tree/main/DualArmSandShovel-v1)
- [40,000-step checkpoint](https://huggingface.co/Linslab/ManiLadder_Models/blob/main/small_flow_matching_policy/DualArmSandShovel-v1/ckpt_step_40000.pt)

Including SandShovel, the repository contains 100 task directories and 12,594
data files. All 243 newly published SandShovel artifact files across the three
locations were verified against their original sizes and hashes.


## Additional datasets: BagDropIn-v1 and BagHanging-v1 wall releases

The matched preprocessed copies of the two wall releases were moved here from
`preprocessed/<task>/` in
[Linslab/ManiLadder_Dataset](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset)
(revision `e0dcdd9c467469453535479bec8ab0ffff362492`) on 2026-11-15:

- `BagDropIn-v1/`: 20 HDF5 trajectories with RADIO features, 80 camera videos,
  `norm_stats.json`, `release.json` and the release `README.md`
  (wall release 2026-11-09, paired with the selected 30k checkpoint).
- `BagHanging-v1/`: 20 HDF5 trajectories with RADIO features, 80 camera videos
  and `norm_stats.json` (wall release 2026-11-16, paired with the selected 20k
  checkpoint).

The raw demonstrations and release notes are in
[BagDropIn-v1](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset/tree/main/BagDropIn-v1)
and
[BagHanging-v1](https://huggingface.co/datasets/Linslab/ManiLadder_Dataset/tree/main/BagHanging-v1)
of the raw dataset; paths quoted inside those notes use the previous
`raw/<task>/` and `preprocessed/<task>/` layout.

All 200 binary files were checked against the original SHA-256 hashes and
sizes during the transfer, and the 4 other files against their original Git
blob hashes. With these two tasks the repository contained 102 task directories
and 12,798 data files.


## Duplicate nested copies removed (2026-11-15)

Thirteen task directories carried a second, byte-identical copy of their
contents under `<task>/preprocessed/<task>/`, inherited from the source
snapshot: ClutterGrasp-v1, DualArmBilliardBridge-v1, DualArmFoldCarton-v1,
DualArmFoldHandKerchief-v1, DualArmRopeCylinderWarpping-v1,
DualArmRopeStretch-v1, FitnessBall-v1, FlipPan-v1, HitBilliard-v1,
RodThroughHoles-v1, RopePalmCageHoldDex-v1, StraightenTwoRopesSequential-v1
and TennisRally-v1.

These 1,413 nested files (about 317 GB) were removed after each one was checked
against its copy directly under `<task>/` (same Git blob hash, SHA-256 and
size). No task lost any data, and every task directory now holds its files
directly, with no nested directories. The repository contains 102 task
directories and 11,385 data files. The last revision that still has the nested
copies is `4c8c1b52316c0486d0dba926118f2f4af6901aca`.
