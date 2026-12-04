"""Portable recalculation of revision metrics from the accompanying minimal dataset.

Run from any extracted archive: python code/recompute_revision.py
No project checkout, model weights, image cache, training, network, or private path required.
"""
from pathlib import Path
import json,argparse
import numpy as np,pandas as pd
from sklearn.metrics import accuracy_score,f1_score
ROOT=Path(__file__).resolve().parents[1]
CLASSES=['No_Fault','AG','BG','CG','AB','AC','BC','ABG','ACG','BCG','ABCG']
DOMAINS=['resistance_target','operating_target','measurement_target','composite_target'];MODELS=['native_se','eca_ce','eca_kd']
def metric(frame):
    true=frame['true_class'] if 'true_class' in frame else frame['fault_type']
    if not len(frame) or not set(true)<=set(CLASSES) or not set(frame.predicted_class)<=set(CLASSES):raise ValueError('Invalid prediction cell')
    return np.array([accuracy_score(true,frame.predicted_class),f1_score(true,frame.predicted_class,labels=CLASSES,average='macro',zero_division=0)])
def summarize(frame,models):
    cells=np.empty((len(models),4,4,2));rows=[]
    for mi,m in enumerate(models):
        for k in range(4):
            for di,d in enumerate(DOMAINS):
                sub=frame[(frame.model==m)&(frame.fold==k)&(frame.domain==d)]
                cells[mi,k,di]=metric(sub)
                rows.append({'model':m,'fold':k,'domain':d,'n':len(sub),'accuracy':float(cells[mi,k,di,0]),'macro_f1':float(cells[mi,k,di,1])})
    return {'models':{m:{'fold_balanced':cells[mi].mean(1).tolist(),'mean':cells[mi].mean((0,1)).tolist(),
         'population_sd':cells[mi].mean(1).std(0).tolist(),'domain_mean':cells[mi].mean(0).tolist(),'domain_sd':cells[mi].std(0).tolist()} for mi,m in enumerate(models)},'cells':rows}
def tensor(frame,models,conditions,record_column):
    frame=frame.copy();frame['true_class']=frame['true_class'] if 'true_class' in frame else frame['fault_type']
    frame['condition']=frame['condition'] if 'condition' in frame else 'single'
    n=None;truthmap=frame[['domain',record_column,'true_class']].drop_duplicates()
    if truthmap.duplicated(['domain',record_column]).any():raise ValueError('Paired labels mismatch')
    ids=[]
    for d in DOMAINS:
        group=[]
        for c in CLASSES:
            v=sorted(truthmap[(truthmap.domain==d)&(truthmap.true_class==c)][record_column].tolist())
            n=len(v) if n is None else n
            if len(v)!=n or len(v)!=len(set(v)):raise ValueError('Unbalanced or duplicate base records')
            group.append(v)
        ids.append(group)
    p=np.empty((len(models),4,len(conditions),4,11,n),dtype=np.int64);mapping={c:i for i,c in enumerate(CLASSES)}
    for mi,m in enumerate(models):
        for k in range(4):
            for si,s in enumerate(conditions):
                sub=frame[(frame.model==m)&(frame.fold==k)&(frame.condition==s)]
                if len(sub)!=44*n or sub.duplicated(record_column).any():raise ValueError('Incomplete/duplicate model-fold-condition')
                sub=sub.set_index(record_column)
                for di in range(4):
                    for ci in range(11):p[mi,k,si,di,ci]=sub.loc[ids[di][ci],'predicted_class'].map(mapping).to_numpy()
    return p
def score(p):
    m,k,s,d,c,n=p.shape;offset=np.arange(m*k*s*d*c).reshape(m,k,s,d,c,1)*c
    cm=np.bincount((offset+p).ravel(),minlength=m*k*s*d*c*c).reshape(m,k,s,d,c,c)
    tp=np.diagonal(cm,axis1=-2,axis2=-1).astype(float);den=cm.sum(-1)+cm.sum(-2)
    f=np.divide(2*tp,den,out=np.zeros_like(tp),where=den!=0).mean(-1)
    return np.stack([tp.sum(-1)/cm.sum((-1,-2)),f],axis=-1)
def bootstrap(p,repeats,seed,index_file=None):
    n=p.shape[-1];rng=np.random.default_rng(seed);draws=[]
    retained=np.load(index_file,allow_pickle=False) if index_file else None
    for b in range(repeats):
        idx=retained[b] if retained is not None else rng.integers(n,size=(4,11,n))
        sample=np.take_along_axis(p,idx[None,None,None,...],axis=-1)
        draws.append(score(sample).mean((1,3)))
    # draws: repeat,model,condition,metric; domain/fold averaged in each draw.
    values=np.asarray(draws);point=score(p).mean((1,3));contrasts={}
    for a in range(1,len(p)):
        for b in range(a):
            contrasts[f'{a}_minus_{b}']={'difference':(point[a]-point[b]).tolist(),
                'ci95':np.quantile(values[:,a]-values[:,b],[.025,.975],axis=0).tolist()}
    return {'model_point_estimates':point.tolist(),'model_ci95':np.quantile(values,[.025,.975],axis=0).tolist(),'contrasts':contrasts,'repeats':repeats,'seed':seed}
def main(skip_intervals=False):
    clean=pd.read_csv(ROOT/'original_cohort/clean_reference_predictions.csv')
    noise=pd.read_csv(ROOT/'original_cohort/awgn_predictions.csv');grid=pd.read_csv(ROOT/'original_cohort/frequency_angle_predictions.csv')
    fresh=pd.read_csv(ROOT/'fresh_cohort/fresh_predictions.csv')
    out={'metric_order':['accuracy','macro_f1'],'original_clean':summarize(clean,MODELS),'original_fresh':summarize(fresh,MODELS),
         'noise':{},'grid_combined':summarize(grid,MODELS),'grid_conditions':{},'aligned':{}}
    for s in ['clean','30_dB','27_dB','25_dB']:out['noise'][s]=summarize(noise[noise.condition==s],MODELS)
    for (f,a),sub in grid.groupby(['frequency_hz','phase_angle_deg']):out['grid_conditions'][f'{f}|{a}']=summarize(sub,MODELS)
    for cohort in ['original352','extended2200']:
        sub=pd.read_csv(ROOT/'aligned_control/predictions.csv');sub=sub[sub.cohort==cohort].rename(columns={'arm':'model'})
        models=['se_aligned','eca_aligned'];out['aligned'][cohort]=summarize(sub,models)
        if not skip_intervals:out['aligned'][cohort]['paired']=bootstrap(tensor(sub,models,['single'],'record_id'),5000,2026112001,ROOT/f'aligned_control/{cohort}_bootstrap_indices.npy')
    if not skip_intervals:
        out['fresh_paired']=bootstrap(tensor(fresh,MODELS,['single'],'record_id'),2000,2026102301)
        sub=noise[noise.model.isin(['eca_ce','eca_kd']) & noise.condition.isin(['30_dB','27_dB','25_dB'])]
        out['noise_paired']=bootstrap(tensor(sub,['eca_ce','eca_kd'],['30_dB','27_dB','25_dB'],'record_identity'),10000,2026111901)
    path=ROOT/'recomputed_revision_results.json';path.write_text(json.dumps(out,indent=2),encoding='utf8')
    print('Recomputed clean/fresh/noise/grid/aligned metrics'+(' and all paired intervals' if not skip_intervals else ''),flush=True)
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--skip-intervals',action='store_true');a=p.parse_args();main(a.skip_intervals)
