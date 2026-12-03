# Agreement of each estimate with the unknown true peak, after removing the share of disagreement that belongs to OptiTrack.
import numpy as np,pandas as pd,pickle,warnings; warnings.filterwarnings('ignore')
from scipy.signal import find_peaks
from data_io import load_T, OUT
T=load_T(('valid',)); pred=pickle.load(open(OUT+'/pred.pkl','rb')); FS=120; reps=[]
est={'app':'app as recorded','fused':'fusion + phase correction','gb':'gradient boosting fusion'}
for k,d in T.items():
    w=d['w']; o=d['o'][w]; sgn=-1 if d['joint'] in('Knee','Elbow') else 1; f=(np.min if sgn<0 else np.max)
    pk,_=find_peaks(sgn*o,prominence=np.ptp(o)*0.4,distance=FS); ed=[0]+[int((pk[q]+pk[q+1])/2) for q in range(len(pk)-1)]+[len(o)]
    for q in range(len(pk)):
        s=slice(ed[q],ed[q+1]); r=dict(joint=d['joint'],part=d['part'],ao=f(d['a'][w][s])-f(o[s]),io=f(d['i'][w][s])-f(o[s]),ai=f(d['a'][w][s])-f(d['i'][w][s]))
        for e,m in est.items(): r[e]=f(pred[m][k][w][s])-f(o[s])
        reps.append(r)
P=pd.DataFrame(reps); rng=np.random.default_rng(2); out=[]
for j in ['Knee','Shoulder','Elbow']:
    df=P[P.joint==j]; parts=df.part.unique(); grp={p:g for p,g in df.groupby('part')}
    def one(d):
        vo=(d.ao.var()+d.io.var()-d.ai.var())/2; return [vo]+[d[e].var() for e in est]
    e0=one(df); B=np.array([one(pd.concat([grp[p] for p in rng.choice(parts,len(parts))])) for _ in range(2000)])
    for q,e in enumerate(est):
        adj=lambda v,vo: np.sqrt(max(v-max(vo,0),0)); b=np.array([adj(x[q+1],x[0]) for x in B])
        out.append(dict(joint=j,estimate=est[e],sd_vs_optitrack=np.sqrt(e0[q+1]),loa_half_vs_optitrack=1.96*np.sqrt(e0[q+1]),optitrack_own_sd=np.sqrt(max(e0[0],0)),sd_vs_truth=adj(e0[q+1],e0[0]),lo=np.percentile(b,2.5),hi=np.percentile(b,97.5),loa_half_vs_truth=1.96*adj(e0[q+1],e0[0])))
O=pd.DataFrame(out); O.to_csv(OUT+'/truth_adjusted.csv',index=False); pd.set_option('display.width',250); print(O.round(1).to_string(index=False))
