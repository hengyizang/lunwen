"""Verify this archive and replay numerical analyses in a separate working copy."""
from pathlib import Path
import argparse, csv, datetime, hashlib, json, os, shutil, subprocess, sys, time

ROOT=Path(__file__).resolve().parent
DATA=Path('workspace/03_数据与复现')
TARGET=DATA/'当前目标数据'
PROC=TARGET/'06_processing'
FIXED=Path('original/workspace/06_分析代码与阶段证据/阶段32_复审问题修正与固定试采集_20261112/scripts/analyze_fixed_pilot.py')

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
    return h.hexdigest()

def verify():
    rows=list(csv.DictReader((ROOT/'MANIFEST.csv').open(encoding='utf-8-sig',newline='')))
    errors=[]
    for i,r in enumerate(rows,1):
        p=ROOT/r['path']
        if not p.resolve().is_relative_to(ROOT):raise ValueError('Invalid manifest path')
        if not p.is_file():errors.append({'path':r['path'],'error':'missing'})
        elif p.stat().st_size!=int(r['bytes']) or digest(p)!=r['sha256']:
            errors.append({'path':r['path'],'error':'size or SHA-256 mismatch'})
        if i%500==0:print(f'Checked {i}/{len(rows)} files',flush=True)
    result={'status':'passed' if not errors else 'failed','files':len(rows),'errors':errors}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return not errors

def clone(work):
    # All writes from historical analysis scripts are confined to this copy.
    # Numerical replay needs features and checkpoints, not waveform HDF5 files.
    for name in ['workspace','original','v33_attribution','diagnostics_r10']:
        shutil.copytree(ROOT/name,work/name,ignore=shutil.ignore_patterns('*.h5','*.pyc','__pycache__','run_results','01_raw'))

def jobs(mode,work):
    if mode=='quick':
        return [
            ('original_metrics',['original/replay.py','metrics','--out',str(work/'checks/metrics')]),
            ('audit_components',['original/replay.py','audit','--out',str(work/'checks/audit')]),
            ('fixed_152',[str(FIXED)]),
            ('expert_and_cost',[str(DATA/'同信息专家对照/confirmed_cost_analysis.py')]),
            ('r10_diagnostics',['diagnostics_r10/analyze_r10.py']),
            ('attribution',['v33_attribution/replay_attribution.py']),
            ('controlled_replay',[str(PROC/'verify_controlled_replay.py'),'--skip-raw']),
            ('public_cross_machine',[str(DATA/'公开三机床对照/scripts/verify_analysis.py')]),
        ]
    if mode=='models':
        return [('saved_models',['original/replay.py','models','--out',str(work/'checks/models')])]
    if mode=='history':
        specs=[('coverage_'+r,[str(PROC/'verify_history_coverage.py'),'--history',r]) for r in ['complete','uniform_half','early_half']]
        regs=['complete']+[f'r{n}_s{s}' for s in [1,2,3] for n in [25,50,75]]+['quant_1N','quant_5N','quant_10N']
        specs += [('robustness_'+r,[str(PROC/'verify_robustness_validation.py'),'--regime',r]) for r in regs]
        return specs
    raise ValueError(mode)

def compare_tables(work):
    import pandas as pd
    checked=[]
    pairs=[]
    for p in (ROOT/'diagnostics_r10/expected').glob('*.csv'):
        pairs.append((p,work/'diagnostics_r10/analysis'/p.name))
    for p in (ROOT/DATA/'同信息专家对照/results').glob('*.csv'):
        q=work/p.relative_to(ROOT)
        if q.is_file():pairs.append((p,q))
    f=FIXED.parent.parent/'results'
    for p in (ROOT/f).glob('*.csv'):
        pairs.append((p,work/f/p.name))
    for old,new in pairs:
        a=pd.read_csv(old,float_precision='round_trip');b=pd.read_csv(new,float_precision='round_trip')
        pd.testing.assert_frame_equal(a,b,check_dtype=False,check_exact=False,rtol=1e-10,atol=1e-8)
        checked.append(str(old.relative_to(ROOT)))
    return checked

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode',choices=['verify','quick','models','history'])
    ap.add_argument('--out',type=Path,help='New output directory; it must not already exist')
    a=ap.parse_args()
    if a.mode=='verify':return 0 if verify() else 1
    out=(a.out or ROOT/'reproduction_runs'/datetime.datetime.now().strftime('%Y%m%d_%H%M%S')).resolve()
    if out.exists():raise FileExistsError(f'Use a new output directory: {out}')
    out.mkdir(parents=True);work=out/'working_copy'
    print('Creating an isolated working copy (waveforms excluded).',flush=True)
    clone(work)
    env=os.environ.copy()
    env.update(PYTHONIOENCODING='utf-8',PYTHONDONTWRITEBYTECODE='1',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',OPENBLAS_NUM_THREADS='2')
    summary={'mode':a.mode,'status':'running','python':sys.version,'jobs':[],'full_retraining':False,'raw_public_data_required':False}
    for name,args in jobs(a.mode,work):
        print(f'Running {name}',flush=True);start=time.monotonic()
        with (out/(name+'.log')).open('w',encoding='utf-8') as log:
            result=subprocess.run([sys.executable,*args],cwd=work,env=env,stdout=log,stderr=subprocess.STDOUT)
        summary['jobs'].append({'name':name,'exit_code':result.returncode,'seconds':round(time.monotonic()-start,3)})
        print(f'{name}: '+('PASS' if result.returncode==0 else 'FAIL'),flush=True)
        if result.returncode:
            summary['status']='failed';break
    else:
        if a.mode=='quick':summary['tables_compared_to_archive']=compare_tables(work)
        summary['status']='passed'
    (out/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f"{summary['status'].upper()}: {out/'summary.json'}",flush=True)
    return 0 if summary['status']=='passed' else 1

if __name__=='__main__':raise SystemExit(main())
