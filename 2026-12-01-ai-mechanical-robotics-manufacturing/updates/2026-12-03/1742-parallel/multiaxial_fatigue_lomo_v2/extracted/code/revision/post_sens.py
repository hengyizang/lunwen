# -*- coding: utf-8 -*-
"""E1b (R1.5) and E3b (R2.3, R3.4) sensitivity arms against the audited arm A1, LOMO, 1152 tests.

E1b  work/A1_nucorr : corrected Poisson's ratios (nu = 0.30) for the domains changed in
     data/nucorr; trees rerun by the CPU lane (01_tabular_gap.py), hybrid + CNN-BiGRU ens3
     (lomo.nucorr.*, same seeds 101k and validation splits as lomo.audited.* -> paired).
E3b  work/A1_plastic: Ramberg-Osgood plasticity-corrected FS/SWT (Medians constants) for the
     covered materials; trees rerun, hybrid ens3 rerun (lomo.plastic.*, paired); the
     CNN-BiGRU has no FS/SWT input, so its files ARE the audited ones (difference 0 by design).
Decision rules (REVISION_COMPUTE_PLAN section 6): E1b is a sensitivity analysis (D2: nu stays as
released in the headline); E3b is reported as a sensitivity analysis and does NOT replace the
headline features, whatever the result.

Per model: R2/RMSE/within-3x on all 1152 tests and on the tests of the materials whose inputs
changed; paired material-cluster bootstrap (40 materials, B=2000, RandomState(0)) 95% CI of the
change in pooled RMSE and R2; per-material RMSE for the changed materials.
Writes out/post/e1b_nucorr.csv, e3b_plastic.csv, sens_per_material.csv, sens_changed_inputs.json.
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.join(C.ROOT, "out", "post")
W = os.path.join(C.ROOT, "work")
B = 2000
LOG3 = np.log10(3.0)

tab, _, _ = C.load_variant("audited")
y = tab.logNf.values.astype(np.float64)          # float64 reference (deep files: float32 y, <= 2.4e-7)
FILES = tab.file.values
mats = tab.mat.values
MATS_ALL = list(C.load_variant("released")[0].mat.unique())
idx_by_mat = [np.where(mats == m)[0] for m in MATS_ALL]
assert len(tab) == 1152 and sum(len(i) for i in idx_by_mat) == 1152


def rd(path):
    with open(path, encoding="utf-8") as fh:
        return pd.read_csv(fh)


def align(df):
    s = df.set_index("file")
    assert s.index.is_unique and set(s.index) == set(FILES), "file set differs"
    assert np.allclose(s.loc[FILES, "y"].values.astype(float), y, rtol=0, atol=1e-6), "y differs"
    return s.loc[FILES, "yp"].values.astype(float)


def metrics(yy, pp):
    e = pp - yy
    return dict(R2=float(1 - np.sum(e ** 2) / np.sum((yy - yy.mean()) ** 2)),
                RMSE=float(np.sqrt(np.mean(e ** 2))), within3=float(np.mean(np.abs(e) <= LOG3) * 100))


def preds(folder):
    d = os.path.join(W, folder, "analysis")
    t = rd(os.path.join(d, "lomo_pred_tab.csv"))
    t = t[t.subset == "all"]
    P = {m: align(t[t.model == m][["file", "y", "yp"]]) for m in ("XGBoost", "RandomForest", "Ridge(physics)")}
    for name, arch in (("hybrid-ens3", "hybrid"), ("CNN-BiGRU-ens3", "cnnbigru")):
        P[name] = align(rd(os.path.join(d, "lomo_pred_%s-ens3_all.csv" % arch)))
    return P


def changed_materials(variant, cols):
    """materials with any test whose model inputs differ from the audited data"""
    tv, _, _ = C.load_variant(variant)
    assert list(tv.file) == list(tab.file)
    diff = np.zeros(len(tab), bool)
    per_col = {}
    for c in cols:
        a, b = tab[c].values.astype(float), tv[c].values.astype(float)
        dc = ~np.isclose(a, b, rtol=0, atol=1e-12)
        per_col[c] = int(dc.sum())
        diff |= dc
    return sorted(set(mats[diff])), int(diff.sum()), per_col


rng = np.random.RandomState(0)
PICKS = [np.concatenate([idx_by_mat[i] for i in rng.randint(0, 40, 40)]) for _ in range(B)]
A = preds("A1_audited")
summary_inputs, per_mat = {}, []


def compare(folder, variant, label, cols):
    P = preds(folder)
    chg, n_chg_tests, per_col = changed_materials(variant, cols)
    sel = np.isin(mats, chg)
    summary_inputs[label] = dict(variant=variant, changed_materials=chg, n_tests_changed_inputs=n_chg_tests,
                                 n_tests_of_changed_materials=int(sel.sum()), per_column=per_col)
    rows = []
    for name in A:
        a, b = A[name], P[name]
        ma, mb = metrics(y, a), metrics(y, b)
        sa, sb = metrics(y[sel], a[sel]), metrics(y[sel], b[sel])
        dR2, dRM = [], []
        for p in PICKS:
            x, z = metrics(y[p], a[p]), metrics(y[p], b[p])
            dR2.append(z["R2"] - x["R2"])
            dRM.append(z["RMSE"] - x["RMSE"])
        rows.append(dict(model=name, R2_audited=round(ma["R2"], 4), R2_arm=round(mb["R2"], 4),
                         dR2=round(mb["R2"] - ma["R2"], 4),
                         dR2_ci95=[round(float(v), 4) for v in np.percentile(dR2, [2.5, 97.5])],
                         RMSE_audited=round(ma["RMSE"], 4), RMSE_arm=round(mb["RMSE"], 4),
                         dRMSE=round(mb["RMSE"] - ma["RMSE"], 4),
                         dRMSE_ci95=[round(float(v), 4) for v in np.percentile(dRM, [2.5, 97.5])],
                         w3_audited=round(ma["within3"], 1), w3_arm=round(mb["within3"], 1),
                         RMSE_changed_audited=round(sa["RMSE"], 4), RMSE_changed_arm=round(sb["RMSE"], 4),
                         n_changed=int(sel.sum()), max_abs_pred_change=float(np.max(np.abs(b - a))),
                         max_abs_pred_change_unchanged_mats=float(np.max(np.abs(b[~sel] - a[~sel])))))
        for m in chg:
            ix = np.where(mats == m)[0]
            per_mat.append(dict(arm=label, model=name, mat=m, n=len(ix),
                                rmse_audited=float(np.sqrt(np.mean((a[ix] - y[ix]) ** 2))),
                                rmse_arm=float(np.sqrt(np.mean((b[ix] - y[ix]) ** 2))),
                                bias_audited=float(np.mean(a[ix] - y[ix])), bias_arm=float(np.mean(b[ix] - y[ix]))))
    res = pd.DataFrame(rows)
    rank_a = list(res.sort_values("R2_audited", ascending=False).model)
    rank_b = list(res.sort_values("R2_arm", ascending=False).model)
    res["ranking_unchanged"] = rank_a == rank_b
    return res


# model inputs that the variants change (any of these): properties and physics features
COLS = ["NU", "FS", "SWT", "logFS", "logSWT"]
e1b = compare("A1_nucorr", "nucorr", "E1b_nucorr", COLS)
e3b = compare("A1_plastic", "plastic", "E3b_plastic", COLS)
C.atomic_write_text(os.path.join(OUT, "e1b_nucorr.csv"), C.df_to_csv_text(e1b))
C.atomic_write_text(os.path.join(OUT, "e3b_plastic.csv"), C.df_to_csv_text(e3b))
C.atomic_write_text(os.path.join(OUT, "sens_per_material.csv"), C.df_to_csv_text(pd.DataFrame(per_mat)))
C.atomic_write_json(os.path.join(OUT, "sens_changed_inputs.json"), summary_inputs)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
for lab, r in (("E1b nu-corrected", e1b), ("E3b plasticity-corrected", e3b)):
    print("=== %s" % lab)
    print(r.T.to_string())
print(json.dumps(summary_inputs, indent=1))
