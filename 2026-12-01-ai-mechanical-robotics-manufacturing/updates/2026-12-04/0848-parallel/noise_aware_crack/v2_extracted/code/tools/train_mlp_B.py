"""Baseline MLP family B: inputs (D, c_top, s, dz, x) -> z, long format so only points with a crack are samples (= masked loss). 5-fold CV by case.
usage: python tools/train_mlp_B.py [seed]   (from corr2d/, env microgen)"""
import sys, numpy as np, pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import GroupKFold
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 0
d = pd.read_csv('Results/dataset_B.csv'); X = np.linspace(4, 96, 25); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); F = np.c_[d[['D', 'c_top', 's', 'dz']].values[r], X[c]]; y = Z[r, c]; g = r
for hl in [(25, 25), (50, 50), (100, 100)]:
    p = np.zeros_like(y)
    for tr, te in GroupKFold(5).split(F, y, g):
        sc = StandardScaler().fit(F[tr]); m = MLPRegressor(hidden_layer_sizes=hl, max_iter=3000, random_state=seed).fit(sc.transform(F[tr]), y[tr]); p[te] = m.predict(sc.transform(F[te]))
    ape = np.abs(p - y) / y * 100; mx = pd.Series(ape).groupby(g).max()
    print(hl, f'R2 {1 - ((p - y) ** 2).sum() / ((y - y.mean()) ** 2).sum():.4f} APE mean {ape.mean():.2f}% | Max(APE)/ca median {mx.median():.1f}% p90 {mx.quantile(.9):.1f}% | RMSE {np.sqrt(((p - y) ** 2).mean()):.2f} mm | n={len(y)}')
