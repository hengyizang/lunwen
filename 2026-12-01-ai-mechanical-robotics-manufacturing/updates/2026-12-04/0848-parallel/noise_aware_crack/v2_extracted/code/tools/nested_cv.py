"""Nested CV cho thang kien truc (tra loi phan bien 2, y 3): vong ngoai GroupKFold(5) theo ca (cung fold voi ensemble_A.py),
vong trong GroupKFold(5) tren tap huan luyen cua moi fold ngoai de chon kien truc theo thang dung sai rho (ensemble vong trong 5 seed de giam chi phi);
du doan test ngoai lay tu Results/_ens{F}_{kien truc}.npy (ensemble 10 seed, cung fold ngoai).
  python tools/nested_cv.py fit A|B     -> Results/_nested{F}.npy (du doan vong trong, 5 fold ngoai x 6 kien truc x 5 seed); NJ=so tien trinh
  python tools/nested_cv.py eval        -> chon kien truc tung fold ngoai bang rho vong trong, rho nested tren diem san, bootstrap theo ca
(corr2d/, env microgen) -> logs/nested_cv.out"""
import os
for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[k] = '1'
import sys, glob, numpy as np, pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25); ARCH = [(25, 25), (50, 50), (100, 100), (50, 50, 50), (100, 100, 100), (200, 200, 200)]; NS = 5
def load(FAM):
    d = pd.read_csv(f'Results/dataset_{FAM}_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); cols = ['D', 'c_top', 's'] + (['dz'] if FAM == 'B' else []); Z = d[[f'z{j:02d}' for j in range(25)]].values
    r, c = np.nonzero(~np.isnan(Z)); F = np.c_[d[cols].values[r], X[c]]; y = Z[r, c]; sp, D = d.s.values[r], d.D.values[r]
    fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5) & (y < 99.9)
    return d, F, y, r, c, fp
mk = lambda hl, s: make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=hl, learning_rate_init=.001, tol=1e-7, n_iter_no_change=50, max_iter=5000, random_state=s))
def job(F, y, g, tr, hl, s):   # du doan vong trong tren tr (theo fold trong)
    pin = np.zeros(len(tr))
    for a, b in GroupKFold(5).split(F[tr], y[tr], g[tr]): pin[b] = mk(hl, s).fit(F[tr][a], y[tr][a]).predict(F[tr][b])
    return pin
if __name__ == '__main__':
    if sys.argv[1] == 'fit':
        from joblib import Parallel, delayed
        FAM = sys.argv[2]; d, F, y, g, c, fp = load(FAM); folds = list(GroupKFold(5).split(F, y, g))
        tasks = [(o, ia, s) for o in range(5) for ia in range(len(ARCH)) for s in range(NS)]
        res = Parallel(n_jobs=int(os.environ.get('NJ', 6)), verbose=5)(delayed(job)(F, y, g, folds[o][0], ARCH[ia], s) for o, ia, s in tasks)
        IN = np.full((5, len(ARCH), NS, len(y)), np.nan, np.float32)
        for (o, ia, s), pin in zip(tasks, res): IN[o, ia, s, folds[o][0]] = pin
        np.save(f'Results/_nested{FAM}.npy', IN); print('saved', FAM)
    else:
        from revision_floor import floor_points
        for FAM in 'AB':
            d, F, y, g, c, fp = load(FAM); folds = list(GroupKFold(5).split(F, y, g)); IN = np.load(f'Results/_nested{FAM}.npy'); OUT = [np.load(f'Results/_ens{FAM}_{"x".join(map(str, a))}.npy').mean(0) for a in ARCH]; match, fl = floor_points(FAM, d, y, g, c, fp)
            pred = np.full(len(y), np.nan); print(f'== Ho {FAM}: {match.sum()} diem san, {len(np.unique(g[match]))} ca')
            for o, (tr, te) in enumerate(folds):
                m = match & np.isin(np.arange(len(y)), tr); rho = [np.abs(IN[o, ia].mean(0) - y)[m].mean() / fl[m].mean() for ia in range(len(ARCH))]
                tau = 1.0
                while not any(v <= tau + 1e-9 for v in rho): tau += .1
                ia = next(i for i, v in enumerate(rho) if v <= tau + 1e-9); pred[te] = OUT[ia][te]
                print(f'  fold ngoai {o}: rho vong trong ' + ' '.join(f'{v:.2f}' for v in rho) + f' ({len(np.unique(g[m]))} ca san) -> tau {tau:.1f}, chon {ARCH[ia]}')
            err = np.abs(pred - y); cs = np.unique(g[match]); rng = np.random.default_rng(0); br = []
            for _ in range(2000):
                ix = rng.choice(cs, len(cs)); br.append(np.concatenate([err[(g == k) & match] for k in ix]).mean() / np.concatenate([fl[(g == k) & match] for k in ix]).mean())
            print(f'  nested: MAE footprint {err[fp].mean():.2f} mm (khong nested (25,25): {np.abs(np.load(f"Results/_ens{FAM}_25x25.npy").mean(0) - y)[fp].mean():.2f}); tren diem san {err[match].mean():.2f}; rho nested {err[match].mean() / fl[match].mean():.2f} [{np.percentile(br, 2.5):.2f}, {np.percentile(br, 97.5):.2f}], can tren 1 phia {np.percentile(br, 95):.2f}')
