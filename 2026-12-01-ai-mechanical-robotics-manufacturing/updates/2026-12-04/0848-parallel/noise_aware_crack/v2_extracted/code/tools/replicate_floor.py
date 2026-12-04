"""San nhieu truong d: so ban lap dich luoi (+0.25,+0.25 mm) R_<ca> (Results_t2) voi ca goc (D: Results; E: Results_t2).
D: mat thoat (4 mat, 'none' neu khong cham mat nao), tap mat giao nhau, Chamfer/Dice (50x50, dung sai 2.4 mm, ca co/khong vanh 4 mm), trong so theo quan the D (73% nearest-face dung / 27% sai).
E: chi Dice/Chamfer. Ve cap: plots_export/replicate_pairs_D.png"""
import glob, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import distance_transform_edt as edt
N = 50; hh = 2.0; c = (np.arange(N) + .5) * hh; EX, EZ = np.meshgrid(c, c, indexing='ij')
ld = lambda p: np.load(p)['dk'].reshape(N, 4, N, 4).mean((1, 3))
def fcount(d, k=2): b = d > .5; return np.array([b[:, -k:].sum(), b[:k, :].sum(), b[-k:, :].sum(), b[:, :k].sum()])
def prim(d): f = fcount(d); return int(f.argmax()) if f.any() else -1
def met(t, p, keep, tol=1.2):
    T, P = (t > .5) & keep, (p > .5) & keep
    if not T.any() or not P.any(): return np.nan, np.nan
    dT, dP = edt(~T) * hh, edt(~P) * hh; a, b = (dT[P] <= tol * hh).mean(), (dP[T] <= tol * hh).mean(); return 2 * a * b / (a + b + 1e-12), (dT[P].mean() + dP[T].mean()) / 2
def nearest(rb): x, z, D = rb[0]; return int(np.argmin([100 - z - D / 2, x - D / 2, 100 - x - D / 2, z - D / 2]))
alld = [(prim(ld(f)) == nearest(np.load(f)['rebars'])) for f in sorted(glob.glob('Results/VD_*.npz'))]; ph = float(np.mean(alld)); print(f'D quan the: nearest-face dung {ph:.2f} (n={len(alld)})')
rows, pairs = [], []
for f in sorted(glob.glob('Results_t2/R_V*.npz')):
    nm = os.path.basename(f)[2:-4]; orig = f'Results/{nm}.npz' if nm[1] == 'D' else f'Results_t2/{nm}.npz'
    if not os.path.exists(orig): continue
    a, b = ld(orig), ld(f); rb = np.load(orig)['rebars']; sd = np.min([np.hypot(EX - x, EZ - z) - D / 2 for x, z, D in rb], 0); fa, fb = prim(a), prim(b)
    hit = (fa == nearest(rb)) if nm[1] == 'D' else True; ov = bool(((fcount(a) > 0) & (fcount(b) > 0)).any())
    rows.append((nm[1], hit, fa == fb and fa >= 0, ov, *met(a, b, sd > -1), *met(a, b, sd > 4))); pairs.append((nm, a, b, rb, fa, fb))
r = np.array(rows, dtype=object); isD = r[:, 0] == 'D'
def line(lab, s):
    if not s.sum(): return
    x = r[s][:, 2:].astype(float); ag = x[:, 0] > 0
    print(f'{lab:24s} n={s.sum():2d} cung mat {x[:,0].mean():.2f} giao tap mat {x[:,1].mean():.2f} | toan: Dice {np.nanmean(x[:,2]):.3f} Ch {np.nanmean(x[:,3]):.2f} | bo vanh: Dice {np.nanmean(x[:,4]):.3f} Ch {np.nanmean(x[:,5]):.2f} | Ch(cap cung mat, bo vanh) {np.nanmean(x[ag,5]) if ag.any() else np.nan:.2f}')
line('D replicate (mau)', isD); line('D nearest-face dung', isD & r[:, 1].astype(bool)); line('D nearest-face sai', isD & ~r[:, 1].astype(bool))
h, m = isD & r[:, 1].astype(bool), isD & ~r[:, 1].astype(bool)
if h.sum() and m.sum():
    x = r[:, 2:].astype(float); w = lambda col: ph * np.nanmean(x[h, col]) + (1 - ph) * np.nanmean(x[m, col])
    print(f'D TRONG SO QUAN THE: cung mat {w(0):.2f} giao {w(1):.2f} | toan Dice {w(2):.3f} Ch {w(3):.2f} | bo vanh Dice {w(4):.3f} Ch {w(5):.2f}')
line('E replicate', ~isD)
dis = [p for p, rr in zip(pairs, rows) if rr[0] == 'D' and not rr[2]][:8]; agr = [p for p, rr in zip(pairs, rows) if rr[0] == 'D' and rr[2]][:4]; sel = dis + agr
if sel:
    fig, ax = plt.subplots(2, len(sel), figsize=(2.2 * len(sel), 5))
    for k, (nm, a, b, rb, fa, fb) in enumerate(sel):
        for i, (f, t) in enumerate([(a, 'goc'), (b, 'dich')]):
            q = ax[i, k]; q.imshow(f.T, origin='lower', extent=[0, 100, 0, 100], vmin=0, vmax=1, cmap='magma'); x, z, D = rb[0]; q.add_patch(plt.Circle((x, z), D / 2, fill=False, color='c')); q.set_xticks([]); q.set_yticks([]); q.set_title(f'{nm[3:]} {t} f={fa if i == 0 else fb}' + (' *' if k < len(dis) else ''), fontsize=7)
    plt.tight_layout(); plt.savefig('plots_export/replicate_pairs_D.png', dpi=90); print('saved plot (8 khac mat dau, 4 cung mat sau; f: 0 top 1 left 2 right 3 bottom -1 none)')
