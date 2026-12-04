"""San nhieu ho B: z(x) cua DT_* (dich 0.25 mm) vs DB_* goc, x=12-88 mm, cung cach trich nhu extract_zx.py (khong dien lap, so tren diem co nut o ca hai). usage: python tools/noise_B_floor.py"""
import glob, numpy as np
from scipy.ndimage import label
X = np.linspace(4, 96, 25)
def zx(nm):
    d = np.load(f'Results/{nm}.npz')['dk']; n = d.shape[0]; hh = 100 / n; i0 = int(50 / hh); m = d > .5; k = np.nonzero(m[i0 - 1:i0 + 1].any(0))[0]
    if len(k) == 0: return None
    z = np.full(25, np.nan); zp0 = (k.mean() + .5) * hh
    for idx in (range(12, 25), range(12, -1, -1)):
        zp = zp0
        for j in idx:
            k = np.nonzero(m[min(int(X[j] / hh), n - 1)])[0]
            if len(k) == 0: continue
            runs = np.split(k, np.nonzero(np.diff(k) > 1)[0] + 1); c = np.array([(g.mean() + .5) * hh for g in runs]); zp = z[j] = c[np.argmin(np.abs(c - zp))]
    return z
dz, per = [], []
for f in sorted(glob.glob('Results/DT_*.npz')):
    i = f[-7:-4]; a, b = zx('DB_' + i), zx('DT_' + i)
    if a is None or b is None: print(i, 'khong co nut'); continue
    s = ~np.isnan(a) & ~np.isnan(b) & (X >= 12) & (X <= 88); e = np.abs(a - b)[s]; dz += list(e); per.append(e.mean()); print(i, f'mean|dz| {e.mean():.2f} max {e.max():.1f} n={s.sum()}')
dz = np.array(dz); print(f'B san nhieu: mean|dz| {dz.mean():.2f} mm (trung binh theo ca {np.mean(per):.2f}, trung vi {np.median(per):.2f}), RMSE {np.sqrt((dz**2).mean()):.2f}, n={len(dz)}')
