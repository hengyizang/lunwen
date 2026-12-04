# Training-side code

Requires the training environment (Ultralytics 8.4.86, PyTorch 2.12.1, an NVIDIA GPU); the package list of the
server used is in `../data/environment/requirements_frozen.txt`.  Data root: `~/steel` or the environment
variable `STEEL_ROOT`.

| File | Purpose |
|---|---|
| `make_splits.py` | Original stratified 70/15/15 split (seed 42). Depends on file-system order; kept for the record. |
| `restore_splits.py` | Rebuilds the exact subsets from `data/splits/split_manifest.csv`. Use this one. |
| `train_benchmark.py` | 4 detectors x 2 data sets x 3 seeds, one protocol. |
| `imbalance_harness.py` | Repeat-factor sampling and box-level copy-paste as a trainer subclass. |
| `train_remedies.py` | Harness validation, the 12 remedy runs and the 5 sweep runs. |
| `evaluate_runs.py` | Test-set evaluation of all runs and export of the per-image records. |
| `supplementary_measurements.py` | Data-set statistics, confusion counts, model complexity, deployment benchmark. |

The experiments were run as notebook cells; these files are the cells consolidated into scripts.  Comments were
translated to English and the sweep settings were turned into arguments of `make_trainer`; the computations are
unchanged.  `imbalance_harness.py` was re-tested after consolidation with stubbed framework classes; the other
files were not re-executed as scripts.

## Runs of the revision (version 1.1.0)

| File | Purpose |
|---|---|
| `rev1_cell14_part1.py` | Notebook cell as executed: checks, data scan (file inventory, thumbnails), seeds 45 and 46 for all detectors, YOLO11s with batch 8, deployment re-measurement (PyTorch/TensorRT at FP32 and FP16, end-to-end latency). |
| `make_rev1_splits.py` | Builds the image groups (GC10-DET: identifier in the file name; NEU-DET: overlapping crops) and five group-aware 70/15/15 splits per data set from the output of the data scan. Its result is `../data/splits/group_aware_splits.csv`. |
| `rev1_cell15_part2.py` | Notebook cell as executed: rebuilds the group-aware splits on the server from the embedded assignment, 40 training runs, evaluation with per-image records, full-resolution overlap check for NEU-DET, example image pairs. |
| `rev1_identifier_similarity.py` | Similarity of the fine texture of 64 x 64 thumbnails for pairs of GC10-DET images with and without a common identifier, and the most similar training image of every test image. Needs the thumbnails of the data scan (not redistributed): `python training/rev1_identifier_similarity.py <folder of the scan>`. Results: `data/results/rev1_gc10_identifier_similarity.csv`, `rev1_gc10_nearest_train.csv`. |

The two cells are released unchanged, with their Korean comments and log messages, because they are the code that
actually ran.  Neither installs or updates a package (`YOLO_AUTOINSTALL=false`).
