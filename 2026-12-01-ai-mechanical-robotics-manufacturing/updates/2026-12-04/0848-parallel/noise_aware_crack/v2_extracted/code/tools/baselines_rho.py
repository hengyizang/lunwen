"""rho = MAE/san cho hai baseline (NN-case, ridge-poly3; GroupKFold 5 theo ca) tren cung diem khop san voi ensemble MLP(25,25), ho A va B, h=0.25.
Bootstrap 2000 theo ca san. usage: python tools/baselines_rho.py   (corr2d/; can Results/_ens{F}_25x25.npy) -> in ra stdout"""
import glob, numpy as np, pandas as pd
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25)
def zx(nm):  # nhu criterion_AB.py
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
for fam, cols, pre in [('A', ['D', 'c_top', 's'], 'HS'), ('B', ['D', 'c_top', 's', 'dz'], 'HT')]:
    d = pd.read_csv(f'Results/dataset_{fam}_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
    r, c = np.nonzero(~np.isnan(Z)); P = d[cols].values; F = np.c_[P[r], X[c]]; y = Z[r, c]; g = r
    sp, D = d.s.values[r], d.D.values[r]; fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5) & (y < 99.9)
    row = {n: i for i, n in enumerate(d['name'])}; match = np.zeros(len(y), bool); fl = np.full(len(y), np.nan)
    for f in sorted(glob.glob(f'Results/{pre}_*.npz')):
        i = f[-7:-4]; nm = f'D{fam}_{i}'; zr = zx(f'{pre}_{i}')
        if nm not in row or zr is None: continue
        s = np.nonzero((g == row[nm]) & fp)[0]; ok = ~np.isnan(zr[c[s]]); match[s[ok]] = True; fl[s[ok]] = np.abs(y[s[ok]] - zr[c[s[ok]]])
    err = {'ensemble MLP(25,25)': np.abs(np.load(f'Results/_ens{fam}_25x25.npy').mean(0) - y)}
    for nm in ('NN-case', 'ridge-poly3'):
        p = np.zeros_like(y)
        for tr, te in GroupKFold(5).split(F, y, g):
            if nm == 'NN-case':
                trc = np.unique(g[tr]); sc = StandardScaler().fit(P[trc])
                for cs in np.unique(g[te]):
                    j = trc[np.argmin(((sc.transform(P[trc]) - sc.transform(P[[cs]])) ** 2).sum(1))]; s = g[te] == cs; zj = Z[j]; ok = ~np.isnan(zj); p[te[s]] = np.interp(X[c[te[s]]], X[ok], zj[ok])
            else: p[te] = make_pipeline(StandardScaler(), PolynomialFeatures(3), StandardScaler(), RidgeCV(np.logspace(-3, 3, 20))).fit(F[tr], y[tr]).predict(F[te])
        err[nm] = np.abs(p - y)
    cs = np.unique(g[match]); pts = {k: g == k for k in cs}; rng = np.random.default_rng(0); idx = [rng.choice(cs, len(cs)) for _ in range(2000)]
    fm = fl[match].mean(); print(f'== {fam}: {match.sum()} diem khop, {len(cs)} ca, san {fm:.2f} mm')
    for nm, e in err.items():
        b = [np.concatenate([e[pts[k] & match] for k in ix]).mean() / np.concatenate([fl[pts[k] & match] for k in ix]).mean() for ix in idx]
        print(f'{nm:20s} MAE khop {e[match].mean():.2f} mm, rho {e[match].mean() / fm:.2f} [{np.percentile(b, 2.5):.2f}, {np.percentile(b, 97.5):.2f}], MAE footprint {e[fp].mean():.2f}')
    # so sanh cap ensemble - ridge-poly3 theo ca (bootstrap 2000 theo ca): diem khop san va toan footprint
    for lab, sel, cc in (('khop san', match, cs), ('footprint', fp, np.unique(g[fp]))):
        pp = {k: g == k for k in cc}; dif = []
        for _ in range(2000):
            ix = rng.choice(cc, len(cc)); dif.append(np.concatenate([(err['ensemble MLP(25,25)'] - err['ridge-poly3'])[pp[k] & sel] for k in ix]).mean())
        print(f'{fam} ensemble - poly3 ({lab}, {len(cc)} ca): {np.mean(dif):+.2f} mm [{np.percentile(dif, 2.5):+.2f}, {np.percentile(dif, 97.5):+.2f}]')
