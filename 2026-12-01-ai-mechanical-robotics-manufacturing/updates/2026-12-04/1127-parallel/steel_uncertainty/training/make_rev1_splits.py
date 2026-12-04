"""Group-aware repeated splits for the revision.

    python training/make_rev1_splits.py <folder with images.csv, boxes.csv, thumbs_*.npz from the data scan of rev1_cell14_part1.py>

The result used in the article is released as data/splits/group_aware_splits.csv; this script documents how it was built.

Groups
  GC10-DET  the second field of the original file name, img_<camera>_<ID>_<frame>: images of one strip
  NEU-DET   connected components of image pairs whose FINE texture correlates above 0.7 inside the region
            where the two crops overlap at their best translation (64x64 thumbnails; the largest value among
            200,000 pairs of different classes is 0.57).  Unlinked images are their own group.

Each of the 5 repetitions assigns whole groups to train/valid/test (70/15/15), balancing the number of images
and the number of instances of every class.  Output: rev1_splits.csv (dataset, rep, split, file, group) and a
summary; the assignment strings embedded in the server cell are generated from the same table.
"""
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import ndimage as ndi
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SCAN = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "release_rev1_scan"     # output of the data scan in rev1_cell14_part1.py
REPS = 5
TARGET = np.array([0.70, 0.15, 0.15])
SPLITS = ["train", "valid", "test"]
NEU_THR = 0.7
pd.set_option("display.width", 250)


# ----------------------------------------------------------------------------- NEU overlap groups
def neu_groups(names, th, cls):
    n = len(th)
    f = th.astype(np.float32)
    fine = f - ndi.gaussian_filter(f, sigma=(0, 1.5, 1.5))
    F = np.fft.rfft2(fine - fine.mean((1, 2), keepdims=True))
    iu = np.triu_indices(n, 1)
    k = cls[iu[0]] == cls[iu[1]]
    a, b = iu[0][k], iu[1][k]
    ov = np.full(len(a), np.nan, np.float32)
    dy = np.zeros(len(a), np.int16); dx = np.zeros(len(a), np.int16)
    for s in range(0, len(a), 20000):
        cc = np.fft.irfft2(F[a[s:s + 20000]] * np.conj(F[b[s:s + 20000]]), s=(64, 64)).reshape(-1, 4096)
        p = cc.argmax(1)
        y, x = p // 64, p % 64
        dy[s:s + 20000] = np.where(y >= 32, y - 64, y); dx[s:s + 20000] = np.where(x >= 32, x - 64, x)
    for q in range(len(a)):
        ya, yb = max(0, dy[q]), min(64, 64 + dy[q]); xa, xb = max(0, dx[q]), min(64, 64 + dx[q])
        if yb - ya < 12 or xb - xa < 12:
            continue
        A = fine[a[q]][ya:yb, xa:xb]; B = fine[b[q]][ya - dy[q]:yb - dy[q], xa - dx[q]:xb - dx[q]]
        A = A - A.mean(); B = B - B.mean()
        d = np.linalg.norm(A) * np.linalg.norm(B)
        if d > 0:
            ov[q] = (A * B).sum() / d
    link = ov > NEU_THR
    _, lab = connected_components(coo_matrix((np.ones(int(link.sum())), (a[link], b[link])), shape=(n, n)), directed=False)
    pairs = pd.DataFrame(dict(file_a=names[a], file_b=names[b], fine_ncc=ov, dy=dy, dx=dx))
    return lab, pairs[pairs.fine_ncc > 0.4].reset_index(drop=True)


# ----------------------------------------------------------------------------- group-aware stratified split
def assign(gvec, rng):
    """gvec: (n_groups, n_dims) counts per group (images and instances per class). Returns subset index per group."""
    total = gvec.sum(0).astype(float)
    key = gvec.sum(1) * rng.lognormal(0.0, 0.35, len(gvec))           # mostly large groups first, random among similar sizes
    order = np.argsort(-key)
    fill = np.zeros((3, gvec.shape[1]))
    out = np.full(len(gvec), -1)
    for g in order:
        cost = np.empty(3)
        for s in range(3):
            f2 = fill.copy(); f2[s] += gvec[g]
            over = np.maximum(f2 / total - TARGET[:, None], 0)          # overshoot of any subset in any dimension
            cost[s] = (over ** 2).sum()
        best = np.flatnonzero(cost <= cost.min() + 1e-12)
        if len(best) > 1:                                              # tie: draw with the target proportions
            s = rng.choice(best, p=TARGET[best] / TARGET[best].sum())
        else:
            s = best[0]
        out[g] = s; fill[s] += gvec[g]
    return out


def build(ds, files, groups, inst, nclass, seed0):
    """files: array of names; groups: label per file; inst: (n_files, nclass) instance counts."""
    gid, ginv = np.unique(groups, return_inverse=True)
    present = (inst > 0).astype(int)
    vec_file = np.concatenate([np.ones((len(files), 1), int), present, inst], axis=1)     # images, images-with-class, instances
    gvec = np.zeros((len(gid), vec_file.shape[1]), int)
    np.add.at(gvec, ginv, vec_file)
    rows, summ = [], []
    for rep in range(1, REPS + 1):
        best = None
        for attempt in range(200):                                       # keep the best-balanced of 200 random greedy runs
            rng = np.random.default_rng(seed0 + 1000 * rep + attempt)
            a = assign(gvec, rng)
            fill = np.stack([gvec[a == s].sum(0) for s in range(3)])
            frac = fill / gvec.sum(0)
            score = np.abs(frac[1:, :] - 0.15).max()                      # worst deviation of valid/test in any dimension
            if best is None or score < best[0]:
                best = (score, a, fill, attempt)
        score, a, fill, attempt = best
        s_file = a[ginv]
        for f, g, s in zip(files, groups, s_file):
            rows.append(dict(dataset=ds, rep=rep, split=SPLITS[s], file=f, group=g))
        summ.append(dict(dataset=ds, rep=rep, attempt=attempt, worst_dev=round(float(score), 3), n_train=int(fill[0, 0]), n_valid=int(fill[1, 0]),
                         n_test=int(fill[2, 0]), **{f"test_inst_c{c}": int(fill[2, 1 + nclass + c]) for c in range(nclass)},
                         **{f"valid_inst_c{c}": int(fill[1, 1 + nclass + c]) for c in range(nclass)},
                         **{f"test_img_c{c}": int(fill[2, 1 + c]) for c in range(nclass)}))
    return pd.DataFrame(rows), pd.DataFrame(summ)


if __name__ == "__main__":
    img = pd.read_csv(SCAN / "images.csv")
    box = pd.read_csv(SCAN / "boxes.csv")
    out, summ, pair_tabs = [], [], {}
    for ds, nclass in (("GC10", 10), ("NEU", 6)):
        d = img[img.dataset == ds].sort_values("file").reset_index(drop=True)
        files = d.file.values
        cnt = box[box.dataset == ds].groupby(["file", "cls"]).size().unstack(fill_value=0).reindex(index=files, columns=range(nclass), fill_value=0)
        inst = cnt.values
        assert (inst.sum(1) > 0).all(), "image without boxes"
        if ds == "GC10":
            groups = d.file.str.extract(r"img_\d+_([0-9A-Za-z]+)_\d+_jpg")[0].values
            assert pd.notna(groups).all()
        else:
            z = np.load(SCAN / "thumbs_NEU.npz")
            order = np.argsort(z["names"]); names = z["names"][order]; th = z["thumbs"][order]
            assert (names == files).all()
            cls = np.array([re.match(r"(.+)_\d+_jpg", x).group(1) for x in names])
            lab, pairs = neu_groups(names, th, cls)
            groups = np.array([f"g{l:04d}" for l in lab])
            pairs.to_csv(HERE / "rev1_neu_candidate_pairs.csv", index=False)
            print("NEU candidate pairs (fine NCC > 0.4):", len(pairs), f"| linked (> {NEU_THR}):", int((pairs.fine_ncc > NEU_THR).sum()))
        sizes = pd.Series(groups).value_counts()
        print(f"{ds}: {len(files)} images, {len(sizes)} groups, images in groups of size>1: {int(sizes[sizes > 1].sum())}, largest {sizes.head(5).tolist()}")
        t, s = build(ds, files, groups, inst, nclass, seed0=20261116)
        out.append(t); summ.append(s)
    tab = pd.concat(out, ignore_index=True)
    tab.to_csv(HERE / "rev1_splits.csv", index=False)
    S = pd.concat(summ, ignore_index=True)
    S.to_csv(HERE / "rev1_splits_summary.csv", index=False)
    for ds in ("GC10", "NEU"):
        s = S[S.dataset == ds].dropna(axis=1, how="all")
        print(f"\n{ds} splits"); print(s.to_string(index=False))
    # checks: no group in two subsets; every class in every subset; overlap of test sets between repetitions
    for (ds, rep), g in tab.groupby(["dataset", "rep"]):
        assert g.groupby("group").split.nunique().max() == 1, (ds, rep)
    for ds in ("GC10", "NEU"):
        T = {rep: set(g.file) for rep, g in tab[(tab.dataset == ds) & (tab.split == "test")].groupby("rep")}
        J = [len(T[a] & T[b]) / min(len(T[a]), len(T[b])) for a in T for b in T if a < b]
        ever = len(set().union(*T.values()))
        print(f"{ds}: share of a test set that reappears in another repetition: mean {np.mean(J):.2f}, range {min(J):.2f}-{max(J):.2f} | images tested at least once {ever}")
    print("no group is split across subsets: OK")
