"""So nhan z(x) h=0.5 (DA_*) voi h=0.25 (DH_*) va voi ban lap dich 0.25 mm (DS_*) tren cung 10 ca, footprint nhu baselines_AB.py.
usage: python tools/h_check_A.py   (corr2d/, env microgen)"""
import glob, numpy as np, pandas as pd, json
X = np.linspace(4, 96, 25)
def zx(nm):   # nhu baselines_AB.py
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
doe = pd.read_csv('Results/doe_A.csv').set_index('name'); rows = []
for f in sorted(glob.glob('Results/DH_*.npz')):
    i = f[-7:-4]; D, c, s = doe.loc[f'DA_{i}', ['D', 'c_top', 's']]; za, zh, zs = zx(f'DA_{i}'), zx(f'DH_{i}'), zx(f'DS_{i}')
    fp = (X >= 12) & (X <= 88) & ~(np.abs(np.abs(X - 50) - s / 2) < D / 2 + 1.5) & (za < 99.9)
    tb = [json.load(open(f'Results/{n}_{i}.json')).get('t_bridge') for n in ('DA', 'DH')]
    rows.append(dict(ca=f'DA_{i}', D=D, c_top=c, s=s, h_dz=np.nanmean(np.abs(za - zh)[fp]), h_max=np.nanmax(np.abs(za - zh)[fp]), san_dz=np.nanmean(np.abs(za - zs)[fp]), tb_lech=(tb[1] - tb[0]) / tb[1] * 100 if all(tb) else np.nan))
r = pd.DataFrame(rows); print(r.round(2).to_string(index=False))
print(f'\nTrung binh: lech h0.5-h0.25 {r.h_dz.mean():.2f} mm (trung vi {r.h_dz.median():.2f}) | san dich 0.25 mm {r.san_dz.mean():.2f} mm | t_bridge lech {r.tb_lech.mean():+.1f}%')
