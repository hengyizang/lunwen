# -*- coding: utf-8 -*-
"""Build work/A1_tuned/analysis: the E2 nested-tuned arm in the v4 file contract, so the
downstream scripts (03, 05, 06, 06b, 08, 09, 11, 12, 14) run on it unchanged.

E2 failed its pre-set rule (out/post/e2_decision.json: ranking changed, Ridge gap < 0.15), so
"the nested numbers replace the global ones"; this folder carries those numbers.
  lomo_pred_tab.csv   XGBoost/RF/Ridge(physics), subset 'all' only, from out/tab_nested
                      (nested LOMO; the strain-only subset was not tuned and is left out)
  rand_pred_tab.csv   the same models, nested random split (5 seeds), subset 'all'
  gap_results.csv     summary of the two (same columns as 01_tabular_gap.py writes)
  lomo_pred_<arch>-ens3_all.csv   refit.audited.* (written by assemble.py)
  lomo_pred_cnnbigru_all.csv      refit member 0 (written by assemble.py)
  rand_pred_<arch>_all.csv        COPIES of A1_audited (v4 setting): no nested random split
                                  exists for the deep models (as in E2)
Not run here: 01 (would retrain untuned trees), 07/17 (ablation stays a v4-setting analysis).
"""
import os
import shutil
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
from lane_cpu import make_workdir

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
W = os.path.join(C.ROOT, "work")
NEST = os.path.join(C.ROOT, "out", "tab_nested")
STEM = {"XGBoost": "XGBoost", "RandomForest": "RandomForest", "Ridge(physics)": "Ridge_physics"}
LOG3 = np.log10(3.0)

d = make_workdir("A1_tuned", "audited")
src = os.path.join(W, "A1_audited", "analysis")


def rd(path):
    with open(path, encoding="utf-8") as fh:
        return pd.read_csv(fh)


def m(yy, pp):
    e = np.asarray(pp, float) - np.asarray(yy, float)
    return (1 - np.sum(e ** 2) / np.sum((yy - np.mean(yy)) ** 2), float(np.sqrt(np.mean(e ** 2))),
            float(np.mean(np.abs(e) <= LOG3) * 100))


ref_l = rd(os.path.join(src, "lomo_pred_tab.csv"))
ref_r = rd(os.path.join(src, "rand_pred_tab.csv"))
lomo, rand, gap = [], [], []
for name, stem in STEM.items():
    recs = [C.read_json(os.path.join(NEST, "%s__lomo__%02d.json" % (stem, k))) for k in range(40)]
    assert all(r and r["status"] == "ok" and r["model"] == name for r in recs)
    p = pd.concat([pd.DataFrame(dict(file=r["file"], mat=r["mat"], y=r["y"], yp=r["yp"])) for r in recs])
    p = p.set_index("file")
    ref = ref_l[(ref_l.model == name) & (ref_l.subset == "all")]
    assert p.index.is_unique and set(p.index) == set(ref.file) and len(p) == 1152
    p = p.loc[ref.file.values].reset_index()                 # the v4 row order
    assert (p.mat.values == ref.mat.values).all() and np.array_equal(p.y.values, ref.y.values)
    lomo.append(p.assign(model=name, subset="all")[["model", "subset", "file", "mat", "y", "yp"]])
    seeds = []
    for k in range(5):
        r = C.read_json(os.path.join(NEST, "%s__rand__%02d.json" % (stem, k)))
        assert r and r["status"] == "ok"
        q = pd.DataFrame(dict(file=r["file"], mat=r["mat"], y=r["y"], yp=r["yp"])).set_index("file")
        rr = ref_r[(ref_r.model == name) & (ref_r.subset == "all") & (ref_r.seed == k)]
        assert set(q.index) == set(rr.file), "random split %d differs from 01_tabular_gap.py" % k
        q = q.loc[rr.file.values].reset_index()
        assert np.array_equal(q.y.values, rr.y.values)
        rand.append(q.assign(model=name, subset="all", seed=k)[["model", "subset", "seed", "file", "mat", "y", "yp"]])
        seeds.append(m(q.y.values, q.yp.values))
    r2l, rml, w3l = m(p.y.values, p.yp.values)
    s = np.array(seeds)
    gap.append(dict(R2_LOMO=round(r2l, 3), R2_random=round(s[:, 0].mean(), 3), R2_random_sd=round(s[:, 0].std(ddof=1), 3),
                    RMSE_LOMO=round(rml, 3), RMSE_random=round(s[:, 1].mean(), 3), model=name,
                    subset="all-1152 (nested)", w3_LOMO=round(w3l, 1), w3_random=round(s[:, 2].mean(), 1)))
C.atomic_write_text(os.path.join(d, "lomo_pred_tab.csv"), C.df_to_csv_text(pd.concat(lomo, ignore_index=True)))
C.atomic_write_text(os.path.join(d, "rand_pred_tab.csv"), C.df_to_csv_text(pd.concat(rand, ignore_index=True)))
C.atomic_write_text(os.path.join(d, "gap_results.csv"), C.df_to_csv_text(pd.DataFrame(gap)))
for arch in ("hybrid", "cnnbigru", "gru", "cnn"):
    f = "rand_pred_%s_all.csv" % arch
    shutil.copyfile(os.path.join(src, f), os.path.join(d, f + ".tmp"))
    os.replace(os.path.join(d, f + ".tmp"), os.path.join(d, f))
C.atomic_write_text(os.path.join(d, "README_TUNED.txt"), __doc__)
print(pd.DataFrame(gap).to_string(index=False))
print("A1_tuned built:", sorted(f for f in os.listdir(d) if f.endswith((".csv", ".txt"))))
