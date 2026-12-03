# -*- coding: utf-8 -*-
"""Is the top-predicted-life-decile bias a real long-life effect, or an
artifact of conditioning on a noisy prediction?

Stratifying by PREDICTED life selects on the prediction error itself: tests
whose error happens to be large and positive are pushed into the top decile.
Null model: keep the residual magnitudes but destroy any genuine dependence of
the error on life, by permuting residuals across tests (yp_null = y + perm(res)).
If the observed top-decile bias sits inside the null band, the apparent
non-conservatism is a selection effect, not a property of the model.

Writes decile_null.csv.
"""
import os
import numpy as np
import pandas as pd
from audit import audited_mask

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
RNG = np.random.default_rng(20260926)
B = 2000

def top_decile_bias(y, yp):
    d = pd.qcut(yp, 10, labels=False)
    m = (d == 9)
    return float((yp[m] - y[m]).mean())

def rmse(y, yp):
    return float(np.sqrt(((yp - y) ** 2).mean()))

MODELS = []
for arch in ("hybrid-ens3", "cnnbigru-ens3"):
    p = rd("lomo_pred_%s_all.csv" % arch).dropna(subset=["yp"])
    MODELS.append((arch, p))
tab = rd("lomo_pred_tab.csv")
for m in ("XGBoost", "RandomForest"):
    sub = tab[(tab.model == m) & (tab.subset == "all")].dropna(subset=["yp"])
    MODELS.append((m, sub))

rows = []
for arch, p in MODELS:
    p = p[audited_mask(p.file)]
    y, yp = p.y.values, p.yp.values
    obs = top_decile_bias(y, yp)
    res = yp - y
    null = np.array([top_decile_bias(y, y + RNG.permutation(res)) for _ in range(B)])
    lo, hi = np.percentile(null, [2.5, 97.5])
    # the robust alternative statistic: does ERROR grow with predicted life?
    d = pd.qcut(yp, 10, labels=False)
    rmse_top = rmse(y[d == 9], yp[d == 9])
    rmse_rest = rmse(y[d < 9], yp[d < 9])
    rows.append(dict(arch=arch,
                     observed_top_decile_bias=round(obs, 3),
                     null_mean=round(float(null.mean()), 3),
                     null_lo=round(float(lo), 3), null_hi=round(float(hi), 3),
                     inside_null=bool(lo <= obs <= hi),
                     excess_over_null=round(obs - float(null.mean()), 3),
                     rmse_top_decile=round(rmse_top, 3),
                     rmse_deciles_1_9=round(rmse_rest, 3)))

out = pd.DataFrame(rows)
out.to_csv(open(os.path.join(HERE, "decile_null.csv"), "w",
                encoding="utf-8", newline=""), index=False)
pd.set_option("display.width", 200, "display.max_columns", 20)
print("=== top-decile bias vs selection-on-noise null (B=%d) ===" % B)
print(out.to_string(index=False))
print("\nWrote decile_null.csv")
