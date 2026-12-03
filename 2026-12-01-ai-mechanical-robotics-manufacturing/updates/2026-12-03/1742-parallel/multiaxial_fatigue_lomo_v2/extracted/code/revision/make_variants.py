# -*- coding: utf-8 -*-
"""Build the dataset variants of the v5 revision in data/<variant>/.

  released : the v4 dataset files, unchanged (1167 tests)
  audited  : the 15 physically inconsistent records removed (1152 tests): the 12
             5%Cr records of the v4 audit, plus 3 SNCM630 records (R01-R03) found in
             the revision audit, whose strain amplitudes are stored in percent
             (0.5-1.0 instead of 0.005-0.010; FS ~1e4 against 1-4 in the domain)
  nucorr   : audited, with the three implausible Poisson ratios set to 0.30 and
             the path features recomputed (float64 paths) where nu changes them

Each variant holds dataset.npz (X_seq, y, group, mode), dataset_tab.csv and the
group/material maps. Gate G5 checks run at the end; the script exits non-zero if
any fails. Idempotent: rebuilding gives byte-identical files.
Run in the v4 environment:  python make_variants.py
"""
import hashlib
import io
import json
import os
import shutil
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from v5common import ROOT, DATA, atomic_write_bytes, atomic_write_json, atomic_write_text

if sys.version_info[0] == 3 and hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

V4 = os.path.join(ROOT, "v4code")
sys.path.insert(0, V4)
from audit import defective_mask

COPY = ["dataset.npz", "dataset_tab.csv", "material_groups.csv", "group_material_map.csv"]
NU_FIX = 0.30
FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
        "FS", "SWT", "logFS", "logSWT"]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def save_npz(path, **arrs):
    buf = io.BytesIO()
    np.savez(buf, **arrs)
    atomic_write_bytes(path, buf.getvalue())


def save_tab(path, tab):
    atomic_write_text(path, tab.to_csv(index=False))


def load(dirname):
    Z = np.load(os.path.join(dirname, "dataset.npz"))
    arrs = {k: Z[k] for k in Z.files}
    with open(os.path.join(dirname, "dataset_tab.csv"), "r", encoding="utf-8") as fh:
        tab = pd.read_csv(fh)
    return arrs, tab


def tab_lines(path):
    """header + data lines of a CSV, byte-exact (each keeps its line ending)"""
    with open(path, "r", encoding="utf-8", newline="") as fh:
        lines = fh.readlines()
    return lines[0], lines[1:]


def write_variant(name, arrs, lines, src_dir):
    """lines: header + data lines, written verbatim, so unchanged rows stay
    byte-identical to v4 (no float re-serialisation)"""
    d = os.path.join(DATA, name)
    os.makedirs(d, exist_ok=True)
    save_npz(os.path.join(d, "dataset.npz"), **arrs)
    atomic_write_text(os.path.join(d, "dataset_tab.csv"), "".join(lines))
    for f in COPY[2:]:
        shutil.copyfile(os.path.join(src_dir, f), os.path.join(d, f))


# ---------------------------------------------------------------- released
rel = os.path.join(DATA, "released")
os.makedirs(rel, exist_ok=True)
for f in COPY:
    shutil.copyfile(os.path.join(V4, f), os.path.join(rel, f))
arrs, tab = load(rel)
print("released:", len(tab), "rows")

# ---------------------------------------------------------------- audited
REVISION_DEFECTS = ["SNCM630-R01.csv", "SNCM630-R02.csv", "SNCM630-R03.csv"]
bad = defective_mask(tab.file) | tab.file.str.strip().isin(REVISION_DEFECTS).values
assert int(bad.sum()) == 15, int(bad.sum())
keep = ~bad
arrs_a = {k: v[keep] for k, v in arrs.items()}
tab_a = tab[keep].reset_index(drop=True)
HDR, LINES = tab_lines(os.path.join(rel, "dataset_tab.csv"))
assert len(LINES) == len(tab)
lines_a = [HDR] + [l for l, k in zip(LINES, keep) if k]
write_variant("audited", arrs_a, lines_a, rel)
print("audited :", len(tab_a), "rows (removed %d)" % int(bad.sum()))

# ---------------------------------------------------------------- nucorr
src = io.open(os.path.join(V4, "00_build_dataset.py"), encoding="utf-8-sig").read()
i0, i1 = src.index("TH = np.deg2rad"), src.index("FEAT = [")
ns = {"np": np}
exec(compile(src[i0:i1], "00_build_dataset.py", "exec"), ns)
path_features = ns["path_features"]

t = tab_a.copy()
# float64 paths from make_raw.py: float32 X_seq flips the FS critical plane for
# ~12% of tests (near-equal shear amplitudes), so features must not be
# recomputed from dataset.npz
X_raw_all = np.load(os.path.join(DATA, "raw", "X_raw.npy"))
with open(os.path.join(DATA, "raw", "files.csv"), "r", encoding="utf-8") as fh:
    raw_files = pd.read_csv(fh).file.tolist()
assert raw_files == tab.file.tolist(), "raw/X_raw.npy row order differs from dataset_tab.csv"
X_raw = X_raw_all[keep]
BAD = sorted(t.loc[~np.isclose(t.NU, NU_FIX) & ((t.NU < 0.2) | (t.NU > 0.4)), "group"].unique())
# recomputing from the stored sequences reproduces the stored features only to
# rounding, so compare recomputed-with-released-nu against recomputed-with-0.30
# (as 16_nu_sensitivity.py does) and replace ONLY the features that really change
re_base = pd.DataFrame([path_features(X_raw[i], t["ctrl"][i], t.E[i], t.SY[i], t.NU[i])
                        for i in range(len(t))], columns=FEAT)
recompute_dev = max(float(np.abs(re_base[c].values - t[c].values).max()) for c in FEAT)
print("nucorr  : max |recomputed(float64) - stored| over all features %.2e" % recompute_dev)
nu_new = np.array([NU_FIX if g in BAD else v for g, v in zip(t.group, t.NU)])
re_fix = pd.DataFrame([path_features(X_raw[i], t["ctrl"][i], t.E[i], t.SY[i], nu_new[i])
                       for i in range(len(t))], columns=FEAT)
changed = np.zeros(len(t), bool)
for c in FEAT:
    changed |= np.abs(re_fix[c].values - re_base[c].values) > 1e-9
inbad = t.group.isin(BAD).values
t["NU"] = nu_new
for c in FEAT:
    t.loc[changed, c] = re_fix.loc[changed, c].values
# rewrite ONLY the rows in the three domains (NU always, features where changed);
# every other line is copied verbatim from the audited table
import csv
cols = HDR.rstrip("\r\n").split(",")
lines_n = [HDR]
for i, l in enumerate(lines_a[1:]):
    if not inbad[i]:
        lines_n.append(l)
        continue
    eol = l[len(l.rstrip("\r\n")):]
    vals = next(csv.reader([l.rstrip("\r\n")]))
    vals[cols.index("NU")] = repr(float(nu_new[i]))
    if changed[i]:
        for c in FEAT:
            vals[cols.index(c)] = repr(float(re_fix.loc[i, c]))
    buf = io.StringIO()
    csv.writer(buf, lineterminator=eol).writerow(vals)
    lines_n.append(buf.getvalue())
write_variant("nucorr", arrs_a, lines_n, rel)
print("nucorr  : groups %s set to nu=%.2f; features changed in %d of %d tests in them (outside: %d)"
      % (BAD, NU_FIX, int((changed & inbad).sum()), int(inbad.sum()), int((changed & ~inbad).sum())))

# ---------------------------------------------------------------- gate G5
fails = []
def check(cond, msg):
    print(("  PASS " if cond else "  FAIL ") + msg)
    if not cond:
        fails.append(msg)

print("\nGate G5")
_, ta = load(os.path.join(DATA, "audited"))
check(len(ta) == 1152, "audited has 1152 rows (%d)" % len(ta))
check(ta.group.nunique() == 41, "audited has 41 domains (%d)" % ta.group.nunique())
check(ta.material.str.strip().nunique() == 40, "audited has 40 LOMO folds (%d)" % ta.material.str.strip().nunique())
check(int(defective_mask(ta.file).sum()) == 0 and not ta.file.str.strip().isin(REVISION_DEFECTS).any(),
      "no defective record left (15 removed)")
g_cr = tab.loc[defective_mask(tab.file), "group"].iloc[0]
ncr = int((ta.group == g_cr).sum())
check(ncr == 30, "5%%Cr domain keeps 30 tests (%d)" % ncr)
nsn = int((ta.material.str.strip() == "SNCM630").sum())
check(nsn == 14, "SNCM630 domain keeps 14 tests (%d)" % nsn)
check(int((ta.ctrl == "strain").sum()) == 911, "audited strain subset: 911 (914 - 3 SNCM630)")
check(np.sqrt(ta.amp1_n ** 2 + ta.amp2_n ** 2).max() < 50, "no unit-type outlier left (max severity %.1f)"
      % np.sqrt(ta.amp1_n ** 2 + ta.amp2_n ** 2).max())
_, tn = load(os.path.join(DATA, "nucorr"))
check(len(tn) == 1152 and int((changed & ~inbad).sum()) == 0, "nucorr changes features only inside the 3 domains")
check(len(BAD) == 3, "three implausible-nu domains (%d)" % len(BAD))
check(recompute_dev < 1e-9, "float64 recomputation reproduces stored features (%.1e)" % recompute_dev)
_, la = tab_lines(os.path.join(DATA, "audited", "dataset_tab.csv"))
check(la == [l for l, k in zip(LINES, keep) if k], "audited rows byte-identical to the released rows")
_, ln = tab_lines(os.path.join(DATA, "nucorr", "dataset_tab.csv"))
check(all(a == b for a, b, ib in zip(la, ln, inbad) if not ib) and sum(a != b for a, b in zip(la, ln)) == int(inbad.sum()),
      "nucorr differs from audited only in the %d rows of the three domains" % int(inbad.sum()))
tn_rt = pd.read_csv(open(os.path.join(DATA, "nucorr", "dataset_tab.csv"), encoding="utf-8"), float_precision="round_trip")
check(np.allclose(tn_rt.NU.values[inbad], NU_FIX, atol=0, rtol=0) and
      all(np.array_equal(tn_rt[c].values[changed], re_fix[c].values[changed]) for c in FEAT),
      "nucorr values parse back exactly (round trip)")
check(int((changed & inbad).sum()) == 24, "24 of 32 tests change, as in the manuscript (%d)" % int((changed & inbad).sum()))
_, tr_ = load(rel)
check(sha(os.path.join(rel, "dataset.npz")) == sha(os.path.join(V4, "dataset.npz")) and
      sha(os.path.join(rel, "dataset_tab.csv")) == sha(os.path.join(V4, "dataset_tab.csv")),
      "released files byte-identical to v4")

manifest = {v: {f: sha(os.path.join(DATA, v, f)) for f in COPY} for v in ["released", "audited", "nucorr"]}
manifest["nu_fixed_groups"] = [int(g) for g in BAD]
manifest["removed_records"] = sorted(tab.file[bad].str.strip().tolist())
# v5 audit rule for the work folders: the same 15 records, so the as-released arm
# (trained on all 1167) is scored on exactly the tests of the audited arm
atomic_write_text(os.path.join(DATA, "audit_v5.py"), '''# -*- coding: utf-8 -*-
"""v5 audit rule (IJF revision): 15 physically inconsistent records.
The 12 5%Cr records of the v4 audit (11 stored at pi/2 x nominal, 1 zero amplitude)
and 3 SNCM630 records (R01-R03) whose strain amplitudes are stored in percent."""
import re
import numpy as np

DEFECT_PATTERN = re.compile(r"^5% chrome work roll steel-[12]-")
REVISION_DEFECTS = {"SNCM630-R01.csv", "SNCM630-R02.csv", "SNCM630-R03.csv"}


def defective_mask(files):
    return np.array([bool(DEFECT_PATTERN.match(str(f).strip())) or str(f).strip() in REVISION_DEFECTS
                     for f in files])


def audited_mask(files):
    return ~defective_mask(files)
''')
manifest["G5"] = "PASS" if not fails else "FAIL: " + "; ".join(fails)
atomic_write_json(os.path.join(DATA, "MANIFEST.json"), manifest)
print("\nG5:", manifest["G5"])
sys.exit(1 if fails else 0)
