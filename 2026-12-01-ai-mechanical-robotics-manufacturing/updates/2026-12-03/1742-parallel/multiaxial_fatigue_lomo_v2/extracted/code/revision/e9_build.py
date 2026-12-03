# -*- coding: utf-8 -*-
"""E9: build the external-alloy test set (protocol: C:\\runs\\ijf_rev\\e9\\E9_PROTOCOL.md).

Reads the transcribed source tables (a folder holding 42CrMo4_FABEST_raw.csv, 18Ni300_raw.csv, AM30*.csv,
AZ80*.csv, 30CrNiMo8_T2*.csv and properties*.csv), selects the tests by the protocol, synthesises the
241-point loading paths in the dataset's convention and computes the features with the dataset's own
path_features (copied verbatim from v4 00_build_dataset.py and checked against the 1152 audited tests).
Usage: python e9_build.py <source_dir> [--drop-az80-shear-2pct]
Writes data/external[_sens]/{dataset_tab.csv, dataset.npz, X_raw.npy, build_report.json}.
"""
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import v5common as C

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
SRC = sys.argv[1]
SENS = "--drop-az80-shear-2pct" in sys.argv
OUT = os.path.join(C.DATA, "external_sens" if SENS else "external")

# ------------------------------------------------------------------ dataset feature code (verbatim, v4)
TH = np.deg2rad(np.arange(0, 180, 1.0))
C2, S2 = np.cos(2 * TH), np.sin(2 * TH)


def path_features(a, mode, E, SY, NU):
    E = E * 1000.0                                  # GPa -> MPa
    c1, c2 = a[:, 0], a[:, 1]
    a1 = (c1.max() - c1.min()) / 2; m1 = (c1.max() + c1.min()) / 2
    a2 = (c2.max() - c2.min()) / 2; m2 = (c2.max() + c2.min()) / 2
    ey = SY / E
    if mode == "strain":
        s1, s2m = a1 / ey, m1 / ey
        s2, s2m2 = a2 / ey, m2 / ey
    else:
        s1, s2m = a1 / SY, m1 / SY
        s2, s2m2 = a2 / SY, m2 / SY
    if a1 > 1e-12 and a2 > 1e-12:
        x, y = (c1 - m1) / a1, (c2 - m2) / a2
        area = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
        npf = min(area / np.pi, 1.5)
        plen = np.sum(np.hypot(np.diff(x), np.diff(y))) / (2 * np.pi)
    else:
        npf, plen = 0.0, 0.0
    if mode == "strain":
        ex, g = c1, c2
        ey_t = -NU * ex
        en = ((ex + ey_t)[:, None] / 2 + (ex - ey_t)[:, None] / 2 * C2
              + (g[:, None] / 2) * S2)
        gt = (-(ex - ey_t)[:, None] * S2 + g[:, None] * C2)
        dg = (gt.max(0) - gt.min(0)) / 2
        j = int(np.argmax(dg))
        gam_a = dg[j]
        sn_max = E * en[:, j].max()
        k = int(np.argmax(en.max(0) - en.min(0)))
        en_a = (en[:, k].max() - en[:, k].min()) / 2
        snk = E * en[:, k].max()
        FS = (gam_a / ey) * (1 + max(sn_max, 0) / SY)
        SWT = max(snk, 0) * en_a * E / SY ** 2
    else:
        sx, tau = c1, c2
        sn = sx[:, None] / 2 + sx[:, None] / 2 * C2 + tau[:, None] * S2
        tt = -sx[:, None] / 2 * S2 + tau[:, None] * C2
        dt = (tt.max(0) - tt.min(0)) / 2
        j = int(np.argmax(dt))
        tau_a = dt[j]
        sn_max = sn[:, j].max()
        k = int(np.argmax(sn.max(0) - sn.min(0)))
        sn_a = (sn[:, k].max() - sn[:, k].min()) / 2
        FS = ((1 + NU) * tau_a / SY) * (1 + max(sn_max, 0) / SY)
        SWT = max(sn[:, k].max(), 0) * sn_a / SY ** 2
    return [s1, s2m, s2, s2m2, npf, plen, FS, SWT,
            np.log10(max(FS, 1e-2)), np.log10(max(SWT, 1e-2))]


FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]

# ------------------------------------------------------------------ check 1: features reproduce the dataset
aud = pd.read_csv(open(os.path.join(C.DATA, "audited", "dataset_tab.csv"), encoding="utf-8"))
raw = np.load(os.path.join(C.DATA, "raw", "X_raw.npy"))
files = pd.read_csv(open(os.path.join(C.DATA, "raw", "files.csv"), encoding="utf-8")).file.tolist()
pos = {f: i for i, f in enumerate(files)}
mx = 0.0
for _, r in aud.iterrows():
    f = np.array(path_features(raw[pos[r.file]], r.ctrl, r.E, r.SY, r.NU))
    ref = r[FEAT].values.astype(float)
    mx = max(mx, float(np.max(np.abs(f - ref) / np.maximum(1.0, np.abs(ref)))))
assert mx < 1e-9, mx
print("check 1: features of all %d audited tests reproduced (max rel diff %.1e)" % (len(aud), mx))

# ------------------------------------------------------------------ path synthesis (dataset convention)
T = 2 * np.pi * np.arange(241) / 240.0


def sine_path(a1, a2, phase_deg):
    return np.column_stack([a1 * np.sin(T), a2 * np.sin(T + np.deg2rad(phase_deg))])


def box_path(a1, a2):
    """counter-clockwise box starting at the middle of the right side, 60 steps per side (dataset files)"""
    s = np.arange(241) / 240.0 * 8.0                         # arc length on the unit box, perimeter 8
    s = (s + 1.0) % 8.0                                      # start at (1, 0): one unit up from (1, -1)
    pts = []
    for v in s:
        if v < 2:
            x, y = 1.0, -1.0 + v
        elif v < 4:
            x, y = 1.0 - (v - 2), 1.0
        elif v < 6:
            x, y = -1.0, 1.0 - (v - 4)
        else:
            x, y = -1.0 + (v - 6), -1.0
        pts.append((x, y))
    p = np.array(pts)
    return np.column_stack([a1 * p[:, 0], a2 * p[:, 1]])


# check 2: regenerate dataset paths from amplitude and phase and compare with the stored files
def first_harmonic(c):
    f = np.fft.rfft(c[:-1])                                  # 240 samples = one period
    return 2 * np.abs(f[1]) / 240.0, np.angle(f[1])


nchk, worst = 0, 0.0
for _, r in aud[(aud.np_factor < 1.01)].sample(60, random_state=0).iterrows():
    a = raw[pos[r.file]]
    if np.ptp(a[:, 0]) == 0 and np.ptp(a[:, 1]) == 0:
        continue
    A1, p1 = first_harmonic(a[:, 0]); A2, p2 = first_harmonic(a[:, 1])
    if abs(a[:, 0] - a[:, 0].mean()).max() > 0 and A1 < 0.98 * a[:, 0].max():
        continue                                             # not sinusoidal (triangular etc.)
    ph = np.degrees(p2 - p1) if A1 > 0 and A2 > 0 else 0.0
    syn = sine_path(A1, A2, ph)
    d = float(np.max(np.abs(syn - a)) / max(np.abs(a).max(), 1e-12))
    if d < 1e-3:
        nchk += 1
    worst = max(worst, d) if d < 1e-3 else worst
sq = aud[aud.np_factor > 1.2]                               # the 12 square (box) paths of the dataset
nbox = 0
for _, r in sq.iterrows():
    a = raw[pos[r.file]]
    syn = box_path(np.abs(a[:, 0]).max(), np.abs(a[:, 1]).max())
    if np.max(np.abs(syn - a)) / np.abs(a).max() < 1e-6:
        nbox += 1
print("check 2: %d sampled sinusoidal dataset paths regenerated (max rel diff %.1e); %d of %d square paths exact "
      "(the others start at another corner/side)" % (nchk, worst, nbox, len(sq)))
assert nchk >= 30 and nbox >= 4

# ------------------------------------------------------------------ properties
pfile = sorted(glob.glob(os.path.join(SRC, "properties*.csv")))[0]
props = pd.read_csv(open(pfile, encoding="utf-8"))
P = {a: dict(zip(g.quantity, g.value.astype(float))) for a, g in props.groupby("alloy")}


def one(path_csv):
    m = sorted(glob.glob(os.path.join(SRC, path_csv)))
    assert len(m) == 1, (path_csv, m)
    return pd.read_csv(open(m[0], encoding="utf-8"))


rows, report = [], {}


def add(alloy, sid, ctrl, a, Nf, ptype):
    p = P[alloy]
    rows.append(dict(file="EXT-%s-%s.csv" % (alloy, sid), ctrl=ctrl, material=alloy, temp_C=25.0,
                     E=p["E"], TS=p["TS"], SY=p["SY"], NU=p["NU"], logNf=float(np.log10(Nf)),
                     path_type=ptype, path=a))


# 42CrMo4 (FABEST): broken specimens only
f = one("42CrMo4_FABEST_raw.csv")
keep = f[~f.test_id.str.endswith("_Rm") & (f.status == "finished") & f.n_break.notna()]
keep = keep[~keep.comment.fillna("").str.contains("grip|fretting", case=False)]
for _, r in keep.iterrows():
    ptype = "axial" if r.tau_a == 0 else ("torsion" if r.sig_a == 0 else ("IP" if r.phase_deg == 0 else "OOP%d" % r.phase_deg))
    add("42CrMo4", r.test_id, "stress", sine_path(r.sig_a, r.tau_a, r.phase_deg), r.n_break, ptype)
report["42CrMo4"] = dict(rows_in_file=int((~f.test_id.str.endswith("_Rm")).sum()), used=int(len(keep)))
# 18Ni300: every cracked zero-mean test
f = one("18Ni300_raw.csv")
keep = f[(f.crack == 1) & (f.sig_m.fillna(0) == 0) & (f.tau_m.fillna(0) == 0)]
for _, r in keep.iterrows():
    sa, ta = float(r.sig_a or 0), float(r.tau_a or 0)
    ptype = "axial" if ta == 0 else ("torsion" if sa == 0 else ("IP" if r.phase_deg == 0 else "OOP%d" % r.phase_deg))
    # labels repeat across load cases (e.g. 490_NW_12 is an axial AND a torsion specimen): prefix the case
    add("18Ni300", "c%d-%s" % (int(r.load_case), r.test_id), "stress", sine_path(sa, ta, r.phase_deg), r.Nf, ptype)
report["18Ni300"] = dict(rows_in_file=int(len(f)), used=int(len(keep)))
# AM30: ED axial (3.2), torsion (4.1), axial-torsional (4.2)
f = one("AM30*.csv")
keep = f[f.table.astype(str).isin(["3.2", "4.1", "4.2"])]
for _, r in keep.iterrows():
    e, g = r.eps_a_pct / 100.0, r.gam_a_pct / 100.0
    ptype = "axial" if g == 0 else ("torsion" if e == 0 else ("IP" if r.phase_deg == 0 else "OOP%d" % r.phase_deg))
    add("AM30", r.spec_id, "strain", sine_path(e, g, r.phase_deg), r.Nf, ptype)
report["AM30"] = dict(rows_in_file=int(len(f)), used=int(len(keep)))
# AZ80 condition E: strain-controlled rows, minus author-invalid rows (and the 2 % shear pair in the sensitivity)
f = one("AZ80*.csv")
keep = f[~f.note.fillna("").str.startswith("EXCLUDE")]
if SENS:
    keep = keep[~keep.note.fillna("").str.startswith("suspicious")]
for _, r in keep.iterrows():
    e, g = r.eps_a_pct / 100.0, r.gam_a_pct / 100.0
    ptype = "axial" if g == 0 else ("torsion" if e == 0 else ("IP" if r.phase_deg == 0 else "OOP%d" % r.phase_deg))
    add("AZ80", "T%s-%s" % (r.table, r.test_id), "strain", sine_path(e, g, r.phase_deg), r.Nf, ptype)
report["AZ80"] = dict(rows_in_file=int(len(f)), used=int(len(keep)))
# 30CrNiMo8HH: all but two-square and butterfly
f = one("30CrNiMo8_T2*.csv")
keep = f[~f.load_path.str.contains("Two-square|Butter", case=False)]
for _, r in keep.iterrows():
    lp = r.load_path.strip()
    if lp == "Square":
        a, ptype = box_path(r.eps_a, r.gam_a), "square"
    else:
        ph = 0.0 if lp in ("Tension", "Torsion", "In-phase") else float(lp.split()[0])
        ptype = {"Tension": "axial", "Torsion": "torsion", "In-phase": "IP"}.get(lp, "OOP%d" % ph)
        a = sine_path(r.eps_a, r.gam_a, ph)
    add("30CrNiMo8HH", "R%02d" % r.row, "strain", a, r.Nf, ptype)
report["30CrNiMo8HH"] = dict(rows_in_file=int(len(f)), used=int(len(keep)))

# ------------------------------------------------------------------ features, normalised sequences, outputs
df = pd.DataFrame(rows)
assert df.file.is_unique, df.file[df.file.duplicated()].tolist()
X_raw = np.stack(df.path.values)
feats = pd.DataFrame([path_features(X_raw[i], df.ctrl[i], df.E[i], df.SY[i], df.NU[i]) for i in range(len(df))],
                     columns=FEAT)
tab = pd.concat([df[["file", "ctrl", "material", "temp_C", "E", "TS", "SY", "NU", "logNf", "path_type"]], feats], axis=1)
tab.insert(3, "group", -1)
X_seq = X_raw.copy()
for i in range(len(df)):
    X_seq[i] = X_raw[i] / ((df.SY[i] / (df.E[i] * 1000.0)) if df.ctrl[i] == "strain" else df.SY[i])
os.makedirs(OUT, exist_ok=True)
C.atomic_write_text(os.path.join(OUT, "dataset_tab.csv"), C.df_to_csv_text(tab))
np.save(os.path.join(OUT, "X_raw.npy"), X_raw)
np.savez_compressed(os.path.join(OUT, "dataset.npz"), X_seq=X_seq.astype(np.float32),
                    y=tab.logNf.values.astype(np.float32), group=tab.group.values,
                    mode=(tab.ctrl == "stress").astype(int).values)
report["source_dir"] = SRC
report["properties_file"] = pfile
report["total"] = int(len(tab))
C.atomic_write_json(os.path.join(OUT, "build_report.json"), report)
print(json.dumps(report, indent=1))
print(tab.groupby(["material", "path_type"]).size().unstack(fill_value=0).to_string())
print(tab.groupby("material")[["amp1_n", "amp2_n", "np_factor", "logFS", "logSWT", "logNf"]].agg(["min", "max"]).round(3).to_string())
