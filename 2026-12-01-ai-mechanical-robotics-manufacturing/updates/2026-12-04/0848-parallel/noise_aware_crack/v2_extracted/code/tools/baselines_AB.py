"""Baseline ho A/B (z(x), 5-fold GroupKFold theo ca) cham tren cung footprint voi san nhieu: x=12-88, ngoai nhip coc (|x-xbar|<D/2+1.5), z<99.9 (khong diem dien top).
SAN NHIEU khop: diem (ca, x) nam trong footprint va ca ban goc lan ban lap (DS_* cho A, DT_* cho B) deu co nut; san = |z_goc - z_lap|, nhieu mot nhan ~ san/sqrt2 neu doc lap. Moi mo hinh duoc cham tren dung cac diem nay.
Mo hinh: NN-case, ridge, ridge-poly3, MLP(25,25) lr0.01 tol1e-7 (5 seed 0-4, trung binh +- sd), MLP(50,50) mac dinh. Wilcoxon cap theo ca (MLP seed0 - poly3) tren footprint. Max(APE) kieu MLST (max tren moi diem test, eq.9) va trung vi theo ca.
usage: python tools/baselines_AB.py [h025] [AB]   (h025: dataset_*_h025.csv, ban lap HS_/HT_; AB: ho can chay; corr2d/, env microgen)"""
import glob, sys, numpy as np, pandas as pd
H25 = len(sys.argv) > 1 and sys.argv[1] == 'h025'; FAM = sys.argv[2] if len(sys.argv) > 2 else 'AB'
from scipy.stats import wilcoxon
from sklearn.neural_network import MLPRegressor
from sklearn.linear_model import RidgeCV
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25)
def zx(nm):   # cung cach trich nhu extract_zx.py, khong dien lap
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
mlp25 = lambda s: make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(25, 25), learning_rate_init=.01, tol=1e-7, n_iter_no_change=50, max_iter=3000, random_state=s))
for fam, cols, pre in [('A', ['D', 'c_top', 's'], 'HS' if H25 else 'DS'), ('B', ['D', 'c_top', 's', 'dz'], 'HT' if H25 else 'DT')]:
    if fam not in FAM: continue
    d = pd.read_csv(f'Results/dataset_{fam}{"_h025" if H25 else ""}.csv'); d = d[d.ok == 1].reset_index(drop=True) if fam == 'A' else d; Z = d[[f'z{j:02d}' for j in range(25)]].values
    r, c = np.nonzero(~np.isnan(Z)); P = d[cols].values; F = np.c_[P[r], X[c]]; y = Z[r, c]; g = r
    sp, D = d['s'].values[r], d['D'].values[r]; inbar = np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5; fp = (X[c] >= 12) & (X[c] <= 88) & ~inbar & (y < 99.9)
    row = {n: i for i, n in enumerate(d['name'])}; match = np.zeros(len(y), bool); fl = np.full(len(y), np.nan)
    for f in sorted(glob.glob(f'Results/{pre}_*.npz')):
        i = f[-7:-4]; nm = f'D{fam}_{i}'; zr = zx(f'{pre}_{i}')
        if nm not in row or zr is None: continue
        s = np.nonzero((g == row[nm]) & fp)[0]; ok = ~np.isnan(zr[c[s]]); match[s[ok]] = True; fl[s[ok]] = np.abs(y[s[ok]] - zr[c[s[ok]]])
    e0 = fl[match]; print(f'== {fam}: {len(d)} ca, {fp.sum()} diem footprint, {match.sum()} diem khop san ({len(np.unique(g[match]))} ca). SAN khop: mean|dz| {e0.mean():.2f} RMSE {np.sqrt((e0**2).mean()):.2f} trung vi {np.median(e0):.2f} p90 {np.percentile(e0, 90):.2f} | /sqrt2: {e0.mean() / 2 ** .5:.2f} / {np.sqrt((e0**2).mean()) / 2 ** .5:.2f}')
    mods = {'NN-case': None, 'ridge': make_pipeline(StandardScaler(), RidgeCV(np.logspace(-3, 3, 20))), 'ridge-poly3': make_pipeline(StandardScaler(), PolynomialFeatures(3), StandardScaler(), RidgeCV(np.logspace(-3, 3, 20))),
            **{f'MLP25 s{s}': mlp25(s) for s in range(5)}, 'MLP(50,50)': make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(50, 50), max_iter=3000, random_state=0))}
    res, pc, PR = {}, {}, {}
    for nm, m in mods.items():
        p = np.zeros_like(y)
        for tr, te in GroupKFold(5).split(F, y, g):
            if m is None:
                trc = np.unique(g[tr]); sc = StandardScaler().fit(P[trc])
                for cs in np.unique(g[te]):
                    j = trc[np.argmin(((sc.transform(P[trc]) - sc.transform(P[[cs]])) ** 2).sum(1))]; s = g[te] == cs; zj = Z[j]; ok = ~np.isnan(zj); p[te[s]] = np.interp(X[c[te[s]]], X[ok], zj[ok])
            else: p[te] = m.fit(F[tr], y[tr]).predict(F[te])
        PR[nm] = p; ape = np.abs(p - y) / y * 100; res[nm] = {}
        for lab, sel in [('footprint', fp), ('khop san', match)]:
            e = np.abs(p - y)[sel]; res[nm][lab] = (e.mean(), np.sqrt((e ** 2).mean()), 1 - (e ** 2).sum() / ((y[sel] - y[sel].mean()) ** 2).sum())
        res[nm]['maxall'] = ape.max(); res[nm]['maxfp'] = ape[fp].max(); res[nm]['medcase_all'] = pd.Series(ape).groupby(g).max().median(); res[nm]['medcase_fp'] = pd.Series(ape[fp]).groupby(g[fp]).max().median()
        pc[nm] = pd.Series(np.abs(p - y)[fp]).groupby(g[fp]).mean()
        if not nm.startswith('MLP25') or nm.endswith('s0'): print(f'{fam} {nm:12s} footprint mean|dz| {res[nm]["footprint"][0]:.2f} RMSE {res[nm]["footprint"][1]:.2f} R2 {res[nm]["footprint"][2]:.3f} | khop san mean|dz| {res[nm]["khop san"][0]:.2f} RMSE {res[nm]["khop san"][1]:.2f} | MaxAPE: max-moi-diem {res[nm]["maxall"]:.0f}% (footprint {res[nm]["maxfp"]:.0f}%), trung vi theo ca {res[nm]["medcase_all"]:.1f}% (footprint {res[nm]["medcase_fp"]:.1f}%)', flush=True)
    for lab in ('footprint', 'khop san'):
        a = np.array([[res[f'MLP25 s{s}'][lab][k] for k in (0, 1)] for s in range(5)]); print(f'{fam} MLP(25,25) 5 seed, {lab}: mean|dz| {a[:,0].mean():.2f} +- {a[:,0].std(ddof=1):.2f}, RMSE {a[:,1].mean():.2f} +- {a[:,1].std(ddof=1):.2f}')
    a = np.array([res[f'MLP25 s{s}']['medcase_all'] for s in range(5)]); print(f'{fam} MLP25 Max(APE) trung vi theo ca (moi diem): {a.mean():.1f} +- {a.std(ddof=1):.1f}%')
    for s in (0, 1, 2): q = pd.concat([pc[f'MLP25 s{s}'], pc['ridge-poly3']], axis=1).dropna(); print(f'{fam} Wilcoxon cap theo ca (MLP25 seed{s} - poly3) n={len(q)}: hieu trung binh {(q.iloc[:,0]-q.iloc[:,1]).mean():+.3f} mm, p={wilcoxon(q.iloc[:,0], q.iloc[:,1]).pvalue:.3g}')
    # top-5 APE (MLP25 seed0): ca, x, nhan, du doan, nhan o x lan can (kiem tra loi tracker)
    p0 = PR['MLP25 s0']; ape = np.abs(p0 - y) / y * 100
    for i in np.argsort(-ape)[:5]: print(f'{fam} top-APE {d["name"][g[i]]} x={X[c[i]]:.0f} nhan {y[i]:.1f} dudoan {p0[i]:.1f} APE {ape[i]:.0f}% | nhan lan can z[j-2..j+2] {np.round(Z[g[i], max(0, c[i]-2):c[i]+3], 1)}')
    # bootstrap theo ca (2000 lan) tren diem khop san: san, mo hinh, hieu mo hinh - san
    cases = np.unique(g[match]); rng = np.random.default_rng(0); mseed = lambda pf: np.mean([np.abs(PR[f'MLP25 s{k}'] - y) for k in range(5)], 0)
    err = {'floor': np.where(match, fl, np.nan), 'MLP25': mseed(None), 'poly3': np.abs(PR['ridge-poly3'] - y), 'NN-case': np.abs(PR['NN-case'] - y)}
    pts = {k: g == k for k in cases}; bs = {k: [] for k in ('floor', 'MLP25', 'poly3', 'NN-case', 'MLP25-floor', 'poly3-floor')}
    for _ in range(2000):
        ix = rng.choice(cases, len(cases)); m_ = {n: np.concatenate([err[n][pts[k] & match] for k in ix]).mean() for n in err}
        for n in err: bs[n].append(m_[n])
        bs['MLP25-floor'].append(m_['MLP25'] - m_['floor']); bs['poly3-floor'].append(m_['poly3'] - m_['floor'])
    for n, v in bs.items(): print(f'{fam} bootstrap 95% {n:12s} {np.mean(v):+.2f} [{np.percentile(v, 2.5):+.2f}, {np.percentile(v, 97.5):+.2f}]')
    print(f'{fam} san khop trung vi/p90 {np.median(e0):.2f}/{np.percentile(e0, 90):.2f}; NN-case khop san mean|dz| {err["NN-case"][match].mean():.2f}')
