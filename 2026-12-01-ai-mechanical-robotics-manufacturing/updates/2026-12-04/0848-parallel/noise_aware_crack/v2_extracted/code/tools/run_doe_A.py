"""Family A DOE (PLAN_ANN_dataset.md): 2 bars at equal height, x = 50 +- s/2, z = 100 - c_top - D/2.
Sobol over (D, c_top, s), rounded to 0.5 mm, rejects geometries with bar gap < 8 mm or side clearance < 9.5 mm.
usage: python tools/run_doe_A.py [N=100] [workers=8] [c_top_max=40] [start=0] [seed=1] [c_top_min=15]  (start>0 appends to doe_A.csv, names DA_<start>..)   (run from corr2d/, env microgen; skips finished cases)"""
import subprocess, sys, os, csv
import numpy as np
from scipy.stats import qmc
from concurrent.futures import ThreadPoolExecutor
N = int(sys.argv[1]) if len(sys.argv) > 1 else 100; W = int(sys.argv[2]) if len(sys.argv) > 2 else 8
CM = float(sys.argv[3]) if len(sys.argv) > 3 else 40; S0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0; SEED = int(sys.argv[5]) if len(sys.argv) > 5 else 1
CMIN = float(sys.argv[6]) if len(sys.argv) > 6 else 15
lo, hi = np.array([14, CMIN, 30.]), np.array([25, CM, 56.])
rows = []
for x in qmc.Sobol(3, seed=SEED).random(1024):
    D, c, s = np.round((lo + x * (hi - lo)) * 2) / 2
    if s - D >= 8 and 50 - s / 2 - D / 2 >= 9.5: rows.append((D, c, s))
    if len(rows) == N: break
with open('Results/doe_A.csv', 'a' if S0 else 'w', newline='') as f:
    w = csv.writer(f)
    if not S0: w.writerow(['name', 'D', 'c_top', 's'])
    [w.writerow([f'DA_{S0 + i:03d}', *r]) for i, r in enumerate(rows)]
def run(i):
    D, c, s = rows[i]; nm = f'DA_{S0 + i:03d}'
    if os.path.exists(f'Results/{nm}.json') and 't_bridge' in open(f'Results/{nm}.json').read() and os.path.exists(f'logs/{nm}.done'): return
    z = 100 - c - D / 2; geo = f'{50 - s / 2},{z},{D};{50 + s / 2},{z},{D}'
    env = dict(os.environ, MKL_NUM_THREADS='3')
    with open(f'logs/{nm}.log', 'w') as lg:
        r = subprocess.run([sys.executable, 'fem2d.py', nm, geo, '--h', '0.5', '--split', 'hybrid', '--radial', '--half', '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=env)
    if r.returncode == 0: open(f'logs/{nm}.done', 'w').close()
with ThreadPoolExecutor(W) as ex: list(ex.map(run, range(len(rows))))
