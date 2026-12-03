# Additional statistics (items 1-4, 6, 7). Participant is the unit throughout.
import numpy as np,pandas as pd,pickle,warnings,itertools; warnings.filterwarnings('ignore')
from scipy import stats
from scipy.signal import find_peaks
rng=np.random.default_rng(7); FS=120; J=['Knee','Shoulder','Elbow']
from data_io import load_T, OUT
T=load_T(('valid',)); pred=pickle.load(open(OUT+'/pred.pkl','rb')); R=pd.read_csv(OUT+'/methods_trials.csv')
RAW='app as recorded'; LF='linear fusion'; FP='fusion + phase correction'
METH=[RAW,'app, population line','app, line + phase correction',LF,FP,'fusion + Kalman smoother','fusion + Kalman + phase','gradient boosting fusion','neural network fusion (1 s window)']
def holm(p):
    p=np.asarray(p); o=np.argsort(p); m=len(p); adj=np.empty(m); run=0
    for r,i in enumerate(o): run=max(run,(m-r)*p[i]); adj[i]=min(run,1)
    return adj
def bootci(x,f=np.median,B=5000):
    x=np.asarray(x); b=[f(x[rng.integers(0,len(x),len(x))]) for _ in range(B)]; return np.percentile(b,[2.5,97.5])
# ---------- 1 + 2: Friedman, Holm-corrected Wilcoxon, effect sizes
out1=[]; fr=[]
for j in J:
    M=R[(R.joint==j)&R.kind.isin(METH)].groupby(['part','kind']).rmse.mean().unstack()[METH].dropna()
    st,p=stats.friedmanchisquare(*[M[m] for m in METH]); W=st/(len(M)*(len(METH)-1)); fr.append(dict(joint=j,n=len(M),methods=len(METH),chi2=st,p=p,kendall_W=W))
    fam=[(m,RAW) for m in METH[1:]]+[(FP,m) for m in (LF,'fusion + Kalman smoother','gradient boosting fusion','neural network fusion (1 s window)')]
    rows=[]
    for a,b in fam:
        d=(M[a]-M[b]).values; w=stats.wilcoxon(M[a],M[b]); n=len(d); rk=stats.rankdata(np.abs(d)); rbc=(rk[d<0].sum()-rk[d>0].sum())/rk.sum(); ci=bootci(d)
        rows.append(dict(joint=j,method=a,versus=b,median_a=M[a].median(),median_b=M[b].median(),median_diff=np.median(d),ci_lo=ci[0],ci_hi=ci[1],p_raw=w.pvalue,rank_biserial=rbc,improved_pct=(d<0).mean()*100))
    adj=holm([r['p_raw'] for r in rows])
    for r,a_ in zip(rows,adj): r['p_holm']=a_
    out1+=rows
F=pd.DataFrame(fr); P1=pd.DataFrame(out1); F.to_csv(OUT+'/stat_friedman.csv',index=False); P1.to_csv(OUT+'/stat_pairwise.csv',index=False)
pd.set_option('display.width',300); pd.set_option('display.max_columns',30)
print('== Friedman'); print(F.round(4).to_string(index=False)); print('== Pairwise (Holm within joint, 12 tests)'); print(P1.round(3).to_string(index=False))
# ---------- repetition table with actual values
rows=[]
for k,d in T.items():
    w=d['w']; o=d['o'][w]; sgn=-1 if d['joint'] in('Knee','Elbow') else 1; f=np.min if sgn<0 else np.max
    pk,_=find_peaks(sgn*o,prominence=np.ptp(o)*0.4,distance=FS); ed=[0]+[int((pk[q]+pk[q+1])/2) for q in range(len(pk)-1)]+[len(o)]
    for q in range(len(pk)):
        s=slice(ed[q],ed[q+1]); r=dict(joint=d['joint'],part=d['part'],trial=k[1],pk_o=f(o[s]),rom_o=np.ptp(o[s]))
        for nm,x in (('app',d['a'][w]),('imu',d['i'][w]),('fus',pred[FP][k][w])): r['pk_'+nm]=f(x[s]); r['rom_'+nm]=np.ptp(x[s])
        rows.append(r)
Q=pd.DataFrame(rows); Q.to_csv(OUT+'/stat_reps.csv',index=False); print('reps',len(Q),Q.groupby('joint').size().to_dict())
EST=[('app','MMC'),('imu','IMU'),('fus','Fusion + phase')]
# ---------- 3: is the peak bias zero?   4: did the spread of differences narrow?
o3=[];o4=[]
def ba_sd(d,g):
    grp=d.groupby(g); n=grp.size(); k=len(n); N=n.sum(); m=d.mean(); MSw=(grp.var(ddof=1)*(n-1)).sum()/(N-k); MSb=(n*(grp.mean()-m)**2).sum()/(k-1); n0=(N-(n**2).sum()/N)/(k-1); return np.sqrt(max((MSb-MSw)/n0,0)+MSw)
for j in J:
    q=Q[Q.joint==j]; pm={e:(q['pk_'+e]-q.pk_o).groupby(q.part).mean() for e,_ in EST}
    for e,nm in EST:
        x=pm[e]; t=stats.ttest_1samp(x,0); ci=stats.t.interval(0.95,len(x)-1,x.mean(),x.sem()); o3.append(dict(joint=j,estimate=nm,n=len(x),bias=x.mean(),ci_lo=ci[0],ci_hi=ci[1],p_t=t.pvalue,p_wilcoxon=stats.wilcoxon(x).pvalue))
    for a,b,lab in (('fus','app','Fusion + phase vs MMC'),('fus','imu','Fusion + phase vs IMU')):
        x,y=pm[a],pm[b]; n=len(x); r=np.corrcoef(x+y,x-y)[0,1]; tt=r*np.sqrt((n-2)/(1-r**2)); p=2*stats.t.sf(abs(tt),n-2)      # Pitman-Morgan on participant means
        parts=q.part.unique(); grp={p_:g for p_,g in q.groupby('part')}; rat=[]
        for _ in range(2000):
            bs=pd.concat([grp[p_].assign(part=f'{p_}_{i}') for i,p_ in enumerate(rng.choice(parts,len(parts)))]); rat.append(ba_sd(bs['pk_'+a]-bs.pk_o,bs.part)/ba_sd(bs['pk_'+b]-bs.pk_o,bs.part))
        sa,sb=ba_sd(q['pk_'+a]-q.pk_o,q.part),ba_sd(q['pk_'+b]-q.pk_o,q.part)
        o4.append(dict(joint=j,comparison=lab,sd_between_a=x.std(),sd_between_b=y.std(),pitman_morgan_p=p,loa_sd_a=sa,loa_sd_b=sb,ratio=sa/sb,ratio_lo=np.percentile(rat,2.5),ratio_hi=np.percentile(rat,97.5)))
B3=pd.DataFrame(o3); B4=pd.DataFrame(o4); B3.to_csv(OUT+'/stat_bias.csv',index=False); B4.to_csv(OUT+'/stat_loa_width.csv',index=False)
print('== Peak bias vs zero'); print(B3.round(3).to_string(index=False)); print('== Spread of peak differences'); print(B4.round(3).to_string(index=False))
# ---------- 6: variance components of the peak difference (participant / recording / repetition)
def vc(df,col):
    d=df[col]-df.pk_o; t=d.groupby(df.trial); nt=t.size(); sw=((t.var(ddof=1)*(nt-1)).sum())/(nt.sum()-len(nt)); tm=t.mean(); tp=df.groupby('trial').part.first()
    g=tm.groupby(tp); two=g.filter(lambda x: len(x)>1); srec_raw=tm[two.index].groupby(tp[two.index]).var(ddof=1).mean() if len(two) else np.nan
    nbar=nt.mean(); srec=max(srec_raw-sw/nbar,0); pmn=g.mean(); kbar=g.size().mean(); sp=max(pmn.var(ddof=1)-srec/kbar-sw/(nbar*kbar),0); return sp,srec,sw
o6=[]
for j in J:
    q=Q[Q.joint==j]; parts=q.part.unique(); grp={p_:g for p_,g in q.groupby('part')}
    for e,nm in EST:
        v=np.array(vc(q,'pk_'+e)); bs=[]
        for _ in range(1000):
            b=pd.concat([grp[p_].assign(part=f'{p_}_{i}',trial=grp[p_].trial+f'_{i}') for i,p_ in enumerate(rng.choice(parts,len(parts)))]); bs.append(vc(b,'pk_'+e))
        bs=np.array(bs); sh=bs/bs.sum(1,keepdims=True)*100; tot=v.sum()
        o6.append(dict(joint=j,estimate=nm,sd_participant=np.sqrt(v[0]),sd_recording=np.sqrt(v[1]),sd_repetition=np.sqrt(v[2]),pct_participant=v[0]/tot*100,pct_recording=v[1]/tot*100,pct_repetition=v[2]/tot*100,
            rec_pct_lo=np.percentile(sh[:,1],2.5),rec_pct_hi=np.percentile(sh[:,1],97.5),part_pct_lo=np.percentile(sh[:,0],2.5),part_pct_hi=np.percentile(sh[:,0],97.5)))
V=pd.DataFrame(o6); V.to_csv(OUT+'/stat_variance_components.csv',index=False); print('== Variance components of peak difference'); print(V.round(1).to_string(index=False))
# ---------- 7: ICC(A,1) on participant means, bootstrap CI
def icc_a1(x,y):
    X=np.c_[x,y]; n,k=X.shape; gm=X.mean(); MSR=k*((X.mean(1)-gm)**2).sum()/(n-1); MSC=n*((X.mean(0)-gm)**2).sum()/(k-1); MSE=((X-X.mean(1,keepdims=True)-X.mean(0,keepdims=True)+gm)**2).sum()/((n-1)*(k-1))
    return (MSR-MSE)/(MSR+(k-1)*MSE+k*(MSC-MSE)/n)
o7=[]
for j in J:
    q=Q[Q.joint==j].groupby('part').mean(numeric_only=True)
    for meas,ml in (('pk','Peak angle'),('rom','ROM')):
        for e,nm in EST:
            x,y=q[f'{meas}_{e}'].values,q[f'{meas}_o'].values; v=icc_a1(x,y); idx=[rng.integers(0,len(x),len(x)) for _ in range(5000)]; b=[icc_a1(x[i],y[i]) for i in idx]
            o7.append(dict(joint=j,measure=ml,estimate=nm,n=len(x),icc=v,ci_lo=np.percentile(b,2.5),ci_hi=np.percentile(b,97.5),sd_omc_between=y.std(ddof=1)))
I=pd.DataFrame(o7); I.to_csv(OUT+'/stat_icc.csv',index=False); print('== ICC(A,1)'); print(I.round(2).to_string(index=False))
