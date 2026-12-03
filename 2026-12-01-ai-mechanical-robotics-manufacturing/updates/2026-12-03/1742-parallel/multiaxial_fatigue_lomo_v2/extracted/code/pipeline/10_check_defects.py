# -*- coding: utf-8 -*-
"""Independent check of (1) the duplicated CNN seed-0 row in seq_results.csv and
(2) the pi/2 amplitude defect in the 5% chrome work roll steel stress files,
plus (3) the evaluation-only sensitivity of excluding those records."""
import os, re, difflib
import numpy as np, pandas as pd

A  = r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2\analysis"
DS = r"C:\Users\Newton\OneDrive - Recep Tayyip Erdoğan Üniversitesi\Claude\Polymers\fatigue\study2\A Deep Learning Dataset for Metal Multiaxial Fatigue Life Prediction"
rd = lambda p: pd.read_csv(open(p, encoding="utf-8"))

# (1) duplicate rows in seq_results.csv
sr = rd(os.path.join(A, "seq_results.csv"))
dup = sr[sr.duplicated(keep=False)]
print("=== (1) seq_results.csv duplicates ===")
print(dup.to_string(index=False) if len(dup) else "none")
cnn = sr[(sr.arch == "cnn") & (sr.protocol == "random") & (sr.subset == "strain")]
print("cnn/random/strain rows:", len(cnn), "| R2 mean with dup:", round(cnn.R2.mean(), 4),
      "| deduped:", round(cnn.drop_duplicates().R2.mean(), 4),
      "| deduped sd:", round(cnn.drop_duplicates().R2.std(ddof=0), 4),
      "| deduped RMSE:", round(cnn.drop_duplicates().RMSE.mean(), 4),
      "| deduped within3:", round(cnn.drop_duplicates().within3.mean(), 2))

# (2) 5% Cr work roll steel files: stored amplitude vs filename amplitude
tab = rd(os.path.join(A, "dataset_tab.csv"))
g34 = tab[tab.material == "5% chrome work roll steel"]
print("\n=== (2) 5% chrome work roll steel: group", sorted(g34.group.unique()), "n =", len(g34),
      "| E/TS/SY =", g34.E.iloc[0], g34.TS.iloc[0], g34.SY.iloc[0])
folder = os.path.join(DS, "All data_Stress")
files = os.listdir(folder)
low = {f.lower(): f for f in files}
comp = lambda s: re.sub(r"[^0-9a-z]", "", s.lower())
clow = {comp(f): f for f in files}
def resolve(name):
    n = str(name).strip()
    if n.lower() in low: return low[n.lower()]
    if comp(n) in clow: return clow[comp(n)]
    m = difflib.get_close_matches(comp(n), clow.keys(), n=1, cutoff=0.86)
    return clow[m[0]] if m else None
rows = []
for _, r in g34.iterrows():
    real = resolve(r.file)
    a = pd.read_csv(open(os.path.join(folder, real), encoding="utf-8", errors="replace"),
                    header=None).iloc[:, :2].apply(pd.to_numeric, errors="coerce").values
    amp = (a.max(0) - a.min(0)) / 2
    nums = [float(x) for x in re.findall(r"\d+\.?\d*", os.path.splitext(r.file)[0])]
    rows.append(dict(file=r.file, series=os.path.splitext(r.file)[0].split("-")[0],
                     fname_nums=nums, stored_amp1=round(amp[0], 1), stored_amp2=round(amp[1], 1),
                     logNf=round(r.logNf, 2), FS=round(r.FS, 3)))
d = pd.DataFrame(rows)
def ratio(row):
    nom = [x for x in row.fname_nums if x > 100]        # nominal amplitude(s) in MPa
    st = max(row.stored_amp1, row.stored_amp2)
    return round(st / nom[0], 4) if nom else np.nan
d["stored/nominal"] = d.apply(ratio, axis=1)
d["flag"] = np.where(np.isclose(d["stored/nominal"], np.pi / 2, atol=0.01), "PI/2",
             np.where((d.stored_amp1 < 1e-6) & (d.stored_amp2 < 1e-6), "CONSTANT", ""))
pd.set_option("display.width", 220, "display.max_colwidth", 40)
print(d[["file", "series", "stored_amp1", "stored_amp2", "stored/nominal", "flag", "logNf", "FS"]].to_string(index=False))
bad = d[d.flag != ""]
print(f"\nflagged: {len(bad)} of {len(d)}  ->  {bad.flag.value_counts().to_dict()}")
print("max stored amplitude among flagged (MPa):", bad[["stored_amp1", "stored_amp2"]].values.max(), "| TS =", g34.TS.iloc[0])

# (3) evaluation-only sensitivity: exclude flagged files from existing LOMO predictions
print("\n=== (3) sensitivity: excluding the flagged records from the existing LOMO predictions ===")
badset = set(bad.file)
for arch in ["hybrid-ens3", "cnnbigru-ens3"]:
    p = rd(os.path.join(A, f"lomo_pred_{arch}_all.csv")).merge(tab[["file", "ctrl"]], on="file")
    def mets(q):
        e = q.yp - q.y
        ss = ((q.y - q.y.mean()) ** 2).sum()
        return (round(1 - (e ** 2).sum() / ss, 3), round(float(np.sqrt((e ** 2).mean())), 3),
                round(float(np.mean(np.abs(e) <= np.log10(3)) * 100), 1))
    keep = ~p.file.isin(badset)
    print(f"{arch:14s} all-1167: R2/RMSE/w3 = {mets(p)}   | excl {len(badset)}: {mets(p[keep])}")
    s = p[p.ctrl == "stress"]
    print(f"{'':14s} stress-253: {mets(s)}   | stress excl: {mets(s[~s.file.isin(badset)])}")
