"""Chay lai bo du lieu A/B o h=0.25 (cung cau hinh run_doe_A/B.py). Ten: HA_/HB_ (ca goc), HS_/HT_ (ban lap dich nua o = 0.125 mm theo z, cung id voi DS_/DT_).
Thu tu hang doi: HA, HS, HB, HT. Bo qua ca da co logs/<ten>.done. HA_ lay lai tu DH_ neu da co.
Chay tiep an toan: ca dang chay boi driver cu (mo coi) duoc cho xong roi danh dau .done; tong so fem2d tren may khong vuot qua workers.
usage: python tools/run_h025_all.py [workers=10]   (corr2d/, env microgen)"""
import subprocess, sys, os, glob, shutil, time, threading, psutil, pandas as pd
from concurrent.futures import ThreadPoolExecutor
H = 0.25; A = pd.read_csv('Results/doe_A.csv').set_index('name'); B = pd.read_csv('Results/doe_B.csv').set_index('name')
for f in glob.glob('logs/DH_*.done'):   # 10 ca h0.25 da chay o tools/run_h025_A.py
    i = f[-8:-5]
    for ext in ('json', 'npz', 'png'):
        if os.path.exists(f'Results/DH_{i}.{ext}') and not os.path.exists(f'Results/HA_{i}.{ext}'): shutil.copy(f'Results/DH_{i}.{ext}', f'Results/HA_{i}.{ext}')
    open(f'logs/HA_{i}.done', 'w').close()
jobs = [('HA_' + n[3:], A.loc[n], 0, True) for n in A.index] + [('HS_' + f[-7:-4], A.loc['DA_' + f[-7:-4]], H / 2, True) for f in sorted(glob.glob('Results/DS_*.npz'))]
jobs += [('HB_' + n[3:], B.loc[n], 0, False) for n in B.index] + [('HT_' + f[-7:-4], B.loc['DB_' + f[-7:-4]], H / 2, False) for f in sorted(glob.glob('Results/DT_*.npz'))]
W = int(sys.argv[1]) if len(sys.argv) > 1 else 10; lock = threading.Lock()
def fems():   # {ten ca: process} cua moi fem2d dang chay tren may
    out = {}
    for q in psutil.process_iter(['cmdline']):
        c = q.info['cmdline'] or []
        if any(a.endswith('fem2d.py') for a in c): out[c[c.index(next(a for a in c if a.endswith('fem2d.py'))) + 1]] = q
    return out
def run(j):
    nm, r, sh, half = j
    if os.path.exists(f'logs/{nm}.done'): return
    f = fems()
    if nm in f:   # ca mo coi tu driver cu: cho xong, kiem tra roi danh dau
        f[nm].wait()
        if os.path.exists(f'Results/{nm}.npz') and 't1:' in open(f'logs/{nm}.log').read(): open(f'logs/{nm}.done', 'w').close()
        return
    z = 100 - r.c_top - r.D / 2 + sh; dz = 0 if half else r.dz
    geo = f'{50 - r.s / 2},{z},{r.D};{50 + r.s / 2},{z - dz},{r.D}'
    with lock:   # tong so fem2d tren may < W
        while len(fems()) >= W: time.sleep(20)
        lg = open(f'logs/{nm}.log', 'w')
        pr = subprocess.Popen([sys.executable, 'fem2d.py', nm, geo, '--h', str(H), '--split', 'hybrid', '--radial', *(['--half'] if half else []), '--stop2', '--umax', '0.012'], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')); time.sleep(5)
    rc = pr.wait(); lg.close()
    if rc == 0: open(f'logs/{nm}.done', 'w').close()
with ThreadPoolExecutor(W + 10) as ex: list(ex.map(run, jobs))
