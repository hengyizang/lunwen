import numpy as np,pandas as pd,pickle,warnings; warnings.filterwarnings('ignore')
import e3_methods as M
from data_io import OUT
T=M.T; s=0.5; Tx={}
for k,d in T.items():
    dd=dict(d)
    for q,key in enumerate(('o','a','i')): dd[key]=d['anc'][q]+s*(d[key]-d['anc'][q])
    Tx[k]=dd
p=M.run(Tx); O,R,P=M.score(p,Tx); O.to_csv(OUT+'/stress_summary.csv',index=False); P.to_csv(OUT+'/stress_reps.csv',index=False); R.to_csv(OUT+'/stress_trials.csv',index=False); print('done')
