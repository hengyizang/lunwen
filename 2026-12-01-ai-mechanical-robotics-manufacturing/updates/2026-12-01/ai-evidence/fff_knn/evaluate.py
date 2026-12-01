"""Reproduce the FFF print-level out-of-fold evaluation using Python 3."""
import argparse
import csv
import hashlib
import json
from collections import Counter
from io import BytesIO
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent
URL = "https://rdr.kuleuven.be/api/access/datafile/397421"
EXPECTED_MD5 = "ee10c7c1615be64ca9b51c8dfd0b35c7"
HEADERS = ["print_id", "length_mm", "print_speed_mm_s", "fan_speed_pct", "layer_thickness_mm", "quality_label"]
CLASSES = ["Failure", "Transition", "Success"]
LEVELS = [20, 37, 54, 71, 88, 105, 122, 140]


def refresh(path):
    """Optional download-based route. The included CSV needs only the standard library."""
    from openpyxl import load_workbook
    with urlopen(Request(URL, headers={"User-Agent": "research-snapshot/1.0"}), timeout=90) as response:
        raw = response.read()
    if hashlib.md5(raw).hexdigest() != EXPECTED_MD5:
        raise ValueError("Source file differs from the publisher's MD5 for the pinned workbook.")
    ws = load_workbook(BytesIO(raw), data_only=True, read_only=True).worksheets[0]
    seq = list(ws.values)
    assert list(seq[0][:5]) == ["Sample nr.", "Length", "Print Speed", "Fan Speed", "Layer Thickness"]
    assert seq[0][16] == "Classification"
    source = [(int(r[0]),r[1],r[2],r[3],r[4],r[16]) for r in seq[1:] if r[0] is not None]
    assert len(source) == 256
    with path.open("w", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(HEADERS)
        out.writerows(source)


def read_inputs(path):
    with path.open(encoding="utf-8", newline="") as stream:
        source = list(csv.DictReader(stream))
    assert len(source) == 256 and sorted(int(r["print_id"]) for r in source) == list(range(1, 257))
    assert Counter(r["quality_label"] for r in source) == {"Failure":73,"Transition":108,"Success":75}
    return [(int(r["print_id"]), [float(r[col]) for col in HEADERS[1:5]], r["quality_label"])
            for r in source if int(r["print_id"]) != 64]


def total(values):
    # Left-to-right accumulation fixes floating-point behavior across Python versions.
    value = 0.0
    for part in values:
        value += part
    return value


def vote(labels):
    counts = Counter(labels)
    return max(CLASSES, key=lambda label: counts[label])


def metrics(rows, field):
    matrix = [[0] * 3 for _ in CLASSES]
    for item in rows:
        matrix[CLASSES.index(item["observed"])][CLASSES.index(item[field])] += 1
    f1s = []
    for k in range(3):
        row_total = sum(matrix[k])
        column_total = sum(rr[k] for rr in matrix)
        f1s.append(2 * matrix[k][k] / (row_total + column_total))
    ncorrect = sum(matrix[k][k] for k in range(3))
    return {"confusion_matrix":matrix, "n_correct":ncorrect, "accuracy":ncorrect / len(rows),
            "macro_f1":sum(f1s)/len(f1s), "class_f1":dict(zip(CLASSES, f1s))}


def evaluate(source):
    assert sorted(set(row[1][1] for row in source)) == LEVELS
    predictions = []
    for level in LEVELS:
        train = [r for r in source if r[1][1] != level]
        test = [r for r in source if r[1][1] == level]
        mean = [total(r[1][j] for r in train) / len(train) for j in range(4)]
        var = [total((r[1][j] - mean[j])**2 for r in train) / len(train) for j in range(4)]
        assert all(v > 0 for v in var)
        majority = vote(r[2] for r in train)
        for fid, values, label in test:
            def distance(r):
                d = total((r[1][j] - values[j])**2 / var[j] for j in range(4))
                return (d, r[0])
            neighbors = sorted(train, key=distance)[:5]
            predictions.append({"print_id":fid, "heldout_speed_mm_s":level, "train_n":len(train),
                                "observed":label, "knn_prediction":vote(r[2] for r in neighbors),
                                "majority_prediction":majority,
                                "neighbor_print_ids":"|".join(str(r[0]) for r in neighbors)})
    assert len(predictions) == len({p["print_id"] for p in predictions}) == 255
    return sorted(predictions,key=lambda r:r["print_id"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh", action="store_true", help="redownload source XLSX (openpyxl required)")
    args = parser.parse_args()
    input_path = ROOT / "inputs.csv"
    if args.refresh:
        refresh(input_path)
    predictions = evaluate(read_inputs(input_path))
    with (ROOT / "oof_predictions.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=predictions[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(predictions)
    result = {"classes":CLASSES, "n_source":256, "n_evaluated":len(predictions),
              "excluded_print_ids":[64], "holdout_speed_mm_s":LEVELS, "knn":metrics(predictions,"knn_prediction"),
              "fold_training_majority":metrics(predictions,"majority_prediction")}
    (ROOT / "metrics.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result))


if __name__ == "__main__":
    main()

