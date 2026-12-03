---
license: mit
---

# ManiLadder Dataset

Raw scripted demonstrations for the 112 ManiLadder tasks. Each task has its own
folder at the repository root:

```text
<task>/
  metadata.json
  traj_0.h5
  traj_1.h5
  ...
  videos/<camera>_ep<N>.mp4
```

Trajectory counts, camera names and extra files (statistics, provenance notes,
release notes) vary by task.

## Download a task

```python
from huggingface_hub import snapshot_download

snapshot_download(
    repo_id="Linslab/ManiLadder_Dataset",
    repo_type="dataset",
    allow_patterns="StackBlock-v1/*",
    local_dir="./dataset",
)
```

Replace `StackBlock-v1` with the task folder you need.

## Preprocessed data

All preprocessed task directories are in
[ChongkaiGao/ManiLadder_preprocessed_dataset](https://huggingface.co/datasets/ChongkaiGao/ManiLadder_preprocessed_dataset)
under `<task>/...`. This includes the matched preprocessed copies of the
BagDropIn-v1 and BagHanging-v1 wall releases, which were previously kept in this
repository.

Trained checkpoints are in [Linslab/ManiLadder_Models](https://huggingface.co/Linslab/ManiLadder_Models): `small_flow_matching_policy/<task>/` (small flow-matching policy), `pi05/` (PI0.5 LoRA) and `astra/<task>/` (frozen script policies). Release notes written before 2026-11-16 quote the previous model paths (`<task>/...` at the root of `ManiLadder_Models`, and the separate `ManiLadder_PI05_Models` repository).

## Layout change (2026-11-15)

This repository now holds one folder per task and nothing else. File contents
were not changed; only paths moved:

| Previous path | Current location |
| --- | --- |
| `raw/<task>/...` | `<task>/...` in this repository |
| `preprocessed/BagDropIn-v1/...`, `preprocessed/BagHanging-v1/...` | `<task>/...` in [ChongkaiGao/ManiLadder_preprocessed_dataset](https://huggingface.co/datasets/ChongkaiGao/ManiLadder_preprocessed_dataset) |
| `releases/BagHanging-v1_wall_20261116/*` | `BagHanging-v1/README.md`, `BagHanging-v1/release.json`, `BagHanging-v1/artifact_manifest.json` |
| `releases/BagDropIn-v1_wall_20261109/artifact_manifest.json` | `BagDropIn-v1/artifact_manifest.json` |

The per-task release notes and `artifact_manifest.json` files were written
before this change, so the paths quoted inside them use the previous layout;
map them with the table above. The last revision with the previous layout is
`e0dcdd9c467469453535479bec8ab0ffff362492`.

## Wall releases

- [BagDropIn-v1 wall release (2026-11-09)](BagDropIn-v1/README.md): use the
  matched preprocessed copy with the selected 30k checkpoint, not the old
  short-pole statistics.
- [BagHanging-v1 wall release (2026-11-16)](BagHanging-v1/README.md): paired
  with the selected 20k checkpoint.
