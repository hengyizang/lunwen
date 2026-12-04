"""Bo sung h=0.25: (1) 10 ban lap ho B (HT_) va 10 ban lap ho A (HS_) cho ca goc da co, chon deu theo chi so; (2) N ca moi ho B (HB_, Sobol seed 2, noi tiep DB_150) vao Results/doe_B.csv.
Thu tu: ban lap truoc, ca moi sau. Bo qua ca da co logs/<ten>.done. usage: python tools/run_extra_B.py [workers=9] [N=30]   (corr2d/, env microgen) -> logs/extra_B.out"""
import subprocess, sys, os, glob, csv, numpy as np, pandas as pd
from scipy.stats import qmc
from concurrent.futures import ThreadPoolExecutor
W = int(sys.argv[1]) if len(sys.argv) > 1 else 9; N = int(sys.argv[2]) if len(sys.argv) > 2 else 30; H = 0.25
A = pd.read_csv('Results/doe_A.csv').set_index('name'); B = pd.read_csv('Results/doe_B.csv').set_index('name')
dA = pd.read_csv('Results/dataset_A_h025.csv'); dB = pd.read_csv('Results/dataset_B_h025.csv')
have = lambda p: {f[-7:-4] for f in glob.glob(f'Results/{p}_*.npz')}
def pick(d, p, k=10):
    c = [n[3:] for n in d[d.ok == 1]['name'] if n[3:] not in have(p) and os.path.exists(f'logs/{"HA" if p == "HS" else "HB"}_{n[3:]}.done')]
    return c[::max(1, len(c) // k)][:k]
jobs = [('HT_' + i, B.loc['DB_' + i], H / 2, False) for i in pick(dB, 'HT')] + [('HS_' + i, A.loc['DA_' + i], H / 2, True) for i in pick(dA, 'HS')]
if len(B) < 150 + N:
    lo, hi = np.array([14, 15., 30., 3.]), np.array([25, 40., 56., 20.]); new = []
    for x in qmc.Sobol(4, seed=2).random(1024):
        D, c, s, dz = np.round((lo + x * (hi - lo)) * 2) / 2
        if np.hypot(s, dz) - D >= 8 and 50 - s / 2 - D / 2 >= 9.5: new.append((D, c, s, dz))
        if len(new) == N: break
    with open('Results/doe_B.csv', 'a', newline='') as f: csv.writer(f).writerows([[f'DB_{150 + i:03d}', *r] for i, r in enumerate(new)])
    B = pd.read_csv('Results/doe_B.csv').set_index('name')
jobs += [('HB_' + n[3:], B.loc[n], 0, False) for n in B.index if int(n[3:]) >= 150]
print(len(jobs), 'jobs:', [j[0] for j in jobs], flush=True)
def run(j):
    nm, r, sh, half = j
    if os.path.exists(f'logs/{nm}.done'): return
    z = 100 - r.c_top - r.D / 2 + sh; dz = 0 if half else r.dz
    geo = f'{50 - r.s / 2},{z},{r.D};{50 + r.s / 2},{z - dz},{r.D}'
    with open(f'logs/{nm}.log', 'w') as lg:
        rc = subprocess.run([sys.executable, 'fem2d.py', nm, geo, '--h', str(H), '--split', 'hybrid', '--radial', *(['--half'] if half else []), '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')).returncode
    if rc == 0: open(f'logs/{nm}.done', 'w').close()
    print('done' if rc == 0 else f'FAIL rc={rc}', nm, flush=True)
with ThreadPoolExecutor(W) as ex: list(ex.map(run, jobs))
print('ALL FINISHED', flush=True)
