"""Audit fixed Zenodo archives and fit C11 regression with geometry-only descriptors."""
import argparse
import csv
import hashlib
import io
import json
import zipfile
from collections import Counter
from pathlib import Path

import numpy as np
import sklearn
from sklearn.ensemble import ExtraTreesRegressor
from sklearn.metrics import mean_absolute_error, r2_score

BASE = Path(__file__).resolve().parent
DIGESTS = {'v1':'3ec26914e6a28429881f5bc3d434bd8b','v2':'9f269c5042b59fbc0703aab521eea5ec'}

def write_table(name, rows):
    with (BASE/name).open('w', newline='') as stream:
        w = csv.DictWriter(stream, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

def load(path, prefix):
    X, Y, families = [], [], []
    with zipfile.ZipFile(path) as z:
        for key in sorted(z.namelist()):
            if not key.startswith(prefix+'clean48_') or not key.endswith('__X.npy'):
                continue
            family = key.removeprefix(prefix+'clean48_').removesuffix('__X.npy')
            def arr(suffix):
                return np.load(io.BytesIO(z.read(key.replace('__X.npy', suffix))),allow_pickle=False)
            x, y, frac = arr('__X.npy'), arr('__y.npy'), arr('__frac.npy')
            assert x.shape[1:]==(48,48) and y.shape==(len(x),6) and np.isfinite(y).all()
            assert np.isin(x,[0,1]).all() and np.allclose(x.mean((1,2)),frac)
            X.append(x)
            Y.append(y)
            families.extend([family]*len(x))
    return np.concatenate(X), np.concatenate(Y), np.array(families)

def identities(x):
    return [row.tobytes() for row in np.packbits(x.reshape(len(x),-1),axis=1)]

def variants(x):
    rotations = [np.rot90(x,k,axes=(1,2)) for k in range(4)]
    return [min(ss) for ss in zip(*[identities(a) for a in rotations+[r[:,::-1,:] for r in rotations]])]

def features(x):
    # Translation-sensitive 6x6 pooled geometry, solid fraction, and interface lengths.
    pooled=x.reshape(-1,6,8,6,8).mean((2,4)).reshape(-1,36)
    return np.column_stack([pooled,x.mean((1,2))]+[(x!=np.roll(x,1,axis=a)).mean((1,2)) for a in (1,2)])

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--old',type=Path,required=True)
    p.add_argument('--current',type=Path,default=BASE/'raw/MetaXFam-D-2.0.0.zip')
    args=p.parse_args()
    sources={}
    for version,path in [('v1',args.old),('v2',args.current)]:
        data=path.read_bytes()
        assert hashlib.md5(data).hexdigest()==DIGESTS[version]
        sources[version]=dict(bytes=len(data),md5=DIGESTS[version],sha256=hashlib.sha256(data).hexdigest())
    audit={'packages':sources,'numpy':np.__version__,'scikit_learn':sklearn.__version__}
    sets={}
    split_rows=[]
    for label,path,prefix in [('v1',args.old,'data/'),('v2_benchmark',args.current,'zenodo_metaxfam_v2/data_benchmark/'),('v2_pool',args.current,'zenodo_metaxfam_v2/data_full_pool/')]:
        x,y,fam=load(path,prefix)
        exact=identities(x)
        canonical=variants(x)
        counts=Counter(exact)
        unique_families=np.unique(fam)
        subsets=[set(k for k,f in zip(exact,fam) if f==family) for family in unique_families]
        family_freq=Counter(k for s in subsets for k in s)
        audit[label]=dict(rows=len(x),families=len(unique_families),unique_exact=len(counts),
            unique_up_to_grid_D4=len(set(canonical)),unique_within_families_sum=sum(map(len,subsets)),
            hashes_in_multiple_families=sum(n>1 for n in family_freq.values()))
        sets[label]=set(counts)
        rng=np.random.default_rng(20261203)
        perm=rng.permutation(len(x))
        train,test=np.split(perm,[len(x)*3//4])
        for kind,ids in [('exact',exact),('D4',canonical)]:
            tr={ids[i] for i in train}
            split_rows.append(dict(release=label,identity=kind,train=len(train),test=len(test),test_with_train_match=sum(ids[i] in tr for i in test)))
        if label=='v2_benchmark':
            examples=[]
            for family in unique_families:
                members=np.flatnonzero(fam==family)
                for i in [members[0],members[len(members)//2],members[-1]]:
                    row=dict(index=int(i),family=family,solid_fraction=x[i].mean(),packed_mask_hex=exact[i].hex())
                    row.update(dict(zip(['C11','C12','C13','C22','C23','C33'],y[i])))
                    examples.append(row)
            write_table('representative_54.csv',examples)
            feat=features(x)
            all_results=[]
            split_members=[]
            # Use the same single predeclared four-family draw for the two protocols.
            trfam=sorted(np.random.default_rng(7).choice(unique_families,4,replace=False))
            tr=np.flatnonzero(np.isin(fam,trfam)); te=np.flatnonzero(~np.isin(fam,trfam))
            indices=[('4_families_vs_14',tr,te)]
            pooled=np.random.default_rng(20261203).permutation(len(x))
            indices.append(('random_688_vs_2408',pooled[:len(tr)],pooled[len(tr):]))
            shared_test=np.intersect1d(indices[0][2],indices[1][2])
            paired=[]
            for name,train,test in indices:
                model=ExtraTreesRegressor(n_estimators=96,min_samples_leaf=2,random_state=20261203,n_jobs=1)
                pred=model.fit(feat[train],y[train,0]).predict(feat[test])
                common_pred=model.predict(feat[shared_test])
                paired.append(dict(protocol=name,train_n=len(train),shared_test_n=len(shared_test),R2=float(r2_score(y[shared_test,0],common_pred)),MAE=float(mean_absolute_error(y[shared_test,0],common_pred))))
                grouping=[('all',np.ones(len(test),dtype=bool))]+[(f,fam[test]==f) for f in np.unique(fam[test])]
                for f,mask in grouping:
                    all_results.append(dict(protocol=name,family=f,train_n=len(train),test_n=int(mask.sum()),
                        R2=float(r2_score(y[test[mask],0],pred[mask])),MAE=float(mean_absolute_error(y[test[mask],0],pred[mask]))))
                for group,ix in [('train',train),('test',test)]:
                    split_members.extend(dict(protocol=name,scope=group,index=int(i),family=fam[i],sha256=hashlib.sha256(exact[i]).hexdigest()) for i in ix)
            write_table('baseline.csv',all_results)
            write_table('shared_test.csv',paired)
            import gzip
            with gzip.GzipFile(filename=str(BASE/'split_manifest.csv.gz'),mode='wb',mtime=0) as zz:
                with io.TextIOWrapper(zz,encoding='utf-8',newline='') as stream:
                    w=csv.DictWriter(stream,fieldnames=list(split_members[0]));w.writeheader();w.writerows(split_members)
    audit['benchmark_exact_in_pool']=len(sets['v2_benchmark'] & sets['v2_pool'])
    audit['benchmark_exact_in_v1']=len(sets['v2_benchmark'] & sets['v1'])
    write_table('duplicate_split.csv',split_rows)
    (BASE/'audit.json').write_text(json.dumps(audit,indent=2)+'\n')
    with zipfile.ZipFile(args.current) as z:
        reported=json.loads(z.read('zenodo_metaxfam_v2/audit/benchmark_v2.json'))
    write_table('author_v2_results.csv',[dict(target=k.split('|')[0],model=k.split('|')[1],**v) for k,v in reported.items() if '|' in k])

if __name__=='__main__':
    main()
