# -*- coding: utf-8 -*-
"""Build data/propcorr/: the audited dataset (1152 tests) with the property errors traced to the sources corrected
(his decision 2026-11-04, option C; evidence in study2/revisions/NU_ORIGIN.md):
  304SS      nu 0.10507 -> 0.30   (released value = E/(2G) - 1 from mismatched moduli; source gives no nu)
  mild       nu 0.40374 -> 0.30   (same arithmetic, E 210 / G 74.8 GPa)
  Haynes188  E 146.93456 -> 170.0 GPa  (released value = the source's E(T) fit at 760 C evaluated with the G-fit's
                                         quadratic coefficient, 8.44e-5 instead of 4.44e-5; correct fit value 170.04)
             nu 0.5 -> 0.34        (released value = the source's PLASTIC nu; its E and G fits at 760 C give 0.339)
Path features are recomputed from the float64 paths (00_build_dataset.path_features) for the three domains and
replaced only where they change; X_seq is rescaled for Haynes188 (strain control: X_raw / (SY / (E * 1000))).
Every other row and array element is copied verbatim from data/audited. Gates at the end; non-zero exit on failure.
Run in the v4 environment (Anaconda):  python make_propcorr.py
"""
import csv
import hashlib
import io
import os
import shutil
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5common import ROOT, DATA, atomic_write_bytes, atomic_write_json, atomic_write_text

FIX = {"304SS": {"NU": 0.30}, "mild": {"NU": 0.30}, "Haynes188": {"E": 170.0, "NU": 0.34}}
FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
V4 = os.path.join(ROOT, "v4code")
AUD, NUC, OUT = (os.path.join(DATA, v) for v in ("audited", "nucorr", "propcorr"))


def sha(p):
    with open(p, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def lines_of(p):
    with open(p, "r", encoding="utf-8", newline="") as fh:
        ls = fh.readlines()
    return ls[0], ls[1:]


src = io.open(os.path.join(V4, "00_build_dataset.py"), encoding="utf-8-sig").read()
ns = {"np": np}
exec(compile(src[src.index("TH = np.deg2rad"):src.index("FEAT = [")], "00_build_dataset.py", "exec"), ns)
path_features = ns["path_features"]

Z = np.load(os.path.join(AUD, "dataset.npz"))
arrs = {k: Z[k].copy() for k in Z.files}
with open(os.path.join(AUD, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    t = pd.read_csv(fh)
HDR, LA = lines_of(os.path.join(AUD, "dataset_tab.csv"))
assert len(LA) == len(t) == 1152
X_all = np.load(os.path.join(DATA, "raw", "X_raw.npy"))
with open(os.path.join(DATA, "raw", "files.csv"), "r", encoding="utf-8") as fh:
    rawf = pd.read_csv(fh).file.tolist()
pos = {f: i for i, f in enumerate(rawf)}
X_raw = X_all[[pos[f] for f in t.file]]

mat = t.material.str.strip()
assert set(FIX) <= set(mat)
inb = mat.isin(list(FIX)).values
E_new, NU_new = t.E.values.astype(float).copy(), t.NU.values.astype(float).copy()
for m, kv in FIX.items():
    s = (mat == m).values
    if "E" in kv:
        E_new[s] = kv["E"]
    NU_new[s] = kv["NU"]

base = pd.DataFrame([path_features(X_raw[i], t.ctrl[i], t.E[i], t.SY[i], t.NU[i]) for i in range(len(t))], columns=FEAT)
dev = max(float(np.abs(base[c].values - t[c].values).max()) for c in FEAT)
new = pd.DataFrame([path_features(X_raw[i], t.ctrl[i], E_new[i], t.SY[i], NU_new[i]) for i in range(len(t))],
                   columns=FEAT)
changed = np.zeros(len(t), bool)
for c in FEAT:
    changed |= np.abs(new[c].values - base[c].values) > 1e-9

# X_seq: only rows whose E changed (strain control scale SY / (E * 1000)); check the stored rows first
hay = (mat == "Haynes188").values
assert (t.ctrl[hay] == "strain").all()
old_seq = np.stack([X_raw[i] / (t.SY[i] / (t.E[i] * 1000.0)) for i in np.where(hay)[0]]).astype(np.float32)
seq_dev = float(np.abs(old_seq - arrs["X_seq"][hay]).max())
arrs["X_seq"][hay] = np.stack([X_raw[i] / (t.SY[i] / (E_new[i] * 1000.0)) for i in np.where(hay)[0]]).astype(np.float32)

cols = HDR.rstrip("\r\n").split(",")
out_lines = [HDR]
for i, l in enumerate(LA):
    if not inb[i]:
        out_lines.append(l)
        continue
    eol = l[len(l.rstrip("\r\n")):]
    vals = next(csv.reader([l.rstrip("\r\n")]))
    vals[cols.index("NU")] = repr(float(NU_new[i]))
    if E_new[i] != t.E[i]:
        vals[cols.index("E")] = repr(float(E_new[i]))
    if changed[i]:
        for c in FEAT:
            vals[cols.index(c)] = repr(float(new.loc[i, c]))
    b = io.StringIO()
    csv.writer(b, lineterminator=eol).writerow(vals)
    out_lines.append(b.getvalue())

os.makedirs(OUT, exist_ok=True)
buf = io.BytesIO()
np.savez(buf, **arrs)
atomic_write_bytes(os.path.join(OUT, "dataset.npz"), buf.getvalue())
atomic_write_text(os.path.join(OUT, "dataset_tab.csv"), "".join(out_lines))
shutil.copyfile(os.path.join(AUD, "material_groups.csv"), os.path.join(OUT, "material_groups.csv"))
with open(os.path.join(AUD, "group_material_map.csv"), "r", encoding="utf-8") as fh:
    gm = pd.read_csv(fh)
for m, kv in FIX.items():
    s = gm.material.str.strip() == m
    assert s.sum() == 1, m
    if "E" in kv:
        gm.loc[s, "E"] = kv["E"]
    gm.loc[s, "nu"] = kv["NU"]
atomic_write_text(os.path.join(OUT, "group_material_map.csv"), gm.to_csv(index=False))

# ---------------------------------------------------------------- gates
fails = []


def check(ok, msg):
    print(("  PASS " if ok else "  FAIL ") + msg)
    if not ok:
        fails.append(msg)


with open(os.path.join(OUT, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tp = pd.read_csv(fh, float_precision="round_trip")
with open(os.path.join(NUC, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
    tn = pd.read_csv(fh, float_precision="round_trip")
_, LP = lines_of(os.path.join(OUT, "dataset_tab.csv"))
_, LN = lines_of(os.path.join(NUC, "dataset_tab.csv"))
Zp = np.load(os.path.join(OUT, "dataset.npz"))
check(dev < 1e-9, "float64 recomputation reproduces the stored features (%.1e)" % dev)
check(seq_dev == 0.0, "stored Haynes188 X_seq reproduced exactly from X_raw before rescaling (%.1e)" % seq_dev)
check(len(tp) == 1152 and list(tp.file) == list(t.file), "1152 rows, same order")
check(all(a == b for a, b, k in zip(LA, LP, inb) if not k), "rows outside the 3 domains byte-identical to audited")
check(int((changed & ~inb).sum()) == 0, "features change only inside the 3 domains")
st = mat.isin(["304SS", "mild"]).values
check(all(a == b for a, b, k in zip(LN, LP, st) if k), "304SS and mild rows identical to the nucorr rows (same nu fix)")
check(np.allclose(tp.NU[inb], NU_new[inb], rtol=0, atol=0) and np.allclose(tp.E[hay], 170.0, rtol=0, atol=0),
      "corrected E / nu parse back exactly")
check(all(np.array_equal(tp[c].values[changed], new[c].values[changed]) for c in FEAT), "features parse back exactly")
nh = ~hay
check(np.array_equal(Zp["X_seq"][nh], Z["X_seq"][nh]) and np.array_equal(Zp["y"], Z["y"]) and
      np.array_equal(Zp["group"], Z["group"]) and np.array_equal(Zp["mode"], Z["mode"]),
      "X_seq outside Haynes188, y, group, mode identical to audited")
r = Zp["X_seq"][hay].astype(np.float64) / Z["X_seq"][hay].astype(np.float64)
r = r[np.isfinite(r) & (np.abs(Z["X_seq"][hay]) > 1e-3)]
check(np.allclose(r, 170.0 / 146.93456, rtol=1e-6), "Haynes188 X_seq scaled by 170.0/146.93456 (%.6f-%.6f)"
      % (r.min(), r.max()))
print("changed feature rows: 304SS %d/%d, mild %d/%d, Haynes188 %d/%d" % tuple(
    v for m in ("304SS", "mild", "Haynes188") for v in (int((changed & (mat == m).values).sum()), int((mat == m).sum()))))
atomic_write_json(os.path.join(OUT, "BUILD.json"), dict(fix=FIX, n_rows_changed=int(inb.sum()),
                                                        n_feature_rows_changed=int(changed.sum()),
                                                        sha={f: sha(os.path.join(OUT, f)) for f in
                                                             ("dataset.npz", "dataset_tab.csv")},
                                                        gates="PASS" if not fails else "FAIL: " + "; ".join(fails)))
print("propcorr:", "PASS" if not fails else "FAIL")
sys.exit(1 if fails else 0)
