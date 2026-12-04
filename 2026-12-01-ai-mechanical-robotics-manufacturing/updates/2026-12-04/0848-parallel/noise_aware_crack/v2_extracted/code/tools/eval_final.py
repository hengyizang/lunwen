"""Bang cuoi: U-Net CV (Results/_unet_cv_flip1.npy) vs NN, quy tac doan thang (min-cover va moi-loi), san replicate; che vanh 4 mm; theo ho D/E2/E3/E4 va tren 40 D + 10 E replicate.
Chay sau tools/unet_label_test.py 1 300 2."""
import glob, numpy as np
from scipy.ndimage import distance_transform_edt as edt
N = 50; hh = 2.; c = (np.arange(N) + .5) * hh; EX, EZ = np.meshgrid(c, c, indexing='ij')
names = [str(n) for n in np.load('Results/_unet_cv_names.npy')]; R = np.load('Results/_unet_cv_flip1.npy')
P = lambda n: f'Results/{n}.npz' if n[:2] == 'VD' else f'Results_t2/{n}.npz'
ld = lambda p: np.load(p)['dk'].reshape(N, 4, N, 4).mean((1, 3)); Y = np.array([ld(P(n)) for n in names]); RB = [np.load(P(n))['rebars'] for n in names]
SD = lambda rb: np.min([np.hypot(EX - x, EZ - z) - D / 2 for x, z, D in rb], 0)
def met(t, p, keep, tol=1.2):
    T, Q = (t > .5) & keep, (p > .5) & keep
    if not T.any() or not Q.any(): return np.nan, np.nan
    dT, dQ = edt(~T) * hh, edt(~Q) * hh; a, b = (dT[Q] <= tol * hh).mean(), (dQ[T] <= tol * hh).mean(); return 2 * a * b / (a + b + 1e-12), (dT[Q].mean() + dQ[T].mean()) / 2
def covers(b): x, z, D = b; return np.array([100 - z - D / 2, x - D / 2, 100 - x - D / 2, z - D / 2])
def seg(bars):   # nut thang tu tam loi vuong goc toi mat gan nhat
    m = np.zeros((N, N))
    for b in bars:
        x, z, D = b; k = int(covers(b).argmin()); e = [(x, 100), (0, z), (100, z), (x, 0)][k]
        for s in np.linspace(0, 1, 400): px, pz = x + s * (e[0] - x), z + s * (e[1] - z); m[min(int(px // hh), N - 1), min(int(pz // hh), N - 1)] = 1
    return m
rule_min = np.array([seg([min(rb, key=lambda b: covers(b).min())]) for rb in RB]); rule_all = np.array([seg(rb) for rb in RB])
def feats(rb):
    m = np.zeros((N, N)); Dm = np.zeros((N, N)); sd = np.full((N, N), 1e3); cv = np.zeros((4, N, N))
    for cx, cz, D in rb:
        r = np.hypot(EX - cx, EZ - cz) - D / 2; near = r < sd; sd = np.minimum(sd, r); ins = r < 0; m[ins] = 1; Dm[ins] = D / 25
        for k, v in enumerate(covers((cx, cz, D))): cv[k][near] = v / 50
    return np.concatenate([np.stack([m, Dm, np.clip(sd, -25, 50) / 50, EX / 100, EZ / 100]), cv]).ravel()
X = np.array([feats(rb) for rb in RB]); idx = np.random.default_rng(0).permutation(len(X)); NNp = np.zeros_like(Y)
for te in np.array_split(idx, 5):
    tr = np.setdiff1d(idx, te)
    for i in te: NNp[i] = Y[tr[np.argmin(((X[tr] - X[i]) ** 2).sum(1))]]
fam = np.array([n[:2] if n[:2] == 'VD' else f'E{len(rb)}' for n, rb in zip(names, RB)]); keeps = [SD(rb) > 4 for rb in RB]
def tab(sel, lab):
    out = f'{lab:12s} n={sel.sum():3d} |'
    for nm, A in [('UNet', R), ('NN', NNp), ('ruleMin', rule_min), ('ruleAll', rule_all)]:
        m = np.array([met(Y[i], A[i], keeps[i]) for i in np.where(sel)[0]]); out += f' {nm} Dice {np.nanmean(m[:,0]):.3f} Ch {np.nanmean(m[:,1]):.2f} |'
    print(out)
for f in ['VD', 'E2', 'E3', 'E4']: tab(fam == f, f)
tab(fam != 'VD', 'E all')
rep = np.array([(n in {p[p.rfind('R_') + 2:-4] for p in glob.glob('Results_t2/R_V*.npz')}) for n in names])
tab(rep & (fam == 'VD'), 'D replic'); tab(rep & (fam != 'VD'), 'E replic')
