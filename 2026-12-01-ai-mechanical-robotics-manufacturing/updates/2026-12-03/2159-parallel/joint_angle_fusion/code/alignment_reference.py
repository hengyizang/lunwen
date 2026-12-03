# Reference only: the resampling, movement-window and alignment functions that produced signals/ (Section 2.4).
# They were applied to the raw recordings, which are not part of this package, so this file is not run by the
# scripts here. Functions are as used in the analysis.
import numpy as np
import pandas as pd

FS = 120   # common sampling rate, Hz


def grid(t, y):
    """Resample a signal with non-uniform time stamps (MMC application, IMU) to a uniform 120 Hz grid."""
    t = np.asarray(t, float); y = np.asarray(y, float); t = t - t[0]; ok = np.diff(t, prepend=-1) > 0; t, y = t[ok], y[ok]
    tg = np.arange(0, t[-1], 1 / FS); return tg, np.interp(tg, t, y)


def omc_grid(t0, a):
    """OMC angle on its true time base (frame times t0), 120 Hz grid, NaN in gaps longer than 0.25 s."""
    tg = np.arange(0, t0[-1] + 1e-9, 1 / FS); o = np.interp(tg, t0, a)
    for g in np.where(np.diff(t0) > 0.25)[0]:
        o[(tg > t0[g]) & (tg < t0[g + 1])] = np.nan
    o[tg < t0[0]] = np.nan
    return tg, o


def movewin(t, o):
    """Movement window: 1 s centred moving SD > 8 deg, extended by 0.5 s at each end."""
    s = pd.Series(o).rolling(FS, center=True, min_periods=FS // 2).std().values
    idx = np.where(s > 8)[0]; return t[idx[0]] - 0.5, t[idx[-1]] + 0.5


def best_shift(o, t, x, tx, win, rng=30, mask_before=None, cov=0.8):
    """Time shift of x (time base tx) that maximises its correlation with o inside win; search +/-30 s, >= 80% overlap.
    Returns (shift_s, r, overlap_fraction)."""
    m = (t >= win[0]) & (t < win[1]) & ~np.isnan(o); tr = t[m]; r = o[m]; best = (-2, 0, 0)

    def ev(d):
        xs = np.interp(tr + d, tx, x, left=np.nan, right=np.nan)
        if mask_before is not None: xs[(tr + d) < mask_before] = np.nan
        ok = ~np.isnan(xs)
        if ok.sum() < cov * len(tr): return None
        return np.corrcoef(r[ok], xs[ok])[0, 1], ok.mean()
    for d in np.arange(-rng, rng, 1 / FS * 2):
        e = ev(d)
        if e and e[0] > best[0]: best = (e[0], d, e[1])
    d0 = best[1]
    for d in np.arange(d0 - 2 / FS, d0 + 2 / FS, 1 / FS):
        e = ev(d)
        if e and e[0] > best[0]: best = (e[0], d, e[1])
    return best[1], best[0], best[2]


def build_record(t, o, ta, a, ti, i):
    """Aligned triplet as in signals/ (t, o: OMC from omc_grid; ta, a and ti, i: MMC and IMU from grid).
    The record runs from 2.5 s before the OMC movement window to its end. MMC is shifted by da, its lag to OMC
    from best_shift on the OMC window (MMC samples in the first 3.5 s of the application record discarded).
    IMU is aligned to the MMC angle by best_shift on the MMC movement window (no OMC used), so its lag to OMC
    is da + dai."""
    win = movewin(t, o)
    da, ca, _ = best_shift(o, t, a, ta, win, mask_before=3.5)
    wa = movewin(ta, a); dai, cai, _ = best_shift(a, ta, i, ti, wa)
    m = (t >= win[0] - 2.5) & (t < win[1]) & ~np.isnan(o); tr = t[m]
    aa = np.interp(tr + da, ta, a, left=np.nan, right=np.nan); aa[(tr + da) < 3.5] = np.nan
    ii = np.interp(tr + da + dai, ti, i, left=np.nan, right=np.nan)
    return tr, o[m], aa, ii, tr >= win[0]
