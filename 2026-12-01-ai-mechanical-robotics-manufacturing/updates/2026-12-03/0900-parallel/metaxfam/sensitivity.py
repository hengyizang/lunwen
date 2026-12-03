"""Compare a fixed mixed-family model with 20 four-family C11 models on shared test rows."""
import csv
from pathlib import Path
import sys
import numpy as np
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from audit import BASE, features, load

def model():
    return ExtraTreesRegressor(n_estimators=96,min_samples_leaf=2,random_state=20261203,n_jobs=1)

def main():
    x,y,families=load(BASE/'raw/MetaXFam-D-2.0.0.zip','zenodo_metaxfam_v2/data_benchmark/')
    geometry=features(x)
    target=y[:,0]
    fams=np.unique(families)
    rng=np.random.default_rng(7)
    subsets=[]
    while len(subsets)<20:
        sub=tuple(sorted(rng.choice(fams,4,replace=False)))
        if sub not in subsets:
            subsets.append(sub)
    permutation=np.random.default_rng(20261203).permutation(len(x))
    mixed_train=permutation[:688]
    mixed_test=permutation[688:]
    mixed_model=model().fit(geometry[mixed_train],target[mixed_train])
    rows=[]
    for sub in subsets:
        train=np.flatnonzero(np.isin(families,sub))
        shared=mixed_test[~np.isin(families[mixed_test],sub)]
        novel_model=model().fit(geometry[train],target[train])
        mixed_pred=mixed_model.predict(geometry[shared])
        novel_pred=novel_model.predict(geometry[shared])
        mixed_r2=r2_score(target[shared],mixed_pred)
        novel_r2=r2_score(target[shared],novel_pred)
        rows.append(dict(training_families='|'.join(sub),n_train_each=len(train),n_shared_test=len(shared),
                         mixed_R2=mixed_r2,heldout_R2=novel_r2,paired_R2_gap=mixed_r2-novel_r2,
                         mixed_MAE=mean_absolute_error(target[shared],mixed_pred),
                         heldout_MAE=mean_absolute_error(target[shared],novel_pred)))
    out=Path(sys.argv[1]) if len(sys.argv)>1 else BASE/'sensitivity_20.csv'
    with out.open('w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for k in ['mixed_R2','heldout_R2','paired_R2_gap','mixed_MAE','heldout_MAE']:
        print(k,np.quantile([r[k] for r in rows],[0,.25,.5,.75,1]))
    print('mixed wins',sum(r['paired_R2_gap']>0 for r in rows))
if __name__=='__main__':
    main()
