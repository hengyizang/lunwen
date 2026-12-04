# -*- coding: utf-8 -*-
"""Reproduce the frozen reserved-test scores from the included feature cache.

Self-contained, relative paths only. Mirrors the original final_evaluation.py
protocol exactly:
  - grouped inner split of the 1,911 development cycles (seed 20261026,
    validation fraction 0.18, groups = four-label tuple)
  - greedy normal/robust selection on the inner split
  - fresh model refit per scenario on all 1,911 cycles, then one-time scoring
    of the 294 held-out cycles (normal + every single-sensor loss)
Writes a fresh verification report; never overwrites frozen artifacts.
"""
import json
import time
from pathlib import Path

import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import f1_score

BUNDLE = Path(__file__).resolve().parents[1]
PHYSICAL = [f"PS{i}" for i in range(1, 7)] + ["EPS1", "FS1", "FS2"] + [f"TS{i}" for i in range(1, 5)] + ["VS1"]
TARGETS = ["cooler", "valve", "pump", "accumulator"]
N_SENSORS = len(PHYSICAL)
N_FEAT = 6
SEED = 20261026
TREES = 120
TOL = 1e-12


def cols_for(sensor_subset):
    out = []
    for s in sorted(sensor_subset):
        out.extend(range(s * N_FEAT, s * N_FEAT + N_FEAT))
    return tuple(out)


def grouped_inner_split(indices, groups, seed, val_frac):
    rng = np.random.default_rng(seed)
    uniq = np.unique(groups[indices])
    rng.shuffle(uniq)
    n_val = max(1, int(round(val_frac * len(uniq))))
    val_groups = set(uniq[:n_val].tolist())
    va_mask = np.array([groups[i] in val_groups for i in indices])
    return indices[~va_mask], indices[va_mask]


def greedy(k, evaluate):
    chosen = set()
    for _ in range(k):
        best, best_key = None, None
        for s in range(N_SENSORS):
            if s in chosen:
                continue
            n, w = evaluate(chosen | {s})
            if best is None or w > best:
                best, best_key = w, s
        chosen.add(best_key)
    return chosen


def greedy_normal(k, evaluate):
    chosen = set()
    for _ in range(k):
        best, best_key = None, None
        for s in range(N_SENSORS):
            if s in chosen:
                continue
            n, w = evaluate(chosen | {s})
            if best is None or n > best:
                best, best_key = n, s
        chosen.add(best_key)
    return chosen


def main():
    t0 = time.time()
    data = np.load(BUNDLE / "data/interim/physical_cycle_features.npz", allow_pickle=False)
    X, profile = data["X"], data["profile"]
    partition = json.loads((BUNDLE / "config/partition_v1.json").read_text(encoding="utf-8"))
    dev = np.concatenate([np.asarray(partition["indices"]["training"], dtype=int),
                          np.asarray(partition["indices"]["validation"], dtype=int)])
    test = np.asarray(partition["indices"]["reserved_test"], dtype=int)
    levels = {c: sorted(set(profile[:, c].tolist())) for c in range(4)}
    groups = np.array([hash(tuple(profile[i, :4].tolist())) for i in range(len(profile))])

    # ---- inner grouped split + greedy selection ----
    in_tr, in_va = grouped_inner_split(dev, groups, SEED, 0.18)
    Xtr, Xva = X[in_tr], X[in_va]
    ytr = {c: profile[in_tr, c] for c in range(4)}
    yva = {c: profile[in_va, c] for c in range(4)}
    inner_cache = {}

    def inner_score(cols, c):
        key = (cols, c)
        if key in inner_cache:
            return inner_cache[key]
        if len(cols) == 0:
            v = 0.0
        else:
            clf = RandomForestClassifier(n_estimators=TREES, max_features="sqrt", min_samples_leaf=2,
                                         class_weight="balanced_subsample", random_state=SEED, n_jobs=-1)
            clf.fit(Xtr[:, cols], ytr[c])
            v = float(f1_score(yva[c], clf.predict(Xva[:, cols]),
                               average="macro", labels=levels[c], zero_division=0))
        inner_cache[key] = v
        return v

    def inner_eval(sset):
        normal = float(np.mean([inner_score(cols_for(sset), c) for c in range(4)]))
        loss = [float(np.mean([inner_score(cols_for(sset - {s}), c) for c in range(4)])) for s in sset]
        return normal, (min(loss) if loss else 0.0)

    selected = {"full_14": set(range(N_SENSORS))}
    for k in (5, 8, 11):
        selected[f"normal_k{k}"] = greedy_normal(k, inner_eval)
        selected[f"robust_k{k}"] = greedy(k, inner_eval)

    # ---- fresh model per scenario on all development; one-time test scoring ----
    Xdev_all, Xte = X[dev], X[test]
    ydev_all = {c: profile[dev, c] for c in range(4)}
    yte = {c: profile[test, c] for c in range(4)}

    def score_cols(cols, c):
        if len(cols) == 0:
            return 0.0
        clf = RandomForestClassifier(n_estimators=TREES, max_features="sqrt", min_samples_leaf=2,
                                     class_weight="balanced_subsample", random_state=SEED, n_jobs=-1)
        clf.fit(Xdev_all[:, cols], ydev_all[c])
        return float(f1_score(yte[c], clf.predict(Xte[:, cols]),
                              average="macro", labels=levels[c], zero_division=0))

    configurations = {}
    for name, sset in selected.items():
        scenarios = {"normal": cols_for(sset)}
        for s in sorted(sset):
            scenarios[f"loss_{PHYSICAL[s]}"] = cols_for(sset - {s})
        comp = {}
        for c in range(4):
            per = {scen: score_cols(cols, c) for scen, cols in scenarios.items()}
            loss_keys = [k for k in per if k.startswith("loss_")]
            comp[TARGETS[c]] = {
                "normal": per["normal"],
                "per_sensor_loss": {k.replace("loss_", ""): per[k] for k in loss_keys},
                "worst": min(per[k] for k in loss_keys) if loss_keys else per["normal"],
            }
        configurations[name] = {
            "normal_mean": float(np.mean([comp[t]["normal"] for t in TARGETS])),
            "J_component": float(np.mean([comp[t]["worst"] for t in TARGETS])),
            "J_system": float(min(np.mean([comp[t]["per_sensor_loss"][s] for t in TARGETS])
                                  for s in [PHYSICAL[x] for x in sorted(sset)])),
            "components": comp,
        }
        print(f"scored {name}: normal={configurations[name]['normal_mean']:.4f} "
              f"J_component={configurations[name]['J_component']:.4f}", flush=True)

    # ---- compare against frozen ----
    frozen = json.loads((BUNDLE / "frozen/final_evaluation.json").read_text(encoding="utf-8"))
    checks, all_ok = {}, True
    for name, rec in configurations.items():
        f = frozen["configurations"][name]
        diffs = [rec["normal_mean"] - f["normal_mean_macro_f1"],
                 rec["J_component"] - f["worst_case_mean_macro_f1"]]
        for c in range(4):
            tname = TARGETS[c]
            diffs.append(rec["components"][tname]["normal"] - f["components"][tname]["normal"]["macro_f1"])
            for sname, v in rec["components"][tname]["per_sensor_loss"].items():
                diffs.append(v - f["components"][tname]["per_sensor_loss"][sname]["macro_f1"])
        max_diff = max(abs(d) for d in diffs)
        ok = max_diff < TOL
        all_ok &= ok
        checks[name] = {"max_abs_diff": max_diff, "match": ok}

    outdir = BUNDLE / "outputs/verification_frozen"
    outdir.mkdir(parents=True, exist_ok=True)
    report = {
        "dev_cycles": len(dev), "test_cycles": len(test), "tolerance": TOL,
        "all_match": all_ok, "checks": checks,
        "reproduced_summary": {n: {k: rec[k] for k in ("normal_mean", "J_component", "J_system")}
                               for n, rec in configurations.items()},
        "elapsed_seconds": round(time.time() - t0, 1),
    }
    (outdir / "verification_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"all_match": all_ok, "checks": checks, "elapsed": report["elapsed_seconds"]}, indent=2))


if __name__ == "__main__":
    main()
