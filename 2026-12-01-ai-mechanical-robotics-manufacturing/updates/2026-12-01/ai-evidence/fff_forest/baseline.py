"""One print per example. Run after installing scikit-learn==1.8.0 and openpyxl."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
from urllib.request import urlopen
from collections import Counter

import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import balanced_accuracy_score, confusion_matrix, f1_score

HERE = Path(__file__).resolve().parent
BASE = "https://rdr.kuleuven.be/api/access/datafile/"
LABELS = ["Failure", "Transition", "Success"]
FEATURES = ["fan_pct", "speed_mm_s", "layer_mm", "design_length_mm"]


def publisher_file(file_id, md5):
    with urlopen(BASE + str(file_id), timeout=90) as response:
        data = response.read()
    assert hashlib.md5(data).hexdigest() == md5, file_id
    return data


def original_inputs():
    from openpyxl import load_workbook
    design = publisher_file(303660, "a18237b4ad7607c37c438e08eac68439")
    book = publisher_file(397421, "ee10c7c1615be64ca9b51c8dfd0b35c7")
    sheet = load_workbook(io.BytesIO(book), read_only=True, data_only=True).worksheets[0]
    rows = iter(sheet.values)
    header = [str(x).strip() if x is not None else "" for x in next(rows)]
    observations = [dict(zip(header, row)) for row in rows if row[0] is not None]
    return list(csv.DictReader(io.StringIO(design.decode("utf-8-sig")))), observations


def inputs(designs, observations):
    truth = {int(r["Sample nr."]): r for r in observations}
    assert len(truth) == len(observations) == len(designs) == 256
    result = []
    disagreements = []
    for design in designs:
        pid = int(design["Sampel nr."])
        row = truth[pid]
        aliases = [("Fan Speed (%)", "Fan Speed"), ("Print Speed (mm/s)", "Print Speed"),
                   ("Layer Height (mm)", "Layer Thickness"), ("Length (mm)", "Length")]
        vals = [float(design[a]) for a, b in aliases]
        for (a, b), v in zip(aliases, vals):
            if v != float(row[b]):
                disagreements.append((pid, a, v, float(row[b])))
        label = str(row["Classification"]).strip()
        votes = [int(row[k + " votes"]) for k in LABELS]
        assert label in LABELS and sum(votes) == 3
        result.append(dict(print_id=pid, **dict(zip(FEATURES, vals)), label=label,
                           three_way_tie=int(votes == [1, 1, 1])))
    assert sorted(r["print_id"] for r in result) == list(range(1, 257))
    assert disagreements == [(64, "Length (mm)", 10.0, 12.5)], disagreements
    return sorted(result, key=lambda r: r["print_id"])


def scores(truth, preds):
    return dict(n=len(truth),
                support=dict(Counter(truth)),
                macro_f1=float(f1_score(truth, preds, labels=LABELS, average="macro", zero_division=0)),
                balanced_accuracy=float(balanced_accuracy_score(truth, preds)),
                confusion_matrix=confusion_matrix(truth, preds, labels=LABELS).tolist())


def tabulate(path, data):
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=list(data[0]), lineterminator="\n")
        out.writeheader()
        out.writerows(data)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", choices=["frozen", "publisher"], default="frozen")
    args = parser.parse_args()
    if args.source == "publisher":
        data = inputs(*original_inputs())
    else:
        with (HERE / "print_inputs.csv").open(encoding="utf-8", newline="") as f:
            data = list(csv.DictReader(f))
        for r in data:
            for feature in FEATURES:
                r[feature] = float(r[feature])
            r["print_id"], r["three_way_tie"] = int(r["print_id"]), int(r["three_way_tie"])
    assert len(data) == 256 and len({r["print_id"] for r in data}) == 256
    assert Counter(r["label"] for r in data) == {"Failure": 73, "Transition": 108, "Success": 75}
    assert sum(r["three_way_tie"] for r in data) == 7
    params = dict(n_estimators=300, max_depth=5, min_samples_leaf=3, max_features=1.0,
                  random_state=20261201, n_jobs=1)
    folds, predictions = {}, []
    for group in sorted({r["design_length_mm"] for r in data}):
        train = [r for r in data if r["design_length_mm"] != group]
        test = [r for r in data if r["design_length_mm"] == group]
        assert {r["print_id"] for r in test}.isdisjoint({r["print_id"] for r in train})
        train_x = [[r[k] for k in FEATURES] for r in train]
        train_y = [r["label"] for r in train]
        test_x = [[r[k] for k in FEATURES] for r in test]
        test_y = [r["label"] for r in test]
        model = RandomForestClassifier(**params).fit(train_x, train_y)
        fitted = model.predict(test_x).tolist()
        counts = Counter(train_y)
        most_common = max(LABELS, key=lambda label: counts[label])
        naive = [most_common] * len(test)
        folds[str(group)] = dict(training_n=len(train),training_label_counts=dict(counts),
                                 majority_class=most_common,forest=scores(test_y, fitted),
                                 majority=scores(test_y, naive))
        for row, p, q in zip(test, fitted, naive):
            predictions.append(dict(print_id=row["print_id"],held_out_length_mm=group,
                                    observed=row["label"],forest=p,majority=q))
    predictions.sort(key=lambda r:r["print_id"])
    assert [r["print_id"] for r in predictions] == list(range(1, 257))
    y = [r["observed"] for r in predictions]
    report = dict(sklearn_version=sklearn.__version__,forest_parameters=params,features=FEATURES,
                  labels=LABELS,source_print_count=256,three_way_ties=7,folds=folds,
                  pooled={p:scores(y,[r[p] for r in predictions]) for p in ["forest","majority"]})
    if args.source == "publisher":
        tabulate(HERE / "print_inputs.csv", data)
    tabulate(HERE / "predictions.csv",predictions)
    (HERE / "metrics.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report["pooled"]))


if __name__ == "__main__":
    main()
