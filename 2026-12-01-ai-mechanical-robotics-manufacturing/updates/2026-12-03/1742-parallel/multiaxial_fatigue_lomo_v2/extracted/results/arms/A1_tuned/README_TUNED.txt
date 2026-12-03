Build work/A1_tuned/analysis: the E2 nested-tuned arm in the v4 file contract, so the
downstream scripts (03, 05, 06, 06b, 08, 09, 11, 12, 14) run on it unchanged.

E2 failed its pre-set rule (out/post/e2_decision.json: ranking changed, Ridge gap < 0.15), so
"the nested numbers replace the global ones"; this folder carries those numbers.
  lomo_pred_tab.csv   XGBoost/RF/Ridge(physics), subset 'all' only, from out/tab_nested
                      (nested LOMO; the strain-only subset was not tuned and is left out)
  rand_pred_tab.csv   the same models, nested random split (5 seeds), subset 'all'
  gap_results.csv     summary of the two (same columns as 01_tabular_gap.py writes)
  lomo_pred_<arch>-ens3_all.csv   refit.audited.* (written by assemble.py)
  lomo_pred_cnnbigru_all.csv      refit member 0 (written by assemble.py)
  rand_pred_<arch>_all.csv        COPIES of A1_audited (v4 setting): no nested random split
                                  exists for the deep models (as in E2)
Not run here: 01 (would retrain untuned trees), 07/17 (ablation stays a v4-setting analysis).
