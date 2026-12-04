"""Mesh-noise test: re-run 10 DOE cases with bars shifted +0.25 mm in z (half a cell, symmetry kept) -> Results/DS_*.npz. usage: python tools/run_noise_A.py (corr2d/, env microgen)"""
import subprocess, sys, os, csv
from concurrent.futures import ThreadPoolExecutor
rows = {r['name']: r for r in csv.DictReader(open('Results/doe_A.csv'))}; names = [f'DA_{i:03d}' for i in range(0, 200, 20)]
def run(nm):
    r = rows[nm]; D, c, s = float(r['D']), float(r['c_top']), float(r['s']); z = 100 - c - D / 2 + 0.25; out = 'DS_' + nm[3:]
    with open(f'logs/{out}.log', 'w') as lg:
        rc = subprocess.run([sys.executable, 'fem2d.py', out, f'{50 - s / 2},{z},{D};{50 + s / 2},{z},{D}', '--h', '0.5', '--split', 'hybrid', '--radial', '--half', '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')).returncode
    if rc == 0: open(f'logs/{out}.done', 'w').close()
with ThreadPoolExecutor(8) as ex: list(ex.map(run, names))
