import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project folder
DATA = os.path.join(ROOT, 'data', 'predictive_maintenance.csv')
import sys; sys.argv=['x',DATA,os.path.join(ROOT,'out'),'--quick']
sys.path.insert(0,os.path.join(ROOT,'code'))
import experiments as E, numpy as np, json
from nn import SeqRegressor, train
from sklearn.ensemble import RandomForestRegressor
out={}
for st in ['exo','ar']:
    D=E.build(st,10,'chrono'); W,y,tr,va=D['W'],D['y'],D['tr'],D['va']
    last=W[:,-1,:]; flat=W.reshape(len(W),-1)
    for nm,X in [('last',last),('window',flat)]:
        for dep in [4,6,8,12]:
            for leaf in [5,10]:
                m=RandomForestRegressor(n_estimators=150,max_depth=dep,min_samples_leaf=leaf,n_jobs=-1,random_state=0).fit(X[tr],y[tr])
                out[f'rf_{st}_{nm}_{dep}_{leaf}']=float(np.mean((m.predict(X[va])-y[va])**2))
    for kind in E.DEEP:
        for lr in [5e-4,1e-3,2e-3,5e-3]:
            m=SeqRegressor(kind,W.shape[2],seed=0); h,best=train(m,W[tr],y[tr],W[va],y[va],epochs=60,lr=lr,seed=0)
            out[f'{kind}_{st}_{lr}']=best; print(st,kind,lr,round(best,5),flush=True)
json.dump(out,open(os.path.join(ROOT,'out','screen.json'),'w'),indent=1)
