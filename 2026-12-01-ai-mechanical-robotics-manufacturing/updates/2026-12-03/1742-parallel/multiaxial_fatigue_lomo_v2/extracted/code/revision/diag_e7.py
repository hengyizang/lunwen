# -*- coding: utf-8 -*-
"""E7 diagnosis: is the R2 collapse of S1-S3 driven by a few test rows?
Per job: R2 on all test rows, R2 without the 3 SNCM630 percent-unit records
(R01-R03, in the released strain subset), the 3 largest squared errors (file, y, yp),
and the share of SSE they carry."""
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C
import e7_gru

BAD = {"SNCM630-R01.csv", "SNCM630-R02.csv", "SNCM630-R03.csv"}


def r2(yy, pp):
    return float(1 - np.sum((yy - pp) ** 2) / np.sum((yy - yy.mean()) ** 2))


rows = []
for step in e7_gru.STEPS:
    for s in e7_gru.seeds_for(step):
        p = C.read_job("e7.%s.s%d" % (step, s))
        e2 = (p.y - p.yp) ** 2
        keep = ~p.file.isin(BAD)
        top = p.assign(e2=e2).sort_values("e2", ascending=False).head(3)
        rows.append(dict(step=step, seed=s, n_test=len(p), n_bad_in_test=int((~keep).sum()),
                         R2_all=round(r2(p.y.values, p.yp.values), 4),
                         R2_wo_sncm=round(r2(p.y.values[keep], p.yp.values[keep]), 4),
                         top3_sse_share=round(float(top.e2.sum() / e2.sum()), 3),
                         top3=" | ".join("%s y=%.2f yp=%.2f" % (r.file, r.y, r.yp) for r in top.itertuples())))
out = pd.DataFrame(rows)
pd.set_option("display.width", 250)
pd.set_option("display.max_colwidth", 120)
print(out.drop(columns=["top3"]).to_string(index=False))
print()
for r in out.itertuples():
    if r.R2_all < 0.5:
        print("%-16s s%d  %s" % (r.step, r.seed, r.top3))
out.to_csv(open(os.path.join(C.ROOT, "out", "post", "e7_diag.csv"), "w", encoding="utf-8", newline=""), index=False)
