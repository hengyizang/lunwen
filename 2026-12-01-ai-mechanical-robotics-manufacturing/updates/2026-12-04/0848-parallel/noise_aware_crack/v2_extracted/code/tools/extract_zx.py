"""Labels for ANN (MLST 2024 format): crack height z at 25 fixed x (4..96 mm) from Results/DA_*.npz -> Results/dataset_A.csv.
Crack = d>0.5 cells (the crack is cut by the rim halo at each bar, so no connectivity); starting at x=50 go outward, per column take the run nearest the previous column's height (NaN if absent).
Rows: name, D, c_top, s, t_bridge, ok (1 = no gap outside bar spans), z00..z24 (gaps inside bar spans linearly filled). usage: python tools/extract_zx.py [A|B] [H] (H: doc nhan h=0.25 tu HA_/HB_ -> dataset_{F}_h025.csv, ten ca giu DA_/DB_; family B: doe_B.csv has dz, NaN kept where no crack exists = mask, ok = no internal gap; from corr2d/, env microgen)"""
import csv, json, os, sys
F = sys.argv[1] if len(sys.argv) > 1 else 'A'; PF = sys.argv[2] if len(sys.argv) > 2 else ''; SUF = '_h025' if PF else ''
import numpy as np
from scipy.ndimage import label
X = np.linspace(4, 96, 25); out = []
for r in csv.DictReader(open(f'Results/doe_{F}.csv')):
    nm = r['name']; fn = PF + nm[1:] if PF else nm
    if not os.path.exists(f'logs/{fn}.done'): continue
    d = np.load(f'Results/{fn}.npz')['dk']; n = d.shape[0]; hh = 100 / n
    i0 = int(50 / hh); m = d > 0.5; tb = json.load(open(f'Results/{fn}.json'))['t_bridge']
    k = np.nonzero(m[i0 - 1:i0 + 1].any(0))[0]
    if len(k) == 0 or tb is None: continue
    z = np.full(25, np.nan); zp0 = (k.mean() + .5) * hh
    for idx in (range(12, 25), range(12, -1, -1)):
        zp = zp0
        for j in idx:
            k = np.nonzero(m[min(int(X[j] / hh), n - 1)])[0]
            if len(k) == 0: continue
            runs = np.split(k, np.nonzero(np.diff(k) > 1)[0] + 1); c = np.array([(g.mean() + .5) * hh for g in runs]); zp = z[j] = c[np.argmin(np.abs(c - zp))]
    v = np.nonzero(~np.isnan(z))[0]; top = 0   # crack that reaches the top face ends there: columns beyond it get z = 100 (unified label, no classification)
    if z[v[0]] > 88 and v[0] > 0: z[:v[0]] = 100; top = 1
    if z[v[-1]] > 88 and v[-1] < 24: z[v[-1] + 1:] = 100; top = 1
    D, sp = float(r['D']), float(r['s']); inbar = (np.abs(X - (50 - sp / 2)) < D / 2 + 1.5) | (np.abs(X - (50 + sp / 2)) < D / 2 + 1.5); nan = np.isnan(z)
    ok = int(not (nan & ~inbar).any()) if F == 'A' else int(not (nan & ~inbar & (np.arange(25) > v[0]) & (np.arange(25) < v[-1])).any())   # B: ok = no internal gap
    nan = nan & (np.arange(25) > v[0]) & (np.arange(25) < v[-1]) & inbar; z[nan] = np.interp(X[nan], X[~np.isnan(z)], z[~np.isnan(z)])   # crack runs through the hole: linear fill inside bar span
    out.append([nm, r['D'], r['c_top'], r['s'], *([r['dz']] if F == 'B' else []), tb, ok, top, *np.round(z, 2)])
with open(f'Results/dataset_{F}{SUF}.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['name', 'D', 'c_top', 's', *(['dz'] if F == 'B' else []), 't_bridge', 'ok', 'top', *[f'z{j:02d}' for j in range(25)]]); w.writerows(out)
print(len(out), 'cases')
