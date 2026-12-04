"""Ho B: cac ca co sai so trung binh moi ca (footprint) > THR mm (mac dinh 2): ve z(x) nhan vs ensemble out-of-fold, va rho (MAE/san) khi loai cac ca do khoi danh gia (chua retrain).
usage: python tools/outliers_B.py [THR]   (corr2d/, env microgen; can Results/_ensB_100x100.npy) -> plots_export/outliers_B.png, logs/outliers_B.out"""
import sys, glob, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
THR = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0; X = np.linspace(4, 96, 25)
exec(open('tools/criterion_AB.py', encoding='utf-8').read().split("d = pd.read_csv")[0].split("FAM =")[0])  # imports only
src = open('tools/criterion_AB.py', encoding='utf-8').read(); zx_src = src[src.index('def zx'):src.index('d = pd.read_csv')]; exec(zx_src)
d = pd.read_csv('Results/dataset_B_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); y = Z[r, c]; g = r; sp, D = d.s.values[r], d.D.values[r]
fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5) & (y < 99.9)
E = np.load('Results/_ensB_100x100.npy').mean(0); err = np.abs(E - y)
pc = pd.Series(err[fp]).groupby(g[fp]).mean(); bad = pc.index[pc > THR].values
row = {n: i for i, n in enumerate(d['name'])}; match = np.zeros(len(y), bool); fl = np.full(len(y), np.nan)
for f in sorted(glob.glob('Results/HT_*.npz')):
    i = f[-7:-4]; nm = f'DB_{i}'; zr = zx(f'HT_{i}')
    if nm not in row or zr is None: continue
    s = np.nonzero((g == row[nm]) & fp)[0]; ok = ~np.isnan(zr[c[s]]); match[s[ok]] = True; fl[s[ok]] = np.abs(y[s[ok]] - zr[c[s[ok]]])
def rho(keep):
    m = match & keep; cs = np.unique(g[m]); rng = np.random.default_rng(0); pts = {k: g == k for k in cs}; br = []
    for _ in range(2000):
        ix = rng.choice(cs, len(cs)); br.append(np.concatenate([err[pts[k] & m] for k in ix]).mean() / np.concatenate([fl[pts[k] & m] for k in ix]).mean())
    return err[m].mean() / fl[m].mean(), np.percentile(br, 2.5), np.percentile(br, 97.5), len(cs), m.sum()
allk = np.ones(len(y), bool); keep = ~np.isin(g, bad)
out = [f'THR {THR} mm: {len(bad)} ca loai ({len(bad) / len(d) * 100:.1f}%): ' + ', '.join(d['name'][bad])]
rep = set(g[match]); out.append('trong do co cap lap: ' + ', '.join(d['name'][b] for b in bad if b in rep) + f' ({sum(b in rep for b in bad)}/{len(rep)} ca lap)')
out.append(f'MAE footprint: tat ca {err[fp].mean():.2f} mm, sau loai {err[fp & keep].mean():.2f} mm')
for lab, k in [('tat ca', allk), ('sau loai', keep)]:
    a, lo, hi, n, npt = rho(k); out.append(f'rho ({lab}): {a:.2f} [{lo:.2f}, {hi:.2f}], {n} ca lap, {npt} diem khop')
print('\n'.join(out)); open('logs/outliers_B.out', 'w', encoding='utf-8').write('\n'.join(out))
n = len(bad); cols = 4; rows = int(np.ceil(n / cols)); fig, ax = plt.subplots(rows, cols, figsize=(3.2 * cols, 2.4 * rows), sharex=True, squeeze=False)
for a, b in zip(ax.ravel(), bad):
    s = (g == b); a.plot(X[c[s]], y[s], 'o-', ms=3, c='k', label='label'); a.plot(X[c[s]], E[s], 's--', ms=3, c='tab:red', label='ensemble')
    a.axvspan(0, 12, color='0.9'); a.axvspan(88, 100, color='0.9'); a.set_title(f"{d['name'][b]}  D={d.D[b]:.1f} s={d.s[b]:.1f}  MAE {pc[b]:.1f}", fontsize=7); a.tick_params(labelsize=6)
for a in ax.ravel()[n:]: a.axis('off')
ax[0, 0].legend(fontsize=6); fig.supxlabel('x (mm)', fontsize=8); fig.supylabel('z (mm)', fontsize=8); fig.tight_layout(); fig.savefig('plots_export/outliers_B.png', dpi=200)
