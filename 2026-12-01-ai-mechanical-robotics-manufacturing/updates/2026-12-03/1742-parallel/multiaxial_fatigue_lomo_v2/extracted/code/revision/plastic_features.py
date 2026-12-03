# -*- coding: utf-8 -*-
"""E3b: plasticity-corrected critical-plane features (sensitivity analysis).

The v4 features estimate the normal stress on the critical plane elastically
(sigma_n = E * eps_n under strain control) and use stress amplitudes as strain
proxies under stress control. Here the cyclic stress-strain curve
    eps_a = sigma_a / E + (sigma_a / K')**(1/n')          (Ramberg-Osgood)
with K', n' estimated from the monotonic properties (constants: CYCLIC below, from
the verified estimation-method table) corrects both, through the von Mises
equivalent amplitude of the path (uniform-scaling approximation):
  strain control: r = sigma_eq / (E eps_eq) <= 1 scales every elastic normal-stress
                  estimate (FS and SWT planes);
  stress control: q = E eps_eq / sigma_eq >= 1 scales the strain-like factors
                  (the shear term of FS and the amplitude term of SWT).
Plane selection, normalisation and the log floor are exactly as in
00_build_dataset.path_features, so only the plasticity correction differs. Must be
fed the float64 paths (data/raw/X_raw.npy).
"""
import math

import numpy as np

TH = np.deg2rad(np.arange(0, 180, 1.0))
C2, S2 = np.cos(2 * TH), np.sin(2 * TH)

# K' = a * Su, n' per class: filled from the verified constants table (E3 workflow)
CYCLIC = {}


def ro_stress(eps_a, E, K, n):
    """invert eps = s/E + (s/K)^(1/n) for s >= 0 (bisection, E/K in MPa)"""
    if eps_a <= 0:
        return 0.0
    lo, hi = 0.0, E * eps_a
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if mid / E + (mid / K) ** (1.0 / n) > eps_a:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def ro_strain(sig_a, E, K, n):
    return sig_a / E + (max(sig_a, 0.0) / K) ** (1.0 / n)


def eq_amplitude(c1, c2, mode):
    """largest instantaneous von Mises equivalent of the path about its mean:
    strain control sqrt(e^2 + g^2/3), stress control sqrt(s^2 + 3 t^2). For a
    proportional path this equals the in-phase amplitude combination; for an
    out-of-phase path it does not add the two amplitudes as if they peaked together."""
    d1 = c1 - (c1.max() + c1.min()) / 2
    d2 = c2 - (c2.max() + c2.min()) / 2
    if mode == "strain":
        return float(np.sqrt(d1 ** 2 + d2 ** 2 / 3.0).max())
    return float(np.sqrt(d1 ** 2 + 3.0 * d2 ** 2).max())


def cp_quantities(a, mode, E, SY, NU, K, n):
    """physical critical-plane quantities (MPa, strains) for the classical life
    equations, plasticity-corrected as in path_features_plastic:
    gam_a, sn_fs (FS plane: max shear-strain amplitude) and eps_a, sig_max (SWT
    plane: max normal-strain range under strain control, max normal-stress range
    under stress control)."""
    E = E * 1000.0
    c1, c2 = a[:, 0], a[:, 1]
    a1 = (c1.max() - c1.min()) / 2
    a2 = (c2.max() - c2.min()) / 2
    if mode == "strain":
        ex, g = c1, c2
        eps_eq = eq_amplitude(c1, c2, "strain")
        r = ro_stress(eps_eq, E, K, n) / (E * eps_eq) if eps_eq > 0 else 1.0
        ey_t = -NU * ex
        en = ((ex + ey_t)[:, None] / 2 + (ex - ey_t)[:, None] / 2 * C2 + (g[:, None] / 2) * S2)
        gt = (-(ex - ey_t)[:, None] * S2 + g[:, None] * C2)
        dg = (gt.max(0) - gt.min(0)) / 2
        j = int(np.argmax(dg))
        k = int(np.argmax(en.max(0) - en.min(0)))
        return dict(gam_a=float(dg[j]), sn_fs=float(r * E * en[:, j].max()),
                    eps_a=float((en[:, k].max() - en[:, k].min()) / 2), sig_max=float(r * E * en[:, k].max()), corr=r)
    sx, tau = c1, c2
    sig_eq = eq_amplitude(c1, c2, "stress")
    q = E * ro_strain(sig_eq, E, K, n) / sig_eq if sig_eq > 0 else 1.0
    sn = sx[:, None] / 2 + sx[:, None] / 2 * C2 + tau[:, None] * S2
    tt = -sx[:, None] / 2 * S2 + tau[:, None] * C2
    dt = (tt.max(0) - tt.min(0)) / 2
    j = int(np.argmax(dt))
    k = int(np.argmax(sn.max(0) - sn.min(0)))
    G = E / (2.0 * (1.0 + NU))
    return dict(gam_a=float(q * dt[j] / G), sn_fs=float(sn[:, j].max()),
                eps_a=float(q * (sn[:, k].max() - sn[:, k].min()) / 2 / E), sig_max=float(sn[:, k].max()), corr=q)


def path_features_plastic(a, mode, E, SY, NU, K, n):
    E = E * 1000.0
    c1, c2 = a[:, 0], a[:, 1]
    a1 = (c1.max() - c1.min()) / 2
    m1 = (c1.max() + c1.min()) / 2
    a2 = (c2.max() - c2.min()) / 2
    m2 = (c2.max() + c2.min()) / 2
    ey = SY / E
    if mode == "strain":
        s1, s2m, s2, s2m2 = a1 / ey, m1 / ey, a2 / ey, m2 / ey
    else:
        s1, s2m, s2, s2m2 = a1 / SY, m1 / SY, a2 / SY, m2 / SY
    if a1 > 1e-12 and a2 > 1e-12:
        x, y = (c1 - m1) / a1, (c2 - m2) / a2
        area = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
        npf = min(area / np.pi, 1.5)
        plen = np.sum(np.hypot(np.diff(x), np.diff(y))) / (2 * np.pi)
    else:
        npf, plen = 0.0, 0.0
    if mode == "strain":
        ex, g = c1, c2
        eps_eq = eq_amplitude(c1, c2, "strain")                # von Mises, plastic nu = 0.5
        sig_eq = ro_stress(eps_eq, E, K, n)
        r = sig_eq / (E * eps_eq) if eps_eq > 0 else 1.0
        ey_t = -NU * ex
        en = ((ex + ey_t)[:, None] / 2 + (ex - ey_t)[:, None] / 2 * C2 + (g[:, None] / 2) * S2)
        gt = (-(ex - ey_t)[:, None] * S2 + g[:, None] * C2)
        dg = (gt.max(0) - gt.min(0)) / 2
        j = int(np.argmax(dg))
        gam_a = dg[j]
        sn_max = r * E * en[:, j].max()
        k = int(np.argmax(en.max(0) - en.min(0)))
        en_a = (en[:, k].max() - en[:, k].min()) / 2
        snk = r * E * en[:, k].max()
        FS = (gam_a / ey) * (1 + max(sn_max, 0) / SY)
        SWT = max(snk, 0) * en_a * E / SY ** 2
        corr = r
    else:
        sx, tau = c1, c2
        sig_eq = eq_amplitude(c1, c2, "stress")
        eps_eq = ro_strain(sig_eq, E, K, n)
        q = E * eps_eq / sig_eq if sig_eq > 0 else 1.0
        sn = sx[:, None] / 2 + sx[:, None] / 2 * C2 + tau[:, None] * S2
        tt = -sx[:, None] / 2 * S2 + tau[:, None] * C2
        dt = (tt.max(0) - tt.min(0)) / 2
        j = int(np.argmax(dt))
        tau_a = dt[j]
        sn_max = sn[:, j].max()
        k = int(np.argmax(sn.max(0) - sn.min(0)))
        sn_a = (sn[:, k].max() - sn[:, k].min()) / 2
        FS = q * ((1 + NU) * tau_a / SY) * (1 + max(sn_max, 0) / SY)
        SWT = q * max(sn[:, k].max(), 0) * sn_a / SY ** 2
        corr = q
    return [s1, s2m, s2, s2m2, npf, plen, FS, SWT,
            np.log10(max(FS, 1e-2)), np.log10(max(SWT, 1e-2)), corr]
