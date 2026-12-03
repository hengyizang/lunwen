# Sensitivity to the 16 reference-suspect recordings.
# The suspect recordings are read from the package (aligned as the reference-valid ones). Training is the e3_methods.py linear fusion
# and fusion + phase correction, leave-one-participant-out per joint.
#   variant 'valid-trained'  : training on reference-valid recordings of the other participants (as in the main analysis);
#                              applied to valid AND suspect recordings of the held-out participant.
#   variant 'all-trained'    : training also includes the suspect recordings of the other participants.
import numpy as np, pandas as pd, pickle, sys, os, warnings; warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import e3_methods as M
from data_io import load_T, OUT
FS = M.FS
from scipy import stats
from scipy.signal import find_peaks
E = OUT
J = ['Knee', 'Shoulder', 'Elbow']; FP = 'fusion + phase correction'; LF = 'linear fusion'; APP = 'app as recorded'; IMU = 'IMU as recorded'

def run2(TT, train_ok):
    """e3_methods.run restricted to linear fusion and fusion + phase correction, with an explicit training set.
    Loops over every participant who has any recording of the joint; trains on train_ok recordings of the others."""
    pred = {m: {} for m in (APP, IMU, LF, FP)}
    for j in J:
        kj = [k for k in TT if TT[k]['joint'] == j]
        for p in sorted({TT[k]['part'] for k in kj}):
            trk = [k for k in kj if TT[k]['part'] != p and train_ok(k)]; tek = [k for k in kj if TT[k]['part'] == p]
            cat = lambda f: np.concatenate([f(k) for k in trk])
            y = cat(lambda k: TT[k]['o'][TT[k]['w']][::M.SUB]); A = cat(lambda k: TT[k]['a'][TT[k]['w']][::M.SUB]); I = cat(lambda k: TT[k]['i'][TT[k]['w']][::M.SUB])
            wf = np.linalg.lstsq(np.c_[np.ones_like(A), A, I], y, rcond=None)[0]
            fus = lambda a, i: wf[0] + wf[1] * a + wf[2] * i
            X = []; Y = []
            for k in trk:
                d = TT[k]; e = fus(d['a'], d['i']); w = d['w']; we = M.ewin(e, d['t']); X.append(M.four(M.phase(e))[w][::M.SUB]); Y.append(((d['o'] - e) / e[we].std())[w][::M.SUB])
            X = np.vstack(X); cpf = np.linalg.lstsq(np.c_[np.ones(len(X)), X], np.concatenate(Y), rcond=None)[0]
            addp = lambda e, t, c: e + e[M.ewin(e, t)].std() * (c[0] + M.four(M.phase(e)) @ c[1:])
            for k in tek:
                d = TT[k]; a, i, w = d['a'], d['i'], d['w']; f = fus(a, i)
                pred[APP][k] = a; pred[IMU][k] = i; pred[LF][k] = f; pred[FP][k] = addp(f, d['t'], cpf)
    return pred

def per_rec(pred, TT):
    rm = lambda x, y: np.sqrt(np.mean((x - y) ** 2)); rows = []; reps = []
    for kind in pred:
        for k in pred[kind]:
            d = TT[k]; w = d['w']; o = d['o'][w]; c = pred[kind][k][w]; sgn = -1 if d['joint'] in ('Knee', 'Elbow') else 1
            rows.append(dict(kind=kind, joint=d['joint'], part=d['part'], group=k[0], trial=k[1], suspect=(d['cls'] == 'suspect'), rmse=rm(o, c)))
            pk, _ = find_peaks(sgn * o, prominence=np.ptp(o) * 0.4, distance=FS); ed = [0] + [int((pk[q] + pk[q + 1]) / 2) for q in range(len(pk) - 1)] + [len(o)]
            for q in range(len(pk)):
                so, sc = o[ed[q]:ed[q + 1]], c[ed[q]:ed[q + 1]]; po, pc = (so.min(), sc.min()) if sgn < 0 else (so.max(), sc.max())
                reps.append(dict(kind=kind, joint=d['joint'], part=d['part'], trial=k[1], suspect=(d['cls'] == 'suspect'), peak_d=pc - po))
    return pd.DataFrame(rows), pd.DataFrame(reps)

def summarise(R, P, variant):
    wav = []; sus = []; bas = []; wil = []
    for j in J:
        for setname, sel in (('162 valid', ~R.suspect), ('178 valid + suspect', R.suspect | ~R.suspect)):
            for kind in (APP, IMU, LF, FP):
                pr = R[sel & (R.kind == kind) & (R.joint == j)].groupby('part').rmse.mean()
                wav.append(dict(variant=variant, joint=j, set=setname, method=kind, n_participants=len(pr), n_recordings=int((sel & (R.kind == kind) & (R.joint == j)).sum()),
                                rmse_median=pr.median(), q1=pr.quantile(.25), q3=pr.quantile(.75)))
        for kind in (APP, IMU, LF, FP):
            r = R[R.suspect & (R.kind == kind) & (R.joint == j)].rmse
            sus.append(dict(variant=variant, joint=j, method=kind, n_recordings=len(r), rmse_median=r.median(), rmse_min=r.min(), rmse_max=r.max()))
        for kind in (APP, IMU, FP):
            p = P[(P.kind == kind) & (P.joint == j)]; mb, sb = M.ba(p.peak_d, p.part)
            bas.append(dict(variant=variant, joint=j, set='178 valid + suspect', method=kind, n_reps=len(p), n_participants=p.part.nunique(), peak_bias=mb, loa_lo=mb - 1.96 * sb, loa_hi=mb + 1.96 * sb, loa_width=3.92 * sb))
        base = R[(R.kind == APP) & (R.joint == j)].groupby('part').rmse.mean(); fp = R[(R.kind == FP) & (R.joint == j)].groupby('part').rmse.mean().reindex(base.index)
        wil.append(dict(variant=variant, joint=j, set='178 valid + suspect', n_participants=len(base), app_median=base.median(), fusion_phase_median=fp.median(),
                        better_pct=(fp < base).mean() * 100, wilcoxon_p=stats.wilcoxon(base, fp).pvalue))
    return [pd.DataFrame(x) for x in (wav, sus, bas, wil)]

if __name__ == '__main__':
    Ts = load_T(('suspect',))
    print('suspect recordings', len(Ts), pd.Series([d['joint'] for d in Ts.values()]).value_counts().to_dict())
    T = M.T; TT = dict(T); TT.update(Ts)
    pickle.dump(Ts, open(E + '/T_suspect.pkl', 'wb')); pickle.dump(TT, open(E + '/T178.pkl', 'wb'))
    out = {}
    for variant, ok in (('valid-trained', lambda k: k in T), ('all-trained', lambda k: True)):
        pred = run2(TT, ok); R, P = per_rec(pred, TT)
        if variant == 'valid-trained':
            ref = pickle.load(open(E + '/pred.pkl', 'rb'))   # check: identical to e3 on the 162 valid
            dev = max(np.abs(pred[FP][k] - ref[FP][k]).max() for k in T); print('max |fusion+phase - e3 pred| on valid recordings:', dev)
            pickle.dump(pred, open(E + '/pred178_validtrained.pkl', 'wb'))
        R.to_csv(f'{E}/A_trials_{variant}.csv', index=False)
        out[variant] = summarise(R, P, variant)
    for q, nm in enumerate(('A_waveform_rmse', 'A_suspects_only', 'A_peak_BA_178', 'A_wilcoxon_178')):
        D = pd.concat([out[v][q] for v in out]); D.to_csv(f'{E}/{nm}.csv', index=False)
        pd.set_option('display.width', 250); print('==', nm); print(D.round(3).to_string(index=False))
