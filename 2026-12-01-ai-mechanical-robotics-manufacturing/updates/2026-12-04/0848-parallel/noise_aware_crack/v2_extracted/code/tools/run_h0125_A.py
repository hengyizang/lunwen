"""Kiem hoi tu h=0.125 (= l/4) tren 3 ca ho A (DA_060, 020, 100), ten DQ_<id>. So sanh voi HA_ (h0.25) va DA_ (h0.5).
usage: python tools/run_h0125_A.py [workers=2]   (corr2d/, env microgen)"""
import subprocess, sys, os, pandas as pd
from concurrent.futures import ThreadPoolExecutor
A = pd.read_csv('Results/doe_A.csv').set_index('name')
def run(i):
    r = A.loc[f'DA_{i}']; nm = f'DQ_{i}'; z = 100 - r.c_top - r.D / 2
    if os.path.exists(f'logs/{nm}.done'): return
    with open(f'logs/{nm}.log', 'w') as lg:
        rc = subprocess.run([sys.executable, 'fem2d.py', nm, f'{50 - r.s / 2},{z},{r.D};{50 + r.s / 2},{z},{r.D}', '--h', '0.125', '--split', 'hybrid', '--radial', '--half', '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')).returncode
    if rc == 0: open(f'logs/{nm}.done', 'w').close()
with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as ex: list(ex.map(run, ['060', '020', '100']))
