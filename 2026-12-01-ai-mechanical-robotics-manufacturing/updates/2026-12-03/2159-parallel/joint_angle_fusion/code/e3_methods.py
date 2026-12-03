# Candidate post-collection methods, all learned leave-one-participant-out and applied without OptiTrack.
import numpy as np,pandas as pd,pickle,sys,warnings; warnings.filterwarnings('ignore')
from scipy.signal import hilbert,butter,filtfilt,find_peaks
from scipy import stats
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.neural_network import MLPRegressor
FS=120; SUB=6; K=3
from data_io import load_T, OUT
T=load_T(('valid',)); keys=list(T)   # 162 reference-valid recordings
bl,al=butter(2,2/(FS/2))
def phase(z):
    z=filtfilt(bl,al,z-z.mean()); return np.angle(hilbert(z))
def four(ph): return np.column_stack([f(k*ph) for k in range(1,K+1) for f in (np.sin,np.cos)])
def ewin(e,t):
    # movement window of an estimate, rule of Section 2.4 (c0.movewin): 1 s centred moving SD > 8 deg, +/-0.5 s; whole record if empty
    s=pd.Series(e).rolling(FS,center=True,min_periods=FS//2).std().values; idx=np.where(s>8)[0]
    if len(idx)==0: return np.ones(len(e),bool)
    return (t>=t[idx[0]]-0.5)&(t<=t[idx[-1]]+0.5)
def lin(x,y): return np.linalg.lstsq(np.c_[np.ones_like(x),x],y,rcond=None)[0]
def deriv(x): return filtfilt(bl,al,np.gradient(filtfilt(bl,al,x))*FS)
def kalman(za,zi,ra,ri,q):
    # constant-velocity model, two measurements of the angle, Rauch-Tung-Striebel smoother
    n=len(za); dt=1/FS; F=np.array([[1,dt],[0,1]]); Q=q*np.array([[dt**3/3,dt**2/2],[dt**2/2,dt]]); H=np.array([[1,0],[1,0]]); R=np.diag([ra,ri])
    x=np.array([(za[0]+zi[0])/2,0]); P=np.diag([100,1e4]); xs=np.zeros((n,2)); Ps=np.zeros((n,2,2)); xp=np.zeros((n,2)); Pp=np.zeros((n,2,2))
    for t in range(n):
        if t: x=F@x; P=F@P@F.T+Q
        xp[t],Pp[t]=x,P; S=H@P@H.T+R; Kg=P@H.T@np.linalg.inv(S); x=x+Kg@(np.array([za[t],zi[t]])-H@x); P=(np.eye(2)-Kg@H)@P; xs[t],Ps[t]=x,P
    for t in range(n-2,-1,-1):
        C=Ps[t]@F.T@np.linalg.inv(Pp[t+1]); xs[t]=xs[t]+C@(xs[t+1]-xp[t+1]); Ps[t]=Ps[t]+C@(Ps[t+1]-Pp[t+1])@C.T
    return xs[:,0]
def feats(d,a=None,i=None):
    a=d['a'] if a is None else a; i=d['i'] if i is None else i; hi=d['joint'] in('Knee','Elbow')
    z=((a-a.mean())/a.std()+(i-i.mean())/i.std())/2; ph=phase(z)
    pr=lambda x,p: np.percentile(x,p)
    rec=[a.std(),i.std(),pr(a,95 if hi else 5),pr(i,95 if hi else 5),pr(a,5 if hi else 95),pr(i,5 if hi else 95)]
    return np.column_stack([a,i,a-i,deriv(a),deriv(i),np.sin(ph),np.cos(ph)]+[np.full(len(a),v) for v in rec])
def win(a,i,taps=np.arange(-60,61,12)):
    n=len(a); idx=np.clip(np.arange(n)[:,None]+taps[None,:],0,n-1); return np.c_[a[idx],i[idx]]
METH=['app as recorded','IMU as recorded','app, population line','app, line + phase correction','linear fusion','fusion + phase correction','fusion + Kalman smoother','fusion + Kalman + phase','gradient boosting fusion','neural network fusion (1 s window)','oracle: best line per recording on fusion']
def run(Tx,train_keys_of=None,quick=False):
    pred={m:{} for m in METH}
    for j in ['Knee','Shoulder','Elbow']:
        kj=[k for k in keys if T[k]['joint']==j]
        for p in sorted({T[k]['part'] for k in kj}):
            trk=[k for k in kj if T[k]['part']!=p]; tek=[k for k in kj if T[k]['part']==p]
            cat=lambda f: np.concatenate([f(k) for k in trk])
            y=cat(lambda k:T[k]['o'][T[k]['w']][::SUB]); A=cat(lambda k:T[k]['a'][T[k]['w']][::SUB]); I=cat(lambda k:T[k]['i'][T[k]['w']][::SUB])
            ca=lin(A,y); ci=lin(I,y); wf=np.linalg.lstsq(np.c_[np.ones_like(A),A,I],y,rcond=None)[0]
            fus=lambda a,i: wf[0]+wf[1]*a+wf[2]*i
            # residual variances for the Kalman filter, phase profiles (amplitude-normalised)
            ra=np.mean((y-(ca[0]+ca[1]*A))**2); ri=np.mean((y-(ci[0]+ci[1]*I))**2)
            def prof(base):   # base(k) -> estimate over full record ; returns Fourier coefficients of (o-est)/amp against phase of est
                X=[];Y=[]
                for k in trk:
                    d=T[k]; e=base(d['a'],d['i']); w=d['w']; we=ewin(e,d['t']); X.append(four(phase(e))[w][::SUB]); Y.append(((d['o']-e)/e[we].std())[w][::SUB])
                X=np.vstack(X); return np.linalg.lstsq(np.c_[np.ones(len(X)),X],np.concatenate(Y),rcond=None)[0]
            def addp(e,t,c): return e+e[ewin(e,t)].std()*(c[0]+four(phase(e))@c[1:])   # sigma over the estimate's own window
            appl=lambda a,i: ca[0]+ca[1]*a
            cpa=prof(appl); cpf=prof(fus)
            kf=lambda a,i: kalman((ca[0]+ca[1]*a),(ci[0]+ci[1]*i),ra/(ra+ri)*2*ra*0+ra,ri,2000.)   # R from training residual variance
            if not quick:
                cpk=None
                Xg=np.vstack([feats(T[k])[T[k]['w']][::SUB] for k in trk]); gb=HistGradientBoostingRegressor(max_iter=200,learning_rate=0.08,max_leaf_nodes=15,l2_regularization=1.0,random_state=0).fit(Xg,y)
                Xw=np.vstack([win(T[k]['a'],T[k]['i'])[T[k]['w']][::SUB] for k in trk]); mu,sd=Xw.mean(),Xw.std()
                nn=MLPRegressor(hidden_layer_sizes=(32,16),alpha=1e-2,max_iter=300,early_stopping=True,random_state=0).fit((Xw-mu)/sd,(y-y.mean())/y.std())
            for k in tek:
                d=Tx[k]; a,i,w=d['a'],d['i'],d['w']; f=fus(a,i)
                pred['app as recorded'][k]=a; pred['IMU as recorded'][k]=i; pred['app, population line'][k]=appl(a,i); pred['app, line + phase correction'][k]=addp(appl(a,i),d['t'],cpa)
                pred['linear fusion'][k]=f; pred['fusion + phase correction'][k]=addp(f,d['t'],cpf)
                q=np.polyfit(f[w],d['o'][w],1); pred['oracle: best line per recording on fusion'][k]=np.polyval(q,f)
                if not quick:
                    kk=kf(a,i); pred['fusion + Kalman smoother'][k]=kk; pred['fusion + Kalman + phase'][k]=addp(kk,d['t'],cpf)
                    pred['gradient boosting fusion'][k]=gb.predict(feats(d)); pred['neural network fusion (1 s window)'][k]=nn.predict((win(a,i)-mu)/sd)*y.std()+y.mean()
    return pred
def ba(d,g):
    grp=d.groupby(g); n=grp.size(); k=len(n); N=n.sum(); m=d.mean(); MSw=(grp.var(ddof=1)*(n-1)).sum()/(N-k); MSb=(n*(grp.mean()-m)**2).sum()/(k-1); n0=(N-(n**2).sum()/N)/(k-1)
    return m,np.sqrt(max((MSb-MSw)/n0,0)+MSw)
def score(pred,Tx,tag=''):
    rm=lambda x,y:np.sqrt(np.mean((x-y)**2)); rows=[]; reps=[]
    for kind in pred:
        if not pred[kind]: continue
        for k in keys:
            d=Tx[k]; w=d['w']; o=d['o'][w]; c=pred[kind][k][w]; sgn=-1 if d['joint'] in('Knee','Elbow') else 1
            rows.append(dict(kind=kind,joint=d['joint'],part=d['part'],trial=k[1],rmse=rm(o,c),bias=np.mean(c-o)))
            pk,_=find_peaks(sgn*o,prominence=np.ptp(o)*0.4,distance=FS); ed=[0]+[int((pk[q]+pk[q+1])/2) for q in range(len(pk)-1)]+[len(o)]
            for q in range(len(pk)):
                so,sc=o[ed[q]:ed[q+1]],c[ed[q]:ed[q+1]]; po,pc=(so.min(),sc.min()) if sgn<0 else (so.max(),sc.max())
                reps.append(dict(kind=kind,joint=d['joint'],part=d['part'],trial=k[1],peak_d=pc-po,rom_d=np.ptp(sc)-np.ptp(so),rom_o=np.ptp(so)))
    R=pd.DataFrame(rows); P=pd.DataFrame(reps); out=[]
    for j in ['Knee','Shoulder','Elbow']:
        base=R[(R.kind=='app as recorded')&(R.joint==j)].groupby('part').rmse.mean(); fl=R[(R.kind=='linear fusion')&(R.joint==j)].groupby('part').rmse.mean()
        for kind in pred:
            if not pred[kind]: continue
            r=R[(R.kind==kind)&(R.joint==j)]; pr=r.groupby('part').rmse.mean().reindex(base.index); p=P[(P.kind==kind)&(P.joint==j)]; mb,sb=ba(p.peak_d,p.part); mr,sr=ba(p.rom_d,p.part)
            out.append(dict(joint=j,method=kind,rmse_med=pr.median(),q1=pr.quantile(.25),q3=pr.quantile(.75),better_pct=(pr<base).mean()*100,
                p_vs_raw=stats.wilcoxon(base,pr).pvalue if kind!='app as recorded' else np.nan,p_vs_linfusion=stats.wilcoxon(fl,pr).pvalue if kind!='linear fusion' else np.nan,
                peak_bias=mb,loa_lo=mb-1.96*sb,loa_hi=mb+1.96*sb,loa_width=3.92*sb,peak_within5=(p.peak_d.abs()<=5).mean()*100,peak_within10=(p.peak_d.abs()<=10).mean()*100,rom_bias=mr,rom_mae=p.rom_d.abs().mean(),rom_ratio=np.mean((p.rom_d+p.rom_o)/p.rom_o)))
    O=pd.DataFrame(out); return O,R,P
if __name__=='__main__':
    pred=run(T); pickle.dump(pred,open(OUT+'/pred.pkl','wb')); O,R,P=score(pred,T); O.to_csv(OUT+'/methods_summary.csv',index=False); R.to_csv(OUT+'/methods_trials.csv',index=False); P.to_csv(OUT+'/methods_reps.csv',index=False)
    pd.set_option('display.width',300); pd.set_option('display.max_columns',40); print(O.round(2).to_string())
