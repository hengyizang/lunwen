# -*- coding: utf-8 -*-
"""Export the 12 physically inconsistent records named in the manuscript as a
machine-readable CSV for the data release.

Eleven pure-axial / pure-torsion files of the 5% chrome work roll steel store
amplitudes at exactly pi/2 times the nominal filename value; a twelfth is a
constant path with zero amplitude.  All 12 belong to the same domain.

Writes analysis/defect_records_12.csv.  Run: python 13_export_defects.py
"""
import difflib, io, os, re

import numpy as np
import pandas as pd

A = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(A)
DS = os.path.join(ROOT,
                  "A Deep Learning Dataset for Metal Multiaxial Fatigue Life Prediction")
STRESS = os.path.join(DS, "All data_Stress")

rd = lambda p: pd.read_csv(open(p, encoding="utf-8"))

tab = rd(os.path.join(A, "dataset_tab.csv"))
g = tab[tab.material == "5% chrome work roll steel"]
if not len(g):
    raise SystemExit("5% chrome work roll steel rows not found in dataset_tab.csv")

files = os.listdir(STRESS)
low = {f.lower(): f for f in files}
comp = lambda s: re.sub(r"[^0-9a-z]", "", s.lower())
clow = {comp(f): f for f in files}


def resolve(name):
    n = str(name).strip()
    if n.lower() in low:
        return low[n.lower()]
    if comp(n) in clow:
        return clow[comp(n)]
    m = difflib.get_close_matches(comp(n), clow.keys(), n=1, cutoff=0.86)
    return clow[m[0]] if m else None


rows = []
for _, r in g.iterrows():
    real = resolve(r.file)
    if real is None:
        continue
    a = pd.read_csv(open(os.path.join(STRESS, real), encoding="utf-8",
                         errors="replace"), header=None)
    a = a.iloc[:, :2].apply(pd.to_numeric, errors="coerce").values
    amp = (np.nanmax(a, 0) - np.nanmin(a, 0)) / 2.0
    nums = [float(x) for x in re.findall(r"\d+\.?\d*", os.path.splitext(r.file)[0])]
    nom = [x for x in nums if x > 100]
    stored = float(max(amp[0], amp[1]))
    ratio = stored / nom[0] if nom else np.nan
    if amp[0] < 1e-6 and amp[1] < 1e-6:
        flag, reason = "ZERO_AMPLITUDE", "constant path, zero amplitude, finite life"
    elif np.isclose(ratio, np.pi / 2, atol=0.01):
        flag, reason = "PI_OVER_2", "stored amplitude is pi/2 x the nominal filename value"
    else:
        continue
    rows.append(dict(
        file=r.file, material=r.material, group=int(r.group),
        control_mode="stress",
        nominal_amplitude_MPa=nom[0] if nom else np.nan,
        stored_axial_amplitude_MPa=round(float(amp[0]), 2),
        stored_shear_amplitude_MPa=round(float(amp[1]), 2),
        stored_over_nominal=round(ratio, 4) if nom else np.nan,
        logNf=round(float(r.logNf), 4),
        flag=flag, reason=reason))

d = pd.DataFrame(rows).sort_values(["flag", "file"]).reset_index(drop=True)
out = os.path.join(A, "defect_records_12.csv")
d.to_csv(out, index=False, encoding="utf-8")

print("wrote %s" % os.path.basename(out))
print("records: %d  (PI_OVER_2 %d, ZERO_AMPLITUDE %d)"
      % (len(d), (d.flag == "PI_OVER_2").sum(), (d.flag == "ZERO_AMPLITUDE").sum()))
print("domains covered: %s" % sorted(d.group.unique()))
print(d[["file", "stored_over_nominal", "logNf", "flag"]].to_string(index=False))
