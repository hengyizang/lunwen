# -*- coding: utf-8 -*-
"""E10b read-out. Written 2026-11-04, BEFORE any E10b network was trained.

Question: E10 found that 70 % (hybrid) and 74 % (CNN-BiGRU) of the extra squared error from
3000-epoch training sits in the three alloys with implausible Poisson ratios (304SS 0.105,
Haynes188 0.5, mild 0.404; 32 tests). With nu = 0.30 for them (variant nucorr), does the damage go?

Per arch, on the 32 tests of the three alloys (each scored in its own LOMO fold, member 0, seed 0):
  d_aud = RMSE(long.audited) - RMSE(lomo.audited)     (E10, existing)
  d_cor = RMSE(long.nucorr)  - RMSE(lomo.nucorr)      (E10b, new)
pooled over the 32 tests, and per alloy.
Decision rule (fixed before the results; descriptive: 3 folds, one seed, no test of significance):
  - d_aud <= 0                      -> nothing to explain for this arch (report only);
  - d_cor <= 0.5 * d_aud            -> "correcting nu removes most of the long-training damage on
                                        these alloys: the implausible inputs drive it";
  - d_cor >  0.5 * d_aud            -> "the damage persists with corrected nu: the implausible
                                        inputs are not its main cause".
Caveat to carry with any verdict: the nucorr networks differ from the audited ones everywhere
(nu is standardised over the training alloys, so every alloy's nu input moves), not only in
the three alloys' own inputs.
Writes out/post/e10b_nucorr_long.csv (pooled + per alloy).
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
MATS = list(C.load_variant("released")[0].mat.unique())
MI = {m: i for i, m in enumerate(MATS)}
OUTLIERS = ["304SS", "Haynes188", "mild"]
tab = {v: C.load_variant(v)[0] for v in ("audited", "nucorr")}
assert (tab["audited"].file.values == tab["nucorr"].file.values).all()
assert np.allclose(tab["audited"].logNf.values, tab["nucorr"].logNf.values)


def preds(prefix, variant, arch):
    ids = ["%s.%s.%s.m%02d.k0" % (prefix, variant, arch, MI[m]) for m in OUTLIERS]
    if not all(C.job_done(i) for i in ids):
        return None
    p = pd.concat([C.read_job(i) for i in ids]).set_index("file")
    t = tab[variant][tab[variant].mat.isin(OUTLIERS)]
    assert len(p) == len(t) == 32 and set(p.index) == set(t.file), (prefix, variant, arch)
    return t.assign(yp=p.loc[t.file, "yp"].values)[["file", "mat", "logNf", "yp"]]


def rmse(d):
    return float(np.sqrt(np.mean((d.yp - d.logNf) ** 2)))


rows = []
for arch in ("hybrid", "cnnbigru"):
    P = {(pre, v): preds(pre, v, arch) for pre in ("lomo", "long") for v in ("audited", "nucorr")}
    if any(x is None for x in P.values()):
        print("%s: E10b not complete (%d of 3 long.nucorr jobs done)" % (
            arch, sum(C.job_done("long.nucorr.%s.m%02d.k0" % (arch, MI[m])) for m in OUTLIERS)))
        continue
    for scope in ["pooled (32 tests)"] + OUTLIERS:
        sel = (lambda d: d) if scope.startswith("pooled") else (lambda d, s=scope: d[d.mat == s])
        r = {k: rmse(sel(v)) for k, v in P.items()}
        d_aud = r[("long", "audited")] - r[("lomo", "audited")]
        d_cor = r[("long", "nucorr")] - r[("lomo", "nucorr")]
        row = dict(model=arch, scope=scope, n=len(sel(P[("lomo", "audited")])),
                   rmse_short_aud=round(r[("lomo", "audited")], 4), rmse_long_aud=round(r[("long", "audited")], 4),
                   rmse_short_cor=round(r[("lomo", "nucorr")], 4), rmse_long_cor=round(r[("long", "nucorr")], 4),
                   d_aud=round(d_aud, 4), d_cor=round(d_cor, 4))
        if scope.startswith("pooled"):
            if d_aud <= 0:
                row["verdict"] = "no long-training damage on these alloys (nothing to explain)"
            elif d_cor <= 0.5 * d_aud:
                row["verdict"] = "correcting nu removes most of the damage: the implausible inputs drive it"
            else:
                row["verdict"] = "damage persists with corrected nu: the implausible inputs are not its main cause"
            row["ratio_cor_to_aud"] = round(d_cor / d_aud, 3) if d_aud > 0 else np.nan
        rows.append(row)
if rows:
    out = pd.DataFrame(rows)
    out.to_csv(open(os.path.join(OUT, "e10b_nucorr_long.csv"), "w", encoding="utf-8", newline=""), index=False)
    pd.set_option("display.width", 250)
    print(out.to_string(index=False))
