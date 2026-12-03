# -*- coding: utf-8 -*-
"""E3a: elastic-subset rescoring (R2.3, R3.4). Run with the Anaconda v4 env (XGBoost 1.6.2).

Criteria (the submitted Discussion, Sec. 4): a strain-controlled test is ELASTIC if its axial strain
amplitude is below the yield strain (amp1_n < 1); a stress-controlled test is ELASTIC if its von Mises
equivalent stress amplitude, amplitudes combined in phase, sqrt(s1^2 + 3 s2^2), does not exceed sigma_y.
(The first run showed that this in-phase form, on the 241 unflagged stress tests, is the form that
reproduces the submitted count of 35; the path-instantaneous form gives 21 -> fixed to the in-phase form
to reproduce the paper, without reading any subset result as a reason.) Secondary (stricter): the same
in-phase von Mises form on the strain channel, sqrt(e^2 + g^2/3) < eps_y, so torsion-dominated strain
tests are judged on their shear channel too.

Part A: every audited LOMO prediction (A1, global v4 settings; deep = ens3) rescored on the elastic and
yielded subsets; random-split predictions rescored on the same subsets (gap check).
Part B: the three tabular models retrained on the elastic tests only (LOMO by material name, same
make_model + StandardScaler as 01_tabular_gap) and scored on the elastic tests.

Reading rules, fixed before the first run (2026-11-04):
 R1 ranking: the model ranking by LOMO RMSE on the elastic subset equals the all-test ranking
    -> the conclusions do not rest on the yielded tests.
 R2 gap: random-split RMSE < LOMO RMSE on the elastic subset for every model
    -> the random-to-LOMO gap is not an artefact of the elastic estimate.
 R3 contamination: training on elastic tests only changes a tree model's LOMO RMSE on the elastic tests
    by less than 0.03 decades -> the yielded tests do not corrupt training.
Outputs: out/post/e3a_*.csv, out/post/e3a_summary.json
"""
import io
import json
import os

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import r2_score
from sklearn.preprocessing import StandardScaler

ROOT = r"C:\runs\ijf_rev"
ARM = os.environ.get("IJF_ARM", "audited")      # propcorr = corrected properties (2026-11-04)
SFX = "" if ARM == "audited" else "_" + ARM
A1 = os.path.join(ROOT, "work", "A1_" + ARM, "analysis")
A0 = os.path.join(ROOT, "work", "A0_released", "analysis")
OUT = os.path.join(ROOT, "out", "post")
LOG3 = np.log10(3.0)
FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot",
              "amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
              "FS", "SWT", "logFS", "logSWT"]
TREES = ["Ridge(physics)", "RandomForest", "XGBoost"]


def rd(p):
    with io.open(p, "r", encoding="utf-8") as fh:
        return pd.read_csv(fh)


def wr(df, name):
    name = name.replace(".csv", SFX + ".csv")
    tmp = os.path.join(OUT, name + ".tmp")
    with io.open(tmp, "w", encoding="utf-8", newline="") as fh:
        df.to_csv(fh, index=False, float_format="%.6f")
    os.replace(tmp, os.path.join(OUT, name))


def make_model(name):                                   # 01_tabular_gap.py, verbatim settings
    if name == "Ridge(physics)":
        return Ridge(alpha=1.0), FEATS_PHYS
    if name == "RandomForest":
        return RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4), FEATS_FULL
    if name == "XGBoost":
        return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4,
                                subsample=0.9, colsample_bytree=0.9,
                                reg_lambda=1.0, random_state=0, n_jobs=4), FEATS_FULL
    raise ValueError(name)


def vm_peak(c1, c2, mode, about_mean):
    if about_mean:
        c1 = c1 - (c1.max() + c1.min()) / 2
        c2 = c2 - (c2.max() + c2.min()) / 2
    if mode == "strain":
        return float(np.sqrt(c1 ** 2 + c2 ** 2 / 3.0).max())
    return float(np.sqrt(c1 ** 2 + 3.0 * c2 ** 2).max())


def classify(tab, X, idx):
    """adds vm_n (von Mises about the mean, peak incl. mean) normalised by the yield value"""
    a = np.empty(len(tab)); b = np.empty(len(tab))
    for i, (r, j) in enumerate(zip(tab.itertuples(), idx)):
        c1, c2 = X[j, :, 0].astype(float), X[j, :, 1].astype(float)
        yv = r.SY / (r.E * 1000.0) if r.ctrl == "strain" else r.SY
        a[i] = vm_peak(c1, c2, r.ctrl, True) / yv
        b[i] = vm_peak(c1, c2, r.ctrl, False) / yv
    tab = tab.copy()
    tab["vm_amp_n"], tab["vm_peak_n"] = a, b
    return tab


def inphase(t):
    return np.where(t.ctrl == "strain", np.sqrt(t.amp1_n ** 2 + t.amp2_n ** 2 / 3.0),
                    np.sqrt(t.amp1_n ** 2 + 3.0 * t.amp2_n ** 2))


def met(y, yp):
    e = yp - y
    return dict(n=int(len(y)), RMSE=float(np.sqrt(np.mean(e ** 2))),
                R2=float(r2_score(y, yp)) if len(y) > 2 else np.nan,
                within3=float(np.mean(np.abs(e) <= LOG3) * 100), bias=float(np.mean(e)))


def dom_rmse(d):
    g = [np.sqrt(np.mean((s.yp - s.y) ** 2)) for _, s in d.groupby("mat") if len(s) >= 3]
    return float(np.mean(g)), len(g)


X = np.load(os.path.join(ROOT, "data", "raw", "X_raw.npy"))
files = rd(os.path.join(ROOT, "data", "raw", "files.csv")).file.tolist()
pos = {f: i for i, f in enumerate(files)}
assert len(files) == len(set(files)) == X.shape[0]

# ---- 0. reproduce the submitted counts (released set: 914 strain / 582 yielded; stress 35 of 241)
rel = rd(os.path.join(A0, "dataset_tab.csv"))
rel = classify(rel, X, [pos[f] for f in rel.file])
aud_files = set(rd(os.path.join(A1, "dataset_tab.csv")).file)
st = rel[rel.ctrl == "strain"]
ss = rel[rel.ctrl == "stress"]
ss_kept = ss[ss.file.isin(aud_files)]                    # the 12 flagged records were all stress-controlled
repro = dict(strain_n=int(len(st)), strain_yield=int((st.amp1_n >= 1).sum()),
             stress_n=int(len(ss)), stress_n_unflagged=int(len(ss_kept)),
             stress_exceed_vm_amp=int((ss.vm_amp_n > 1).sum()), stress_exceed_vm_peak=int((ss.vm_peak_n > 1).sum()),
             stress_unflagged_exceed_vm_amp=int((ss_kept.vm_amp_n > 1).sum()),
             stress_unflagged_exceed_vm_peak=int((ss_kept.vm_peak_n > 1).sum()),
             stress_unflagged_exceed_inphase=int((inphase(ss_kept) > 1).sum()))
assert repro["strain_yield"] == 582 and repro["stress_unflagged_exceed_inphase"] == 35, repro
print("reproduction of the submitted counts:", repro)

# ---- audited set and subsets
tab = rd(os.path.join(A1, "dataset_tab.csv"))
assert len(tab) == 1152
tab = classify(tab, X, [pos[f] for f in tab.file])
tab["mat"] = tab.material.str.strip()
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)
tab["vm_inphase_n"] = inphase(tab)
tab["elastic"] = np.where(tab.ctrl == "strain", tab.amp1_n < 1, tab.vm_inphase_n <= 1)
# stress rule identical to the primary (<= 1); fix 2026-11-04 (blind check: '< 1' had moved the two uniaxial
# 5% Cr roll-steel tests at exactly sigma_a = SY into the yielded set)
tab["elastic_vm"] = np.where(tab.ctrl == "strain", tab.vm_inphase_n < 1, tab.vm_inphase_n <= 1)
counts = dict(stress_criterion="in-phase von Mises amplitude",
              elastic=int(tab.elastic.sum()), elastic_strain=int((tab.elastic & (tab.ctrl == "strain")).sum()),
              elastic_stress=int((tab.elastic & (tab.ctrl == "stress")).sum()),
              elastic_materials=int(tab[tab.elastic].mat.nunique()),
              elastic_vm=int(tab.elastic_vm.sum()), elastic_vm_materials=int(tab[tab.elastic_vm].mat.nunique()))
print("audited subsets:", counts)
wr(tab[["file", "mat", "ctrl", "amp1_n", "amp2_n", "vm_inphase_n", "vm_amp_n", "vm_peak_n", "elastic", "elastic_vm"]],
   "e3a_subsets.csv")

# ---- Part A: LOMO and random predictions rescored
lomo = {}
lt = rd(os.path.join(A1, "lomo_pred_tab.csv"))
for m in TREES:
    lomo[m] = lt[(lt.model == m) & (lt.subset == "all")][["file", "mat", "y", "yp"]]
for m, fn in [("hybrid-ens3", "lomo_pred_hybrid-ens3_all.csv"), ("CNN-BiGRU-ens3", "lomo_pred_cnnbigru-ens3_all.csv")]:
    lomo[m] = rd(os.path.join(A1, fn))[["file", "mat", "y", "yp"]]
rt = rd(os.path.join(A1, "rand_pred_tab.csv"))
rand = {m: rt[(rt.model == m) & (rt.subset == "all")][["seed", "file", "y", "yp"]] for m in TREES}
rand["hybrid-ens3"] = rd(os.path.join(A1, "rand_pred_hybrid_all.csv"))[["seed", "file", "y", "yp"]]
rand["CNN-BiGRU-ens3"] = rd(os.path.join(A1, "rand_pred_cnnbigru_all.csv"))[["seed", "file", "y", "yp"]]

key = tab.set_index("file")
rows = []
for m, d in lomo.items():
    assert len(d) == 1152 and set(d.file) == set(tab.file), m
    d = d.merge(tab[["file", "elastic", "elastic_vm", "logNf"]], on="file")
    assert np.allclose(d.y, d.logNf, atol=1e-5), m
    r = rand[m].merge(tab[["file", "elastic", "elastic_vm"]], on="file")
    for crit in ["elastic", "elastic_vm"]:
        for sub, sel, rsel in [("all", np.ones(len(d), bool), np.ones(len(r), bool)),
                               ("elastic", d[crit].values, r[crit].values),
                               ("yielded", ~d[crit].values, ~r[crit].values)]:
            if crit == "elastic_vm" and sub == "all":
                continue
            s = d[sel]
            mm = met(s.y.values, s.yp.values)
            dr, nd = dom_rmse(s)
            rr = [np.sqrt(np.mean((g.yp - g.y) ** 2)) for _, g in r[rsel].groupby("seed")]
            rows.append(dict(criterion=crit if sub != "all" else "-", subset=sub, model=m, n_mat=int(s.mat.nunique()),
                             **mm, dom_RMSE=dr, dom_n=nd, RMSE_random=float(np.mean(rr)),
                             n_random_per_seed=float(rsel.sum()) / r.seed.nunique()))
A = pd.DataFrame(rows)
wr(A, "e3a_rescore.csv")
print(A.round(3).to_string())

# ---- Part B: trees trained on elastic tests only
rowsB, predB = [], []
for crit in ["elastic", "elastic_vm"]:
    d = tab[tab[crit]].reset_index(drop=True)
    y = d.logNf.values
    for m in TREES:
        yp = np.full(len(d), np.nan)
        for mat in d.mat.unique():
            te = (d.mat == mat).values
            if (~te).sum() < 10:
                continue
            model, F = make_model(m)
            sc = StandardScaler().fit(d[F].values[~te])
            model.fit(sc.transform(d[F].values[~te]), y[~te])
            yp[te] = model.predict(sc.transform(d[F].values[te]))
        assert np.isfinite(yp).all()
        ref = lomo[m].set_index("file").loc[d.file, "yp"].values       # all-data model, same tests
        mo, ma = met(y, yp), met(y, ref)
        rowsB.append(dict(criterion=crit, model=m, n=len(d), n_mat=int(d.mat.nunique()),
                          RMSE_elastic_trained=mo["RMSE"], RMSE_all_trained=ma["RMSE"],
                          dRMSE=mo["RMSE"] - ma["RMSE"], R2_elastic_trained=mo["R2"], R2_all_trained=ma["R2"],
                          w3_elastic_trained=mo["within3"], w3_all_trained=ma["within3"]))
        nn = len(d)                                  # old pandas cannot broadcast scalars in a dict
        predB.append(pd.DataFrame(dict(criterion=[crit] * nn, model=[m] * nn, file=list(d.file), mat=list(d.mat),
                                       y=list(y), yp=list(yp), yp_all_trained=list(ref))))
B = pd.DataFrame(rowsB)
wr(B, "e3a_elastic_trained.csv")
wr(pd.concat(predB, ignore_index=True), "e3a_elastic_trained_pred.csv")
print(B.round(3).to_string())

# ---- reading rules
summ = dict(reproduction=repro, counts=counts, rules={})
for crit in ["elastic", "elastic_vm"]:
    allr = A[A.subset == "all"].sort_values("RMSE").model.tolist()
    el = A[(A.subset == "elastic") & (A.criterion == crit)]
    elr = el.sort_values("RMSE").model.tolist()
    gap = {m: float(v) for m, v in zip(el.model, el.RMSE - el.RMSE_random)}
    dB = {m: float(v) for m, v in zip(B[B.criterion == crit].model, B[B.criterion == crit].dRMSE)}
    summ["rules"][crit] = dict(rank_all=allr, rank_elastic=elr, R1_same_ranking=allr == elr,
                               gap_RMSE_lomo_minus_random=gap, R2_gap_every_model=all(v > 0 for v in gap.values()),
                               dRMSE_elastic_trained=dB, R3_no_contamination=all(abs(v) < 0.03 for v in dB.values()))
with io.open(os.path.join(OUT, "e3a_summary%s.json" % SFX), "w", encoding="utf-8") as fh:
    json.dump(summ, fh, indent=1)
print(json.dumps(summ["rules"], indent=1))
