"""Baseline MLP (MLST 2024 format) on Results/dataset_A.csv: input (D, c_top, s, x_obs) -> z at x_obs; split by case.
Reports per-point APE (%), Max(APE) per test case, R2; split by c_top<19 (hard zone). usage: python tools/train_mlp_A.py [seed=0]"""
import sys, numpy as np, pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import r2_score
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
d = pd.read_csv('Results/dataset_A.csv'); d = d[d.ok == 1].reset_index(drop=True); X = np.linspace(4, 96, 25)
zc = [f'z{j:02d}' for j in range(25)]; rng = np.random.default_rng(seed); idx = rng.permutation(len(d)); nte = len(d) // 5; te, tr = idx[:nte], idx[nte:]
def rows(ix): return np.array([[*d.loc[i, ['D', 'c_top', 's']], x] for i in ix for x in X]), d.loc[ix, zc].values.ravel()
OFF = len(sys.argv) > 2   # 2nd arg: predict z - zbar (bar centre height) instead of z
zb = lambda A: 100 - A[:, 1] - A[:, 0] / 2 if OFF else 0
(Xtr, ytr), (Xte, yte) = rows(tr), rows(te); sx = StandardScaler().fit(Xtr); ytr = ytr - zb(Xtr)
for hl in [(25, 25), (100, 100), (100, 100, 15), (200, 200)]:
    m = MLPRegressor(hidden_layer_sizes=hl, activation='relu', solver='adam', learning_rate_init=0.01, max_iter=3000, tol=1e-7, n_iter_no_change=50, random_state=seed).fit(sx.transform(Xtr), ytr)
    p = m.predict(sx.transform(Xte)) + zb(Xte); ape = np.abs(p - yte) / yte * 100; A = ape.reshape(len(te), 25); hard = d.loc[te, 'c_top'].values < 19
    print(f'{hl}: R2 {r2_score(yte, p):.4f} | APE mean {ape.mean():.2f}% | Max(APE) per case median {np.median(A.max(1)):.1f}% max {A.max():.1f}% | easy(c>=19) meanAPE {A[~hard].mean():.2f}% n={(~hard).sum()} | hard(c<19) meanAPE {A[hard].mean() if hard.any() else float("nan"):.2f}% n={hard.sum()}')
