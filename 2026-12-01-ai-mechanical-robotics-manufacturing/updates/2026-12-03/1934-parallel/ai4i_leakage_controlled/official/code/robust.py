import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # project folder
DATA = os.path.join(ROOT, 'data', 'predictive_maintenance.csv')
import sys, pickle
sys.argv=['x',DATA,os.path.join(ROOT,'out'),'--quick']
sys.path.insert(0,os.path.join(ROOT,'code'))
import experiments as E, numpy as np
from nn import SeqRegressor, train
out={}
for st in ['exo','ar']:
    D=E.build(st,10,'chrono'); W,y,tr,va,te=D['W'],D['y'],D['tr'],D['va'],D['te']
    for kind in ['cnn_lstm','cnn_lstm_att']:
        ps=[];ms=[]
        for s in range(5):
            m=SeqRegressor(kind,W.shape[2],seed=s); train(m,W[tr],y[tr],W[va],y[va],epochs=60,lr=5e-3,seed=s)
            p=m.predict(W[te])*D['ysd']+D['ymu']; ps.append(p); ms.append(E.metrics(D['yK'][te],p)); print(st,kind,s,ms[-1],flush=True)
        out[(st,kind)]=dict(preds=np.mean(ps,0),runs=ms)
pickle.dump(out,open(os.path.join(ROOT,'out','robust.pkl'),'wb'))
