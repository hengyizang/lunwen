# E9 double-entry check: copy A (mine) vs copy B (independent agent), every value used by e9_build.py.
import os
import sys

import numpy as np
import pandas as pd

sys.stdout.reconfigure(encoding="utf-8")
A, B = r"C:\runs\ijf_rev\e9\transcribe_A", r"C:\runs\ijf_rev\e9\transcribe_B"
rd = lambda p: pd.read_csv(open(p, encoding="utf-8"))
diffs, checked = [], 0


def cmp(label, a, b, key, pairs):
    """a, b: frames; key: (a_col, b_col); pairs: list of (a_col, b_col)"""
    global checked
    a = a.set_index(a[key[0]].astype(str).str.strip())
    b = b.set_index(b[key[1]].astype(str).str.strip())
    if list(a.index) != list(b.index):
        diffs.append((label, "ID/order", list(a.index), list(b.index)))
        common = [i for i in a.index if i in b.index]
    else:
        common = list(a.index)
    for i in common:
        for ca, cb in pairs:
            va, vb = a.loc[i, ca], b.loc[i, cb]
            checked += 1
            try:
                ok = np.isclose(float(va), float(vb), rtol=0, atol=1e-12)
            except (TypeError, ValueError):
                ok = str(va).strip() == str(vb).strip()
            if not ok:
                diffs.append((label, i, ca, va, vb))
    print("%-26s rows A %3d  B %3d  compared %3d" % (label, len(a), len(b), len(common)))


am = rd(os.path.join(A, "AM30_A.csv"))
cmp("AM30 T3.2", am[am.table == 3.2], rd(os.path.join(B, "AM30_T3_2.csv")), ("spec_id", "Spec_ID"),
    [("eps_a_pct", "eps_a_pct"), ("stress1", "dsigma_over_2_MPa"), ("stress1_mean", "sigma_m_MPa"), ("Nf", "Nf_cycles")])
cmp("AM30 T4.1", am[am.table == 4.1], rd(os.path.join(B, "AM30_T4_1.csv")), ("spec_id", "Spec_ID"),
    [("gam_a_pct", "gamma_a_pct"), ("stress2", "dtau_over_2_MPa"), ("stress2_mean", "tau_m_MPa"), ("Nf", "Nf_cycles")])
cmp("AM30 T4.2", am[am.table == 4.2], rd(os.path.join(B, "AM30_T4_2.csv")), ("spec_id", "Spec_ID"),
    [("eps_a_pct", "eps_a_pct"), ("gam_a_pct", "gamma_a_pct"), ("stress1", "dsigma_range_MPa"), ("stress1_mean", "sigma_m_MPa"),
     ("stress2", "dtau_range_MPa"), ("stress2_mean", "tau_m_MPa"), ("Nf", "Nf_cycles"), ("phase_deg", "phase_deg_from_ID_derived")])
az = rd(os.path.join(A, "AZ80_A.csv"))
b14 = rd(os.path.join(B, "AZ80_T14.csv"))
b14e = b14[(b14.Cond.astype(str).str.strip() == "E") & (b14.control_mode_derived == "strain")]
cmp("AZ80 T14 (cond E strain)", az[az.table == 14], b14e, ("test_id", "Test_ID"), [("eps_a_pct", "eps_a_pct"), ("Nf", "Nf_cycles")])
print("   AZ80 T14 condition-E rows in B by control mode:", b14[b14.Cond.astype(str).str.strip() == "E"].control_mode_derived.value_counts().to_dict())
cmp("AZ80 T15", az[az.table == 15], rd(os.path.join(B, "AZ80_T15.csv")), ("test_id", "Test_ID"), [("gam_a_pct", "gamma_a_pct"), ("Nf", "Nf_cycles")])
cmp("AZ80 T16", az[az.table == 16], rd(os.path.join(B, "AZ80_T16.csv")), ("test_id", "Test_ID"),
    [("eps_a_pct", "eps_a_pct"), ("gam_a_pct", "gamma_a_pct"), ("phase_deg", "phase_Theta_deg"), ("Nf", "Nf_cycles")])
cn = rd(os.path.join(A, "30CrNiMo8_T2_A.csv"))
cmp("30CrNiMo8 T2", cn, rd(os.path.join(B, "30CrNiMo8_T2.csv")), ("row", "row_in_table"),
    [("load_path", "load_path"), ("eps_a", "axial_strain_amplitude_mm_per_mm"), ("gam_a", "shear_strain_amplitude_rad"),
     ("lambda", "strain_ratio_lambda_gamma_a_over_eps_a"), ("Nf", "observed_life_cycles")])
print("\nvalues compared: %d; differences: %d" % (checked, len(diffs)))
for d in diffs:
    print("DIFF", d)
