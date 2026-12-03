# -*- coding: utf-8 -*-
"""Stratified LOMO analysis (v4) + sensitivity analyses.

Headline strata are computed on the AUDITED evaluation set (12 physically
inconsistent 5%Cr records excluded; audit.py). Within-stratum R2 is NOT reported
(it is referenced to each stratum's own mean and turns negative whenever RMSE
exceeds the stratum's own spread). Per stratum: n tests, n domains, RMSE with a
domain-cluster bootstrap 95% CI (>= 4 domains), MAE, bias = mean(log10 Npred -
log10 Nexp) (positive = NON-conservative), within-3x, non-conservative-by-3x,
Pearson r, and the stratum's life SD.

Strata: control mode | temperature | path proportionality | regime by MEASURED
life (conditions on the label -> regression-to-the-mean bias) | regime by
PREDICTED life (the designer's view) | input severity (lowest third of FS within
each domain) | material family.
Extras: stress-controlled stratum by domain; calibration by predicted-life
decile; defective-record sensitivity (as-released vs audited; the zero-amplitude
record separately from the eleven pi/2 records); hot-alloy sensitivity with
name-keyed XGBoost LOMO, both trainings scored on the SAME audited
room-temperature tests.

Writes stratified_v2.csv/.tex, stratified_stress_by_domain.csv,
calibration_deciles.csv, defect_sensitivity.csv, hot_sensitivity.csv.
"""
import os
import numpy as np
import pandas as pd
from sklearn.metrics import r2_score, mean_squared_error
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
from audit import audited_mask, defective_mask

HERE = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(open(os.path.join(HERE, f), "r", encoding="utf-8"))
RNG = np.random.default_rng(20260829)
L3 = np.log10(3)

tab = rd("dataset_tab.csv")
gm = rd("group_material_map.csv")
g2cat = dict(zip(gm.group, gm.category))
g2disp = dict(zip(gm.group, gm["display"] if "display" in gm.columns else gm.material))

attr = tab[["file", "ctrl", "temp_C", "group", "np_factor", "logNf", "FS", "material"]].copy()
attr["category"] = attr.group.map(g2cat)
attr["temp"] = np.where(attr.temp_C > 100, "elevated", "room")
attr["prop"] = np.where(attr.np_factor < 0.05, "proportional", "non-proportional")
attr["regime_measured"] = np.where(attr.logNf < 4.5, "LCF (measured)", "HCF (measured)")
attr["fs_rank"] = attr.groupby("group").FS.rank(pct=True)
attr["severity"] = np.where(attr.fs_rank <= 1 / 3, "low-severity third (FS)", "upper two thirds (FS)")
attr["defect"] = defective_mask(attr.file)
attr["zero_amp"] = attr.file.str.strip().eq("5% chrome work roll steel-2-850.csv")
print("defective records flagged:", int(attr.defect.sum()), "| zero-amplitude:", int(attr.zero_amp.sum()))

def m(g):
    y, yp = g.y.values, g.yp.values
    e = yp - y; n = len(y)
    return dict(n=int(n), n_dom=int(g.group.nunique()),
                RMSE=float(np.sqrt(np.mean(e ** 2))), MAE=float(np.mean(np.abs(e))),
                bias=float(np.mean(e)), within3=float(np.mean(np.abs(e) <= L3) * 100),
                nonconserv3=float(np.mean(e > L3) * 100),
                r=float(np.corrcoef(y, yp)[0, 1]) if n > 2 and y.std() > 0 and yp.std() > 0 else np.nan,
                sd_y=float(y.std()))

def rmse_ci(g, B=2000, rng=None):
    rng = RNG if rng is None else rng
    doms = g.group.unique()
    if len(doms) < 4:
        return (np.nan, np.nan)
    parts = {d: (g[g.group == d].yp - g[g.group == d].y).values for d in doms}
    reps = np.empty(B)
    for b in range(B):
        e = np.concatenate([parts[d] for d in rng.choice(doms, size=len(doms), replace=True)])
        reps[b] = np.sqrt(np.mean(e ** 2))
    return tuple(np.percentile(reps, [2.5, 97.5]))

STRATA = [("Control mode", "ctrl"), ("Temperature", "temp"), ("Loading path", "prop"),
          ("Regime, measured life", "regime_measured"), ("Regime, predicted life", "regime_predicted"),
          ("Severity, input", "severity"), ("Family", "category")]

rows, stress_rows, cal_rows, defect_rows = [], [], [], []
preds = {}
for arch in ["hybrid-ens3", "cnnbigru-ens3"]:
    p_rel = rd(f"lomo_pred_{arch}_all.csv").dropna(subset=["yp"]).merge(attr, on="file", how="left")
    assert p_rel.group.notna().all()
    p_rel["regime_predicted"] = np.where(p_rel.yp < 4.5, "LCF (predicted)", "HCF (predicted)")
    p = p_rel[~p_rel.defect].reset_index(drop=True)          # audited headline set
    preds[arch] = p
    rows.append(dict(arch=arch, stratum="All", level="all tests", **m(p), ci_lo=np.nan, ci_hi=np.nan))
    for name, col in STRATA:
        for lvl, g in p.groupby(col):
            lo, hi = rmse_ci(g)
            rows.append(dict(arch=arch, stratum=name, level=str(lvl), **m(g), ci_lo=lo, ci_hi=hi))
    for d, g in p[p.ctrl == "stress"].groupby("group"):
        stress_rows.append(dict(arch=arch, group=int(d), material=g2disp[d], **m(g)))
    p["dec"] = pd.qcut(p.yp, 10, labels=False)
    for k, g in p.groupby("dec"):
        e = g.yp - g.y
        cal_rows.append(dict(arch=arch, decile=int(k) + 1, n=len(g), mean_pred=float(g.yp.mean()),
                             mean_meas=float(g.y.mean()), bias=float(e.mean()),
                             within3=float(np.mean(np.abs(e) <= L3) * 100),
                             nonconserv3=float(np.mean(e > L3) * 100), nonconserv10=float(np.mean(e > 1.0) * 100)))
    # defective-record sensitivity: as released / audited / excluding only the zero-amplitude record
    for tag, sel in [("all tests", np.ones(len(p_rel), bool)), ("stress-controlled", (p_rel.ctrl == "stress").values)]:
        q = p_rel[sel]
        def sc(qq):
            return (round(r2_score(qq.y, qq.yp), 3), round(float(np.sqrt(mean_squared_error(qq.y, qq.yp))), 3))
        r_rel, r_aud, r_zero = sc(q), sc(q[~q.defect]), sc(q[~q.zero_amp])
        defect_rows.append(dict(arch=arch, subset=tag, n_released=len(q), R2_released=r_rel[0], RMSE_released=r_rel[1],
                                n_audited=int((~q.defect).sum()), R2_audited=r_aud[0], RMSE_audited=r_aud[1],
                                R2_excl_zero_amp_only=r_zero[0], RMSE_excl_zero_amp_only=r_zero[1]))

# The pooled ("All") row is bootstrapped last and from its OWN generator, so the
# per-stratum draws above keep the exact RNG stream they were published with.
RNG_ALL = np.random.default_rng(20260927)
for _r in rows:
    if _r["stratum"] == "All":
        _r["ci_lo"], _r["ci_hi"] = rmse_ci(preds[_r["arch"]], rng=RNG_ALL)

strat = pd.DataFrame(rows).round(3)
strat.to_csv(open(os.path.join(HERE, "stratified_v2.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(stress_rows).round(3).to_csv(open(os.path.join(HERE, "stratified_stress_by_domain.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(cal_rows).round(3).to_csv(open(os.path.join(HERE, "calibration_deciles.csv"), "w", encoding="utf-8", newline=""), index=False)
pd.DataFrame(defect_rows).to_csv(open(os.path.join(HERE, "defect_sensitivity.csv"), "w", encoding="utf-8", newline=""), index=False)

# ---- stress vs strain RMSE difference (hybrid, audited), domain-cluster bootstrap ----
p = preds["hybrid-ens3"]
def boot_diff(B=2000):
    ss, st = p[p.ctrl == "stress"], p[p.ctrl == "strain"]
    ds, dt = ss.group.unique(), st.group.unique()
    ps = {d: (ss[ss.group == d].yp - ss[ss.group == d].y).values for d in ds}
    pt = {d: (st[st.group == d].yp - st[st.group == d].y).values for d in dt}
    reps = np.empty(B)
    for b in range(B):
        es = np.concatenate([ps[d] for d in RNG.choice(ds, len(ds), replace=True)])
        et = np.concatenate([pt[d] for d in RNG.choice(dt, len(dt), replace=True)])
        reps[b] = np.sqrt(np.mean(es ** 2)) - np.sqrt(np.mean(et ** 2))
    return float(reps.mean()), tuple(np.percentile(reps, [2.5, 97.5])), float(np.mean(reps <= 0))
obs = float(np.sqrt(np.mean((p[p.ctrl == "stress"].yp - p[p.ctrl == "stress"].y) ** 2))) - \
      float(np.sqrt(np.mean((p[p.ctrl == "strain"].yp - p[p.ctrl == "strain"].y) ** 2)))
dmean, (dlo, dhi), pneg = boot_diff()
print(f"hybrid RMSE(stress)-RMSE(strain), audited: observed {obs:.3f}, bootstrap mean {dmean:.3f}, 95% CI [{dlo:.3f}, {dhi:.3f}], P(<=0)={pneg:.3f}")
with open(os.path.join(HERE, "stress_vs_strain_ci.txt"), "w", encoding="utf-8") as fh:
    fh.write(f"observed {obs:.4f}\nboot_mean {dmean:.4f}\nci_lo {dlo:.4f}\nci_hi {dhi:.4f}\np_le0 {pneg:.4f}\n")

# ---- hot-alloy sensitivity: name-keyed XGBoost LOMO, both trainings scored on the same audited RT tests ----
tab["is_stress"] = (tab.ctrl == "stress").astype(float)
tab["is_hot"] = (tab.temp_C > 100).astype(float)
FULL = ["E", "TS", "SY", "NU", "is_stress", "is_hot", "amp1_n", "mean1_n", "amp2_n", "mean2_n",
        "np_factor", "path_len", "FS", "SWT", "logFS", "logSWT"]
y = tab.logNf.values; matn = tab.material.str.strip().values
AUD = audited_mask(tab.file); RT = (tab.temp_C <= 100).values
def gbt():
    return xgb.XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=4, subsample=0.9,
                            colsample_bytree=0.9, reg_lambda=1.0, random_state=0, n_jobs=4)
def xgb_lomo(pool):
    # same code path as 01_tabular_gap.py (StandardScaler on the training fold)
    X = tab[FULL].values.astype(float); yp = np.full(len(tab), np.nan)
    for f in sorted(np.unique(matn[pool])):
        te = (matn == f) & pool; tr = pool & (matn != f)
        sc = StandardScaler().fit(X[tr])
        mdl = gbt(); mdl.fit(sc.transform(X[tr]), y[tr]); yp[te] = mdl.predict(sc.transform(X[te]))
    return yp
yp_all = xgb_lomo(np.ones(len(tab), bool)); yp_rt = xgb_lomo(RT)
def sc(mask, yp):
    e = yp[mask] - y[mask]
    return dict(n=int(mask.sum()), R2=round(r2_score(y[mask], yp[mask]), 3),
                RMSE=round(float(np.sqrt(np.mean(e ** 2))), 3), within3=round(float(np.mean(np.abs(e) <= L3) * 100), 1))
hot = pd.DataFrame([
    dict(training="all 40 materials", evaluated_on="audited, all (incl. 2 hot domains)", **sc(AUD, yp_all)),
    dict(training="all 40 materials", evaluated_on="audited, room temperature only", **sc(AUD & RT, yp_all)),
    dict(training="38 room-temperature materials", evaluated_on="audited, room temperature only", **sc(AUD & RT, yp_rt)),
    dict(training="all 40 materials", evaluated_on="audited, hot domains only (20 tests)", **sc(AUD & ~RT, yp_all)),
])
hot.to_csv(open(os.path.join(HERE, "hot_sensitivity.csv"), "w", encoding="utf-8", newline=""), index=False)

# ---- LaTeX body (hybrid-ens3): RMSE with CI where available ----
h = strat[strat.arch == "hybrid-ens3"]
def fmt(v, d=3, sign=False):
    # house rule: fractional quantities are reported to THREE decimal places.
    # within-3x and NC>3x are passed d=0 below -- they are percentages, not
    # fractions, and 70.000% is not wanted.
    if pd.isna(v): return "--"
    return (f"{v:+.{d}f}" if sign else f"{v:.{d}f}")
# the CI goes in its OWN column: keeping it inside the RMSE cell made the table
# 80pt too wide, and \resizebox around an \input breaks on TeX Live (Overleaf)
def ci_cell(r):
    return "--" if pd.isna(r.ci_lo) else f"[{r.ci_lo:.3f}, {r.ci_hi:.3f}]"
# compact labels for the LaTeX table only (the CSV keeps the full names); the
# long forms made the 11-column table overflow the text block
SHORT = {"Regime, measured life": "Regime (meas.)",
         "Regime, predicted life": "Regime (pred.)",
         "Severity, input": "Severity"}
SHORT_LVL = {"low-severity third (FS)": "low third (FS)",
             "upper two thirds (FS)": "upper two thirds",
             "Carbon and Alloy Steel": "Carbon/alloy steel",
             "Nickel-Based Alloy": "Nickel-based alloy",
             "HCF (measured)": "HCF", "LCF (measured)": "LCF",
             "HCF (predicted)": "HCF", "LCF (predicted)": "LCF"}
lines, cur = [], None
for _, r in h.iterrows():
    lvl = SHORT_LVL.get(r.level, r.level)
    if r.stratum != cur:
        if cur is not None: lines.append(r"\midrule")
        cur = r.stratum
        first = r"\multirow{%d}{*}{%s}" % (int((h.stratum == cur).sum()),
                                           SHORT.get(cur, cur))
    else:
        first = ""
    lines.append(f"{first} & {lvl} & {int(r.n)} & {int(r.n_dom)} & {fmt(r.RMSE)} & {ci_cell(r)} "
                 f"& {fmt(r.bias, sign=True)} & {fmt(r.within3, 0)} & {fmt(r.nonconserv3, 0)} & {fmt(r.r)} \\\\")
with open(os.path.join(HERE, "stratified_v2.tex"), "w", encoding="utf-8") as fh:
    # The trailing "%" matters. This file is \input inside a tabular, and LaTeX's
    # \\ scans ahead for an optional [dim] argument. Without the comment that
    # lookahead runs past end-of-file into \bottomrule, and TeX Live (Overleaf)
    # then reports "Misplaced \noalign" on the \bottomrule. MiKTeX 2.9 tolerates
    # it, so the failure only shows up on Overleaf.
    fh.write("\n".join(lines) + "%\n")

pd.set_option("display.width", 240, "display.max_rows", 80)
print("\n=== stratified_v2 (hybrid-ens3, audited) ===\n" + h.to_string(index=False))
print("\n=== stress-controlled stratum by domain (hybrid-ens3, audited) ===")
print(pd.DataFrame(stress_rows).query("arch == 'hybrid-ens3'").round(3).to_string(index=False))
print("\n=== calibration by predicted-life decile (hybrid-ens3, audited) ===")
print(pd.DataFrame(cal_rows).query("arch == 'hybrid-ens3'").round(3).to_string(index=False))
print("\n=== defective-record sensitivity ===\n" + pd.DataFrame(defect_rows).to_string(index=False))
print("\n=== hot-alloy sensitivity (XGBoost, name-keyed LOMO) ===\n" + hot.to_string(index=False))
print("\nWrote stratified_v2.csv/.tex, stratified_stress_by_domain.csv, calibration_deciles.csv, defect_sensitivity.csv, hot_sensitivity.csv, stress_vs_strain_ci.txt")
