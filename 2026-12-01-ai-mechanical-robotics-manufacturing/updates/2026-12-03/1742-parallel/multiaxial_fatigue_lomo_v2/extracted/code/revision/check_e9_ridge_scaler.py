# -*- coding: utf-8 -*-
"""Check: E9 fitted Ridge(physics) without the StandardScaler used in 01_tabular_gap. Effect on E9 numbers."""
import io, os
import numpy as np, pandas as pd
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
ROOT = r"C:\runs\ijf_rev"
F = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
def load(p):
    with io.open(p, "r", encoding="utf-8") as fh:
        t = pd.read_csv(fh)
    t["is_stress"] = (t.ctrl == "stress").astype(float); t["is_hot"] = (t.temp_C > 100).astype(float)
    return t
tr = load(os.path.join(ROOT, "data", "audited", "dataset_tab.csv"))
for var in ["external", "external_sens"]:
    te = load(os.path.join(ROOT, "data", var, "dataset_tab.csv"))
    a = Ridge(alpha=1.0).fit(tr[F].values, tr.logNf.values).predict(te[F].values)
    sc = StandardScaler().fit(tr[F].values)
    b = Ridge(alpha=1.0).fit(sc.transform(tr[F].values), tr.logNf.values).predict(sc.transform(te[F].values))
    old = pd.read_csv(os.path.join(ROOT, "out", "e9", var, "pred_trees.csv"))
    assert np.allclose(old["Ridge(physics)"].values, a)
    r = lambda p, s: np.sqrt(np.mean((p[s] - te.logNf.values[s]) ** 2))
    per = [(m, r(a, (te.material == m).values), r(b, (te.material == m).values)) for m in te.material.unique()]
    print(var, "max|diff| %.5f" % np.abs(a - b).max(),
          "mean per-alloy RMSE unscaled %.4f scaled %.4f" % (np.mean([p[1] for p in per]), np.mean([p[2] for p in per])))
