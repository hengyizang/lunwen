#!/usr/bin/env python3
import hashlib, json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, f1_score, roc_auc_score, average_precision_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
CSV = ROOT / "raw" / "ai4i2020.csv"
OUT = ROOT / "audit_summary.json"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()

def best_threshold(y, p):
    candidates = np.round(np.arange(.05, .951, .01), 2)
    scores = [f1_score(y, p >= t, average="macro") for t in candidates]
    return float(candidates[int(np.argmax(scores))])

def evaluate(train, val, test, features, label="Machine failure"):
    cat = ["Type"]
    num = [x for x in features if x not in cat]
    prep = ColumnTransformer([
        ("num", StandardScaler(), num),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
    ])
    model = make_pipeline(prep, RandomForestClassifier(
        n_estimators=300, class_weight="balanced", random_state=42,
        min_samples_leaf=2, n_jobs=-1,
    ))
    model.fit(train[features], train[label])
    pv = model.predict_proba(val[features])[:, 1]
    threshold = best_threshold(val[label], pv)
    pt = model.predict_proba(test[features])[:, 1]
    pred = pt >= threshold
    cm = confusion_matrix(test[label], pred).tolist()
    return {
        "train_val_test": [len(train), len(val), len(test)],
        "positive_counts": [int(train[label].sum()), int(val[label].sum()), int(test[label].sum())],
        "validation_selected_threshold": threshold,
        "test_confusion_matrix": cm,
        "test_macro_f1": float(f1_score(test[label], pred, average="macro")),
        "test_fault_f1": float(f1_score(test[label], pred, pos_label=1)),
        "test_fault_recall": float(cm[1][1] / sum(cm[1])),
        "test_roc_auc": float(roc_auc_score(test[label], pt)),
        "test_pr_auc": float(average_precision_score(test[label], pt)),
    }

def main():
    d = pd.read_csv(CSV, encoding="utf-8-sig")
    features = ["Type", "Air temperature [K]", "Process temperature [K]",
                "Rotational speed [rpm]", "Torque [Nm]", "Tool wear [min]"]
    modes = ["TWF", "HDF", "PWF", "OSF", "RNF"]
    idx = np.arange(len(d))
    trainval_idx, test_idx = train_test_split(idx, test_size=.20, stratify=d["Machine failure"], random_state=42)
    train_idx, val_idx = train_test_split(trainval_idx, test_size=.20, stratify=d.iloc[trainval_idx]["Machine failure"], random_state=42)

    train_set = set(int(i) for i in train_idx)
    test_adjacent_train = sum(any(j in train_set for j in (int(i)-1, int(i)+1)) for i in test_idx)
    test_adjacent_any_development = sum(any(j not in set(test_idx) and 0 <= j < len(d) for j in (int(i)-1, int(i)+1)) for i in test_idx)

    random_result = evaluate(d.iloc[train_idx], d.iloc[val_idx], d.iloc[test_idx], features)
    chronological_result = evaluate(d.iloc[:6400], d.iloc[6400:8000], d.iloc[8000:], features)

    result = {
        "source": {
            "official_url": "https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset",
            "doi": "10.24432/C5HS5C",
            "donated": "2020-08-29",
            "license": "CC BY 4.0",
            "zip_bytes": 522170,
            "zip_sha256": "f601f14294bcf190f9d720676b7f0aea46a26cde9ab8ebc7b4f8174d9d26b252",
            "csv_bytes": CSV.stat().st_size,
            "csv_sha256": sha256(CSV),
        },
        "data": {
            "rows": len(d), "columns": len(d.columns), "missing": int(d.isna().sum().sum()),
            "unique_udi": int(d["UDI"].nunique()), "faults": int(d["Machine failure"].sum()),
            "target_differs_from_or_of_fault_indicators": int((d["Machine failure"] != d[modes].max(axis=1)).sum()),
        },
        "paper_protocol_audit": {
            "paper_date": "2026-12-01",
            "paper_doi": "10.37965/jdmd.2026.1716",
            "declared_split": "stratified 64/16/20",
            "declared_fixed_seed_value": None,
            "declared_clients": 20,
            "declared_dirichlet_alpha": 0.5,
            "declared_clients_per_round": 6,
            "declared_rounds": 20,
            "declared_local_epochs": 2,
            "test_faults_from_paper_confusion_matrix": 68,
            "seed42_test_faults": int(d.iloc[test_idx]["Machine failure"].sum()),
            "seed42_test_rows_with_uid_adjacent_train_row": test_adjacent_train,
            "seed42_test_rows_with_uid_adjacent_development_row": test_adjacent_any_development,
            "seed42_test_rows": len(test_idx),
        },
        "independent_fixed_rf_smoke_test": {
            "note": "Not a reproduction of RAFS-FL; fixed RF and seed 42 only. Validation chooses threshold. The paper does not disclose its seed or code.",
            "random_stratified_64_16_20": random_result,
            "chronological_64_16_20": chronological_result,
        },
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
