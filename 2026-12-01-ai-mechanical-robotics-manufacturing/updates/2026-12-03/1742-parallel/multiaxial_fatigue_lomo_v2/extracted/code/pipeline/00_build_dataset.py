# -*- coding: utf-8 -*-
"""Build the unified working dataset for the IJF study.

Reads all 1167 loading-path CSVs (strain- and stress-controlled), attaches the
summary-table properties and lg(Nf) labels, assigns material groups (by the
property quadruple E/UTS/sigma_y/nu, which uniquely identifies a material far
more robustly than filename parsing), and computes physics/path features per
test, including critical-plane damage parameters (Fatemi-Socie- and SWT-type).

Outputs (in this folder):
  dataset.npz      X_seq (N,241,2 physics-normalized), X_tab, y, groups, mode
  dataset_tab.csv  one row per test: file, material group/name, properties,
                   path + physics features, label
  material_groups.csv  group id -> name, n tests, control mode(s)

Physics normalization of the sequences: strain channels are divided by the
yield strain (sigma_y/E), stress channels by sigma_y — both channels then mean
"load severity relative to yield" and the two control modes live on one scale.

Critical-plane features (v1): plane-angle scan 0-179 deg on the in-plane state
(eps_x, gamma) or (sigma_x, tau). For strain control the transverse strain is
approximated elastically (eps_y = -nu*eps_x) and normal stress on the critical
plane is estimated elastically (sigma_n ~ E*eps_n) — plasticity is ignored at
feature level (v1 limitation, to be stated in the paper).
"""
import os
import re
import difflib
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
DS = os.path.join(os.path.dirname(HERE),
                  "A Deep Learning Dataset for Metal Multiaxial Fatigue Life Prediction")

def read_csv_uni(path, **kw):
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return pd.read_csv(fh, **kw)

# ------------------------------------------------------------------ summaries
frames = []
for mode, summ, folder in [("strain", "data_all_strain-controlled.csv", "All data_Strain"),
                           ("stress", "data_all_stress-controlled.csv", "All data_Stress")]:
    s = read_csv_uni(os.path.join(DS, summ))
    s.columns = ["file", "E", "TS", "SY", "NU", "junk", "logNf"]
    s = s.drop(columns=["junk"])
    for c in ["E", "TS", "SY", "NU", "logNf"]:
        # some entries carry stray spaces inside the number (e.g. "73. 4")
        s[c] = pd.to_numeric(s[c].astype(str).str.replace(" ", ""), errors="coerce")
    s["ctrl"] = mode
    s["folder"] = folder
    frames.append(s)
df = pd.concat(frames, ignore_index=True)
df["NU"] = df["NU"].fillna(0.3)
bad = df[df[["E", "SY", "logNf"]].isna().any(axis=1)]
if len(bad):
    print("rows with NaN E/SY/logNf (dropped):", bad.file.tolist())
    df = df.dropna(subset=["E", "SY", "logNf"]).reset_index(drop=True)
print("summary rows:", len(df))

# case-insensitive + fuzzy file lookup per folder (summary names contain typos:
# 6082 rows omit the batch token, some 2198 rows drop a digit)
def comp(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())

lookup, complookup = {}, {}
for folder in ["All data_Strain", "All data_Stress"]:
    files = os.listdir(os.path.join(DS, folder))
    lookup[folder] = {f.lower(): f for f in files}
    complookup[folder] = {comp(f): f for f in files}

def resolve(folder, name):
    real = lookup[folder].get(str(name).strip().lower())
    if real is not None:
        return real, "exact"
    c = comp(str(name))
    if c in complookup[folder]:
        return complookup[folder][c], "compressed"
    m = difflib.get_close_matches(c, complookup[folder].keys(), n=1, cutoff=0.86)
    if m:
        return complookup[folder][m[0]], "fuzzy"
    return None, "missing"

# ------------------------------------------------------------------ sequences
seqs, keep, used = [], [], {}
n_fuzzy = 0
for i, r in df.iterrows():
    real, how = resolve(r.folder, r.file)
    if real is None:
        print("MISSING:", r.folder, r.file)
        continue
    if how == "fuzzy":
        n_fuzzy += 1
    kdup = (r.folder, real)
    if kdup in used:
        print("DUPLICATE MATCH:", r.file, "->", real, "(also", used[kdup], ") skipping")
        continue
    used[kdup] = r.file
    a = read_csv_uni(os.path.join(DS, r.folder, real), header=None).iloc[:, :2]
    a = a.apply(pd.to_numeric, errors="coerce").values.astype(float)
    if np.isnan(a).any() or a.shape[0] < 200:
        print("BAD:", r.file, a.shape)
        continue
    if a.shape[0] != 241:                      # resample to 241 if needed
        t0 = np.linspace(0, 1, a.shape[0]); t1 = np.linspace(0, 1, 241)
        a = np.column_stack([np.interp(t1, t0, a[:, j]) for j in range(2)])
    seqs.append(a); keep.append(i)
df = df.loc[keep].reset_index(drop=True)
X_raw = np.stack(seqs)                          # (N,241,2) native units
print("loaded sequences:", X_raw.shape, " fuzzy-matched:", n_fuzzy)

# ------------------------------------------------------------------ material groups
key = df[["E", "TS", "SY", "NU"]].round(3).astype(str).agg("|".join, axis=1)
gid, uniq = pd.factorize(key)
df["group"] = gid

def prefix(fn):
    b = os.path.splitext(str(fn))[0]
    return b.split("-")[0] if "-" in b else b

names = {}
for g in range(len(uniq)):
    p = df.loc[df.group == g, "file"].map(prefix)
    # deterministic tie-break: most frequent prefix, then alphabetical (the old
    # value_counts().index[0] resolved ties non-deterministically across runs)
    vc = p.value_counts()
    names[g] = sorted(vc.items(), key=lambda kv: (-kv[1], kv[0]))[0][0]
# groups whose files are named by loading-path code, not by alloy, get the alloy
# name from the dataset's material index (property quadruple identifies them):
# SA 333 Gr.6 (E=203, UTS=463, SY=307) has 43 files with 43 distinct CA../CS.. prefixes
for g in range(len(uniq)):
    sub = df[df.group == g]
    if names[g].upper().startswith(("CA", "CS")) and abs(sub.E.iloc[0] - 203.0) < 0.5:
        names[g] = "SA333"
df["material"] = df.group.map(names)
HOT = {"GH4169": 650.0, "Haynes188": 760.0, "Hayes188": 760.0}
df["temp_C"] = df.material.map(lambda m: HOT.get(m, 25.0))
print("material groups:", df.group.nunique())

# ------------------------------------------------------------------ features
TH = np.deg2rad(np.arange(0, 180, 1.0))
C2, S2 = np.cos(2 * TH), np.sin(2 * TH)

def path_features(a, mode, E, SY, NU):
    # UNITS: the summary tables give E in GPa and sigma_y in MPa. Every derived
    # quantity below (yield strain, elastic normal stress E*eps, SWT) needs E in
    # MPa; the v1 pipeline (before 2026-08-29) omitted this conversion, which
    # scaled the strain-controlled yield strain by 1e3 and crippled FS/SWT and
    # the sequence normalisation for the 914 strain-controlled tests.
    E = E * 1000.0                                  # GPa -> MPa
    c1, c2 = a[:, 0], a[:, 1]
    a1 = (c1.max() - c1.min()) / 2; m1 = (c1.max() + c1.min()) / 2
    a2 = (c2.max() - c2.min()) / 2; m2 = (c2.max() + c2.min()) / 2
    ey = SY / E                                     # yield strain (dimensionless)
    # dimensionless severity per channel
    if mode == "strain":
        s1, s2m = a1 / ey, m1 / ey
        s2, s2m2 = a2 / ey, m2 / ey
    else:
        s1, s2m = a1 / SY, m1 / SY
        s2, s2m2 = a2 / SY, m2 / SY
    # non-proportionality: normalized loop area (0 = proportional, 1 = circle)
    if a1 > 1e-12 and a2 > 1e-12:
        x, y = (c1 - m1) / a1, (c2 - m2) / a2
        area = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
        npf = min(area / np.pi, 1.5)
        plen = np.sum(np.hypot(np.diff(x), np.diff(y))) / (2 * np.pi)
    else:
        npf, plen = 0.0, 0.0
    # ---- critical-plane scan --------------------------------------------
    if mode == "strain":
        ex, g = c1, c2
        ey_t = -NU * ex                              # elastic transverse approx
        en = ((ex + ey_t)[:, None] / 2 + (ex - ey_t)[:, None] / 2 * C2
              + (g[:, None] / 2) * S2)               # (t, theta) normal strain
        gt = (-(ex - ey_t)[:, None] * S2 + g[:, None] * C2)  # shear strain (gamma)
        dg = (gt.max(0) - gt.min(0)) / 2             # shear amplitude per plane
        j = int(np.argmax(dg))
        gam_a = dg[j]
        sn_max = E * en[:, j].max()                  # elastic normal-stress estimate
        k = int(np.argmax(en.max(0) - en.min(0)))
        en_a = (en[:, k].max() - en[:, k].min()) / 2
        snk = E * en[:, k].max()
        FS = (gam_a / ey) * (1 + max(sn_max, 0) / SY)          # dimensionless
        SWT = max(snk, 0) * en_a * E / SY ** 2                  # dimensionless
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
        FS = ((1 + NU) * tau_a / SY) * (1 + max(sn_max, 0) / SY)  # gamma=(1+nu)*2*tau/E scaled
        SWT = max(sn[:, k].max(), 0) * sn_a / SY ** 2
    # log floor 1e-2 (was 1e-6): a zero-amplitude record otherwise sits 4+ decades
    # below every real value and drags any linear backbone off the chart
    return [s1, s2m, s2, s2m2, npf, plen, FS, SWT,
            np.log10(max(FS, 1e-2)), np.log10(max(SWT, 1e-2))]

FEAT = ["amp1_n", "mean1_n", "amp2_n", "mean2_n", "np_factor", "path_len",
        "FS", "SWT", "logFS", "logSWT"]
rows = [path_features(X_raw[i], df["ctrl"][i], df.E[i], df.SY[i], df.NU[i])
        for i in range(len(df))]
feats = pd.DataFrame(rows, columns=FEAT)
tab = pd.concat([df[["file", "ctrl", "material", "group", "temp_C",
                     "E", "TS", "SY", "NU", "logNf"]], feats], axis=1)

# physics-normalized sequences: strain / yield strain, stress / sigma_y
# (E in GPa -> MPa for the yield strain; same unit fix as in path_features)
X_seq = X_raw.copy()
for i in range(len(df)):
    scale = (df.SY[i] / (df.E[i] * 1000.0)) if df["ctrl"][i] == "strain" else df.SY[i]
    X_seq[i] = X_raw[i] / scale

np.savez_compressed(os.path.join(HERE, "dataset.npz"),
                    X_seq=X_seq.astype(np.float32),
                    y=df.logNf.values.astype(np.float32),
                    group=df.group.values,
                    mode=(df["ctrl"] == "stress").astype(int).values)
with open(os.path.join(HERE, "dataset_tab.csv"), "w", encoding="utf-8", newline="") as fh:
    tab.to_csv(fh, index=False)

gsum = tab.groupby(["group", "material"]).apply(
    lambda g: pd.Series({"n": len(g),
                         "modes": "+".join(sorted(g.ctrl.unique())),
                         "logNf_min": g.logNf.min(),
                         "logNf_max": g.logNf.max()})).reset_index()
with open(os.path.join(HERE, "material_groups.csv"), "w", encoding="utf-8", newline="") as fh:
    gsum.to_csv(fh, index=False)
print(gsum.to_string())
print("\nsaved dataset.npz / dataset_tab.csv / material_groups.csv  N =", len(tab))
