"""Hinh cho bai A+B (h=0.25; Results/dataset_{A,B}_h025.csv, Results/_ens{F}_100x100.npy, HA_/HB_ va ban lap HS_/HT_) -> plots_export/paper_fig{1..4}.png
Fig1 hinh hoc va truong d (A, B) kem z(x); Fig2 san nhieu (ban goc vs ban lap); Fig3 parity + ECDF sai so so voi san; Fig4 cac ca xau nhat (mm).
usage: python tools/paper_figs.py   (corr2d/, env microgen)"""
import glob, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle
plt.rcParams.update({'font.size': 10, 'axes.linewidth': .6, 'figure.dpi': 150, 'font.family': 'Palatino Linotype', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Palatino Linotype', 'mathtext.it': 'Palatino Linotype:italic', 'mathtext.bf': 'Palatino Linotype:bold'})   # R1: phong Palatino nhu than bai MDPI, chu x1.25, khung x0.85
X = np.linspace(4, 96, 25); COL = {'A': 'C0', 'B': 'C3'}
def zx(nm):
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
def load(F):
    d = pd.read_csv(f'Results/dataset_{F}_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
    r, c = np.nonzero(~np.isnan(Z)); y = Z[r, c]; sp, D = d.s.values[r], d.D.values[r]
    fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5) & (y < 99.9)
    E = np.load(f'Results/_ens{F}_25x25.npy').mean(0); assert len(E) == len(y)
    return d, Z, r, c, y, fp, E
def floor(F, d, Z, fp, r, c):
    pre = 'HS' if F == 'A' else 'HT'; row = {n: i for i, n in enumerate(d['name'])}; o, p = [], []
    for f in sorted(glob.glob(f'Results/{pre}_*.npz')):
        i = f[-7:-4]; nm = f'D{F}_{i}'; zr = zx(f'{pre}_{i}')
        if nm not in row or zr is None: continue
        for j in range(25):
            if not np.isnan(Z[row[nm], j]) and not np.isnan(zr[j]):
                k = np.nonzero((r == row[nm]) & (c == j))[0][0]
                if fp[k]: o.append(Z[row[nm], j]); p.append(zr[j])
    return np.array(o), np.array(p)
def field(F, nm):
    return np.load(f'Results/H{F}_{nm[-3:]}.npz')['dk']
def draw(a, F, row, title=None):
    dk = field(F, row['name']); a.imshow(dk.T, origin='lower', extent=[0, 100, 0, 100], cmap='Greys', vmin=0, vmax=1)
    s, D, ct = row.s, row.D, row.c_top; zb = 100 - ct - D / 2; dz = row.dz if F == 'B' else 0
    for cx, cz in ((50 - s / 2, zb), (50 + s / 2, zb - dz)): a.add_patch(Circle((cx, cz), D / 2, fc='C1', ec='k', lw=.4))
    z = row[[f'z{j:02d}' for j in range(25)]].values.astype(float); a.plot(X, z, '.', color='C3', ms=3); a.set_xlim(0, 100); a.set_ylim(0, 100); a.set_aspect('equal')
    a.set_title(title or f"{row['name']}  D {D:g}, c_top {ct:g}, s {s:g}" + (f', dz {dz:g}' if F == 'B' else ''), fontsize=8.8)
    a.set_xticks([0, 50, 100]); a.set_yticks([0, 50, 100])
DD = {F: load(F) for F in 'AB'}
# Fig 1
fig, ax = plt.subplots(2, 3, figsize=(6.12, 4.17))
for i, F in enumerate('AB'):
    d = DD[F][0]
    for j, q in enumerate((.15, .5, .85)):
        k = int(np.argsort(d.c_top.values)[int(q * (len(d) - 1))]); draw(ax[i, j], F, d.iloc[k])
for a in ax[:, 0]: a.set_ylabel('z (mm)')
for a in ax[1]: a.set_xlabel('x (mm)')
plt.tight_layout(); plt.savefig('plots_export/paper_fig1.png', dpi=300); plt.close()
# Fig 2 floor
fig, ax = plt.subplots(1, 2, figsize=(4.76, 2.38)); FL = {}
for a, F in zip(ax, 'AB'):
    d, Z, r, c, y, fp, E = DD[F]; o, p = floor(F, d, Z, fp, r, c); FL[F] = np.abs(o - p)
    a.plot([0, 100], [0, 100], 'k-', lw=.5); a.plot(o, p, 'o', ms=2.5, color=COL[F], alpha=.7); a.set_xlabel('z, original grid (mm)'); a.set_ylabel('z, shifted grid (mm)'); a.set_aspect('equal'); a.set_title(f'Family {F}, n = {len(o)}', fontsize=10)
plt.tight_layout(); plt.savefig('plots_export/paper_fig2.png', dpi=300); plt.close()
# Fig 3 parity + ECDF
fig, ax = plt.subplots(2, 2, figsize=(4.76, 4.42))
for i, F in enumerate('AB'):
    d, Z, r, c, y, fp, E = DD[F]; a = ax[0, i]; a.plot([0, 100], [0, 100], 'k-', lw=.5); a.plot(y[fp], E[fp], '.', ms=3, color=COL[F], alpha=.5); a.set_aspect('equal')
    a.set_xlabel('z, FEM (mm)'); a.set_ylabel('z, ensemble (mm)'); a.set_title(f'Family {F}', fontsize=10)
    e = np.sort(np.abs(E - y)[fp]); b = ax[1, i]; b.step(e, np.arange(1, len(e) + 1) / len(e), color=COL[F], label='ensemble'); f = np.sort(FL[F]); b.step(f, np.arange(1, len(f) + 1) / len(f), color='k', ls='--', label='perturbation floor')
    b.set_xlim(0, 8); b.set_xlabel('absolute error (mm)'); b.set_ylabel('cumulative share'); b.legend(frameon=False)
plt.tight_layout(); plt.savefig('plots_export/paper_fig3.png', dpi=300); plt.close()
# Fig 4 worst cases (max |dz| trong footprint), 3 moi ho
fig, ax = plt.subplots(2, 3, figsize=(6.12, 4.25))
for i, F in enumerate('AB'):
    d, Z, r, c, y, fp, E = DD[F]; w = pd.Series(np.abs(E - y)[fp]).groupby(r[fp]).max().sort_values(ascending=False).index[:3]
    for j, k in enumerate(w):
        a = ax[i, j]; draw(a, F, d.iloc[k], title=f"{d.name[k]}  D {d.D[k]:g}, c_top {d.c_top[k]:g}, s {d.s[k]:g}" + (f', dz {d.dz[k]:g}' if F == 'B' else '')); m = r == k
        a.plot(X[c[m]], E[m], 'x', color='C2', ms=3); a.text(2, 3, f'max error {np.abs(E - y)[m & fp].max():.1f} mm', fontsize=8.8, color='C2', bbox=dict(fc='w', ec='none', pad=1))
plt.tight_layout(); plt.savefig('plots_export/paper_fig4.png', dpi=300); plt.close()
for F in 'AB': print(F, 'floor n', len(FL[F]), 'mean %.2f' % FL[F].mean())
