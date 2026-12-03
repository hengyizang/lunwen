# E9: extract the LPBF 18Ni300 (aged 490 C) zero-mean per-test data (Karolczuk et al. 2024, Mendeley CC BY).
# Usage: python -I extract_18ni300.py <MS1_Cases_1_6.xlsx> <AgingTempEffect_on_UniaxialTest_MS1.xlsx> <out_dir>
import csv
import os
import sys

import openpyxl

sys.stdout.reconfigure(encoding="utf-8")
src, aging, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
ws = openpyxl.load_workbook(src, read_only=True, data_only=True)["490"]
rows = list(ws.iter_rows(values_only=True))
hdr = list(rows[0])
ix = {k: hdr.index(k) for k in ["Label", "phase shift", "f, Hz", "Sig_a, Mpa", "Sig_m, Mpa", "Tau_a, Mpa", "Tau_m, Mpa",
                                "Nexp", "Crack?", "Load case"]}
out = []
for r in rows[1:]:
    if not r or len(r) <= ix["Load case"] or r[ix["Label"]] is None:
        continue
    out.append(dict(test_id=r[ix["Label"]], load_case=r[ix["Load case"]], sig_a=r[ix["Sig_a, Mpa"]],
                    sig_m=r[ix["Sig_m, Mpa"]], tau_a=r[ix["Tau_a, Mpa"]], tau_m=r[ix["Tau_m, Mpa"]],
                    phase_deg=r[ix["phase shift"]], freq_hz=r[ix["f, Hz"]], Nf=r[ix["Nexp"]], crack=r[ix["Crack?"]]))
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "18Ni300_raw.csv"), "w", encoding="utf-8", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0]))
    w.writeheader()
    w.writerows(out)
from collections import Counter
print("rows", len(out), "| load cases", sorted(Counter(o["load_case"] for o in out).items()),
      "| crack", Counter(o["crack"] for o in out), "| nonzero means",
      sum(1 for o in out if (o["sig_m"] or 0) != 0 or (o["tau_m"] or 0) != 0))
for lc in sorted(set(o["load_case"] for o in out)):
    s = [o for o in out if o["load_case"] == lc]
    lam = [o["tau_a"] / o["sig_a"] for o in s if o["sig_a"]]
    print("case %s: n %d, phase %s, lambda %s, Nf %s-%s" % (
        lc, len(s), sorted(set(o["phase_deg"] for o in s)),
        ("%.3f-%.3f" % (min(lam), max(lam))) if lam else "-", min(o["Nf"] for o in s), max(o["Nf"] for o in s)))
wb = openpyxl.load_workbook(aging, read_only=True, data_only=True)
for name in wb.sheetnames:
    for r in wb[name].iter_rows(values_only=True):
        if r and r[0] and str(r[0]).startswith("Monotonic"):
            print("aging sheet %s: %s" % (name, [v for v in r if v is not None]))
