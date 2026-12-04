"""Recompute the paper's headline numbers from data/per_motion.csv alone, with numpy and the standard library, and compare
them with the shipped result file paper/figures/fig_data.json (to 1e-9) and the printed macros of paper/numbers.tex.

    python3 scripts/from_csv.py [data/per_motion.csv]

Recomputed independently of the analysis code: the two trackers' 2x2 agreement counts and Cohen's kappa; the longest
flight's AUROC for failure, pooled and within prompt, under each tracker; the executed rate per band of longest flight;
and the pooled and within-band AUROC of foot skating, penetration, foot height and XCoM outside support. An AUROC here
is the concordance over (failed, executed) pairs in the same group (prompt or flight band), ties counting half, as in
main_analysis.band_auroc. Exits 1 on any mismatch.
"""
import csv, json, os, re, sys
import numpy as np

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
TRACKERS = (("protomotions", "pm"), ("gmt", "gmt"))
BANDS = [(0.0, 0.2, "lt02"), (0.2, 0.3, "02to03"), (0.3, 0.4, "03to04"), (0.4, 99.0, "ge04")]   # main_analysis.BANDS
METRICS = (("skate", "skate"), ("penetration", "pen"), ("float_height", None), ("xcom_outside", "xcom"))


def avg_ranks(x):
    """1-based ranks, ties sharing their average rank."""
    _, inv, cnt = np.unique(x, return_inverse=True, return_counts=True)
    return (np.cumsum(cnt) - cnt + (cnt + 1) / 2)[inv]


def auroc(score, fail, group):
    """Mann-Whitney concordance of score with failure over (failed, executed) pairs within each group."""
    num = den = 0.0
    for g in np.unique(group):
        s, f = score[group == g], fail[group == g]
        npos, nneg = f.sum(), (~f).sum()
        if npos and nneg:
            num += avg_ranks(s)[f].sum() - npos * (npos + 1) / 2
            den += npos * nneg
    return num / den


def kappa(a, b):
    po, pe = np.mean(a == b), a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return (po - pe) / (1 - pe)


def macro_range(a, b, f, unit=""):
    """make_numbers.rng: 'a to b' in increasing order, or one value if they round alike."""
    lo, hi = sorted((a, b))
    return f(lo) + unit if f(lo) == f(hi) else f"{f(lo)} to {f(hi)}{unit}"


def main(path):
    assert auroc(np.array([1., 2, 3, 4]), np.array([0, 0, 1, 1], bool), np.zeros(4)) == 1.0
    assert auroc(np.array([1., 1, 2, 3]), np.array([1, 0, 1, 0], bool), np.zeros(4)) == 0.375   # one tie, one win
    rows = list(csv.DictReader(open(path)))
    fig = json.load(open(os.path.join(ROOT, "paper", "figures", "fig_data.json")))
    tex = dict(re.findall(r"\\csname num@([^\\]+)\\endcsname\{(.*)\}", open(os.path.join(ROOT, "paper", "numbers.tex")).read()))
    col = lambda k: np.array([float(r[k]) for r in rows])
    ok = {t: col(f"{t}_success").astype(bool) for t, _ in TRACKERS}
    flight = col("longest_flight")
    prompt = np.array([f"{r['prompt_set']}:{r['prompt']}" for r in rows])
    band = np.array([next(k for k, (lo, hi, _) in enumerate(BANDS) if lo <= f + 1e-9 < hi) for f in flight])
    assert (band == col("flight_band")).all(), "flight_band column differs from the band of longest_flight"
    checks = []                        # (name, recomputed, shipped value, equal?)

    def num(name, got, want):
        checks.append((name, f"{got:.6f}", f"{want:.6f}", abs(got - want) < 1e-9))

    def mac(key, got):
        checks.append((f"numbers.tex {key}", got, tex.get(key, "missing"), tex.get(key) == got))

    a2, p0 = (lambda x: f"{x:.2f}"), (lambda x: f"{100 * x:.0f}")
    pm, gm = ok["protomotions"], ok["gmt"]
    counts = {"11": int((pm & gm).sum()), "10": int((pm & ~gm).sum()), "01": int((~pm & gm).sum()), "00": int((~pm & ~gm).sum())}
    checks.append(("agreement counts (both, only PM, only GMT, neither)", str(counts), str(fig["F5_counts"]),
                   counts == fig["F5_counts"]))
    agree, k = np.mean(pm == gm), kappa(pm.astype(float), gm.astype(float))
    num("tracker agreement", agree, (fig["F5_counts"]["11"] + fig["F5_counts"]["00"]) / len(rows))
    num("kappa", k, fig["F5_kappa_all"])
    mac("agree-pct", p0(agree) + "\\%"); mac("kappa-all", a2(k))
    flight_auc = {}
    for t, s in TRACKERS:
        fail = ~ok[t]
        flight_auc[t] = auroc(flight, fail, np.zeros(len(rows)))
        num(f"longest flight AUROC, pooled, {t}", flight_auc[t], fig["F4"][f"longest_flight|{t}"][0][0])
        num(f"longest flight AUROC, within prompt, {t}", auroc(flight, fail, prompt), fig["F4"][f"longest_flight|{t}"][1][0])
        mac(f"flight-pooled-{s}", a2(flight_auc[t]))
        for k_, (_, _, key) in enumerate(BANDS):
            n, rate = int((band == k_).sum()), ok[t][band == k_].mean()
            want = fig["prose"]["bands_generated"][t][k_]
            if s == "pm":
                checks.append((f"motions in band {key}", str(n), str(want[0]), n == want[0]))
            num(f"executed rate in band {key}, {t}", rate, want[1])
            mac(f"gen-{key}-{s}", p0(rate) + "\\%")
    band_auc = {}
    for m, key in METRICS:
        score = col(m)
        for t, _ in TRACKERS:
            fail = ~ok[t]
            num(f"{m} AUROC, pooled, {t}", auroc(score, fail, np.zeros(len(rows))), fig["F4"][f"{m}|{t}"][0][0])
            band_auc[m, t] = auroc(score, fail, band)
            num(f"{m} AUROC, within flight band, {t}", band_auc[m, t], fig["F4"][f"{m}|{t}"][2][0])
        if key:
            mac(f"{key}-band", macro_range(band_auc[m, "protomotions"], band_auc[m, "gmt"], a2))
    w = max(len(c[0]) for c in checks)
    for name, got, want, same in checks:
        print(f"{name:<{w}}  {got:>14}  {want:>14}  {'ok' if same else 'MISMATCH'}")
    bad = sum(not c[3] for c in checks)
    print(f"\n{len(rows):,} motions; {len(checks) - bad} of {len(checks)} checks match the shipped fig_data.json and numbers.tex")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "data", "per_motion.csv")))
