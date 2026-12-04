"""San ban lap nua o tren diem khop (dung chung cho nested_cv.py): floor_points(FAM, d, y, g, c, fp) -> (match, fl) nhu criterion_AB.py.
Chi tinh ban lap HS_/HT_ da xong (co logs/<ten>.done hoac thuoc 20 ca cu trong logs/revision_replicates.txt)."""
import glob, os, numpy as np
X = np.linspace(4, 96, 25)
def zx(nm):   # nhu criterion_AB.py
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
def floor_points(FAM, d, y, g, c, fp):
    pre = 'HS' if FAM == 'A' else 'HT'; old = eval(open('logs/revision_replicates.txt').read().split('\n')[0])[pre]
    row = {n: i for i, n in enumerate(d['name'])}; match = np.zeros(len(y), bool); fl = np.full(len(y), np.nan)
    for f in sorted(glob.glob(f'Results/{pre}_*.npz')):
        i = f[-7:-4]; nm = f'D{FAM}_{i}'
        if nm not in row or not (i in old or os.path.exists(f'logs/{pre}_{i}.done')): continue
        zr = zx(f'{pre}_{i}')
        if zr is None: continue
        s = np.nonzero((g == row[nm]) & fp)[0]; ok = ~np.isnan(zr[c[s]]); match[s[ok]] = True; fl[s[ok]] = np.abs(y[s[ok]] - zr[c[s[ok]]])
    return match, fl
