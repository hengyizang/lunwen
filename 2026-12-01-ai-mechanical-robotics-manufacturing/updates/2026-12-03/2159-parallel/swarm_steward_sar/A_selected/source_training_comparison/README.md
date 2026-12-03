# YOLO26 source-training comparison (all sizes)

This October 2026 sweep extends the June YOLO26n comparison to every size.
For each of YOLO26n/s/m/l/x, four specialists were trained on one source's
slice of the AerialPerson-Mix training split (788–800 images) and compared with
the released checkpoint trained on all four sources (3,188 images,
`../sweep/`). Specialists reuse that sweep's hyperparameters (100 epochs,
patience 15, batch 32 or 16 for x, image size 640, seed 0, Ultralytics 8.4.37,
COCO-pretrained YOLO26 starting weights) on images rebuilt with
`B_aerialperson_mix/reconstruct_aerialperson_mix.py`. All 25 checkpoints are
evaluated on the same five validation sets: HERIDAL/LADD/NOMAD/SARD slices and
the pooled 797-image Mixed set, which is an independent evaluation, **not the
arithmetic mean of four source APs**.

## Pooled Mixed validation, mAP50–95

| Model | All four | HERIDAL | LADD | NOMAD | SARD |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 0.412 | 0.168 | 0.160 | 0.093 | 0.176 |
| YOLO26s | 0.469 | 0.190 | 0.211 | 0.140 | 0.228 |
| YOLO26m | 0.487 | 0.157 | 0.227 | 0.131 | 0.236 |
| YOLO26l | 0.502 | 0.191 | 0.213 | 0.071 | 0.235 |
| YOLO26x | 0.500 | 0.203 | 0.143 | 0.109 | 0.262 |

## Own-source validation, mAP50–95 (specialist / all four)

| Model | HERIDAL | LADD | NOMAD | SARD |
|---|---:|---:|---:|---:|
| YOLO26n | 0.321 / 0.298 | 0.343 / 0.360 | 0.389 / 0.384 | 0.617 / 0.614 |
| YOLO26s | 0.412 / 0.391 | 0.409 / 0.399 | 0.479 / 0.466 | 0.658 / 0.645 |
| YOLO26m | 0.378 / 0.432 | 0.424 / 0.421 | 0.354 / 0.503 | 0.663 / 0.652 |
| YOLO26l | 0.417 / 0.440 | 0.419 / 0.446 | 0.486 / 0.498 | 0.663 / 0.659 |
| YOLO26x | 0.458 / 0.433 | 0.309 / 0.434 | 0.473 / 0.507 | 0.683 / 0.663 |

Every specialist ran the full 100 epochs, matching the combined models.
9 specialists had first stopped early under the patience-15 rule, on
their small source validation slices; they were retrained with early stopping
disabled (`patience: 0` in their `args.yaml`). Their early-stopped results are
kept in `specialist_sweep_metrics_early_stopped.csv`. Checkpoint selection used
each specialist's own source validation slice, whereas the combined models used
pooled validation. With 3,188 versus 788–800 training images, this is not a
data-volume-controlled ablation and does not attribute the difference to source
variety alone.

## Files

- `specialist_sweep_metrics.csv`: 125 rows (25 checkpoints × 5 validation sets)
  with precision, recall, mAP50, mAP50–95, inference ms, completed/best epoch.
- `specialist_sweep_metrics_early_stopped.csv`: the same table before the
  early-stopped specialists were retrained for 100 epochs.
- `training/yolo26{n,s,m,l,x}/{heridal,ladd,nomad,sard}/`: `best.pt`,
  `args.yaml`, `results.csv`. Paths inside `args.yaml` are those of the training
  workstation.
- `training_budgets.csv`: derived per-run training volume and settings for the
  20 specialists and five combined runs; it names the maximum logged
  mAP50–95 epoch explicitly.
- `source_subset_summary.csv`, `source_specialist_sweep_report.md`: subset
  counts and a per-size summary.
- `reconstruction_fidelity.csv`: 45 previously recorded evaluations (the June
  25-cell ablation and 20 per-source results) recomputed on the rebuilt
  images, all with zero difference.
- `retraining_reproducibility.csv`: the retrained LADD/NOMAD/SARD YOLO26n
  specialists compared with their June results on all five validation sets.
- `historical_yolo26n_ablation/`: the superseded June 25-cell YOLO26n result
  table. Its HERIDAL specialist stopped after 40 of 100 epochs; the sweep
  retrains all four YOLO26n specialists under the same protocol.

## Rerun

After rebuilding the dataset (`AerialPerson-Mix/`, see component B):

```sh
python3 -m pip install ultralytics==8.4.37
python3 scripts/source_specialist_sweep.py --dataset AerialPerson-Mix \
    --balanced-weights sweep --work-dir sweep-rerun --train --patience 0 --evaluate
```

To recompute the 125 results from the released weights without training:

```sh
python3 scripts/source_specialist_sweep.py --dataset AerialPerson-Mix \
    --balanced-weights sweep --specialist-weights source_training_comparison/training \
    --work-dir sweep-rerun --evaluate
```

The 3 June YOLO26n specialists that had completed training (LADD, NOMAD, SARD) were retrained here with the same Ultralytics version (8.4.37) and settings. Their results differ from the June runs by at most 0.024 in mAP50–95 and 0.079 in any reported metric (`retraining_reproducibility.csv`). The cause is not established. The June runs used PyTorch 2.12.0.dev20260407+cu128 and this retraining used 2.12.0+cu130. Only the validation images are verified identical to the originals, not the training images, and GPU training is not guaranteed bitwise reproducible.
