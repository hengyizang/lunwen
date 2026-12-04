"""Ensemble MLP 10 seed tren ho A, B hoac chung AB (A co dz=0) h=0.25 (CV 5-fold theo ca): tung seed (trung binh +- sd) va ensemble (trung binh du doan).
Bao cao: mean|dz| footprint, R2, Max(APE) moi diem, trung vi theo ca, vung giua hai thanh, nhanh ngoai; them mien ngoai dai chuyen kieu c_top/c_side 1.3-1.8.
usage: [NJ=so tien trinh song song theo seed] python tools/ensemble_A.py [A|B|AB] [lop an, mac dinh 100,100]   (corr2d/, env microgen) -> Results/_ens{F}_{HLx}.npy (vd _ensA_100x100.npy)"""
import os
for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[k] = '1'
import sys, numpy as np, pandas as pd
FAM = sys.argv[1] if len(sys.argv) > 1 else 'A'; HL = tuple(int(v) for v in (sys.argv[2] if len(sys.argv) > 2 else '100,100').split(','))
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import GroupKFold
X = np.linspace(4, 96, 25)
rd = lambda f: pd.read_csv(f'Results/dataset_{f}_h025.csv').assign(fam=f)
d = pd.concat([rd(f) for f in FAM], ignore_index=True).fillna({'dz': 0}) if FAM == 'AB' else rd(FAM); d = d[d.ok == 1].reset_index(drop=True); cols = ['D', 'c_top', 's'] + (['dz'] if 'B' in FAM else []); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); F = np.c_[d[cols].values[r], X[c]]; y = Z[r, c]; g = r
sp, D = d.s.values[r], d.D.values[r]; u = np.abs(X[c] - 50); inner = u < sp / 2 - D / 2 - 1.5; outer = u > sp / 2 + D / 2 + 1.5
fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(u - sp / 2) < D / 2 + 1.5) & (y < 99.9)
rat = (d.c_top / (50 - d.s / 2 - d.D / 2)).values[g]; band = (rat > 1.3) & (rat < 1.8)
def stats(p, sel=None):
    sel = np.ones_like(y, bool) if sel is None else sel; e = np.abs(p - y); ape = e / y * 100; f = fp & sel
    return [e[f].mean(), 1 - ((p - y)[f] ** 2).sum() / ((y[f] - y[f].mean()) ** 2).sum(), ape[sel].max(), pd.Series(ape[sel]).groupby(g[sel]).max().median(), ape[inner & sel].max(), e[outer & sel].mean()]
def run(s):
    p = np.zeros_like(y)
    for tr, te in GroupKFold(5).split(F, y, g): p[te] = make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=HL, learning_rate_init=.001, tol=1e-7, n_iter_no_change=50, max_iter=5000, random_state=s)).fit(F[tr], y[tr]).predict(F[te])
    print(f'seed {s}: ' + ' '.join(f'{v:.2f}' for v in stats(p)), flush=True); return p
if __name__ == '__main__':
    from joblib import Parallel, delayed; import os
    P = Parallel(n_jobs=int(os.environ.get('NJ', 1)))(delayed(run)(s) for s in range(10))
    P = np.array(P); np.save(f'Results/_ens{FAM}_{"x".join(map(str, HL))}.npy', P); hdr = 'mean|dz| R2 MaxAPE trungvi_ca giua_thanh_MaxAPE nhanh_ngoai_mean|dz|'
    fam = d.fam.values[g]
    for lab, sel in [('toan bo', None), ('ngoai dai 1.3-1.8', ~band)] + ([(f'chi ho {f}', fam == f) for f in 'AB'] if FAM == 'AB' else []):
        S = np.array([stats(p, sel) for p in P]); E = stats(P.mean(0), sel)
        print(f'== {lab} ({hdr})'); print('  tung seed: ' + ' | '.join(f'{m:.2f}+-{s:.2f}' for m, s in zip(S.mean(0), S.std(0, ddof=1)))); print('  ensemble : ' + ' | '.join(f'{v:.2f}' for v in E))
