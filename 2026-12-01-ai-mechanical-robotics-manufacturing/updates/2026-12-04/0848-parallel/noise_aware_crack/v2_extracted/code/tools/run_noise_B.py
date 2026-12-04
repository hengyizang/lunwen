"""Mesh-noise test ho B: 10 ca DB (ok=1) chay lai voi ca hai coc dich +0.25 mm theo z (nua o, giong run_noise_A.py) -> Results/DT_*.npz. usage: python tools/run_noise_B.py (corr2d/, env microgen)"""
import subprocess, sys, os, csv
from concurrent.futures import ThreadPoolExecutor
rows = {r['name']: r for r in csv.DictReader(open('Results/doe_B.csv'))}; ok = [r['name'] for r in csv.DictReader(open('Results/dataset_B.csv')) if r['ok'] == '1']; names = ok[::max(1, len(ok) // 10)][:10]
def run(nm):
    r = rows[nm]; D, c, s, dz = (float(r[k]) for k in ('D', 'c_top', 's', 'dz')); z = 100 - c - D / 2 + 0.25; out = 'DT_' + nm[3:]
    with open(f'logs/{out}.log', 'w') as lg:
        rc = subprocess.run([sys.executable, 'fem2d.py', out, f'{50 - s / 2},{z},{D};{50 + s / 2},{z - dz},{D}', '--h', '0.5', '--split', 'hybrid', '--radial', '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')).returncode
    if rc == 0: open(f'logs/{out}.done', 'w').close()
with ThreadPoolExecutor(10) as ex: list(ex.map(run, names))
