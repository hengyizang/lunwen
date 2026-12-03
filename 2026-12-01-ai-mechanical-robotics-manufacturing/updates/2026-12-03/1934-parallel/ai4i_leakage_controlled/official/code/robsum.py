import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project folder
DATA = os.path.join(ROOT, 'data', 'predictive_maintenance.csv')
import sys,pickle,numpy as np
from scipy import stats
sys.argv=['x',DATA,os.path.join(ROOT,'out'),'--quick']; sys.path.insert(0,os.path.join(ROOT,'code'))
import experiments as E
R=pickle.load(open(os.path.join(ROOT,'out','main.pkl'),'rb')); T=pickle.load(open(os.path.join(ROOT,'out','tab_refit.pkl'),'rb')); B=pickle.load(open(os.path.join(ROOT,'out','robust.pkl'),'rb'))
def dm(e1,e2):
    d=e1**2-e2**2;n=len(d);s=d.mean()/np.sqrt(np.var(d)/n)*np.sqrt((n-1)/n);return s,2*stats.t.sf(abs(s),n-1)
for st in ['exo','ar']:
    yte=R[(st,'chrono')]['yte']; ref=T[(st,'chrono')]['LR (10-step window)']
    for k in ['cnn_lstm','cnn_lstm_att']:
        r=B[(st,k)]['runs']; m={a:(np.mean([x[a] for x in r]),np.std([x[a] for x in r],ddof=1)) for a in ['MAE','RMSE','R2']}
        print(st,k,{a:(round(v[0],4),round(v[1],4)) for a,v in m.items()},'DM vs LRwin',[round(x,4) for x in dm(yte-B[(st,k)]['preds'],yte-ref)])
