"""Step 14 (revision). Five group-aware repetitions of the 70/15/15 split per data set, one training run each (seed 42).

In these splits all images of a group (GC10-DET: one strip identifier; NEU-DET: crops that overlap on the same piece of
surface) are in the same subset, so the test images are not related to training images through the group.
A  dependence between test and training images in the original split and in the group-aware splits
B  accuracy on the original split (5 seeds) and on the group-aware splits (5 repetitions)
C  image-level and group-level bootstrap inside every new test set
D  spread between repetitions against the uncertainty estimated inside one split
E  ranking of the detectors over the repetitions; corrected resampled t-test (Nadeau and Bengio, 2003)
F  the c / sqrt(n) rule of the original split applied to the new test sets (out-of-sample check)
G  per-class change from the original to the group-aware splits
H  the fall from the original split to the group-aware splits with an approximate interval (it contains the test-set and seed
   uncertainty of the original split and the spread between repetitions, NOT the variability between random partitions)
Output: outputs/derived/split_*.csv
"""
import itertools

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats

from common import CLASS_NAMES, DATA, DATASETS, DERIVED, MODELS, RESULTS, SEEDS5, ap_per_class, ap_weighted, bench_tag, load_run
from rev_common import components, holm, joint_var, theta

pd.set_option("display.width", 250)
REPS, BS = (1, 2, 3, 4, 5), 2000
splits = pd.read_csv(DATA / "splits" / "group_aware_splits.csv")
splits["group"] = splits.group.astype(str)
orig = pd.read_csv(DATA / "splits" / "split_manifest.csv").replace({"dataset": {"gc10-split": "GC10", "neu-det-split": "NEU"}})
group_of = splits[splits.rep == 1].set_index("file").group
raw = pd.read_csv(RESULTS / "rev1_splits_raw.csv")
seed_raw = pd.concat([pd.read_csv(RESULTS / "multiseed_raw.csv"), pd.read_csv(RESULTS / "rev1_multiseed_raw.csv")], ignore_index=True)
seed_raw = seed_raw[seed_raw.Model.isin(MODELS)]


def tag(ds, rep, model):
    return f"{ds}r{rep}__{model}__s42"


# ------------------------------------------------------------------ A. dependence between test and training images
pairs = pd.read_csv(RESULTS / "rev1_neu_pairs_fullres.csv")          # same-class NEU-DET pairs, fine-texture correlation of the overlap at 200 x 200
null = np.load(RESULTS / "rev1_neu_fullres_null.npy")                # the same statistic for 100,000 pairs of different classes
thumb = pd.read_csv(DATA / "splits" / "neu_thumbnail_pairs.csv")     # the 64 x 64 statistic that defined the groups (linked above 0.7)
thumb_link = set(thumb[thumb.fine_ncc > 0.7].file_a + "|" + thumb[thumb.fine_ncc > 0.7].file_b)
pairs["thumb_link"] = (pairs.file_a + "|" + pairs.file_b).isin(thumb_link)
info = dict(null_max=float(np.nanmax(null)), null_q999=float(np.nanquantile(null, 0.999)), thumb_links=len(thumb_link),
            thumb_links_confirmed_05=int((pairs.thumb_link & (pairs.full_ncc > 0.5)).sum()),
            thumb_links_confirmed_08=int((pairs.thumb_link & (pairs.full_ncc > 0.8)).sum()),
            fullres_pairs_05=int((pairs.full_ncc > 0.5).sum()), fullres_pairs_08=int((pairs.full_ncc > 0.8).sum()),
            fullres_05_not_linked=int(((pairs.full_ncc > 0.5) & ~pairs.thumb_link).sum()), fullres_08_not_linked=int(((pairs.full_ncc > 0.8) & ~pairs.thumb_link).sum()))
print("A. NEU-DET overlap at full resolution:", {k: round(v, 3) if isinstance(v, float) else v for k, v in info.items()})


def leak(assign: pd.Series, ds: str, label: str) -> dict:
    """assign: file -> subset.  Share of test images related to a training image."""
    te, tr = assign.index[assign == "test"], set(assign.index[assign == "train"])
    out = dict(dataset=ds, split=label, n_test=len(te), shared_group=float(group_of.reindex(te).isin(set(group_of.reindex(list(tr)))).mean()))
    if ds == "NEU":
        for thr in (0.5, 0.8):
            p = pairs[pairs.full_ncc > thr]
            sa, sb = p.file_a.map(assign), p.file_b.map(assign)
            hit = set(p.file_a[(sa == "test") & (sb == "train")]) | set(p.file_b[(sb == "test") & (sa == "train")])
            out[f"overlap_fullres_{thr}"] = len(hit) / len(te)
            n_img = len(set(p.file_a) | set(p.file_b))
            out[f"images_in_pairs_{thr}"] = n_img / len(assign)
    return out


rows = []
for ds in DATASETS:
    rows.append(leak(orig[orig.dataset == ds].set_index("file").split, ds, "original"))
    for rep in REPS:
        rows.append(leak(splits[(splits.dataset == ds) & (splits.rep == rep)].set_index("file").split, ds, f"group-aware {rep}"))
lk = pd.DataFrame(rows)
lk.to_csv(DERIVED / "split_leakage.csv", index=False)
pd.Series(info).to_csv(DERIVED / "split_neu_overlap_check.csv", header=["value"])
print(lk.round(3).to_string(index=False))
ov = []
for ds in DATASETS:
    T = {rep: set(g.file) for rep, g in splits[(splits.dataset == ds) & (splits.split == "test")].groupby("rep")}
    ov.append((ds, np.mean([len(T[a] & T[b]) / len(T[a]) for a, b in itertools.permutations(T, 2)])))
pd.DataFrame(ov, columns=["dataset", "share"]).to_csv(DERIVED / "split_test_overlap.csv", index=False)
print("share of a test set that is also in the test set of another repetition:", {d: round(v, 3) for d, v in ov})

# ------------------------------------------------------------------ B. accuracy
rows = []
for ds in DATASETS:
    for m in MODELS:
        o = seed_raw[(seed_raw.Dataset == ds) & (seed_raw.Model == m)]
        g = raw[(raw.Dataset == ds) & (raw.Model == m)]
        assert len(o) == 5 and len(g) == 5
        for col, k in (("mAP50", "map50"), ("mAP50-95", "map5095")):
            rows.append(dict(dataset=ds, model=m, metric=k, original_mean=o[col].mean(), original_sd=o[col].std(ddof=1), group_mean=g[col].mean(),
                             group_sd=g[col].std(ddof=1), group_min=g[col].min(), group_max=g[col].max(), change=g[col].mean() - o[col].mean()))
acc = pd.DataFrame(rows)
acc.to_csv(DERIVED / "split_accuracy.csv", index=False)
print("\nB. original split (5 seeds) against group-aware splits (5 repetitions, seed 42)")
print(acc.round(4).to_string(index=False))


# ------------------------------------------------------------------ C. bootstrap inside every new test set
def boot(ds, rep, model, di):
    run = load_run(tag(ds, rep, model))
    names = CLASS_NAMES[ds]
    nc, n = len(names), len(run["order"])
    expect = set(splits[(splits.dataset == ds) & (splits.rep == rep) & (splits.split == "test")].file)
    assert set(run["order"]) == expect, (ds, rep, model)
    rng = np.random.default_rng([2026, 14, di, rep])                              # same weights for the four detectors of a split
    Wi = rng.multinomial(n, np.full(n, 1 / n), size=BS).astype(float)
    codes, uniq = pd.factorize(group_of.reindex(run["order"]))
    Wc = rng.multinomial(len(uniq), np.full(len(uniq), 1 / len(uniq)), size=BS)[:, codes].astype(float)
    pt = ap_per_class(run, np.ones(n), nc)
    ai, ac = ap_weighted(run, nc, Wi), ap_weighted(run, nc, Wc)
    n_inst = np.bincount(run["gt_cls"], minlength=nc)
    out = []
    for c, name in enumerate(names):
        lo, hi = np.nanpercentile(ai[:, c], [2.5, 97.5])
        out.append(dict(dataset=ds, rep=rep, model=model, cls=name, n_inst=int(n_inst[c]), n_img=len(set(run["gt_img"][run["gt_cls"] == c])),
                        n_groups=len(set(codes[run["gt_img"][run["gt_cls"] == c]])), ap=pt[c], se_image=np.nanstd(ai[:, c], ddof=1), hw_image=(hi - lo) / 2,
                        se_group=np.nanstd(ac[:, c], ddof=1)))
    mi, mc = np.nanmean(ai, 1), np.nanmean(ac, 1)
    out.append(dict(dataset=ds, rep=rep, model=model, cls="mAP50", n_inst=int(n_inst.sum()), n_img=n, n_groups=len(uniq), ap=np.nanmean(pt),
                    se_image=mi.std(ddof=1), hw_image=np.subtract(*np.percentile(mi, [97.5, 2.5])) / 2, se_group=mc.std(ddof=1)))
    return out


if __name__ == "__main__":
    jobs = [(ds, rep, m, di) for di, ds in enumerate(DATASETS) for rep in REPS for m in MODELS]
    bt = pd.DataFrame([r for part in Parallel(n_jobs=8)(delayed(boot)(*j) for j in jobs) for r in part])
    bt.to_csv(DERIVED / "split_bootstrap.csv", index=False)
    chk = bt[bt.cls == "mAP50"].merge(raw.rename(columns={"Dataset": "dataset", "Rep": "rep", "Model": "model"}), on=["dataset", "rep", "model"])
    assert (chk.ap - chk.mAP50).abs().max() < 1e-12

    # -------------------------------------------------------------- D. spread between repetitions against within-split uncertainty
    vc = pd.read_csv(DERIVED / "variance_components.csv").set_index(["dataset", "model", "cls"])
    rows = []
    for (ds, m, c), g in bt.groupby(["dataset", "model", "cls"], sort=False):
        rows.append(dict(dataset=ds, model=m, cls=c, n_inst=g.n_inst.mean(), ap_group=g.ap.mean(), ap_original=vc.loc[(ds, m, c), "ap"], var_between=g.ap.var(ddof=1),
                         var_test_image=(g.se_image ** 2).mean(), var_test_group=(g.se_group ** 2).mean(),
                         var_seed_obs=vc.loc[(ds, m, c), "var_seed_obs"], var_inter=vc.loc[(ds, m, c), "var_inter"]))
    sv = pd.DataFrame(rows)
    sv.to_csv(DERIVED / "split_variability.csv", index=False)
    g = sv.groupby(["dataset", "cls"], sort=False)
    pv = g.agg(n_inst=("n_inst", "first"), ap_original=("ap_original", "mean"), ap_group=("ap_group", "mean")).reset_index()
    for k in ("var_between", "var_test_image", "var_test_group", "var_seed_obs", "var_inter"):
        pv[k] = g[k].mean().to_numpy()
    # A single run on a fresh test set varies by var_seed + var_test + var_inter.  The bootstrap variance inside a new test set is
    # var_test + var_inter; the seed component is the between-seed variance of the original split net of its interaction.
    pv["var_seed"] = np.maximum(pv.var_seed_obs - pv.var_inter, 0.0)
    pv["sd_between"] = np.sqrt(pv.var_between)
    pv["sd_predicted_image"] = np.sqrt(pv.var_test_image + pv.var_seed)
    pv["sd_predicted_group"] = np.sqrt(pv.var_test_group + pv.var_seed)
    pv["ratio_image"] = pv.sd_between / pv.sd_predicted_image
    pv["ratio_group"] = pv.sd_between / pv.sd_predicted_group
    pv["change"] = pv.ap_group - pv.ap_original
    pv.to_csv(DERIVED / "split_variability_by_class.csv", index=False)
    # The four detectors are evaluated on the same five test sets and move together, so the pooled between-repetition variance has
    # about len(REPS) - 1 = 4 degrees of freedom, not 16; the repetitions also share test images, which reduces it further.
    dof = len(REPS) - 1
    lo_r, hi_r = np.sqrt(stats.chi2.ppf(0.025, dof) / dof), np.sqrt(stats.chi2.ppf(0.975, dof) / dof)
    pv["outside_image"] = (pv.ratio_image < lo_r) | (pv.ratio_image > hi_r)
    pv["outside_group"] = (pv.ratio_group < lo_r) | (pv.ratio_group > hi_r)
    pv.to_csv(DERIVED / "split_variability_by_class.csv", index=False)
    piv_ = raw.pivot_table(index=["Dataset", "Rep"], columns="Model", values="mAP50")[list(MODELS)]
    r_det = {ds: float(np.mean([np.corrcoef(piv_.loc[ds][a], piv_.loc[ds][b])[0, 1] for a, b in itertools.combinations(MODELS, 2)])) for ds in DATASETS}
    pd.DataFrame([dict(dataset=ds, corr_between_detectors=r_det[ds], dof=dof, range_lo=lo_r, range_hi=hi_r) for ds in DATASETS]).to_csv(
        DERIVED / "split_variability_reference.csv", index=False)
    print(f"\nD/G. per quantity, pooled over detectors (SD between 5 repetitions; predicted = sqrt(test-set variance + net seed variance); "
          f"95 % range of an SD ratio with {dof} df if the prediction is exact: {lo_r:.2f}-{hi_r:.2f}; "
          f"mean correlation of the detectors over the repetitions (mAP@0.5): { {k: round(v, 2) for k, v in r_det.items()} })")
    print("   outside the range, image bootstrap:", pv[pv.outside_image][["dataset", "cls", "ratio_image"]].round(2).to_dict("records"),
          "| group bootstrap:", pv[pv.outside_group][["dataset", "cls", "ratio_group"]].round(2).to_dict("records"))
    print(pv[["dataset", "cls", "n_inst", "ap_original", "ap_group", "change", "sd_between", "sd_predicted_image", "sd_predicted_group", "ratio_image", "ratio_group"]].round(3).to_string(index=False))
    cl = pv[pv.cls != "mAP50"]
    for ds in DATASETS:
        d = cl[cl.dataset == ds]
        print(f"   {ds}: ratio (image bootstrap) median {d.ratio_image.median():.2f}, range {d.ratio_image.min():.2f}-{d.ratio_image.max():.2f}; "
              f"(group bootstrap) median {d.ratio_group.median():.2f}, range {d.ratio_group.min():.2f}-{d.ratio_group.max():.2f}; "
              f"pooled over classes {np.sqrt(d.var_between.sum() / (d.var_test_image + d.var_seed).sum()):.2f} / {np.sqrt(d.var_between.sum() / (d.var_test_group + d.var_seed).sum()):.2f}")

    # -------------------------------------------------------------- E. ranking over the repetitions
    rows, prs = [], []
    for ds in DATASETS:
        piv = raw[raw.Dataset == ds].pivot(index="Rep", columns="Model", values="mAP50")[list(MODELS)]
        rank = piv.rank(axis=1, ascending=False)
        k, n_m = len(piv), len(MODELS)
        W = 12 * ((rank.sum() - k * (n_m + 1) / 2) ** 2).sum() / (k ** 2 * (n_m ** 3 - n_m))
        fr = stats.friedmanchisquare(*[piv[m] for m in MODELS])
        for m in MODELS:
            rows.append(dict(dataset=ds, model=m, mean=piv[m].mean(), first=int((rank[m] == 1).sum()), last=int((rank[m] == n_m).sum()), mean_rank=rank[m].mean(),
                             kendall_w=W, friedman_p=fr.pvalue, values=" ".join(f"{v:.3f}" for v in piv[m])))
        sp = splits[splits.dataset == ds].groupby(["rep", "split"]).size().unstack()
        ratio = (sp.test / sp.train).mean()                                         # n_test / n_train of the corrected resampled t-test
        for a, b in itertools.combinations(MODELS, 2):
            d = (piv[a] - piv[b]).to_numpy()
            se_c = np.sqrt((1 / k + ratio) * d.var(ddof=1))
            t = d.mean() / se_c
            half = stats.t.ppf(0.975, k - 1) * se_c
            prs.append(dict(dataset=ds, a=a, b=b, diff=d.mean(), n_pos=int((d > 0).sum()), lo=d.mean() - half, hi=d.mean() + half, p_corrected=2 * stats.t.sf(abs(t), k - 1),
                            p_uncorrected=stats.ttest_1samp(d, 0).pvalue))
    rk, pr = pd.DataFrame(rows), pd.DataFrame(prs)
    pr["p_corrected_holm"] = np.concatenate([holm(pr[pr.dataset == ds].p_corrected) for ds in DATASETS])
    rk.to_csv(DERIVED / "split_ranking.csv", index=False)
    pr.to_csv(DERIVED / "split_pairwise.csv", index=False)
    print("\nE. mAP@0.5 over the five group-aware repetitions")
    print(rk.round(3).to_string(index=False))
    print(pr.assign(pair=pr.a + " - " + pr.b)[["dataset", "pair", "diff", "n_pos", "lo", "hi", "p_uncorrected", "p_corrected", "p_corrected_holm"]].round(4).to_string(index=False))

    # -------------------------------------------------------------- F. the rule of the original split on the new test sets
    fits = pd.read_csv(DERIVED / "sampling_rule_fits.csv")
    f0 = fits[(fits.quantity == "single run") & (fits.n == "n_inst") & (fits.form == "c/sqrt(n)")].iloc[0]
    cls_ = bt[bt.cls != "mAP50"].groupby(["dataset", "rep", "cls"], sort=False).agg(n_inst=("n_inst", "first"), n_img=("n_img", "first"), ap=("ap", "mean"),
                                                                                   hw=("hw_image", "mean")).reset_index()
    un = cls_[cls_.ap < 0.9].copy()
    un["predicted"] = f0.c / np.sqrt(un.n_inst)
    un["rel_err"] = un.predicted / un.hw - 1
    un["inside"] = np.abs(np.log(un.predicted / un.hw)) <= np.log(f0.new_class_factor)
    un.to_csv(DERIVED / "split_rule_validation.csv", index=False)
    lr = stats.linregress(np.log(un.n_inst), np.log(un.hw))
    print(f"\nF. rule of the original split, half-width = {f0.c:.3f} / sqrt(n), on {len(un)} class x repetition cases with AP < 0.9 (not used for the fit)")
    print(f"   median |relative error| {un.rel_err.abs().median():.3f}, 90th percentile {un.rel_err.abs().quantile(0.9):.3f}, max {un.rel_err.abs().max():.3f} | "
          f"inside the predicted factor {f0.new_class_factor:.2f}: {un.inside.mean():.3f} | c refitted on the new cases {np.exp((np.log(un.hw) + 0.5 * np.log(un.n_inst)).mean()):.3f} | "
          f"free slope {lr.slope:.3f} +- {1.96 * lr.stderr:.3f}")
    print("   by data set:", un.groupby("dataset").apply(lambda d: pd.Series(dict(cases=len(d), median_abs=d.rel_err.abs().median(), inside=d.inside.mean(),
                                                                               c=np.exp((np.log(d.hw) + 0.5 * np.log(d.n_inst)).mean()))), include_groups=False).round(3).to_dict("index"))
    rare = cls_[cls_.cls.isin(["rolled_pit", "crease"])]
    print("   rare classes per repetition (instances, mean AP, mean half-width):")
    print(rare.pivot(index="cls", columns="rep", values=["n_inst", "ap", "hw"]).round(2).to_string())

    # -------------------------------------------------------------- H. the fall from the original split to the group-aware splits
    # original side: joint standard error (test images and seeds) of the mean over the five seeds, and of the mean over all 20 runs
    # group side: standard deviation between the repetitions, with the variance of the mean inflated for the overlap between
    #             repetitions as in the corrected resampled t-test; t quantile with len(REPS) - 1 degrees of freedom
    rows = []
    k = len(REPS)
    tq = stats.t.ppf(0.975, k - 1)
    for di, ds in enumerate(DATASETS):
        sp = splits[splits.dataset == ds].groupby(["rep", "split"]).size().unstack()
        infl = 1 / k + (sp.test / sp.train).mean()
        for what in ["mAP50", *CLASS_NAMES[ds]]:
            per = {}                                                       # per detector: original side
            for mi, m in enumerate(MODELS):
                th, pt = theta([bench_tag(ds, m, sd) for sd in SEEDS5], ds, what)
                per[m] = (th, pt, components(th, pt)["var_inter"])
            g_all = bt[(bt.dataset == ds) & (bt.cls == what)].pivot(index="rep", columns="model", values="ap")[list(MODELS)]
            units = [(m, per[m][0].mean(0), per[m][1].mean(), per[m][1].var(ddof=1) / len(SEEDS5), per[m][2] / len(SEEDS5), len(SEEDS5) - 1, g_all[m])
                     for m in MODELS] if what == "mAP50" else []
            th_all = np.stack([per[m][0].mean(0) for m in MODELS]).mean(0)   # mean over the 20 runs
            units.append(("all", th_all, np.mean([per[m][1].mean() for m in MODELS]), sum(per[m][1].var(ddof=1) for m in MODELS) / len(SEEDS5) / len(MODELS) ** 2,
                          sum(per[m][2] for m in MODELS) / len(SEEDS5) / len(MODELS) ** 2, len(MODELS) * (len(SEEDS5) - 1), g_all.mean(1)))
            for ui, (name, d_img, point, v_seed, v_int, df_seed, g) in enumerate(units):
                se_o = np.sqrt(joint_var(d_img, np.sqrt(v_seed), v_int))        # variance itself: the t quantile below supplies the tails
                se_g = np.sqrt(infl * g.var(ddof=1))
                diff, se = g.mean() - point, np.sqrt(se_o ** 2 + se_g ** 2)
                rows.append(dict(dataset=ds, model=name, cls=what, original=point, group=g.mean(), diff=diff, se_original=se_o, se_group=se_g, se=se,
                                 lo=diff - tq * se, hi=diff + tq * se, p=2 * stats.t.sf(abs(diff / se), k - 1)))
    fall = pd.DataFrame(rows)
    fall.to_csv(DERIVED / "split_fall.csv", index=False)
    print("\nH. group-aware mean minus original-split mean, with an approximate 95 % interval (t, 4 df)")
    print(fall[(fall.cls == "mAP50")].round(4).to_string(index=False))
    c_ = fall[(fall.cls != "mAP50")]
    print(c_.round(3).to_string(index=False))
    print("   classes whose interval excludes zero:", c_[(c_.lo > 0) | (c_.hi < 0)][["dataset", "cls", "diff"]].round(3).to_dict("records"))

