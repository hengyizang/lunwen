# Source Specialist YOLO26 Sweep

Generated: 2026-10-12 13:08

Each YOLO26 size (n/s/m/l/x) was trained once on all four sources (the balanced
sweep checkpoints) and once on each single source's slice of the same training
split. Specialists used the balanced runs' hyperparameters (100 epochs, batch 32,
or 16 for x) and selected checkpoints on their own source's validation slice.
Runs that stopped early under patience 15 were retrained with early stopping
disabled, so every specialist ran 100 epochs like the combined models. All 25 checkpoints are evaluated on the same validation sets;
values below are mAP50--95. The combined model sees 3,188 training images versus
788--800 per specialist, so this is not a data-volume-controlled ablation.

## Source subsets

| Source | Train images | Train instances | Val images | Val instances |
| --- | --- | --- | --- | --- |
| heridal | 788 | 2340 | 197 | 552 |
| ladd | 800 | 2608 | 200 | 926 |
| nomad | 800 | 800 | 200 | 200 |
| sard | 800 | 2044 | 200 | 510 |

## Pooled validation (797 images)

| Model | All four | Single-source range |
| --- | --- | --- |
| YOLO26n | 0.412 | 0.093–0.176 |
| YOLO26s | 0.469 | 0.140–0.228 |
| YOLO26m | 0.487 | 0.131–0.236 |
| YOLO26l | 0.502 | 0.071–0.235 |
| YOLO26x | 0.500 | 0.109–0.262 |

## Per-size mAP50--95

### YOLO26n

| Training | Epochs | Best epoch | HERIDAL | LaDD | NOMAD | SARD | Mixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All four | 100 | 86 | 0.298 | 0.360 | 0.384 | 0.614 | 0.412 |
| HERIDAL | 100 | 90 | 0.321 | 0.205 | 0.015 | 0.021 | 0.168 |
| LaDD | 100 | 86 | 0.079 | 0.343 | 0.005 | 0.000 | 0.160 |
| NOMAD | 100 | 98 | 0.040 | 0.049 | 0.389 | 0.111 | 0.093 |
| SARD | 100 | 91 | 0.021 | 0.041 | 0.055 | 0.617 | 0.176 |
### YOLO26s

| Training | Epochs | Best epoch | HERIDAL | LaDD | NOMAD | SARD | Mixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All four | 100 | 97 | 0.391 | 0.399 | 0.466 | 0.645 | 0.469 |
| HERIDAL | 100 | 87 | 0.412 | 0.204 | 0.030 | 0.039 | 0.190 |
| LaDD | 100 | 100 | 0.170 | 0.409 | 0.006 | 0.004 | 0.211 |
| NOMAD | 100 | 90 | 0.080 | 0.119 | 0.479 | 0.113 | 0.140 |
| SARD | 100 | 99 | 0.056 | 0.104 | 0.053 | 0.658 | 0.228 |
### YOLO26m

| Training | Epochs | Best epoch | HERIDAL | LaDD | NOMAD | SARD | Mixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All four | 100 | 100 | 0.432 | 0.421 | 0.503 | 0.652 | 0.487 |
| HERIDAL | 100 | 90 | 0.378 | 0.153 | 0.014 | 0.041 | 0.157 |
| LaDD | 100 | 97 | 0.208 | 0.424 | 0.006 | 0.005 | 0.227 |
| NOMAD | 100 | 83 | 0.089 | 0.104 | 0.354 | 0.130 | 0.131 |
| SARD | 100 | 87 | 0.079 | 0.103 | 0.044 | 0.663 | 0.236 |
### YOLO26l

| Training | Epochs | Best epoch | HERIDAL | LaDD | NOMAD | SARD | Mixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All four | 100 | 94 | 0.440 | 0.446 | 0.498 | 0.659 | 0.502 |
| HERIDAL | 100 | 82 | 0.417 | 0.204 | 0.032 | 0.032 | 0.191 |
| LaDD | 100 | 85 | 0.178 | 0.419 | 0.005 | 0.011 | 0.213 |
| NOMAD | 100 | 91 | 0.022 | 0.036 | 0.486 | 0.031 | 0.071 |
| SARD | 100 | 86 | 0.084 | 0.098 | 0.052 | 0.663 | 0.235 |
### YOLO26x

| Training | Epochs | Best epoch | HERIDAL | LaDD | NOMAD | SARD | Mixed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| All four | 100 | 98 | 0.433 | 0.434 | 0.507 | 0.663 | 0.500 |
| HERIDAL | 100 | 91 | 0.458 | 0.207 | 0.030 | 0.043 | 0.203 |
| LaDD | 100 | 23 | 0.123 | 0.309 | 0.004 | 0.005 | 0.143 |
| NOMAD | 100 | 97 | 0.078 | 0.090 | 0.473 | 0.039 | 0.109 |
| SARD | 100 | 99 | 0.107 | 0.136 | 0.048 | 0.683 | 0.262 |

Full precision/recall/mAP50 values are in `specialist_sweep_metrics.csv`.
