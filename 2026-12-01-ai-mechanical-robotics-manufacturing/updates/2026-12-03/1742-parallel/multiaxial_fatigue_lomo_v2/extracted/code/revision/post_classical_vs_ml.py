# -*- coding: utf-8 -*-
"""E3c vs ML on the SAME tests: the classical zero-fatigue-data estimates
(out/post/classical_preds.csv) against the LOMO predictions of the audited arm
(work/A1_audited: trees from 01, hybrid-ens3 and CNN-BiGRU-ens3 assembled from the
GPU jobs), scored only on the tests each classical method covers. Per scope: all
covered tests and each material class. y = the npz y (float64, as in the deep files;
differs from dataset_tab's logNf by < 1e-6). Writes out/post/classical_vs_ml.csv.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.join(C.ROOT, "out", "post")
# optional: post_classical_vs_ml.py <work folder> <tag>, e.g. A1_tuned tuned -> classical_vs_ml_tuned.csv
A1 = os.path.join(C.ROOT, "work", sys.argv[1] if len(sys.argv) > 1 else "A1_audited", "analysis")
TAG = ("_" + sys.argv[2]) if len(sys.argv) > 2 else ""
rd = lambda p: pd.read_csv(open(p, encoding="utf-8"), float_precision="round_trip")

ARM = os.environ.get("IJF_ARM", "audited")      # classical estimates of that data arm (propcorr: corrected E/nu)
cl = rd(os.path.join(OUT, "classical_preds%s.csv" % ("" if ARM == "audited" else "_" + ARM))).set_index("file")
preds = {}
lt = rd(os.path.join(A1, "lomo_pred_tab.csv"))
for m in ("XGBoost", "RandomForest", "Ridge(physics)"):
    s = lt[(lt.model == m) & (lt.subset == "all")].set_index("file")
    assert len(s) == len(cl)
    assert np.abs(s.y - cl.y.reindex(s.index)).max() < 1e-6
    preds[m] = s.yp
for arch in ("hybrid", "cnnbigru"):
    s = rd(os.path.join(A1, "lomo_pred_%s-ens3_all.csv" % arch)).set_index("file")
    assert len(s) == len(cl) and np.abs(s.y - cl.y.reindex(s.index)).max() < 1e-6
    preds[arch + "-ens3"] = s.yp
P = pd.DataFrame(preds).reindex(cl.index)
assert not P.isna().any().any()


def score(yy, pp):
    e = pp - yy
    return dict(n=int(len(yy)), RMSE=round(float(np.sqrt(np.mean(e ** 2))), 4), bias=round(float(np.mean(e)), 4),
                within3=round(float(np.mean(np.abs(e) <= np.log10(3)) * 100), 1),
                R2=round(float(1 - np.sum(e ** 2) / np.sum((yy - yy.mean()) ** 2)), 4))


rows = []
for cmeth in ("fs_medians", "swt_medians", "fs_uml", "swt_uml"):
    ok = cl[cmeth].notna() & np.isfinite(cl[cmeth])
    sub = cl[ok]
    scopes = [("all covered", sub.index)] + [(c, g.index) for c, g in sub.groupby("category")]
    for scope, idx in scopes:
        yy = cl.loc[idx, "y"].values
        rows.append(dict(coverage=cmeth, scope=scope, model="classical " + cmeth, **score(yy, cl.loc[idx, cmeth].values)))
        for m in P.columns:
            rows.append(dict(coverage=cmeth, scope=scope, model=m, **score(yy, P.loc[idx, m].values)))
out = pd.DataFrame(rows)
out.to_csv(open(os.path.join(OUT, "classical_vs_ml%s.csv" % TAG), "w", encoding="utf-8", newline=""), index=False)
pd.set_option("display.width", 200)
print(out[out.scope == "all covered"].to_string(index=False))
print()
print(out[(out.coverage == "fs_medians") & (out.scope != "all covered")].to_string(index=False))
