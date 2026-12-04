"""Quet kich thuoc MLP tren ho A h=0.25 (CV 5-fold theo ca, 3 seed): mean|dz| footprint, Max(APE) moi diem, vung giua hai thanh va nhanh ngoai.
usage: python tools/arch_sweep_A.py   (corr2d/, env microgen) -> logs/arch_sweep_A.out"""
import numpy as np, pandas as pd
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25)
d = pd.read_csv('Results/dataset_A_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); F = np.c_[d[['D', 'c_top', 's']].values[r], X[c]]; y = Z[r, c]; g = r
sp, D = d.s.values[r], d.D.values[r]; u = np.abs(X[c] - 50); inner = u < sp / 2 - D / 2 - 1.5; outer = u > sp / 2 + D / 2 + 1.5
fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(u - sp / 2) < D / 2 + 1.5) & (y < 99.9)
for hl in [(25, 25), (50, 50), (100, 100), (50, 50, 50), (100, 100, 100), (200, 200, 200)]:
    R = []
    for s in range(3):
        p = np.zeros_like(y)
        for tr, te in GroupKFold(5).split(F, y, g): p[te] = make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=hl, learning_rate_init=.001 if len(hl) > 2 or hl[0] > 50 else .01, tol=1e-7, n_iter_no_change=50, max_iter=5000, random_state=s)).fit(F[tr], y[tr]).predict(F[te])
        e = np.abs(p - y); ape = e / y * 100
        R.append([e[fp].mean(), 1 - ((p - y)[fp] ** 2).sum() / ((y[fp] - y[fp].mean()) ** 2).sum(), ape.max(), pd.Series(ape).groupby(g).max().median(), ape[inner].max(), e[outer].mean()])
    R = np.array(R); m = R.mean(0)
    print(f'{str(hl):16s} footprint mean|dz| {m[0]:.2f} R2 {m[1]:.3f} | Max(APE) moi diem {m[2]:.1f}% ({R[:,2].min():.0f}-{R[:,2].max():.0f}) trung vi theo ca {m[3]:.1f}% | giua thanh Max(APE) {m[4]:.1f}% | nhanh ngoai mean|dz| {m[5]:.2f}', flush=True)
