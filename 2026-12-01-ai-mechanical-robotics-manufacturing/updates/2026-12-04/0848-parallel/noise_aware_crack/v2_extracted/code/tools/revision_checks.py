"""Bang so lieu cho thu tra loi phan bien R1 (MDPI Eng), ho A va B, h=0.25. Moi muc tu bo qua neu thieu file.
 1 ti le diem bi che / footprint                     5 san nua o (20 cu, 20 moi, 40) va dich nguyen o FS_/FT_
 2 DB_062: APE lon nhat, Max(APE) tren footprint       6 rho + khoang 2 phia 95% + can tren 1 phia 95% (tuong duong)
 3 luoi h0.5 vs h0.25 toan bo du lieu (DA/HA, DB/HB)   7 h0.25 vs h0.125 (DQ_, QB_)
 4 do nhay hinh hoc tron cua ensemble voi dich 0.125   8 do nhay vat lieu MG_/ML_/MN_ so voi HA_
usage: python tools/revision_checks.py   (corr2d/, env microgen) -> logs/revision_checks.out"""
import os
for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS'): os.environ[k] = '1'
import glob, json, numpy as np, pandas as pd
X = np.linspace(4, 96, 25); ZC = [f'z{j:02d}' for j in range(25)]
def zx(nm):   # nhu criterion_AB.py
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
def fpmask(D, s, z): return (X >= 12) & (X <= 88) & ~(np.abs(np.abs(X - 50) - s / 2) < D / 2 + 1.5) & (z < 99.9)
tb = lambda nm: json.load(open(f'Results/{nm}.json')).get('t_bridge')
def boot(cases, fn, n=2000, seed=0):   # bootstrap theo ca
    rng = np.random.default_rng(seed); cases = np.array(cases); return np.array([fn(rng.choice(cases, len(cases))) for _ in range(n)])
old, new = [eval(l) for l in open('logs/revision_replicates.txt').read().split('\n')[:2]]
for F, pre, full, q in (('A', 'HS', 'FS', 'DQ'), ('B', 'HT', 'FT', 'QB')):
    print(f'\n================ Ho {F}')
    d = pd.read_csv(f'Results/dataset_{F}_h025.csv'); d = d[d.ok == 1].reset_index(drop=True); Z = d[ZC].values; row = {n: i for i, n in enumerate(d['name'])}
    FP = np.array([fpmask(d.D[i], d.s[i], np.nan_to_num(Z[i], nan=0)) & ~np.isnan(Z[i]) for i in range(len(d))])
    r, c = np.nonzero(~np.isnan(Z)); y = Z[r, c]; fp = FP[r, c]; E = np.load(f'Results/_ens{F}_25x25.npy').mean(0); err = np.abs(E - y); ape = err / y * 100
    # 1
    tot = Z.size; lab = (~np.isnan(Z)).sum(); pad = (Z >= 99.9).sum(); win = ((X >= 12) & (X <= 88)).sum() * len(d)
    inbar = sum((np.abs(np.abs(X - 50) - d.s[i] / 2) < d.D[i] / 2 + 1.5).sum() for i in range(len(d)))
    print(f'1. {len(d)} ca x 25 = {tot} vi tri; co nhan {lab} ({lab / tot * 100:.1f}%), khong co vet (che) {tot - lab} ({(tot - lab) / tot * 100:.1f}%), trong do pad z=100: {pad} ({pad / tot * 100:.1f}%); footprint {FP.sum()} ({FP.sum() / tot * 100:.1f}% tong, {FP.sum() / lab * 100:.1f}% diem co nhan); vi tri trong bong thanh {inbar}; so ca co it nhat 1 vi tri thieu: {(np.isnan(Z).any(1)).sum()}')
    # 2
    k = np.argmax(ape); kf = np.argmax(np.where(fp, ape, -1)); ke = np.argmax(np.where(fp, err, -1))
    print(f'2. Max(APE) moi diem {ape[k]:.1f}% tai {d.name[r[k]]} x={X[c[k]]:.2f} nhan {y[k]:.2f} du doan {E[k]:.2f} sai so {err[k]:.2f} mm, footprint={fp[k]}; Max(APE) tren footprint {ape[kf]:.1f}% tai {d.name[r[kf]]} x={X[c[kf]]:.2f} nhan {y[kf]:.2f} sai so {err[kf]:.2f} mm; sai so mm lon nhat footprint {err[ke]:.2f} tai {d.name[r[ke]]} x={X[c[ke]]:.2f} nhan {y[ke]:.2f}; sai so mm lon nhat moi diem {err.max():.2f}')
    # 3
    c5 = pd.read_csv(f'Results/dataset_{F}.csv'); c5 = c5[c5.ok == 1].set_index('name'); rows = []
    for nm in d.name:
        if nm not in c5.index: continue
        i = row[nm]; z5 = c5.loc[nm, ZC].values.astype(float); m = FP[i] & fpmask(d.D[i], d.s[i], np.nan_to_num(z5, nan=0)) & ~np.isnan(z5)
        if m.sum() == 0: continue
        t5, t25 = c5.loc[nm, 't_bridge'], d.t_bridge[i]
        rows.append(dict(name=nm, c_top=d.c_top[i], n=m.sum(), mad=np.abs(Z[i] - z5)[m].mean(), sgn=(Z[i] - z5)[m].mean(), dtb=(t25 - t5) / t5 * 100 if t5 and t25 else np.nan))
    R = pd.DataFrame(rows); w = R.n / R.n.sum(); lo = R.c_top <= 20
    print(f'3. h0.5 vs h0.25: {len(R)} ca, {R.n.sum()} diem footprint chung; |dz| TB theo diem {np.sum(R.mad * w):.2f} mm, TB theo ca {R.mad.mean():.2f}, trung vi ca {R.mad.median():.2f}, p90 ca {R.mad.quantile(.9):.2f}; lech co dau TB {np.sum(R.sgn * w):+.2f} mm, ti le ca h0.25 cao hon {np.mean(R.sgn > 0) * 100:.0f}%; t_bridge lech TB {R.dtb.mean():+.1f}% (|.| TB {R.dtb.abs().mean():.1f}%); c_top<=20: {lo.sum()} ca |dz| {R.mad[lo].mean():.2f}, c_top>20: {(~lo).sum()} ca |dz| {R.mad[~lo].mean():.2f}')
    # 5-6 san
    def pairs(prefix, ids):
        out = {}
        for i in ids:
            nm = f'D{F}_{i}'
            if nm not in row or not os.path.exists(f'Results/{prefix}_{i}.npz') or not os.path.exists(f'logs/{prefix}_{i}.done') and prefix in (full,): continue
            zr = zx(f'{prefix}_{i}')
            if zr is None: continue
            m = FP[row[nm]] & ~np.isnan(zr); out[i] = (m, np.abs(Z[row[nm]] - zr))
        return out
    done = lambda p, ids: [i for i in ids if os.path.exists(f'Results/{p}_{i}.npz') and (os.path.exists(f'logs/{p}_{i}.done') or i in old[pre])]
    Eg = np.full(Z.shape, np.nan); Eg[r, c] = err
    def summ(lab_, P):
        if not P: print(f'   {lab_}: chua co'); return
        fl = np.concatenate([v[m] for m, v in P.values()]); e = np.concatenate([Eg[row[f"D{F}_{i}"]][m] for i, (m, v) in P.items()])
        def st(ix): f_ = np.concatenate([P[i][1][P[i][0]] for i in ix]); e_ = np.concatenate([Eg[row[f"D{F}_{i}"]][P[i][0]] for i in ix]); return e_.mean() / f_.mean(), e_.mean() - f_.mean(), f_.mean()
        b = boot(list(P), st)
        print(f'   {lab_}: {len(P)} ca, {len(fl)} diem; san TB {fl.mean():.2f} mm [{np.percentile(b[:, 2], 2.5):.2f}, {np.percentile(b[:, 2], 97.5):.2f}], trung vi {np.median(fl):.2f}, p90 {np.percentile(fl, 90):.2f}, RMS {np.sqrt((fl ** 2).mean()):.2f}; ensemble MAE {e.mean():.2f}; rho {e.mean() / fl.mean():.2f} [{np.percentile(b[:, 0], 2.5):.2f}, {np.percentile(b[:, 0], 97.5):.2f}], can tren 1 phia 95% {np.percentile(b[:, 0], 95):.2f}, P(rho<=1) {np.mean(b[:, 0] <= 1):.2f}, P(rho<=1.1) {np.mean(b[:, 0] <= 1.1):.2f}, P(rho<=1.25) {np.mean(b[:, 0] <= 1.25):.2f}; hieu {e.mean() - fl.mean():+.2f} [{np.percentile(b[:, 1], 2.5):+.2f}, {np.percentile(b[:, 1], 97.5):+.2f}]')
    print('5-6. San nua o va rho cua ensemble (25,25):')
    Po, Pn = pairs(pre, old[pre]), pairs(pre, done(pre, new[pre])); summ('20 ca cu', Po); summ('ca moi', Pn); summ('tat ca', {**Po, **Pn})
    Pf = pairs(full, done(full, old[pre]))
    if Pf:
        com = {i: (Po[i][0] & Pf[i][0]) for i in Pf if i in Po}; h = np.concatenate([Po[i][1][com[i]] for i in com]); f_ = np.concatenate([Pf[i][1][com[i]] for i in com])
        b = boot(list(com), lambda ix: np.concatenate([Pf[i][1][com[i]] for i in ix]).mean() / np.concatenate([Po[i][1][com[i]] for i in ix]).mean())
        print(f'   Dich nguyen o (0.25 mm, bac thang vanh giu nguyen) tren {len(com)} ca, {len(h)} diem chung: nguyen o TB {f_.mean():.2f} mm (trung vi {np.median(f_):.2f}, p90 {np.percentile(f_, 90):.2f}) so voi nua o TB {h.mean():.2f} mm (trung vi {np.median(h):.2f}, p90 {np.percentile(h, 90):.2f}); ti so nguyen/nua {f_.mean() / h.mean():.2f} [{np.percentile(b, 2.5):.2f}, {np.percentile(b, 97.5):.2f}]')
        print('   theo ca (nua o | nguyen o): ' + ', '.join(f'{i}:{Po[i][1][com[i]].mean():.2f}|{Pf[i][1][com[i]].mean():.2f}' for i in com))
    # 4 do nhay tron: ensemble 10 seed huan luyen toan bo, danh gia tai c_top - 0.125 (thanh nang 0.125 mm)
    from sklearn.neural_network import MLPRegressor
    from sklearn.preprocessing import StandardScaler
    from sklearn.pipeline import make_pipeline
    from joblib import Parallel, delayed
    cols = ['D', 'c_top', 's'] + (['dz'] if F == 'B' else []); Fx = np.c_[d[cols].values[r], X[c]]; Fs = Fx.copy(); Fs[:, 1] -= .125; Ff = Fx.copy(); Ff[:, 1] -= .25
    def fit(s): m = make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(25, 25), learning_rate_init=.001, tol=1e-7, n_iter_no_change=50, max_iter=5000, random_state=s)).fit(Fx, y); return m.predict(Fx), m.predict(Fs), m.predict(Ff)
    P = np.array(Parallel(n_jobs=5)(delayed(fit)(s) for s in range(10))).mean(0); allP = {**Po, **Pn}; sel = np.zeros(len(y), bool)
    for i, (m, v) in allP.items(): sel |= (r == row[f'D{F}_{i}']) & m[c]
    print(f'4. Do nhay tron cua ensemble voi c_top-0.125 mm: |dz| TB {np.abs(P[1] - P[0])[fp].mean():.3f} mm tren footprint, {np.abs(P[1] - P[0])[sel].mean():.3f} mm tren diem san (p90 {np.percentile(np.abs(P[1] - P[0])[sel], 90):.3f}, max {np.abs(P[1] - P[0])[sel].max():.3f}); voi 0.25 mm: {np.abs(P[2] - P[0])[sel].mean():.3f} mm')
    # 7
    print('7. h0.25 vs h0.125:')
    for f in sorted(glob.glob(f'Results/{q}_*.npz')):
        i = f[-7:-4]; nm = f'D{F}_{i}'
        if not os.path.exists(f'logs/{q}_{i}.done') or nm not in row: continue
        zq = zx(f'{q}_{i}'); m = FP[row[nm]] & ~np.isnan(zq); dd = (zq - Z[row[nm]])[m]; fl = allP[i][1][allP[i][0]].mean() if i in allP else np.nan
        print(f'   {nm} (D {d.D[row[nm]]}, c_top {d.c_top[row[nm]]}, s {d.s[row[nm]]}{", dz " + str(d.dz[row[nm]]) if F == "B" else ""}): {m.sum()} diem, |dz| TB {np.abs(dd).mean():.2f} mm, co dau {dd.mean():+.2f}, max {np.abs(dd).max():.2f}; san nua o cua ca {fl:.2f}; t_bridge {tb(f"H{F}_{i}") * 1e3:.3f} -> {tb(f"{q}_{i}") * 1e3:.3f} ({(tb(f"{q}_{i}") / tb(f"H{F}_{i}") - 1) * 100:+.2f}%)')
    # 8
    if F == 'A':
        print('8. Do nhay vat lieu (so voi HA_ cung hinh hoc; |dz| TB tren footprint chung, t_bridge):')
        for p, lab_ in (('MG', 'Gc x2'), ('ML', 'l = 1.0 mm'), ('MN', 'nu = 0.20')):
            out = []
            for f in sorted(glob.glob(f'Results/{p}_*.npz')):
                i = f[-7:-4]; nm = f'DA_{i}'
                if not os.path.exists(f'logs/{p}_{i}.done'): continue
                zq = zx(f'{p}_{i}')
                if zq is None: out.append(f'{i}: khong nhan'); continue
                m = FP[row[nm]] & ~np.isnan(zq); fl = allP[i][1][allP[i][0]].mean() if i in allP else np.nan
                out.append(f'{i}: {np.abs(zq - Z[row[nm]])[m].mean():.2f} mm (max {np.abs(zq - Z[row[nm]])[m].max():.2f}, san ca {fl:.2f}), t_b x{tb(f"{p}_{i}") / tb(f"HA_{i}"):.3f}')
            print(f'   {lab_}: ' + '; '.join(out))
