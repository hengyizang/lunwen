"""Tieu chi kep (APE kieu MLST + sai so mm so voi san nhieu ban lap) cho ensemble MLP da luu (tools/ensemble_A.py), ho A hoac B, h=0.25.
In: san khop (HS_/HT_), tung seed va ensemble (mean|dz|, RMSE, R2), ensemble - san tren diem khop (bootstrap 2000 theo ca san), ti so MAE/san,
MAPE, Max(APE) eq.9 (max moi diem) va theo ca (trung vi, p90, ti le ca <5%, <10%), sai so lon nhat mm theo ca, ti le diem |dz|<=1, 2 mm.
usage: python tools/criterion_AB.py [A|B] [lop an, mac dinh 100,100]   (corr2d/, env microgen; can Results/_ens{F}_{HLx}.npy) -> logs/criterion_{F}.out"""
import sys, glob, numpy as np, pandas as pd
FAM = sys.argv[1] if len(sys.argv) > 1 else 'A'; HLx = (sys.argv[2] if len(sys.argv) > 2 else '100,100').replace(',', 'x')
X = np.linspace(4, 96, 25)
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
d = pd.read_csv(f'Results/dataset_{FAM}_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[[f'z{j:02d}' for j in range(25)]].values
r, c = np.nonzero(~np.isnan(Z)); y = Z[r, c]; g = r; sp, D = d.s.values[r], d.D.values[r]
fp = (X[c] >= 12) & (X[c] <= 88) & ~(np.abs(np.abs(X[c] - 50) - sp / 2) < D / 2 + 1.5) & (y < 99.9)
P = np.load(f'Results/_ens{FAM}_{HLx}.npy'); assert P.shape[1] == len(y), (P.shape, len(y)); E = P.mean(0)
row = {n: i for i, n in enumerate(d['name'])}; match = np.zeros(len(y), bool); fl = np.full(len(y), np.nan); pre = 'HS' if FAM == 'A' else 'HT'
for f in sorted(glob.glob(f'Results/{pre}_*.npz')):
    i = f[-7:-4]; nm = f'D{FAM}_{i}'; zr = zx(f'{pre}_{i}')
    if nm not in row or zr is None: continue
    s = np.nonzero((g == row[nm]) & fp)[0]; ok = ~np.isnan(zr[c[s]]); match[s[ok]] = True; fl[s[ok]] = np.abs(y[s[ok]] - zr[c[s[ok]]])
e0 = fl[match]; print(f'== Familia {FAM}, MLP{HLx}: {len(d)} ca, {len(y)} diem, {fp.sum()} diem footprint')
print(f'San (ban lap, {match.sum()} diem khop, {len(np.unique(g[match]))} ca): mean|dz| {e0.mean():.2f} mm, trung vi {np.median(e0):.2f}, p90 {np.percentile(e0, 90):.2f}, RMSE {np.sqrt((e0**2).mean()):.2f}')
mae = lambda p, sel: np.abs(p - y)[sel].mean(); r2 = lambda p, sel: 1 - ((p - y)[sel] ** 2).sum() / ((y[sel] - y[sel].mean()) ** 2).sum(); rm = lambda p, sel: np.sqrt(((p - y)[sel] ** 2).mean())
sd = np.array([[mae(p, fp), rm(p, fp), r2(p, fp), mae(p, match)] for p in P])
print(f'Tung seed (n={len(P)}) footprint: mean|dz| {sd[:,0].mean():.2f} +- {sd[:,0].std(ddof=1):.2f}, RMSE {sd[:,1].mean():.2f} +- {sd[:,1].std(ddof=1):.2f}, R2 {sd[:,2].mean():.3f} +- {sd[:,2].std(ddof=1):.3f}; tren diem san mean|dz| {sd[:,3].mean():.2f} +- {sd[:,3].std(ddof=1):.2f}')
print(f'Ensemble footprint: mean|dz| {mae(E, fp):.2f} mm, RMSE {rm(E, fp):.2f}, R2 {r2(E, fp):.3f}; tren diem san {mae(E, match):.2f} mm; ti so MAE/san (diem san) {mae(E, match) / e0.mean():.2f}; ti so tung seed {sd[:,3].mean() / e0.mean():.2f}')
cs = np.unique(g[match]); rng = np.random.default_rng(0); pts = {k: g == k for k in cs}; err = np.abs(E - y); bd = []; br = []
for _ in range(2000):
    ix = rng.choice(cs, len(cs)); m_ = np.concatenate([err[pts[k] & match] for k in ix]).mean(); f_ = np.concatenate([fl[pts[k] & match] for k in ix]).mean(); bd.append(m_ - f_); br.append(m_ / f_)
print(f'Bootstrap 95% theo ca san: ensemble - san {np.mean(bd):+.2f} [{np.percentile(bd, 2.5):+.2f}, {np.percentile(bd, 97.5):+.2f}] mm; ti so {np.mean(br):.2f} [{np.percentile(br, 2.5):.2f}, {np.percentile(br, 97.5):.2f}]')
ape = lambda p: np.abs(p - y) / y * 100
for lab, p in [('ensemble', E), ('seed0', P[0])]:
    a = ape(p); pc = pd.Series(a).groupby(g).max(); pm = pd.Series(np.abs(p - y)[fp]).groupby(g[fp]).max()
    print(f'{lab} APE: MAPE footprint {a[fp].mean():.2f}%, MAPE moi diem {a.mean():.2f}%; Max(APE) eq.9 (max moi diem) {a.max():.1f}% tai {d["name"][g[np.argmax(a)]]} x={X[c[np.argmax(a)]]:.0f} nhan {y[np.argmax(a)]:.1f}; theo ca trung vi {pc.median():.2f}%, p90 {pc.quantile(.9):.1f}%, ti le ca <5% {np.mean(pc < 5) * 100:.0f}%, <10% {np.mean(pc < 10) * 100:.0f}%; max |dz| theo ca (footprint) trung vi {pm.median():.2f} mm, p90 {pm.quantile(.9):.2f} mm')
a = ape(E); a_fp = a[fp]; print(f'Ensemble: ti le diem footprint |dz|<=1 mm {np.mean(np.abs(E - y)[fp] <= 1) * 100:.0f}%, <=2 mm {np.mean(np.abs(E - y)[fp] <= 2) * 100:.0f}%, <=5 mm {np.mean(np.abs(E - y)[fp] <= 5) * 100:.0f}%; Max(APE) loai y<10 mm: {a[y >= 10].max():.1f}%; so diem y<10 mm: {(y < 10).sum()} ({len(np.unique(g[y < 10]))} ca)')
