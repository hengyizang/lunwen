# Steel defect detection: how much of a per-class gain is noise?

Data, analysis code and training code for

> W. Jeong and J. Song. *How much of a per-class gain is noise? A controlled multi-seed benchmark of YOLOv8,
> YOLO11, YOLO12 and RT-DETR for steel surface defect detection with test-set uncertainty quantification.*
> (in revision, PLOS ONE)

Archived on Zenodo. Version 1.1.0 (revision of the article): https://doi.org/10.5281/zenodo.24493616.
Version 1.0.0 (first submission, 2026-10-01): https://doi.org/10.5281/zenodo.23073155.

The repository lets you check every number in the article without a GPU: the per-image evaluation records of
all 106 training runs are included (109 records, because the three YOLO11s baseline records of the remedy
experiment are the benchmark runs of the same seeds), and the analysis recomputes average precision from them,
reproduces the values the framework reported to 1e-16, and rebuilds every table, figure and quoted number.

## What changed in version 1.1.0

- 16 further benchmark runs (seeds 45 and 46; five seeds per detector and data set).
- 40 runs on group-aware splits (five repetitions per data set), with the image groups and the split manifests.
- 6 batch-size control runs (YOLO11s with batch 8), 3 RT-DETR-L runs without mixed precision and a new set of
  deployment measurements (PyTorch and TensorRT at FP32 and FP16, end-to-end latency).
- Analysis steps 06 to 16: 10,000 bootstrap replicates, variance components and a joint analysis of seeds and
  test images, adjusted comparisons, interval estimators and coverage (single runs and differences), diagnostics
  of the sampling rules, remedy inference with detectable and excluded effects, cluster bootstrap, group-aware
  splits, recall on test images with and without a related training image, and a simulation that checks the
  level of the joint test.
- The similarity of GC10-DET images with and without a common identifier, and the export notes of the two
  mirrors (`data/environment/mirror_*_README.roboflow.txt`).
- All files of version 1.0.0 are still present; steps 01 and 02 reproduce the first submission.

## Quick start (no GPU, about one hour on eight cores)

```bash
pip install -r requirements.txt
python analysis/run_all.py            # add --quick to reuse the stored 10,000 replicates (skips step 06)
```

| Step | Script | What it does |
|---|---|---|
| 01 | `analysis/01_verify_records.py` | Recomputes per-class AP@0.5 from all 109 per-image evaluation records (106 training runs) and compares it with the values reported at evaluation time (maximum difference 1.1e-16). |
| 02 | `analysis/02_bootstrap.py` | The image-level bootstrap of the first submission (1,000 replicates); checks that the server-side summaries are reproduced. |
| 06 | `analysis/06_replicates.py` | 10,000 replicates (10 blocks of 1,000; the first block is that of step 02) for every run on the original test sets, with weights shared by all runs of a data set. |
| 07 | `analysis/07_variance_components.py` | Seed standard deviation and bootstrap standard error on one scale; seed, test-set and interaction components; joint intervals (test-set part from the bootstrap, seed-related part from Student's t, integrated exactly; class `Joint` in `analysis/rev_common.py`). |
| 08 | `analysis/08_model_comparisons.py` | Pairwise comparisons of the detectors (seeds only, test images only, jointly) with Holm adjustment and minimum detectable differences (unadjusted and at the first Holm step); three-seed subsets; rank shares; batch-size control. |
| 09 | `analysis/09_interval_methods.py` | Monte Carlo error, percentile/basic/normal/BCa/centred intervals, coverage in sub-sampled test sets for single runs and for differences between detectors (per-class AP and mAP@0.5), small-sample bias of AP. `--only-f` runs the mAP part alone. |
| 10 | `analysis/10_sampling_rule.py` | The c/sqrt(n) rules: coefficient uncertainty, alternative forms and cut-offs, leave-one-out errors, precision and power. |
| 11 | `analysis/11_remedy_inference.py` | Remedy effects with joint intervals, adjusted p-values, minimum detectable and excluded effects, the seed variance pooled over the remedies, comparison with all five baseline seeds. |
| 12 | `analysis/12_dependence.py` | Cluster (group) bootstrap against the image bootstrap on the original test sets (10,000 replicates each); the comparison of the detectors with groups resampled. |
| 13 | `analysis/13_deployment.py` | Deployment: effect of precision and of the runtime, end-to-end latency. |
| 14 | `analysis/14_group_aware_splits.py` | Relatedness of test and training images, accuracy and ranking on the group-aware splits with intervals of the change, between-repetition spread against within-split estimates, the sampling rule on the re-partitioned test sets. |
| 15 | `analysis/15_related_test_images.py` | Recall on test images of the original split with and without a related training image, stratified by class, with each class and each group of unrelated images left out in turn. |
| 16 | `analysis/16_joint_interval_simulation.py` | Two simulations under the variance-component model (bootstrap table drawn from the model; bootstrap of simulated test images): rejection rate of a true null hypothesis for the joint test, for the test images alone, for the seeds alone and for the crossed bootstrap. |
| 03 | `analysis/03_values.py` | Computes every number quoted in the article and writes `outputs/values.json`, `outputs/values.tex` and `outputs/values_audit.csv` (key, value, source). |
| 04 | `analysis/04_tables.py` | Tables of the article and of the supporting information (LaTeX and CSV). |
| 05 | `analysis/05_figures.py` | Figures (PDF, PNG, 600-dpi TIFF). |

The AP routine in `analysis/common.py` is a re-implementation of the one in Ultralytics 8.4.86 with per-image
weights; no deep-learning framework is needed for the analysis.  `analysis/00_ingest_*.py` are the scripts that
unpacked the server archives into `data/`; they are kept for the record and are not needed to run the analysis.

## Contents

```
data/
  splits/split_manifest.csv       original split: dataset, subset, file name for every image (NEU-DET 1,799; GC10-DET 2,292)
  splits/group_aware_splits.csv   five group-aware repetitions per data set: dataset, repetition, subset, file name, group
  splits/rev1_split_manifest.csv  the same splits as rebuilt on the training server (identical; checked at ingestion)
  splits/neu_thumbnail_pairs.csv  NEU-DET image pairs linked at thumbnail level (these links define the NEU-DET groups)
  perimage/<run>__pred.csv        one row per prediction: image, confidence, predicted class, true-positive flag at IoU 0.5
  perimage/<run>__gt.csv          one row per ground-truth box: image, class
  perimage/class_names.json       class index -> name
  runs/<run>/results.csv          per-epoch training log of each training run; args.yaml: all arguments
  results/*_raw.csv               accuracies reported by the framework at evaluation time (seed level, class level)
  results/rev1_*                  results of the revision: further seeds, batch-size control, group-aware splits, deployment,
                                  full-resolution overlap scores of NEU-DET image pairs, similarity of GC10-DET images
                                  (rev1_gc10_identifier_similarity.csv, rev1_gc10_nearest_train.csv)
  results/server_reference/       bootstrap summaries computed on the training server (reproduced by step 02)
  results/deploy_*.csv, ...       first deployment measurements, model complexity, confusion counts, data-set statistics
  examples_rev1/                  24 example images of related pairs from the two mirrors (CC BY 4.0), shown in S6 Fig
  literature/                     per-class values read from eight published GC10-DET studies
  logs/, environment/             harness set-up lines, progress logs, package lists of the training server
analysis/                         the steps above (NumPy, pandas, SciPy, Matplotlib, joblib, Pillow)
training/                         code that produced the data (Ultralytics 8.4.86, PyTorch 2.12.1, one NVIDIA L4)
outputs/                          what the analysis writes; included so that it can be inspected without running anything
```

Run names (per-image records): `<dataset>__<model>__s<seed>` for the 40 benchmark runs on the original split
(`NEU`, `GC10`; `YOLOv8s`, `YOLO11s`, `YOLO12s`, `RT-DETR-L`; seeds 42-46), `<dataset>__YOLO11s-b8__s<seed>` for
the batch-size control, `<dataset>r<repetition>__<model>__s42` for the group-aware splits, and
`GC10__<arm>_s<seed>` for the class-imbalance experiment on YOLO11s (`R0_baseline`, `R1_rfs`, `R2_paste`,
`R3_rfs_paste`, `R4_clspw`). `R0_baseline` is the YOLO11s benchmark run of the same seed. Sensitivity runs at
seed 42 are named `S1_rfs_t0.05` ... `S5_paste_x0.5`.

## Reproducing the training (GPU)

The images are not redistributed here (apart from the 24 example images in `data/examples_rev1/`). Download the
two public mirrors (YOLO format) and rebuild the exact subsets from the manifests:

- NEU-DET: <https://universe.roboflow.com/zekaikkkk/neu-det-new-6it3g/dataset/7> (CC BY 4.0) into `~/steel/neu-det`
- GC10-DET: <https://universe.roboflow.com/datasets-aaoen/gc10-det-hu31n/dataset/3> (CC BY 4.0) into `~/steel/gc10`

```bash
python training/restore_splits.py        # original subsets exactly as in the article (from data/splits/split_manifest.csv)
python training/train_benchmark.py       # 24 runs (seeds 42-44)
python training/train_remedies.py validate
python training/train_remedies.py main   # 12 runs
python training/train_remedies.py sweep  # 5 runs
python training/evaluate_runs.py         # test-set evaluation and per-image records
python training/supplementary_measurements.py
```

The runs of the revision were made with two notebook cells, released exactly as executed (comments and log
messages are in Korean): `training/rev1_cell14_part1.py` (data scan, seeds 45 and 46, batch-size control,
deployment re-measurement) and `training/rev1_cell15_part2.py` (group-aware splits rebuilt from the embedded
assignment, 40 runs, full-resolution overlap check). `training/make_rev1_splits.py` built the group-aware splits
from the output of the data scan, and `training/rev1_identifier_similarity.py` computed the similarity of GC10-DET
images from the thumbnails of that scan (the thumbnails are not redistributed; the script takes their folder as
its argument and its results are in `data/results/`).

`training/make_splits.py` is the script that created the original split; its result depends on the order in
which the file system lists the files, which is why the manifest, not the script, defines the split.
The package versions of the training server are listed in `data/environment/requirements_frozen.txt`.

Things to know before comparing with your own runs:

- Training of the YOLO models was deterministic on the hardware used (a three-epoch re-run reproduced the stored
  log exactly), but this is not guaranteed across GPU models or library versions.
- Three RT-DETR-L runs on NEU-DET (seeds 43 and 44 on the original split, group-aware repetition 5) hit a
  non-finite training loss under the framework defaults; the checkpoints evaluated are the ones selected before
  the failure (see `outputs/derived/diverged_runs.csv`). A re-run of seeds 42-44 with mixed precision disabled
  (`runs_neu_ampoff__*`, `data/results/rtdetr_ampoff_*.csv`) completed without failures; it is reported as a
  sensitivity check only.
- In a random split of either data set, test images are related to training images (same identifier in the
  file name in GC10-DET, overlapping crops in NEU-DET). Use `data/splits/group_aware_splits.csv` if you need
  test images whose group does not occur in the training subset. The NEU-DET groups were defined on thumbnails
  and leave a small residual overlap, which `outputs/derived/split_leakage.csv` quantifies; on GC10-DET the
  identifier does not capture all visual similarity (`data/results/rev1_gc10_nearest_train.csv`). That the
  GC10-DET identifier marks an acquisition unit is a reading by the authors; the data set does not document it.

## Licence

Code: MIT (`LICENSE`). Data files in `data/` and `outputs/`: CC BY 4.0 (`LICENSE-DATA`). The underlying images
and annotations belong to the NEU-DET and GC10-DET data sets and are governed by the licences of the mirrors above;
this includes the 24 example images in `data/examples_rev1/` and their reproduction in S6 Fig (see `LICENSE-DATA`).

## Citation

See `CITATION.cff`.
