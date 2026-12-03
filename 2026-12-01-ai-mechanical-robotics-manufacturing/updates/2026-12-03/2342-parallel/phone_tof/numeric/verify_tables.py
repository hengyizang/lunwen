#!/usr/bin/env python3
"""Check published tables against the bundled model metrics and historical ledger."""
import csv
import hashlib
import importlib.util
import json
import math
import statistics
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent
SEEDS = (43, 44, 45)
POPULATIONS = {
    "a005": "amplitude_gt_0.05_nonglass",
    "a010": "amplitude_gt_0.10_nonglass",
    "primary": "amplitude_gt_0.15_nonglass",
    "a020": "amplitude_gt_0.20_nonglass",
    "all": "all_valid_gt",
}
MAE_LABELS = {
    "Colour loss": "colour", "Ungated": "ungated", "No gate": "ungated",
    "Random mask": "rnd", "Random mask 0.76%": "rnd",
    "Gated 0.15": "g0.15", "Gate 0.15, finite reduction (control)": "g0.15fe",
}
checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise ValueError(label)
    checks += 1


def load(relative):
    return json.loads((ROOT / relative).read_text())


def rows(path):
    with path.open(newline="") as stream:
        return list(csv.DictReader(stream))


def esm(number):
    path, = (ROOT / "tables/esm").glob(f"S{number:02}_*.csv")
    return rows(path)


def esm_cells(number):
    path, = (ROOT / "tables/esm").glob(f"S{number:02}_*.csv")
    with path.open(newline="") as stream:
        return list(csv.reader(stream))[1:]


def arm(label):
    return MAE_LABELS.get(label, label.replace("Gate ", "g"))


def depth_metric(paths, pop, stat="mae_m"):
    for path in paths:
        d = load(path)
        v = (d.get("metrics") or d.get("depth_m") or {})
        key = POPULATIONS[pop] if "metrics" in d else {
            "primary": "confidence_gt_0_15_nonglass", "all": "all_valid_gt"
        }.get(pop)
        if key in v:
            return v[key][stat] * 1000
    return None


def near(value, expected, decimals, label):
    require(value is not None and math.isclose(value, expected, rel_tol=0, abs_tol=0.5*10**(-decimals)+1e-10),
            f"{label}: computed {value}, published {expected}")


def verify_article(current, ledger, colour_metrics, coverage):
    def normalized(text):
        return " ".join(text.replace("−", "-").replace("--", "-").replace("–", "-").replace(",", "").split())

    def same(actual, expected, label):
        require(len(actual) == len(expected), f"{label}: row length")
        for a, b in zip(actual, expected):
            require(normalized(a) == normalized(b), f"{label}: {a!r} vs {b!r}")

    def contents(key):
        return ledger[key]["value"]

    for r, k in zip(current["1"], ("all_valid_gt", "confidence_gt_0_15", "confidence_gt_0_15_nonglass"), strict=True):
        metric = colour_metrics["depth_m"][k]
        count = metric["candidate_pixels"]
        frames = metric["frames"]
        total = colour_metrics["depth_m"]["all_valid_gt"]["candidate_pixels"]
        same(r[1:], [str(count), str(frames), f"{100 * count / total:.4f}%"], "Table 1")

    groups = [
        ("2b", [r[3:] for r in contents("table2_rows")], 1),
        ("3", [r[1:] for r in contents("table3_rows")], 1),
        ("4a", [r[1:4] for r in contents("table4_rows")[:-2]], 1),
        ("4b", [r[4:] for r in contents("table4_rows")[:-2]], 1),
        ("4c", [r[2:] for r in contents("table4_rows")[-2:]], 2),
        ("5", [[r[0], r[1].removeprefix("per "), *r[2:]] for r in contents("table5_rows")], 0),
        ("6a", [[r[1], *r[3:7]] for r in contents("pasma_table_rows")], 1),
        ("6b", [[r[2], *r[7:]] for r in contents("pasma_table_rows")], 1),
        ("7a", [r[2][:2] for r in contents("t7_rows")[:4]], 2),
        ("7b", [r[2][2:] for r in contents("t7_rows")[:4]], 1),
        ("7c", [r[2][:2] for r in contents("t7_rows")[4:]], 2),
        ("7d", [r[2][2:] for r in contents("t7_rows")[4:]], 1),
        ("9a", [r[1:3] for r in contents("m1_table_rows")], 1),
        ("9b", [r[3:] for r in contents("m1_table_rows")], 1),
        ("10", [r[1:] for r in contents("sirka_table_rows")], 1),
    ]
    for table, rows, start in groups:
        for index, (a, b) in enumerate(zip(current[table], rows, strict=True), 1):
            same(a[start:], b, f"Table {table}/{index}")

    coverage_arms = ("bez brány (100 %)", "random 0,5 %", "random 1,5 %", "random 5,0 %",
                     "nearframe 0,5 %", "nearframe 1,5 %", "nearframe 5,0 %",
                     "near 0,5 %", "near 1,5 %", "near 5,0 %")
    for row, name in zip(current["8"], coverage_arms, strict=True):
        group = coverage["arms"][name]
        for col, metric in [(3, "faro_all_valid"), (4, "kinect_all_valid")]:
            x = group["delta_vs_colour_mm"][metric]
            expected = f"{statistics.mean(x):+.1f} ± {statistics.stdev(x):.1f}"
            same([row[col]], [expected], f"Table 8/{name}/{metric}")
    for number, key in [(24, "esm_table4_frame"), (25, "esm_pas_fine"), (26, "esm_pas_primary"),
                        (28, "esm_sirka_hi_rows"), (29, "esm_body_rows")]:
        for i, (actual, expected) in enumerate(zip(esm_cells(number), contents(key), strict=True), 1):
            same(actual, expected, f"S{number}/{i}")
    for number, key, paired_parts in [(23, "esm_table3_frame", range(1, 5)), (27, "esm_pas_stats", range(2, 7))]:
        for i, (actual, expected) in enumerate(zip(esm_cells(number), contents(key), strict=True), 1):
            expanded = []
            for j, cell in enumerate(expected):
                expanded.extend(cell.split(" ± ") if j in paired_parts else [cell])
            same(actual, expanded, f"S{number}/{i}")


def main():
    models = rows(ROOT / "MODELS.csv")
    require(len({x["model_id"] for x in models}) == len(models), "Model identifiers must be unique")
    require(all((ROOT / p).is_file() for x in models for p in x["metrics"].split("|")), "Missing model metrics")
    scan = [x for x in models if x["scene"] == "scan13m"]
    require(len(scan) == load("tables/aggregate_v4.json")["values"]["n_models_capture"]["value"],
            "Number of capture models differs from the manuscript ledger")
    pins = load("MODEL_INPUTS.json")
    evidence_hashes = load("MODEL_METRICS_SHA256.json")
    for model in models:
        key = model["model_id"]
        blob = json.dumps(pins[key], sort_keys=True, separators=(",", ":"), ensure_ascii=True).encode()
        require(hashlib.sha256(blob).hexdigest() == model["input_fingerprint_sha256"], f"{key}: input fingerprint")
        for path, digest in evidence_hashes[key].items():
            require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, f"{key}: metric digest {path}")
    for path, digest in load("tables/ESM_SHA256.json").items():
        require(hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest, f"ESM digest: {path}")
    by_id = {(x["arm"], int(x["seed"]), x["training"]): x for x in scan}
    groups = {}
    for run in esm(20):
        key = (arm(run["Training arm"]), int(run["Seed"]), run["Run label"])
        evidence = by_id[key]["metrics"].split("|")
        for (pop, _), reported in zip(POPULATIONS.items(), list(run.values())[4:]):
            computed = depth_metric(evidence, pop)
            if reported == "–":
                require(computed is None, f"{key}/{pop}: expected no score")
            else:
                near(computed, float(reported), 1, f"S20 {key}/{pop}")
                if key[0] != "g0.15fe":
                    groups.setdefault((key[0], key[1], pop), []).append(computed)

    train_values = {k: statistics.mean(v) for k, v in groups.items()}
    for line in esm(18):
        label, *cells = line.values()
        for idx, pop in enumerate(POPULATIONS):
            values = [train_values[(arm(label), seed, pop)] for seed in SEEDS]
            for i, fn in enumerate([statistics.mean, statistics.stdev]):
                near(fn(values), float(cells[2*idx+i]), 1, f"S18 {label}/{pop}/{fn.__name__}")
    for line in esm(19):
        label, *cells = line.values()
        label = label.replace("Random mask 0.76%", "Random mask")
        diffs = [train_values[(arm(label), seed, pop)] - train_values[("colour", seed, pop)]
                 for pop in POPULATIONS for seed in SEEDS]
        for i, (value, published) in enumerate(zip(diffs, cells)):
            near(value, float(published), 1, f"S19 {label}, value {i+1}")
    # Recompute the MAE columns of the current main text from the same seed means.
    current = load("tables/article_cells.json")
    for row in current["2a"]:
        name, *cells = row
        for pop, cell in zip(("primary", "all"), cells):
            values = [train_values[(arm(name), seed, pop)] for seed in SEEDS]
            mean, sd = map(float, cell.replace("−", "-").split(" ± "))
            near(statistics.mean(values), mean, 1, f"Table 2a/{name}/{pop}/mean")
            near(statistics.stdev(values), sd, 1, f"Table 2a/{name}/{pop}/sd")
    verify_article(current, load("tables/aggregate_v4.json")["values"],
                   load("runs/scan13m/seed43/full_rgb_only.json"), load("runs/mushroom/coverage/summary.json"))
    stats_spec = importlib.util.spec_from_file_location("exact_permutation", ROOT / "exact_permutation.py")
    stats = importlib.util.module_from_spec(stats_spec)
    stats_spec.loader.exec_module(stats)
    perm = stats.analyze(rows(ROOT / "tables/trainings.csv"))
    saved = load("tables/permutation_tests.json")
    for family, tests in perm.items():
        for actual, expected in zip(tests, saved[family], strict=True):
            require([actual["first_arm"], actual["second_arm"]] == [expected["A"], expected["B"]],
                    f"Permutation contrast changed: {family}")
            for field in ("arrangements", "p_two_sided", "p_holm", "pairs_A_lower", "pairs_total"):
                require(actual[field] == expected[field], f"{family}/{field}: {actual[field]} vs {expected[field]}")
    support = load("figures/FigS1/support_rule.json")
    for row in esm(11):
        if not row["Seed"].isdigit():
            continue
        model, = [r for r in support["pairs"] if r["seed"] == int(row["Seed"])]
        for col, key in [("Primary ΔMAE", "confidence_gt_0_15_nonglass"),
                         ("All valid ToF ΔMAE", "all_valid_gt")]:
            near(model["depth_raw_minus_corrected"][key]["mae_m"] * 1000,
                 float(row[col]), 3, f"S11/{row['Seed']}/{col}")
        near(model["rgb_raw_minus_corrected"]["ccpsnr_mean"], float(row["ΔccPSNR"]), 3,
             f"S11/{row['Seed']}/ccPSNR")
    length = next(row for row in csv.reader((ROOT / "lengths/laser_rangefinder.csv").open(), delimiter=";")
                  if row[0] == "A2")
    near(statistics.mean(float(v.replace(",", ".")) for v in length[5:8]), 6892.7, 1, "Table 10 rangefinder")
    require(len(list((ROOT / "tables/esm").glob("S*.csv"))) == 29, "Expected 29 ESM tables")
    print(f"PASS: {checks} checks (current article tables, supplementary arithmetic and digests, model inputs)", flush=True)
    subprocess.run([sys.executable, "-I", str(ROOT / "historical/verify_numeric_package.py")], check=True)


if __name__ == "__main__":
    main()
