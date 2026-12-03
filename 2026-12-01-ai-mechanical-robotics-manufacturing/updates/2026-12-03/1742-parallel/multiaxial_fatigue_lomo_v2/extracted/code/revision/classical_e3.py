# -*- coding: utf-8 -*-
"""E3b/E3c support: estimated cyclic and strain-life constants per material class,
read from data/constants_e3.json (written from the verified constants table).

  constants(category, Su, E) -> dict(sf, b, ef, c, K, n) or None if not covered
  swt_life / fs_life         -> predicted log10 Nf from critical-plane quantities

SWT (Smith-Watson-Topper):  sigma_max * eps_a = sf^2/E (2N)^(2b) + sf*ef (2N)^(b+c)
FS  (Fatemi-Socie):         gamma_a (1 + k sigma_n,max / Sy) = tf/G (2N)^b0 + gf (2N)^c0
                            tf = sf/sqrt(3), gf = sqrt(3) ef, b0 = b, c0 = c, G = E/(2(1+nu))
(conversion and k as recorded in the constants file). Units: MPa, strains dimensionless.
"""
import json
import math
import os

_CF = None


def _load(path):
    global _CF
    if _CF is None:
        with open(path, "r", encoding="utf-8") as fh:
            _CF = json.load(fh)
    return _CF


def constants(category, Su, E_MPa, method, path, material=None):
    """method: 'uml' or 'medians'; category as in group_material_map.csv;
    materials listed in exclude_materials (e.g. the Co-base Haynes 188, filed as
    'Nickel-Based Alloy') are not covered by any method"""
    cf = _load(path)
    if material is not None and str(material).strip() in cf.get("exclude_materials", []):
        return None
    cls = cf["class_map"].get(category, {}).get(method)
    if not cls:
        return None
    t = cf[method][cls]
    sf = t["sf_over_Su"] * Su
    if "ef" in t:
        ef = t["ef"]
    else:                                                     # UML steel psi rule
        r = Su / E_MPa
        psi = 1.0 if r <= 3e-3 else max(1.375 - 125.0 * r, 0.0)
        ef = t["ef_psi"] * psi
    return dict(sf=sf, b=t["b"], ef=ef, c=t["c"], K=t.get("K_over_Su", float("nan")) * Su,
                n=t.get("n", float("nan")), cls=cls)


def _solve(lhs, f):
    """2N with f(2N) = lhs, f decreasing in 2N; bisection on log10(2N) in [0, 10]"""
    if not (lhs > 0) or math.isnan(lhs):
        return float("nan")
    lo, hi = 0.0, 10.0
    if f(10 ** hi) >= lhs:
        return 10 ** hi
    if f(10 ** lo) <= lhs:
        return 10 ** lo
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if f(10 ** mid) > lhs:
            lo = mid
        else:
            hi = mid
    return 10 ** (0.5 * (lo + hi))


def swt_life(sig_max, eps_a, k, E):
    if sig_max <= 0 or eps_a <= 0:
        return float("nan")
    f = lambda n2: k["sf"] ** 2 / E * n2 ** (2 * k["b"]) + k["sf"] * k["ef"] * n2 ** (k["b"] + k["c"])
    return math.log10(_solve(sig_max * eps_a, f) / 2.0)


def fs_life(gam_a, sn_max, Sy, nu, k, E, kfs):
    if gam_a <= 0:
        return float("nan")
    G = E / (2.0 * (1.0 + nu))
    tf, gf = k["sf"] / math.sqrt(3.0), math.sqrt(3.0) * k["ef"]
    f = lambda n2: tf / G * n2 ** k["b"] + gf * n2 ** k["c"]
    return math.log10(_solve(gam_a * (1.0 + kfs * max(sn_max, 0.0) / Sy), f) / 2.0)
