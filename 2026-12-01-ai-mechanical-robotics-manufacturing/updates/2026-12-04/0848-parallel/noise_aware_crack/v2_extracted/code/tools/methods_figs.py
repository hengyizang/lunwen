"""Hinh minh hoa muc 2 (Methods) cua bai A+B -> plots_export/meth_fig{1..5}.png
1 mo hinh + ho A/B (tham so, bien); 2 giao thuc nhan z(x) va footprint; 3 hoi tu luoi h 0.5/0.25/0.125; 4 ban lap dich nua o; 5 so do quy trinh train + tieu chi kep.
usage: python tools/methods_figs.py   (corr2d/, env microgen)"""
import numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle, FancyBboxPatch, FancyArrowPatch
plt.rcParams.update({'font.size': 10, 'axes.linewidth': .6, 'figure.dpi': 150, 'font.family': 'Palatino Linotype', 'mathtext.fontset': 'custom', 'mathtext.rm': 'Palatino Linotype', 'mathtext.it': 'Palatino Linotype:italic', 'mathtext.bf': 'Palatino Linotype:bold'})   # R1: phong Palatino nhu than bai MDPI, chu x1.25, khung x0.85
X = np.linspace(4, 96, 25); CB, CO, CR = '#4C78A8', '#E0833A', '#C0392B'
def dk(nm): return np.load(f'Results/{nm}.npz')['dk']
def zx(d):
    n = d.shape[0]; hh = 100 / n; i0 = int(50 / hh); m = d > .5; k = np.nonzero(m[i0 - 1:i0 + 1].any(0))[0]
    if len(k) == 0: return None
    z = np.full(25, np.nan); zp0 = (k.mean() + .5) * hh
    for idx in (range(12, 25), range(12, -1, -1)):
        zp = zp0
        for j in idx:
            k = np.nonzero(m[min(int(X[j] / hh), n - 1)])[0]
            if len(k) == 0: continue
            runs = np.split(k, np.nonzero(np.diff(k) > 1)[0] + 1); c = np.array([(g.mean() + .5) * hh for g in runs]); zp = z[j] = c[np.argmin(np.abs(c - zp))]
    return z
def row(F, nm): d = pd.read_csv(f'Results/dataset_{F}_h025.csv'); return d[d.name == nm].iloc[0]
def bars(r, F):
    zb = 100 - r.c_top - r.D / 2; dz = r.dz if F == 'B' else 0
    return [(50 - r.s / 2, zb, r.D), (50 + r.s / 2, zb - dz, r.D)]
def box(a): a.set_xlim(0, 100); a.set_ylim(0, 100); a.set_aspect('equal'); a.set_xticks([0, 50, 100]); a.set_yticks([0, 50, 100])
def dim(a, p, q, txt, off=(0, 0)):
    a.add_patch(FancyArrowPatch(p, q, arrowstyle='<->', mutation_scale=6, lw=.7, color='k')); a.text((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], txt, fontsize=8.8, ha='center', va='center', bbox=dict(fc='w', ec='none', pad=.5))
# ---------- Fig 1: model and layouts
fig, ax = plt.subplots(1, 2, figsize=(6.12, 3.15))
for a, F, nm in zip(ax, 'AB', ('DA_020', 'DB_020')):
    r = row(F, nm); bs = bars(r, F); a.add_patch(Rectangle((0, 0), 100, 100, fc='#F2F2F2', ec='k', lw=.8))
    if F == 'A':
        a.add_patch(Rectangle((0, 0), 50, 100, fc='#D9D9D9', ec='none', alpha=.7)); a.axvline(50, color='k', ls='--', lw=.7)
        a.text(25, 16, 'not modelled\n(mirror image)', ha='center', fontsize=8.8); a.text(75, 16, 'modelled half\n$u_x$ = 0 on axis', ha='center', fontsize=8.8)
    for cx, cz, D in bs:
        a.add_patch(Circle((cx, cz), D / 2, fc='w', ec='k', lw=.8))
        for t in np.linspace(0, 2 * np.pi, 8, endpoint=False):
            a.add_patch(FancyArrowPatch((cx + D / 2 * np.cos(t), cz + D / 2 * np.sin(t)), (cx + (D / 2 + 5) * np.cos(t), cz + (D / 2 + 5) * np.sin(t)), arrowstyle='-|>', mutation_scale=5, lw=.6, color=CR))
    (x1, z1, D), (x2, z2, _) = bs; zl = min(z1, z2) - D / 2 - 8
    dim(a, (x1 - D / 2 - 7, 100), (x1 - D / 2 - 7, z1 + D / 2), '$c_{top}$')
    dim(a, (x1, zl), (x2, zl), 's', (0, 3.5)); dim(a, (x1 - D / 2, z1), (x1 + D / 2, z1), 'D', (0, 3.5))
    if F == 'B': dim(a, (x2 + D / 2 + 5, z1), (x2 + D / 2 + 5, z2), 'dz', (4.5, 0))
    a.plot([0], [0], marker='^', ms=7, color='k', clip_on=False); a.plot([100], [0], marker='o', ms=6, mfc='w', mec='k', clip_on=False)
    a.text(4, 3, 'fixed (x, z)', fontsize=8.1); a.text(96, 3, 'fixed z', fontsize=8.1, ha='right')
    box(a); a.set_title(f'Family {F}', fontsize=10); a.set_xlabel('x (mm)')
ax[0].set_ylabel('z (mm)'); plt.tight_layout(); plt.savefig('plots_export/meth_fig1.png', dpi=300); plt.close()
# ---------- Fig 2: label protocol
fig, ax = plt.subplots(1, 2, figsize=(6.12, 3.06))
for a, F, nm, ttl in ((ax[0], 'A', 'DA_020', 'crack inside the section'), (ax[1], 'A', 'DA_060', 'crack reaching the top face')):
    r = row(F, nm); Z = r[[f'z{j:02d}' for j in range(25)]].values.astype(float); a.imshow(dk('H' + nm[1:]).T, origin='lower', extent=[0, 100, 0, 100], cmap='Greys', vmin=0, vmax=1)
    for cx, cz, D in bars(r, F): a.add_patch(Circle((cx, cz), D / 2, fc='C1', ec='k', lw=.4))
    for x in X: a.axvline(x, color='C0', lw=.3, alpha=.5)
    a.axvspan(0, 12, color='k', alpha=.18, lw=0); a.axvspan(88, 100, color='k', alpha=.18, lw=0)
    fp = (X >= 12) & (X <= 88) & ~(np.abs(np.abs(X - 50) - r.s / 2) < r.D / 2 + 1.5) & (Z < 99.9) & ~np.isnan(Z)
    a.plot(X[fp], Z[fp], 'o', ms=3.2, color=CR, label='footprint (evaluated)'); o = ~fp & ~np.isnan(Z)
    a.plot(X[o], Z[o], 'o', ms=3.2, mfc='w', mec=CR, mew=.7, label='labelled, excluded')
    a.set_title(f'{nm}, {ttl}', fontsize=10); box(a); a.set_xlabel('x (mm)')
ax[0].set_ylabel('z (mm)'); ax[0].legend(loc='lower left', fontsize=8.1, frameon=True, framealpha=.9)
ax[1].text(50, 3, 'grey bands: x < 12 mm and x > 88 mm', ha='center', fontsize=8.1, bbox=dict(fc='w', ec='none', pad=1))
plt.tight_layout(); plt.savefig('plots_export/meth_fig2.png', dpi=300); plt.close()
# ---------- Fig 3: mesh convergence on DA_100
fig, ax = plt.subplots(1, 2, figsize=(6.12, 2.72)); r = row('A', 'DA_100')
for nm, h, c in (('DA_100', 0.5, 'C0'), ('HA_100', 0.25, 'C1'), ('DQ_100', 0.125, 'C3')):
    d = dk(nm); n = d.shape[0]; xs = (np.arange(n) + .5) * 100 / n; ax[0].contour(xs, xs, d.T, levels=[.5], colors=c, linewidths=.9)
    ax[1].plot(X, zx(d), '-o', ms=2.5, lw=.8, color=c, label=f'h = {h:g} mm')
for cx, cz, D in bars(r, 'A'): ax[0].add_patch(Circle((cx, cz), D / 2, fc='#EEE', ec='k', lw=.5))
ax[0].set_xlim(0, 100); ax[0].set_ylim(40, 100); ax[0].set_aspect('equal'); ax[0].set_xlabel('x (mm)'); ax[0].set_ylabel('z (mm)'); ax[0].set_title('Contour d = 0.5, DA_100', fontsize=10)
ax[1].set_xlabel('x (mm)'); ax[1].set_ylabel('crack height z (mm)'); ax[1].legend(frameon=False, fontsize=8.8); ax[1].set_title('Label z(x)', fontsize=10)
plt.tight_layout(); plt.savefig('plots_export/meth_fig3.png', dpi=300); plt.close()
# ---------- Fig 4: perturbation floor
fig = plt.figure(figsize=(6.8, 2.7), layout='constrained'); g = fig.add_gridspec(1, 3, width_ratios=[1, 1.35, 1.2]); a0, a1, a2 = (fig.add_subplot(g[0, i]) for i in range(3))
h = .25; R = 9.0; cx, cz = 28.0, 70.0; ang = np.deg2rad(40); px, pz = cx + R * np.cos(ang), cz + R * np.sin(ang); w = 2.0
ex = np.arange(np.floor((px - w) / h) * h, px + w, h); ez = np.arange(np.floor((pz - w) / h) * h, pz + w, h)
for x0 in ex:
    for z0 in ez:
        if (x0 + h / 2 - cx) ** 2 + (z0 + h / 2 - cz) ** 2 < R ** 2: a0.add_patch(Rectangle((x0, z0), h, h, fc=CB, ec='none', alpha=.55))
        if (x0 + h / 2 - cx - .125) ** 2 + (z0 + h / 2 - cz) ** 2 < R ** 2: a0.add_patch(Rectangle((x0, z0), h, h, fc='none', ec=CO, lw=.6))
t = np.linspace(0, 2 * np.pi, 400); a0.plot(cx + R * np.cos(t), cz + R * np.sin(t), 'k-', lw=.5); a0.plot(cx + .125 + R * np.cos(t), cz + R * np.sin(t), color=CO, lw=.5, ls='--')
a0.set_xlim(px - w, px + w); a0.set_ylim(pz - w, pz + w); a0.set_aspect('equal'); a0.set_title('Rim voids', fontsize=10); a0.set_xlabel('x (mm)'); a0.set_ylabel('z (mm)')

i = '000'; r = row('A', 'DA_' + i); do, ds = dk('HA_' + i), dk('HS_' + i); n = do.shape[0]; xs = (np.arange(n) + .5) * 100 / n
a1.contour(xs, xs, do.T, levels=[.5], colors=CB, linewidths=1); a1.contour(xs, xs, ds.T, levels=[.5], colors=CO, linewidths=1, linestyles='--')
for bx_, bz, D in bars(r, 'A'): a1.add_patch(Circle((bx_, bz), D / 2, fc='#EEE', ec='k', lw=.5))
a1.set_xlim(0, 100); a1.set_ylim(40, 100); a1.set_aspect('equal'); a1.set_title('Contours d = 0.5', fontsize=10); a1.set_xlabel('x (mm)')
zo, zs = zx(do), zx(ds); a2.plot(X, zo, '-o', ms=2.5, lw=.8, color=CB, label='original'); a2.plot(X, zs, '--s', ms=2.5, lw=.8, color=CO, label='shifted')
a2.fill_between(X, zo, zs, color='grey', alpha=.35, lw=0, label='difference'); a2.set_xlabel('x (mm)'); a2.set_ylabel('z (mm)'); a2.legend(frameon=False, fontsize=8.1); a2.set_title('Labels z(x)', fontsize=10)
plt.savefig('plots_export/meth_fig4.png', dpi=300); plt.close()
# ---------- Fig 5: MLP (a) and ANN coupled with the dual criterion (b), after Nguyen et al. 2024 fig. 2
fig, a = plt.subplots(figsize=(7.2, 3.7)); a.set_xlim(0, 152); a.set_ylim(0, 78); a.set_aspect('equal'); a.axis('off')
def ar(p, q, c='k', lw=.9): a.add_patch(FancyArrowPatch(p, q, arrowstyle='-|>', mutation_scale=8, lw=lw, color=c))
def bx(x, y, wd, ht, txt, fc='#EAF1F8', ec=CB, fs=8.1, tc='k', lw=.8, wt='normal'):
    a.add_patch(FancyBboxPatch((x, y), wd, ht, boxstyle='round,pad=0.3,rounding_size=1.2', fc=fc, ec=ec, lw=lw)); a.text(x + wd / 2, y + ht / 2, txt, ha='center', va='center', fontsize=fs, color=tc, weight=wt)
def nd(x, y, r, fc, ec, t='$\\Sigma$'):
    a.add_patch(Circle((x, y), r, fc=fc, ec=ec, lw=.8)); a.text(x, y, t, ha='center', va='center', fontsize=6.9)
# (a) neuron level
xi, x1, x2, xo = 8, 27, 45, 59
ys = [66, 56, 46, 36]
for x, col, n in ((xi, '#EAF1F8', 4), (x1, '#FBEFE3', 4), (x2, '#FBEFE3', 4)):
    for k, y in enumerate(ys):
        if k == 2: a.text(x, y, '$\\vdots$', ha='center', va='center', fontsize=10); continue
        nd(x, y, 3, col, CB if x == xi else CO, '' if x == xi else '$\\Sigma$')
for y in (66, 56, 36):
    for y2 in (66, 56, 36): a.plot([xi + 3, x1 - 3], [y, y2], color='#BBB', lw=.35, zorder=0); a.plot([x1 + 3, x2 - 3], [y, y2], color='#BBB', lw=.35, zorder=0)
for y in (66, 56, 36): a.plot([x2 + 3, xo - 3.5], [y, 51], color='#BBB', lw=.35, zorder=0)
nd(xo, 51, 3.5, '#E8F4EA', '#3A8F4B', 'z')
a.text(xi, 75, 'Input', ha='center', fontsize=8.8); a.text(xi, 28, 'D, $c_{top}$, s, x'+'\n'+'(dz, family B)', ha='center', va='top', fontsize=7.2)
a.text((x1 + x2) / 2, 75, 'Hidden layers', ha='center', fontsize=8.8); a.text((x1 + x2) / 2, 28, '2 x 25 neurons'+'\n'+'ReLU, Adam', ha='center', va='top', fontsize=7.2)
a.text(xo, 75, 'Output', ha='center', fontsize=8.8); a.text(xo, 28, 'crack height'+'\n'+'z (mm)', ha='center', va='top', fontsize=7.2)
a.text(32, 12, '(a)', ha='center', fontsize=10)
# (b) loop
a.add_patch(FancyBboxPatch((70, 49), 80, 27, boxstyle='round,pad=0.3,rounding_size=4', fc='none', ec=CB, lw=.9))
bx(72, 54, 27, 15, 'Phase-field data'+'\n'+'198 (A), 175 (B)'+'\n'+'cases, label z(x)', fc='#D9D9D9', ec='grey', fs=7.5)
bx(105, 54, 26, 15, 'Ensemble of 10 MLPs'+'\n'+'five-fold, grouped'+'\n'+'by case', fc='#FBEFE3', ec=CO, fs=7.5)
ar((99.5, 61.5), (104.5, 61.5), '#7B2D8E', 1.4); ar((131.5, 61.5), (135.3, 61.5), '#7B2D8E', 1.4)
a.add_patch(Circle((141, 61.5), 5.2, fc='white', ec=CR, lw=1)); a.text(141, 61.5, '$\\hat z$', ha='center', va='center', fontsize=10)
bx(100, 20, 48, 17, 'Criterion\nratio to the floor\n$\\rho$ = MAE / F $\\leq$ $\\tau$ ?', fc=CR, ec='#7B1E14', tc='white', fs=8.8, lw=1.2, wt='bold')
bx(72, 20, 20, 17, 'Perturbation\nfloor F (mm)', fc='#FBEFE3', ec=CO, fs=7.5); ar((92.4, 28.5), (99.6, 28.5), CO, 1.2)
ar((141, 56), (141, 37.6), '#7B2D8E', 1.4)
ar((112, 37.6), (112, 53.6), '#7B2D8E', 1.4); a.text(110.5, 45.5, 'No', ha='right', fontsize=8.8)
a.text(114, 45, 'larger network, or raise\n$\\tau$ by 0.1 if none is left', ha='left', va='center', fontsize=6.6, style='italic')
ar((124, 19.5), (124, 12.6), '#3A8F4B', 1.4); a.text(127, 16, 'Yes', fontsize=8.8)
bx(100, 1, 48, 11, 'Accepted surrogate'+'\n'+'report $\\rho$ with bootstrap interval', fc='#E8F4EA', ec='#3A8F4B', fs=7.9)
a.text(110, 8.8, '', fontsize=1.2)
a.text(110, -6, '(b)', ha='center', fontsize=10)
plt.savefig('plots_export/meth_fig5.png', dpi=300, bbox_inches='tight'); plt.close()
print('ok')
