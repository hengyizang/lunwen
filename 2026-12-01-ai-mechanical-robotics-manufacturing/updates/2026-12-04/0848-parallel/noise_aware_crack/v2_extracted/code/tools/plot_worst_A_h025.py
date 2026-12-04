"""Anh truong d (h=0.25, HA_*) cua cac ca Max(APE) lon nhat ho A, chong nhan z(x) va du doan MLP25 (trung binh 5 seed, CV 5-fold theo ca).
usage: python tools/plot_worst_A_h025.py [ten ca ...]   (corr2d/, env microgen) -> plots_export/worst_A_h025.png"""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25); cases = sys.argv[1:] or ['DA_177', 'DA_093', 'DA_199', 'DA_009', 'DA_165']
d = pd.read_csv('Results/dataset_A_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); F = np.c_[d[['D', 'c_top', 's']].values[r], X[c]]; y = Z[r, c]; g = r; p = np.zeros_like(y)
for s in range(5):
    for tr, te in GroupKFold(5).split(F, y, g): p[te] += make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(25, 25), learning_rate_init=.01, tol=1e-7, n_iter_no_change=50, max_iter=3000, random_state=s)).fit(F[tr], y[tr]).predict(F[te]) / 5
fig, ax = plt.subplots(1, len(cases), figsize=(3.2 * len(cases), 3.4))
for a, nm in zip(np.atleast_1d(ax), cases):
    k = d.index[d.name == nm][0]; m = g == k; dk = np.load(f'Results/H{nm[1:]}.npz')['dk']; row = d.loc[k]
    a.imshow(dk.T, origin='lower', extent=[0, 100, 0, 100], cmap='Greys', vmin=0, vmax=1)
    a.plot(X[c[m]], y[m], 'o', color='C0', ms=3, label='label'); a.plot(X[c[m]], p[m], 's--', color='C3', ms=3, label='MLP')
    ape = np.abs(p[m] - y[m]) / y[m] * 100; a.set_title(f'{nm} D{row.D:g} c{row.c_top:g} s{row.s:g}\nmax APE {ape.max():.0f}%', fontsize=8); a.set_xticks([]); a.set_yticks([])
np.atleast_1d(ax)[0].legend(fontsize=7, loc='lower left'); plt.tight_layout(); plt.savefig('plots_export/worst_A_h025.png', dpi=130)
