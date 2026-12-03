# -*- coding: utf-8 -*-
"""E7 (R3.5) summary: R2 per protocol step (forward path S0..S6 = authors -> ours,
reverse path R1..R5 = ours -> authors), mean/SD/min/max over seeds, from the job
markers (R2 is computed in e7_gru.run_config on that job's own test rows) and
re-checked here from the prediction CSVs. Also: the v5 Table 2 GRU (rand.released.gru
.strain, 3 seeds) for reference. Writes out/post/e7_gru_steps.csv.
"""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
import e7_gru

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
OUTD = os.path.join(C.ROOT, "out", "post")
os.makedirs(OUTD, exist_ok=True)


BAD = {"SNCM630-R01.csv", "SNCM630-R02.csv", "SNCM630-R03.csv"}   # percent-unit strains


def r2(df):
    yy, pp = df.y.values, df.yp.values
    return float(1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2))


rows = []
for step, f in e7_gru.STEPS.items():
    r2s, r2c, r2w, ep, bep = [], [], [], [], []
    ids = ["e7.%s.s%d" % (step, s) for s in e7_gru.seeds_for(step)]
    if not all(C.job_done(i) for i in ids):
        print("%s: not complete, skipped" % step)
        continue
    for jid in ids:
        meta = C.read_json(C.job_paths(jid)[1])
        pred = C.read_job(jid)
        r2s.append(meta["R2"])
        r2c.append(r2(pred))
        r2w.append(r2(pred[~pred.file.isin(BAD)]))
        ep.append(meta["epochs"])
        bep.append(meta["best_epoch"])
    assert np.allclose(r2s, r2c, atol=1e-9), (step, r2s, r2c)
    sd = lambda v: round(np.std(v, ddof=1), 4) if len(v) > 1 else np.nan
    rows.append(dict(step=step, n_seeds=len(r2s),
                     R2_mean=round(np.mean(r2s), 4), R2_sd=sd(r2s),
                     R2_min=round(min(r2s), 4), R2_max=round(max(r2s), 4),
                     R2_wo_sncm_mean=round(np.mean(r2w), 4), R2_wo_sncm_sd=sd(r2w),
                     R2_wo_sncm_min=round(min(r2w), 4), R2_wo_sncm_max=round(max(r2w), 4),
                     epochs_mean=round(np.mean(ep), 1), best_epoch_mean=round(np.mean(bep), 1),
                     **{k: int(v) for k, v in f.items()}))
# reference: the v5 Table 2 GRU (our protocol, released strain subset, 3 seeds)
ref, refw = [], []
for s in range(3):
    jid = "rand.released.gru.strain.s%d" % s
    if C.job_done(jid):
        p = C.read_job(jid)
        ref.append(r2(p))
        refw.append(r2(p[~p.file.isin(BAD)]))
if ref:
    rows.append(dict(step="T2_gru_rand_v5", n_seeds=len(ref), R2_mean=round(np.mean(ref), 4),
                     R2_sd=round(np.std(ref, ddof=1), 4), R2_min=round(min(ref), 4),
                     R2_max=round(max(ref), 4), R2_wo_sncm_mean=round(np.mean(refw), 4),
                     R2_wo_sncm_sd=round(np.std(refw, ddof=1), 4)))
out = pd.DataFrame(rows)
out.to_csv(open(os.path.join(OUTD, "e7_gru_steps.csv"), "w", encoding="utf-8", newline=""), index=False)
print(out.to_string(index=False))
