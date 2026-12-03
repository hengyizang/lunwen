# -*- coding: utf-8 -*-
"""E9 tabular models (v4 environment, Anaconda base): XGBoost, RandomForest, Ridge(physics) with the global
v4 hyperparameters (01_tabular_gap.make_model, copied), trained once on the 1152 audited tests of the 40
materials and used to predict the external alloys. Usage: python e9_trees.py [external|external_sens]
Writes out/e9/<variant>/pred_trees.csv (file, material, logNf, one column per model).
"""
import io
import os
import sys

import numpy as np
import pandas as pd
import xgboost as xgb
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge

ROOT = r"C:\runs\ijf_rev"
VAR = sys.argv[1] if len(sys.argv) > 1 else "external"
FEATS_PHYS = ["logFS", "logSWT", "np_factor", "is_stress", "is_hot"]
FEATS_FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot",
              "amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
              "FS", "SWT", "logFS", "logSWT"]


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


def load(p):
    with io.open(p, "r", encoding="utf-8") as fh:
        t = pd.read_csv(fh)
    t["is_stress"] = (t.ctrl == "stress").astype(float)
    t["is_hot"] = (t.temp_C > 100).astype(float)
    return t


TRAIN = os.environ.get("IJF_E9_TRAIN", "audited")      # see e9_deep.py
tr = load(os.path.join(ROOT, "data", TRAIN, "dataset_tab.csv"))
te = load(os.path.join(ROOT, "data", VAR, "dataset_tab.csv"))
assert len(tr) == 1152 and set(te.material) & set(tr.material) == set()
out = te[["file", "material", "logNf"]].copy()
for name in ["XGBoost", "RandomForest", "Ridge(physics)"]:
    model, feats = make_model(name)
    model.fit(tr[feats].values, tr.logNf.values)
    out[name] = model.predict(te[feats].values).astype(float)
od = os.path.join(ROOT, "out", "e9", VAR if TRAIN == "audited" else VAR + "__" + TRAIN)
if not os.path.isdir(od):
    os.makedirs(od)
tmp = os.path.join(od, "pred_trees.csv.tmp")
with io.open(tmp, "w", encoding="utf-8", newline="") as fh:
    out.to_csv(fh, index=False, float_format="%.17g")
os.replace(tmp, os.path.join(od, "pred_trees.csv"))
print("trees done: %d external tests, %d training tests -> %s" % (len(te), len(tr), od))
