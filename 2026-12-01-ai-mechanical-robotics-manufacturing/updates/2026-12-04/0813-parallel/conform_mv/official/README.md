# CONFORM-MV: Risk-Controlled Multi-View Industrial Anomaly Detection

Code and derived results by Hong Yan (Systems and Industrial Engineering, University of
Arizona) accompanying the study "Risk-Controlled Multi-View Industrial Anomaly Detection:
Finite-Sample False Discovery Rate Guarantees on the Real-IAD Benchmark" by Hong Yan and
Zongquan Sun.

## Contents
- `scripts/` — the complete pipeline: data preparation and verification,
  PatchCore/PaDiM scoring, DINOv2 backbone, fusion operators, split/Mondrian
  conformal calibration, BH/BY/Storey/e-BH selection, CRC pixel-level risk
  control, the robustness studies (views, calibration size, contamination, FUIAD,
  cross-category calibration, p-value uniformity, operating curve, per-defect
  power), statistics, and the table/figure producers.
- `results/` — derived outputs only: per-sample anomaly scores, per-category
  metrics, 100-resplit conformal evaluations, robustness results, master summary.
  No dataset images are included.
- `runs/` — provenance for every scoring run (config, seed, git SHA, metrics).
- `repro/run_all.sh` — end-to-end reproduction from the raw archives; it also
  regenerates the tables and figures under `manuscript/figs/`.
- `requirements.txt` — pinned environment (Python 3.11, torch 2.10.0+cu128).

## Reproduction
Request access to Real-IAD (gated, research-only) at
https://huggingface.co/datasets/Real-IAD/Real-IAD, authenticate with a read-scoped
Hugging Face token (set `HF_TOKEN` or place `token.txt` at the repository root),
then run `bash repro/run_all.sh` from the repository root. Seeds are fixed in the
scripts (42 for headline runs; 1000-1099 for the conformal resplits).

## Revision (version 2)
Version 2 adds the experiments of the first revision round: a fine calibration
contamination grid and the trimmed conformal p-value (`r1_contamination_robust.py`),
a matched-level comparison of selection pipelines and a prevalence stress test
(`r1_procedure_comparison.py`, `r1_prevalence_stress.py`), calibration-size curves
with the sizing rule (`r1_calsize_rule.py`, `r1_calfrac_tradeoff.py`), viewpoint
dependence of defects (`r1_view_visibility.py`), category misassignment and a
predicted-category taxonomy (`r1_category_misassignment.py`, `r1_category_taxonomy.py`),
score-level, image-level, and gradual distribution shift with a reference-batch monitor
(`r1_score_shift.py`, `r1_shift_stress.py`, `r1_gradual_drift.py`), pixel-level risk control in both
directions with qualitative mask examples (`r1_pixel_fpr_crc.py`, `r1_mask_examples.py`; the
example figure needs the dataset images and is shipped as `manuscript/figs_R1/fig_masks.png`), transfer validity diagnostics and a shipped-split
exchangeability check (`r1_transfer_validity.py`, `r1_shipped_split_check.py`),
decision-layer and end-to-end latency (`r1_decision_latency.py`, `r1_latency_e2e.py`),
a normalizing-flow scorer under the same wrapper (`r1_fastflow.py`), and the released
Multi-Flow and MATCH code run one model per category on the same calibration split
(`r1_external_flows.py`, which clones the two upstream repositories at pinned commits into
`third_party/`, applies its recorded patches, and needs the packages in
`requirements-external.txt`). Results are
under `results/r1/` and `results/proposed/`; `r1_make_tables.py` and
`r1_make_figures.py` regenerate the revised tables and figures. The determinism
receipt in `results/gates/` certifies that the cached version-1 anchor scores of one
category were reproduced bit for bit before reuse.

## Cached reproduction (CPU, minutes)
`bash repro/reproduce_cached.sh` regenerates every table and every numerical figure from the
archived result files and runs the integrity audit; it needs neither the dataset nor a
GPU. The qualitative mask figure is shipped as a PNG; redrawing it needs the dataset images
and the pixel-CRC cache (`r1_mask_examples.py`). `repro/run_all.sh` is the full pipeline from the gated images.

## License
CC BY-NC-SA 4.0 (see LICENSE). The noncommercial share-alike terms are inherited
from the Real-IAD dataset license, which governs data derived from it (per-sample
scores and labels in `results/`). Raw dataset images are NOT redistributed here;
obtain them from the official gated repository above.

## Links
- Real-IAD project page: https://realiad4ad.github.io/Real-IAD/
- Real-IAD dataset (gated): https://huggingface.co/datasets/Real-IAD/Real-IAD
- VisA: obtained via the anomalib library (amazon-science/spot-diff)
- BTAD: obtained via the anomalib library

## Citation
Please cite the manuscript (reference to be added upon publication) and the
Real-IAD dataset paper (Wang et al., CVPR 2024, arXiv:2403.12580).
