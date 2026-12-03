# -*- coding: utf-8 -*-
"""Random-split vs leave-one-material-out (LOMO) gap — tabular models.

The headline experiment of the IJF paper's 'expose' section, run with fast
models so the gap is quantified before any deep learning enters:
  protocols : (a) random 80/20 split x 5 seeds   (what the dataset paper did)
              (b) LOMO — every material held out once (grouped by material
                  NAME, so 7075's strain- and stress-controlled groups leave
                  together)
  models    : Ridge on physics features (log FS / log SWT + properties)
              Random Forest, XGBoost on the full tabular feature set
  data      : full unified set (n = 1167) and strain-only subset (n = 914,
              comparable to the published benchmark)
Outputs gap_results.csv and per-material LOMO breakdown lomo_by_material.csv.
"""
import os
import numpy as np
import pandas as pd
from sklearn.linear_model import Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error
import xgboost as xgb

HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tab = pd.read_csv(fh)

# canonical material name: merge property-groups that share a name (7075)
tab["mat"] = tab.material.str.strip()
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)

FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot",
              "amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
              "FS", "SWT", "logFS", "logSWT"]
y_all = tab.logNf.values


def metrics(y, yp):
    return dict(R2=r2_score(y, yp),
                RMSE=float(np.sqrt(mean_squared_error(y, yp))),
                MAE=mean_absolute_error(y, yp),
                within3=float(np.mean(np.abs(y - yp) <= np.log10(3)) * 100))


def make_model(name):
    if name == "Ridge(physics)":
        return Ridge(alpha=1.0), FEATS_PHYS
    if name == "RandomForest":
        return RandomForestRegressor(n_estimators=400, random_state=0, n_jobs=4), FEATS_FULL
    if name == "XGBoost":
        return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4,
                                subsample=0.9, colsample_bytree=0.9,
                                reg_lambda=1.0, random_state=0, n_jobs=4), FEATS_FULL
    raise ValueError(name)


MODELS = ["Ridge(physics)", "RandomForest", "XGBoost"]
results, lomo_rows, rand_pred, lomo_pred = [], [], [], []

for subset, sel in [("all-1167", np.ones(len(tab), bool)),
                    ("strain-914", (tab.ctrl == "strain").values)]:
    d = tab[sel].reset_index(drop=True)
    y = y_all[sel]
    sub = subset.split("-")[0]                      # 'all' / 'strain'
    for mname in MODELS:
        # -------- (a) random 80/20, 5 seeds
        rs = []
        for seed in range(5):
            rng = np.random.RandomState(seed)
            idx = rng.permutation(len(d))
            ntr = int(0.8 * len(d))
            tr, te = idx[:ntr], idx[ntr:]
            model, F = make_model(mname)
            sc = StandardScaler().fit(d[F].values[tr])
            model.fit(sc.transform(d[F].values[tr]), y[tr])
            yp = model.predict(sc.transform(d[F].values[te]))
            rs.append(metrics(y[te], yp))
            nte = len(te)   # old pandas cannot broadcast scalars in a dict -> repeat
            rand_pred.append(pd.DataFrame(dict(model=[mname] * nte, subset=[sub] * nte,
                                               seed=[seed] * nte,
                                               file=list(d.file.values[te]), mat=list(d.mat.values[te]),
                                               y=list(y[te]), yp=list(yp))))
        m_rand = {k: float(np.mean([r[k] for r in rs])) for k in rs[0]}
        m_rand_sd = float(np.std([r["R2"] for r in rs]))

        # -------- (b) LOMO
        yp_all = np.full(len(d), np.nan)
        for mat in d.mat.unique():
            te = (d.mat == mat).values
            tr = ~te
            model, F = make_model(mname)
            sc = StandardScaler().fit(d[F].values[tr])
            model.fit(sc.transform(d[F].values[tr]), y[tr])
            yp_all[te] = model.predict(sc.transform(d[F].values[te]))
            if subset == "all-1167":
                lomo_rows.append(dict(model=mname, material=mat, n=int(te.sum()),
                                      **metrics(y[te], yp_all[te])))
        nall = len(d)
        lomo_pred.append(pd.DataFrame(dict(model=[mname] * nall, subset=[sub] * nall,
                                           file=list(d.file.values), mat=list(d.mat.values),
                                           y=list(y), yp=list(yp_all))))
        m_lomo = metrics(y, yp_all)

        results.append(dict(subset=subset, model=mname,
                            R2_random=round(m_rand["R2"], 3),
                            R2_random_sd=round(m_rand_sd, 3),
                            R2_LOMO=round(m_lomo["R2"], 3),
                            RMSE_random=round(m_rand["RMSE"], 3),
                            RMSE_LOMO=round(m_lomo["RMSE"], 3),
                            w3_random=round(m_rand["within3"], 1),
                            w3_LOMO=round(m_lomo["within3"], 1)))
        print(results[-1])

res = pd.DataFrame(results)
with open(os.path.join(HERE, "gap_results.csv"), "w", encoding="utf-8", newline="") as fh:
    res.to_csv(fh, index=False)
lom = pd.DataFrame(lomo_rows)
with open(os.path.join(HERE, "lomo_by_material.csv"), "w", encoding="utf-8", newline="") as fh:
    lom.to_csv(fh, index=False)
# per-test predictions (random held-out 20% per seed; LOMO all rows) so that
# downstream scripts can score the audited and the as-released evaluation sets
with open(os.path.join(HERE, "rand_pred_tab.csv"), "w", encoding="utf-8", newline="") as fh:
    pd.concat(rand_pred, ignore_index=True).to_csv(fh, index=False)
with open(os.path.join(HERE, "lomo_pred_tab.csv"), "w", encoding="utf-8", newline="") as fh:
    pd.concat(lomo_pred, ignore_index=True).to_csv(fh, index=False)

print("\n=== summary ===")
print(res.to_string(index=False))
print("\nworst LOMO materials (XGBoost, all-1167):")
w = lom[lom.model == "XGBoost"].sort_values("R2").head(10)
print(w[["material", "n", "R2", "RMSE", "within3"]].to_string(index=False))
