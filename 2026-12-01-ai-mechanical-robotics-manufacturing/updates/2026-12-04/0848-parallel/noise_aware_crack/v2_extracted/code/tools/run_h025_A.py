"""Kiem hoi tu h: chay lai 10 ca ho A co ban lap (DS_*) o h=0.25, ten DH_<id>, cung cau hinh run_doe_A.py.
usage: python tools/run_h025_A.py [workers=10]   (corr2d/, env microgen)"""
import subprocess, sys, os, glob, pandas as pd
from concurrent.futures import ThreadPoolExecutor
d = pd.read_csv('Results/doe_A.csv').set_index('name'); ids = [f[-7:-4] for f in sorted(glob.glob('Results/DS_*.npz'))]
def run(i):
    D, c, s = d.loc[f'DA_{i}', ['D', 'c_top', 's']]; nm = f'DH_{i}'; z = 100 - c - D / 2
    if os.path.exists(f'logs/{nm}.done'): return
    with open(f'logs/{nm}.log', 'w') as lg:
        r = subprocess.run([sys.executable, 'fem2d.py', nm, f'{50 - s / 2},{z},{D};{50 + s / 2},{z},{D}', '--h', '0.25', '--split', 'hybrid', '--radial', '--half', '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3'))
    if r.returncode == 0: open(f'logs/{nm}.done', 'w').close()
with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 10) as ex: list(ex.map(run, ids))
