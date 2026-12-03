# Retrospective YOLO26 size sweep

`model_comparison.csv` is preserved without edits, with best/final-epoch AP,
precision/recall, configured batch/input size, training hours and checkpoint
size. Matching saved `args.yaml`/`results.csv`/`best.pt` are in `../sweep/`.

YOLO26l's April 15 run precedes the May 5–6 field cases. The n/s/m/x runs are
May 28. They support retrospective comparison rather than a claim that the
whole sweep chose the deployment before field testing. YOLO26l's best logged
mAP50–95 is 0.501; YOLO26x is about 0.500 with a larger checkpoint. N/s/m/l
used batch 32, x batch 16; all configured input size 640 and 100 epochs.

The paper's Table II reports best-epoch AP from training logs and separately
aggregated inference-stage times from source-validation runs. These are distinct
experiments; precision/recall in this archived CSV use the framework's selected
operating point, not a common fixed-confidence comparison. Do not assign the
custom threshold study's maximum-F1 cutoffs to these historical CSV values.
See `../evaluations/README.md` for timing/runtime limits.
