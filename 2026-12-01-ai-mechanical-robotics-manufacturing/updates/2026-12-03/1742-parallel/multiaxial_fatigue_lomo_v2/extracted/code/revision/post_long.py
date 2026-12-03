# -*- coding: utf-8 -*-
"""E10 (user-approved 2026-11-03 21:45): were the LOMO deep models under-trained?

Written BEFORE any E10 result existed. Design: member 0 (seed 0) of hybrid and
CNN-BiGRU on the audited data, 40 LOMO folds, trained 3000 epochs with no early
stopping (hp "v4_long"); the checkpoint rule is v4's (best validation epoch,
improvement > 1e-4). Its partner is lomo.audited.<arch>.mXX.k0 (same seed, same
validation split, early stopping with patience 25), so the long run follows the
same trajectory and only continues past the short run's stopping epoch.

Reported, all on the 1152 audited tests:
  1. single-network LOMO R2/RMSE/within-3, long vs short (paired, same seed);
  2. material-cluster bootstrap (40 materials, 2000 resamples) 95% CI of the
     change in pooled RMSE (long - short);
  3. where the long run's best epoch <= the short run's stopping epoch the two must
     predict identically (determinism check): count and max |difference|;
  4. the long R2 against the 6 short single networks of post_seeds (seeds 101*k).
Decision rule (fixed before the results):
  - long R2 inside [min, max] of the 6 short singles AND the bootstrap CI of the
    RMSE change includes 0 -> "training length does not change the LOMO results";
  - long R2 above the max of the 6 short singles, or CI entirely below 0 -> the
    deep models were under-trained: reported as a sensitivity result, and the
    ranking against XGBoost, the hybrid and the classical baseline is restated;
  - long R2 below the min, or CI entirely above 0 -> longer training overfits the
    training materials (reported as such).
Writes out/post/e10_long.csv and e10_long_per_fold.csv.
"""
import ast
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.join(C.ROOT, "out", "post")
tab, _, y = C.load_variant("audited")
MATS = list(C.load_variant("released")[0].mat.unique())
MI = {m: i for i, m in enumerate(MATS)}
B = 2000


def metrics(yy, pp):
    e = pp - yy
    return dict(R2=float(1 - np.sum(e ** 2) / np.sum((yy - yy.mean()) ** 2)),
                RMSE=float(np.sqrt(np.mean(e ** 2))),
                within3=float(np.mean(np.abs(e) <= np.log10(3)) * 100))


spread = pd.read_csv(open(os.path.join(OUT, "seed_spread.csv"), encoding="utf-8"))
rows, folds = [], []
for arch in ("hybrid", "cnnbigru"):
    ids_l = ["long.audited.%s.m%02d.k0" % (arch, MI[m]) for m in MATS]
    ids_s = ["lomo.audited.%s.m%02d.k0" % (arch, MI[m]) for m in MATS]
    if not all(C.job_done(i) for i in ids_l + ids_s):
        print("%s: E10 not complete (%d of 40 long jobs done)" % (arch, sum(C.job_done(i) for i in ids_l)))
        continue
    L = pd.concat([C.read_job(i) for i in ids_l]).set_index("file").loc[tab.file, "yp"].values
    S = pd.concat([C.read_job(i) for i in ids_s]).set_index("file").loc[tab.file, "yp"].values
    mats = tab.mat.values
    for m, il, is_ in zip(MATS, ids_l, ids_s):
        ml, ms = C.read_json(C.job_paths(il)[1]), C.read_json(C.job_paths(is_)[1])
        sel = mats == m
        folds.append(dict(model=arch, mat=m, n=int(sel.sum()), short_epochs=ms["epochs"],
                          short_best=ms["best_epoch"], long_best=ml["best_epoch"],
                          short_val=ms["best_val"], long_val=ml["best_val"],
                          same_checkpoint=bool(ml["best_epoch"] <= ms["epochs"]),
                          max_abs_diff=float(np.max(np.abs(L[sel] - S[sel]))),
                          rmse_short=float(np.sqrt(np.mean((S[sel] - y[sel]) ** 2))),
                          rmse_long=float(np.sqrt(np.mean((L[sel] - y[sel]) ** 2)))))
    fl = pd.DataFrame([f for f in folds if f["model"] == arch])
    same = fl[fl.same_checkpoint]
    ml_, ms_ = metrics(y, L), metrics(y, S)
    # material-cluster bootstrap of the pooled-RMSE change
    rng = np.random.RandomState(0)
    idx_by_mat = [np.where(mats == m)[0] for m in MATS]
    d = []
    for _ in range(B):
        pick = np.concatenate([idx_by_mat[i] for i in rng.randint(0, len(MATS), len(MATS))])
        d.append(np.sqrt(np.mean((L[pick] - y[pick]) ** 2)) - np.sqrt(np.mean((S[pick] - y[pick]) ** 2)))
    lo, hi = np.percentile(d, [2.5, 97.5])
    singles = ast.literal_eval(spread[(spread.variant == "audited") & (spread.model == arch)].single_R2.iloc[0])
    inside = min(singles) <= ml_["R2"] <= max(singles)
    if inside and lo <= 0 <= hi:
        verdict = "training length does not change the LOMO results"
    elif ml_["R2"] > max(singles) or hi < 0:
        verdict = "UNDER-TRAINED: longer training improves LOMO (sensitivity result; restate rankings)"
    elif ml_["R2"] < min(singles) or lo > 0:
        verdict = "longer training overfits the training materials"
    else:
        verdict = "mixed: R2 and bootstrap CI disagree (report both)"
    # added after the E10 read (05:15, 2026-11-04; reporting only, the rule above is unchanged):
    # which arms of the rule fired, so a verdict carried by one arm is visible in the table
    arms = [a for a, hit in (("R2>max", ml_["R2"] > max(singles)), ("CI<0", hi < 0),
                             ("R2<min", ml_["R2"] < min(singles)), ("CI>0", lo > 0)) if hit]
    rows.append(dict(model=arch, R2_short=round(ms_["R2"], 4), R2_long=round(ml_["R2"], 4),
                     RMSE_short=round(ms_["RMSE"], 4), RMSE_long=round(ml_["RMSE"], 4),
                     dRMSE=round(ml_["RMSE"] - ms_["RMSE"], 4), dRMSE_ci95=[round(float(lo), 4), round(float(hi), 4)],
                     w3_short=round(ms_["within3"], 1), w3_long=round(ml_["within3"], 1),
                     short_singles_R2_range=[min(singles), max(singles)],
                     folds_same_checkpoint=int(len(same)),
                     max_diff_same_checkpoint=float(same.max_abs_diff.max()) if len(same) else np.nan,
                     median_long_best_epoch=float(fl.long_best.median()),
                     median_short_epochs=float(fl.short_epochs.median()), verdict=verdict,
                     arms_fired=" & ".join(arms) if arms else "none"))
if rows:
    out = pd.DataFrame(rows)
    out.to_csv(open(os.path.join(OUT, "e10_long.csv"), "w", encoding="utf-8", newline=""), index=False)
    pd.DataFrame(folds).to_csv(open(os.path.join(OUT, "e10_long_per_fold.csv"), "w", encoding="utf-8", newline=""),
                               index=False)
    pd.set_option("display.width", 250)
    print(out.T.to_string())
