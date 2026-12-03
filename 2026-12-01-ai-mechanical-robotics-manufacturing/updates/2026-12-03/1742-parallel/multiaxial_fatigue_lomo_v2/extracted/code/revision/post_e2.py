# -*- coding: utf-8 -*-
"""E2 (R2.4, R3.2): is the random-vs-LOMO gap an artefact of hyperparameter selection?

Nested LOMO on the audited data (1152 tests) for all five models:
  trees  out/tab_nested/<model>__lomo__XX.json  (5 inner material folds, refit on the outer training set)
  deep   work/A1_tuned/analysis/lomo_pred_<arch>-ens3_all.csv  (refit.audited.*: config chosen by pooled
         inner RMSE over 3 inner material folds; members k = 0..2 use the SAME seeds 101k and validation
         splits as the global lomo.audited.* members, so nested - global is a paired difference; where the
         v4 configuration was selected the refit reuses the global network unchanged)
Global LOMO = work/A1_audited (v4 settings).
Random split: trees nested (tab_nested rand, 5 seeds) and global (A1_audited rand_pred_tab, 5 seeds);
deep models have no nested random split -> their random R2 is the v4-setting split (3 seeds,
rand_pred_<arch>_all.csv), labelled as such.

Decision rule (REVISION_COMPUTE_PLAN section 6, fixed before the runs): "the gap is not an artefact
of hyperparameter selection" may be claimed only if, under nested tuning, (1) the model ranking is
unchanged, (2) each model's LOMO R2 moves by < 0.03, and (3) every model still loses >= 0.15 R2 from
random split to LOMO. Otherwise the nested numbers replace the global ones.

Writes out/post/e2_nested.csv, e2_selection.csv, e2_per_material.csv, e2_decision.json.
"""
import json
import os
import sys
from collections import Counter

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUT = os.path.join(C.ROOT, "out", "post")
os.makedirs(OUT, exist_ok=True)
W = os.path.join(C.ROOT, "work")
NEST = os.path.join(C.ROOT, "out", "tab_nested")
B = 2000
LOG3 = np.log10(3.0)

tab, _, _ = C.load_variant("audited")
# reference y = float64 logNf of dataset_tab (the trees' y); the deep files carry the float32
# dataset.npz y (v4 contract), which differs by <= 2.4e-7 decades -> checked to 1e-6 below
y = tab.logNf.values.astype(np.float64)
FILES = tab.file.values
MATS_ALL = list(C.load_variant("released")[0].mat.unique())        # v4 order = job index order
MI = {m: i for i, m in enumerate(MATS_ALL)}
mats = tab.mat.values
assert len(tab) == 1152 and tab.file.is_unique


def rd(path):
    with open(path, encoding="utf-8") as fh:
        return pd.read_csv(fh)          # default parser ('round_trip' is deprecated in this pandas);
                                        # last-ulp parse differences are far below any reported digit


def align(df):
    """yp in dataset_tab order; y must match the dataset exactly"""
    s = df.set_index("file")
    assert s.index.is_unique and set(s.index) == set(FILES), "file set differs"
    assert np.allclose(s.loc[FILES, "y"].values.astype(float), y, rtol=0, atol=1e-6), "y differs"
    return s.loc[FILES, "yp"].values.astype(float)


def metrics(yy, pp):
    e = pp - yy
    return dict(R2=float(1 - np.sum(e ** 2) / np.sum((yy - yy.mean()) ** 2)),
                RMSE=float(np.sqrt(np.mean(e ** 2))), within3=float(np.mean(np.abs(e) <= LOG3) * 100))


def r2_seeds(df):
    v = [metrics(g.y.values.astype(float), g.yp.values.astype(float))["R2"] for _, g in df.groupby("seed")]
    return float(np.mean(v)), float(np.std(v, ddof=1)), len(v)


TREES = {"XGBoost": "XGBoost", "RandomForest": "RandomForest", "Ridge(physics)": "Ridge_physics"}
DEEP = {"hybrid-ens3": "hybrid", "CNN-BiGRU-ens3": "cnnbigru"}

# ---------------------------------------------------------------- predictions
glob_tab = rd(os.path.join(W, "A1_audited", "analysis", "lomo_pred_tab.csv"))
glob_tab = glob_tab[glob_tab.subset == "all"]
rand_tab = rd(os.path.join(W, "A1_audited", "analysis", "rand_pred_tab.csv"))
rand_tab = rand_tab[rand_tab.subset == "all"]
P_glob, P_nest, rand_glob, rand_nest, sel_rows = {}, {}, {}, {}, []
for name, stem in TREES.items():
    P_glob[name] = align(glob_tab[glob_tab.model == name][["file", "y", "yp"]])
    recs = [C.read_json(os.path.join(NEST, "%s__lomo__%02d.json" % (stem, k))) for k in range(40)]
    assert all(r and r["status"] == "ok" and r["model"] == name for r in recs)
    P_nest[name] = align(pd.DataFrame(dict(file=sum([r["file"] for r in recs], []),
                                           y=sum([r["y"] for r in recs], []), yp=sum([r["yp"] for r in recs], []))))
    for r in recs:
        assert set(r["mat"]) == {r["material"]}
        sel_rows.append(dict(model=name, mat=r["material"], selected=json.dumps(r["selected"], sort_keys=True),
                             v4_selected=bool(r["v4_selected"])))
    g = rand_tab[rand_tab.model == name]
    rand_glob[name] = r2_seeds(g)
    rr = [C.read_json(os.path.join(NEST, "%s__rand__%02d.json" % (stem, k))) for k in range(5)]
    assert all(r and r["status"] == "ok" for r in rr)
    rand_nest[name] = r2_seeds(pd.concat([pd.DataFrame(dict(seed=k, y=r["y"], yp=r["yp"])) for k, r in enumerate(rr)]))
for name, arch in DEEP.items():
    P_glob[name] = align(rd(os.path.join(W, "A1_audited", "analysis", "lomo_pred_%s-ens3_all.csv" % arch)))
    P_nest[name] = align(rd(os.path.join(W, "A1_tuned", "analysis", "lomo_pred_%s-ens3_all.csv" % arch)))
    rg = r2_seeds(rd(os.path.join(W, "A1_audited", "analysis", "rand_pred_%s_all.csv" % arch)))
    rand_glob[name] = rg
    rand_nest[name] = (np.nan, np.nan, 0)                # not run: no nested random split for deep models
    for m in MATS_ALL:
        hs = []
        for k in range(3):
            meta = C.read_json(C.job_paths("refit.audited.%s.m%02d.k%d" % (arch, MI[m], k))[1])
            hs.append(meta["selected_hp"])
        assert len(set(hs)) == 1, (arch, m, hs)       # selection is per fold, identical for all members
        sel_rows.append(dict(model=name, mat=m, selected=hs[0], v4_selected=hs[0] == "lr0.001_w1_dp0.15"))

# ---------------------------------------------------------------- metrics + bootstrap
idx_by_mat = [np.where(mats == m)[0] for m in MATS_ALL]
assert sum(len(i) for i in idx_by_mat) == 1152
rows, raw = [], {}          # raw = unrounded values: the decision rule is applied to these
rng = np.random.RandomState(0)
picks = [np.concatenate([idx_by_mat[i] for i in rng.randint(0, 40, 40)]) for _ in range(B)]
for name in list(TREES) + list(DEEP):
    g, n = P_glob[name], P_nest[name]
    mg, mn = metrics(y, g), metrics(y, n)
    dR2, dRMSE = [], []
    for p in picks:
        a, b = metrics(y[p], g[p]), metrics(y[p], n[p])
        dR2.append(b["R2"] - a["R2"])
        dRMSE.append(b["RMSE"] - a["RMSE"])
    rg, rn = rand_glob[name], rand_nest[name]
    rand_used = rn[0] if rn[2] else rg[0]
    raw[name] = dict(R2_global=mg["R2"], R2_nested=mn["R2"], dR2=mn["R2"] - mg["R2"], gap_nested=rand_used - mn["R2"])
    rows.append(dict(model=name,
                     R2_global=round(mg["R2"], 4), R2_nested=round(mn["R2"], 4), dR2=round(mn["R2"] - mg["R2"], 4),
                     dR2_ci95=[round(float(v), 4) for v in np.percentile(dR2, [2.5, 97.5])],
                     RMSE_global=round(mg["RMSE"], 4), RMSE_nested=round(mn["RMSE"], 4),
                     dRMSE=round(mn["RMSE"] - mg["RMSE"], 4),
                     dRMSE_ci95=[round(float(v), 4) for v in np.percentile(dRMSE, [2.5, 97.5])],
                     w3_global=round(mg["within3"], 1), w3_nested=round(mn["within3"], 1),
                     R2_random_global=round(rg[0], 4), R2_random_nested=(round(rn[0], 4) if rn[2] else None),
                     random_used_for_gap=("nested" if rn[2] else "v4 setting (no nested random split for deep models)"),
                     gap_global=round(rg[0] - mg["R2"], 4), gap_nested=round(rand_used - mn["R2"], 4),
                     folds_v4_selected=sum(r["v4_selected"] for r in sel_rows if r["model"] == name),
                     max_abs_pred_change=float(np.max(np.abs(n - g)))))
res = pd.DataFrame(rows)
# criteria on UNROUNDED values (code review 2026-11-04: rounding first could flip a value
# within 5e-5 of a threshold; ranking by sorted() is stable, ties keep model order)
rank_g = sorted(raw, key=lambda k: -raw[k]["R2_global"])
rank_n = sorted(raw, key=lambda k: -raw[k]["R2_nested"])
c1 = rank_g == rank_n
c2 = all(abs(v["dR2"]) < 0.03 for v in raw.values())
c3 = all(v["gap_nested"] >= 0.15 for v in raw.values())
dec = dict(rank_global=rank_g, rank_nested=rank_n, c1_ranking_unchanged=c1,
           c2_all_abs_dR2_below_0p03=c2, max_abs_dR2=max(abs(v["dR2"]) for v in raw.values()),
           c3_all_gaps_at_least_0p15=c3, min_gap_nested=min(v["gap_nested"] for v in raw.values()),
           verdict=("CLAIM ALLOWED: the gap is not an artefact of hyperparameter selection" if (c1 and c2 and c3)
                    else "CLAIM NOT ALLOWED: nested numbers replace the global ones (rule failed: %s)"
                    % ", ".join(k for k, v in (("ranking", c1), ("|dR2|<0.03", c2), ("gap>=0.15", c3)) if not v)),
           n_tests=1152, bootstrap="material-cluster, 40 materials, B=%d, RandomState(0)" % B)

sel = pd.DataFrame(sel_rows)
freq = (sel.groupby(["model", "selected"]).size().rename("folds").reset_index()
        .sort_values(["model", "folds"], ascending=[True, False]))
per_mat = []
for name in res.model:
    for m, ix in zip(MATS_ALL, idx_by_mat):
        per_mat.append(dict(model=name, mat=m, n=len(ix),
                            rmse_global=float(np.sqrt(np.mean((P_glob[name][ix] - y[ix]) ** 2))),
                            rmse_nested=float(np.sqrt(np.mean((P_nest[name][ix] - y[ix]) ** 2))),
                            selected=sel[(sel.model == name) & (sel.mat == m)].selected.iloc[0]))


def wcsv(df, name):
    C.atomic_write_text(os.path.join(OUT, name), C.df_to_csv_text(df))


wcsv(res, "e2_nested.csv")
wcsv(freq, "e2_selection.csv")
wcsv(pd.DataFrame(per_mat), "e2_per_material.csv")
C.atomic_write_json(os.path.join(OUT, "e2_decision.json"), dec)
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
print(res.drop(columns=["max_abs_pred_change"]).T.to_string())
print(freq.to_string(index=False))
print(json.dumps(dec, indent=1))
