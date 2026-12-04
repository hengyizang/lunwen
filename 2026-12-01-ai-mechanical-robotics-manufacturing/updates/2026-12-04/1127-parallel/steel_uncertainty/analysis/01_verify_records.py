"""Step 1. Recompute every per-class AP@0.5 from the per-image records and compare it with the
value the framework reported at evaluation time (the *_raw.csv files).

This is the check that licenses the bootstrap: if the point estimates are reproduced exactly,
resampling the same records resamples the reported metric and not an approximation of it.
"""
import numpy as np
import pandas as pd

from common import (CLASS_NAMES, DATASETS, DERIVED, MODELS, REMEDIES, RESULTS, SEEDS, ap_per_class,
                    bench_tag, load_run, remedy_tag, sweep_tags)


def check(tag, names, ref_class, ref_map):
    run = load_run(tag)
    ap = ap_per_class(run, np.ones(len(run["order"])), len(names))
    d = max(abs(ap[i] - ref_class[n]) for i, n in enumerate(names))
    return dict(run=tag, n_images=len(run["order"]), n_gt=len(run["gt_cls"]), n_pred=len(run["conf"]),
                max_abs_diff_class=d, abs_diff_map=abs(np.nanmean(ap) - ref_map))


rows = []
bench = pd.read_csv(RESULTS / "per_class_multiseed_raw.csv")
bench_all = pd.read_csv(RESULTS / "multiseed_raw.csv")
for ds in DATASETS:
    for model in MODELS:
        for seed in SEEDS:
            sel = (bench.Dataset == ds) & (bench.Model == model) & (bench.Seed == seed)
            sel_all = (bench_all.Dataset == ds) & (bench_all.Model == model) & (bench_all.Seed == seed)
            rows.append(check(bench_tag(ds, model, seed), CLASS_NAMES[ds], bench[sel].set_index("Class").AP50,
                              bench_all[sel_all].mAP50.item()))

imb = pd.read_csv(RESULTS / "imb_per_class_raw.csv")
imb_all = pd.read_csv(RESULTS / "imb_multiseed_raw.csv")
names = CLASS_NAMES["GC10"]
for rec in ["R0_baseline", *REMEDIES]:
    for seed in SEEDS:
        rows.append(check(remedy_tag(rec, seed), names,
                          imb[(imb.Recipe == rec) & (imb.Seed == seed)].set_index("Class").AP50,
                          imb_all[(imb_all.Recipe == rec) & (imb_all.Seed == seed)].mAP50.item()))

sw = pd.read_csv(RESULTS / "sweep_per_class_raw.csv")
sw_all = pd.read_csv(RESULTS / "sweep_multiseed_raw.csv")
for tag in sweep_tags():
    rec = tag.split("__", 1)[1]
    rows.append(check(tag, names, sw[sw.Recipe == rec].set_index("Class").AP50, sw_all[sw_all.Recipe == rec].mAP50.item()))

amp_file = RESULTS / "rtdetr_ampoff_per_class_raw.csv"          # optional sensitivity runs: RT-DETR-L on NEU-DET without mixed precision
if amp_file.exists():
    ap_ = pd.read_csv(amp_file)
    ap_all = pd.read_csv(RESULTS / "rtdetr_ampoff_raw.csv")
    for seed in sorted(ap_.Seed.unique()):
        rows.append(check(f"NEU__RT-DETR-L-ampoff__s{seed}", CLASS_NAMES["NEU"], ap_[ap_.Seed == seed].set_index("Class").AP50,
                          ap_all[ap_all.Seed == seed].mAP50.item()))

for table in ("rev1_multiseed_raw.csv", "rev1_splits_raw.csv"):      # runs added in the revision (seeds 45/46, batch-8 control, new splits)
    if not (RESULTS / table).exists():
        continue
    r_all = pd.read_csv(RESULTS / table)
    r_cls = pd.read_csv(RESULTS / table.replace("multiseed_raw", "per_class_raw").replace("splits_raw", "splits_per_class_raw"))
    for r in r_all.itertuples():
        split = "Rep" in r_all.columns
        tag = f"{r.Dataset}r{r.Rep}__{r.Model}__s{r.Seed}" if split else f"{r.Dataset}__{r.Model}__s{r.Seed}"
        sel = (r_cls.Dataset == r.Dataset) & (r_cls.Model == r.Model) & (r_cls.Seed == r.Seed)
        if split:
            sel &= r_cls.Rep == r.Rep
        rows.append(check(tag, CLASS_NAMES[r.Dataset], r_cls[sel].set_index("Class").AP50, r.mAP50))

df = pd.DataFrame(rows)
df.to_csv(DERIVED / "verify_records.csv", index=False)
worst = max(df.max_abs_diff_class.max(), df.abs_diff_map.max())
print(df.to_string(index=False))
print(f"\nruns checked: {len(df)} | max |recomputed - reported| = {worst:.3e}")
assert worst < 1e-12, "per-image records do not reproduce the reported AP"
