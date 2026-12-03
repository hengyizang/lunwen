# A — AerialPerson-YOLO26 detector evidence

The `deployed_model/AerialPerson-YOLO26l.pt` file is byte-identical to the
YOLO26l sweep `best.pt`. The saved checkpoint predates the May 5–6 field trials
(April 15); n/s/m/x checkpoints date from May 28. The subsequent size comparison
and June 1 threshold diagnostics are **retrospective**, and do not prove
that their recommendations selected the May deployment settings.

## Contents

- `sweep/yolo26{n,s,m,l,x}/`: saved `best.pt`, `args.yaml`, `results.csv` of the
  models trained on all four sources.
- `reports/`: original `model_comparison.csv`, current explanatory report.
- `threshold_analysis/`: unchanged sweep, operating points, matched box records,
  and the methodological explanation.
- `source_training_comparison/`: the October 2026 source-specialist sweep —
  20 single-source checkpoints (4 sources × 5 sizes) with args/results, all 125
  model/validation results, training budgets, the rebuilt-image fidelity check,
  and the superseded June YOLO26n ablation. See its README.
- `evaluations/`: compact per-source/full-source results and availability table.
- `paper_figures/`: current PDF/PNG precision–recall plot, the YOLO26l source-comparison
  plot shown in the paper, and the same comparison for all five sizes.
- `scripts/`: evaluation/report/training scripts and the current plot generators.

The sweep reports best-epoch validation AP. YOLO26l's mAP50 0.832 / mAP50–95
0.501 comes from its saved training log, not the independent threshold matcher.
Inference-stage timing is separately image-weighted over the 197/200/200/200
per-source validation images; it excludes preprocessing, video transport and
tracking. See `evaluations/README.md`. The only new training/inference in this
refresh is the source-specialist sweep and its evaluations; the size sweep,
threshold analysis and timings are unchanged.

## Recreate the current paper plots

From this component (Python with Matplotlib installed):

```sh
python3 -m pip install -r requirements-plots.txt
python3 scripts/generate_detector_pr_figure.py \
  --sweep threshold_analysis/threshold_sweep.csv \
  --operating-points threshold_analysis/operating_points.csv \
  --output paper_figures/detector_precision_recall
python3 scripts/generate_detector_source_comparison.py \
  --metrics source_training_comparison/specialist_sweep_metrics.csv \
  --output paper_figures/detector_source_comparison \
  --all-sizes-output paper_figures/detector_source_comparison_all_sizes
```

Plot titles are omitted because the paper captions describe the models and
evaluation. Axis/legend labels remain. The plots use recorded CSV values without
interpolation, smoothing or new predictions. Exact numeric evidence and
limitations remain in their adjacent explanations. Model weights use the
existing AGPL-3.0 terms; other released material uses CC-BY-4.0.

The plot generators require Python 3.10+ and Matplotlib (see the accompanying
requirements file). `source_specialist_sweep.py` reruns the specialist sweep
with Ultralytics 8.4.37 against a dataset rebuilt with
`B_aerialperson_mix/reconstruct_aerialperson_mix.py` (see
`source_training_comparison/README.md`). The other six scripts are archived
original-workspace research scripts: they retain original `/app/...` path
assumptions and explicit historical settings where available. Including them
does not recover missing historical CLI metadata.
