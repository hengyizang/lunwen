# -*- coding: utf-8 -*-
"""E9 deep models (GPU, C:\\paper1\\.venv): hybrid and CNN-BiGRU, members k = 0..2 (seed 101k, hp v4), each
trained by v5common.train_member on the 1152 audited tests (tr) and predicting the external tests (te);
the external rows are appended to the frame only as te, so they never enter the training, validation or
scaling sets (train_member fits every scaler on the training rows). One network per output file, written
atomically, so a power cut loses at most the network in flight; rerun to resume.
Usage: python e9_deep.py [external|external_sens]
Writes out/e9/<variant>/deep_<arch>_k<k>.csv and pred_deep.csv (ens3 = mean of k0-k2).
"""
import json
import os
import sys
import time

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

VAR = sys.argv[1] if len(sys.argv) > 1 else "external"
torch = C.setup_torch("cuda", 1)
# training data: audited (default, original E9) or another variant via IJF_E9_TRAIN (e.g. propcorr, 2026-11-04);
# non-default training writes to out/e9/<VAR>__<train>
TRAIN = os.environ.get("IJF_E9_TRAIN", "audited")
OD = os.path.join(C.ROOT, "out", "e9", VAR if TRAIN == "audited" else VAR + "__" + TRAIN)
os.makedirs(OD, exist_ok=True)

tab_a, X_a, y_a = C.load_variant(TRAIN)
Z = np.load(os.path.join(C.DATA, VAR, "dataset.npz"))
with open(os.path.join(C.DATA, VAR, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tab_e = pd.read_csv(fh)
tab_e["mat"] = tab_e.material.str.strip()
tab_e["is_stress"] = (tab_e.ctrl == "stress").astype(float)
tab_e["is_hot"] = (tab_e.temp_C > 100).astype(float)
d = pd.concat([tab_a, tab_e], ignore_index=True, sort=False)
Xs = np.concatenate([X_a, Z["X_seq"]]).astype(np.float32)
y = np.concatenate([y_a, tab_e.logNf.values.astype(np.float64)])
tr = np.r_[np.ones(len(tab_a), bool), np.zeros(len(tab_e), bool)]
te = ~tr
assert len(d) == len(Xs) == len(y) and tr.sum() == 1152

preds = {}
for arch in ("hybrid", "cnnbigru"):
    for k in (0, 1, 2):
        p = os.path.join(OD, "deep_%s_k%d.csv" % (arch, k))
        if not os.path.exists(p):
            t0 = time.time()
            yp, info = C.train_member(torch, "cuda", arch, d, Xs, y, tr, te, 101 * k, "v4")
            C.atomic_write_text(p, C.df_to_csv_text(pd.DataFrame({"file": tab_e.file, "yp": yp})))
            C.atomic_write_json(p.replace(".csv", ".json"), dict(info, arch=arch, k=k, seed=101 * k,
                                                                 wall_s=round(time.time() - t0, 1)))
            print("%s k%d: %d epochs, %.0f s" % (arch, k, info["epochs"], time.time() - t0), flush=True)
        with open(p, "r", encoding="utf-8") as fh:
            preds[(arch, k)] = pd.read_csv(fh).yp.values
out = tab_e[["file", "material", "logNf"]].copy()
for arch, name in (("hybrid", "hybrid-ens3"), ("cnnbigru", "cnnbigru-ens3")):
    out[name] = np.mean([preds[(arch, k)] for k in (0, 1, 2)], axis=0)
    out[name.replace("-ens3", "-k0")] = preds[(arch, 0)]
C.atomic_write_text(os.path.join(OD, "pred_deep.csv"), C.df_to_csv_text(out))
print("deep done ->", OD)
