"""Mo phong bo sung cho vong phan bien R1 (MDPI Eng), cung cau hinh run_h025_all.py. Bo qua ca da co logs/<ten>.done.
  QB_/DQ_ : h=0.125 cho 3 ca ho B (mien day du) va 3 ca ho A gan nguong chuyen kieu (c_top 18-20)
  HS_/HT_ : them 20 ban lap dich nua o (0.125 mm theo z) moi ho, chon deu theo chi so trong cac ca chua co ban lap
  FS_/FT_ : dich NGUYEN o (0.25 mm theo z) tren 20 ca da co ban lap moi ho (bac thang vanh thanh giu nguyen -> chi con nhieu hinh hoc)
  MG_/ML_/MN_ : 5 ca ho A voi Gc=0.01, l=1.0, nu=0.2 (do nhay vat lieu)
usage: python tools/run_revision.py [workers=10]   (corr2d/, env microgen) -> logs/run_revision.out"""
import subprocess, sys, os, glob, pandas as pd
from concurrent.futures import ThreadPoolExecutor
W = int(sys.argv[1]) if len(sys.argv) > 1 else 10; H = 0.25
A = pd.read_csv('Results/doe_A.csv').set_index('name'); B = pd.read_csv('Results/doe_B.csv').set_index('name')
dA = pd.read_csv('Results/dataset_A_h025.csv'); dB = pd.read_csv('Results/dataset_B_h025.csv')
LIST = 'logs/revision_replicates.txt'   # danh sach ban lap co dinh ngay lan chay dau (chay lai khong chon lai)
if os.path.exists(LIST): old, new = [eval(l) for l in open(LIST).read().split('\n')[:2]]
else:
    have = lambda p: sorted(f[-7:-4] for f in glob.glob(f'Results/{p}_*.npz'))
    def pick(d, p, k=20):
        c = [n[3:] for n in d[d.ok == 1]['name'] if n[3:] not in have(p)]; return c[::max(1, len(c) // k)][:k]
    old = {'HS': have('HS'), 'HT': have('HT')}; new = {'HS': pick(dA, 'HS'), 'HT': pick(dB, 'HT')}
    open(LIST, 'w').write(f'{old}\n{new}')
# (ten, hang doe, dich z, half, h, co them)
jobs = [(f'QB_{i}', B.loc[f'DB_{i}'], 0, False, 0.125, []) for i in ('001', '029', '098')] + [(f'DQ_{i}', A.loc[f'DA_{i}'], 0, True, 0.125, []) for i in ('040', '154', '058')]
jobs += [(f'HS_{i}', A.loc[f'DA_{i}'], H / 2, True, H, []) for i in new['HS']] + [(f'FS_{i}', A.loc[f'DA_{i}'], H, True, H, []) for i in old['HS']]
jobs += [(f'{p}_{i}', A.loc[f'DA_{i}'], 0, True, H, x) for i in ('000', '021', '100', '140', '180') for p, x in (('MG', ['--Gc', '0.01']), ('ML', ['--l', '1.0']), ('MN', ['--nu', '0.2']))]
jobs += [(f'HT_{i}', B.loc[f'DB_{i}'], H / 2, False, H, []) for i in new['HT']] + [(f'FT_{i}', B.loc[f'DB_{i}'], H, False, H, []) for i in old['HT']]
print(len(jobs), 'jobs:', [j[0] for j in jobs], flush=True)
def run(j):
    nm, r, sh, half, h, extra = j
    if os.path.exists(f'logs/{nm}.done'): return
    z = 100 - r.c_top - r.D / 2 + sh; dz = 0 if half else r.dz
    geo = f'{50 - r.s / 2},{z},{r.D};{50 + r.s / 2},{z - dz},{r.D}'
    with open(f'logs/{nm}.log', 'w') as lg:
        rc = subprocess.run([sys.executable, 'fem2d.py', nm, geo, '--h', str(h), '--split', 'hybrid', '--radial', *(['--half'] if half else []), '--stop2', '--umax', '0.012', *extra], stdout=lg, stderr=subprocess.STDOUT, env=dict(os.environ, MKL_NUM_THREADS='3')).returncode
    if rc == 0: open(f'logs/{nm}.done', 'w').close()
    print('done' if rc == 0 else f'FAIL rc={rc}', nm, flush=True)
with ThreadPoolExecutor(W) as ex: list(ex.map(run, jobs))
print('ALL FINISHED', flush=True)
