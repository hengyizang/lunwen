#!/usr/bin/env python3
"""Audit structure, duplication, and split sensitivity of the wind-turbine records.

The ML task here is an independent smoke test, not a reproduction of the IEEE
paper: predict major vs non-major fault from fault-phenomenon text and product
name. It contrasts record-random, duplicate-grouped, and chronological splits.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    roc_auc_score,
)
from sklearn.model_selection import GroupShuffleSplit, train_test_split


SEED = 20261203


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def norm(value: object) -> str:
    text = "" if pd.isna(value) else str(value)
    return re.sub(r"\s+", "", text).strip().lower()


def evaluate(texts: pd.Series, y: np.ndarray, train: np.ndarray, test: np.ndarray) -> dict:
    vec = TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 5),
        min_df=2,
        max_features=80_000,
        sublinear_tf=True,
    )
    x_train = vec.fit_transform(texts.iloc[train])
    x_test = vec.transform(texts.iloc[test])
    model = LogisticRegression(
        C=2.0,
        class_weight="balanced",
        max_iter=2000,
        random_state=SEED,
    ).fit(x_train, y[train])
    pred = model.predict(x_test)
    score = model.predict_proba(x_test)[:, 1]
    train_ph = set(texts.iloc[train].str.split("[产品]", regex=False).str[0])
    test_ph = texts.iloc[test].str.split("[产品]", regex=False).str[0]
    return {
        "train_records": int(len(train)),
        "test_records": int(len(test)),
        "train_major": int(y[train].sum()),
        "test_major": int(y[test].sum()),
        "accuracy": accuracy_score(y[test], pred),
        "balanced_accuracy": balanced_accuracy_score(y[test], pred),
        "major_f1": f1_score(y[test], pred),
        "roc_auc": roc_auc_score(y[test], score),
        "test_records_with_exact_phenomenon_seen_in_train": int(test_ph.isin(train_ph).sum()),
        "vocabulary_size": int(len(vec.vocabulary_)),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", type=Path, required=True)
    ap.add_argument("--metadata", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    df = pd.read_excel(args.input)
    expected = json.loads(args.metadata.read_text(encoding="utf-8"))["files"][0]
    expected_sha = expected["content_details"]["sha256_hash"]
    expected_size = expected["content_details"]["size"]
    actual_sha = sha256(args.input)
    actual_size = args.input.stat().st_size

    date_col, phenomenon_col, _, product_col, batch_col, _, _, target_col, _ = df.columns
    df[date_col] = pd.to_datetime(df[date_col], errors="coerce")
    target_clean = df[target_col].map(norm)
    target = target_clean.map({"非重大故障": 0, "重大故障": 1})
    usable = target.notna() & df[date_col].notna()
    work = df.loc[usable].copy().reset_index(drop=True)
    y = target.loc[usable].astype(int).to_numpy()
    phenomenon = work[phenomenon_col].map(norm)
    product = work[product_col].map(norm)
    texts = phenomenon + "[产品]" + product

    indices = np.arange(len(work))
    random_train, random_test = train_test_split(
        indices, test_size=0.2, stratify=y, random_state=SEED
    )

    groups = phenomenon.map(lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest())
    group_train, group_test = next(
        GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED).split(
            indices, y, groups=groups
        )
    )

    batch_values = work[batch_col].map(norm).to_numpy()
    batch_groups = np.asarray(
        [value if value else f"<missing-row-{i}>" for i, value in enumerate(batch_values)]
    )
    batch_train, batch_test = next(
        GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=SEED).split(
            indices, y, groups=batch_groups
        )
    )

    dates = np.sort(work[date_col].dropna().unique())
    cutoff = pd.Timestamp(dates[int(np.floor(0.8 * len(dates)))])
    time_train = indices[work[date_col].to_numpy() < cutoff.to_datetime64()]
    time_test = indices[work[date_col].to_numpy() >= cutoff.to_datetime64()]

    field_stats = []
    for col in df.columns:
        s = df[col]
        nonempty = s.notna() & s.astype(str).str.strip().ne("")
        field_stats.append(
            {
                "field": col,
                "nonempty": int(nonempty.sum()),
                "missing_or_empty": int((~nonempty).sum()),
                "unique_nonempty": int(s.loc[nonempty].astype(str).nunique()),
            }
        )

    row_text = df.fillna("").astype(str).agg(" ".join, axis=1)
    sensitive_pattern_counts = {
        "records_with_email_like_string": int(
            row_text.str.contains(
                r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", regex=True
            ).sum()
        ),
        "records_with_china_mobile_like_11_digits": int(
            row_text.str.contains(r"(?<!\d)1[3-9]\d{9}(?!\d)", regex=True).sum()
        ),
        "records_with_china_id_like_18_chars": int(
            row_text.str.contains(r"(?<!\d)\d{17}[\dXx](?!\d)", regex=True).sum()
        ),
        "note": (
            "Pattern matches are not identity determinations: the 11-digit matches occur "
            "in the batch/serial field and the 18-character match occurs in fault location; "
            "they may be equipment codes. Manual review is required before redistribution."
        ),
    }

    audit = {
        "source": {
            "file": args.input.name,
            "bytes": actual_size,
            "sha256": actual_sha,
            "upstream_bytes": expected_size,
            "upstream_sha256": expected_sha,
            "matches_upstream": actual_size == expected_size and actual_sha == expected_sha,
        },
        "structure": {
            "records": int(len(df)),
            "columns": int(df.shape[1]),
            "date_min": str(df[date_col].min().date()),
            "date_max": str(df[date_col].max().date()),
            "unique_dates": int(df[date_col].nunique()),
            "exact_duplicate_rows": int(df.duplicated().sum()),
            "duplicate_phenomenon_rows": int(df[phenomenon_col].map(norm).duplicated().sum()),
            "product_classes": int(df[product_col].nunique(dropna=True)),
            "batch_or_serial_nonempty": int(
                df[batch_col].notna().mul(df[batch_col].astype(str).str.strip().ne("")).sum()
            ),
            "target_counts": {
                str(k): int(v)
                for k, v in target_clean.replace("", "<missing>").value_counts().items()
            },
            "sensitive_pattern_screen": sensitive_pattern_counts,
            "field_stats": field_stats,
        },
        "independent_smoke_test": {
            "task": "major vs non-major classification from phenomenon text + product name",
            "usable_records": int(len(work)),
            "model": "character 2-5 gram TF-IDF + class-balanced logistic regression",
            "random_record_80_20": evaluate(texts, y, random_train, random_test),
            "duplicate_phenomenon_group_80_20": evaluate(texts, y, group_train, group_test),
            "batch_or_serial_group_80_20": evaluate(texts, y, batch_train, batch_test),
            "chronological_unique_date_80_20": {
                "cutoff": str(cutoff.date()),
                **evaluate(texts, y, time_train, time_test),
            },
            "scope_warning": (
                "This smoke test is not the paper's knowledge extraction, graph retrieval, "
                "causal reasoning, or response generation benchmark. The public table lacks "
                "turbine/site/session identifiers, so no equipment-independent split is possible."
            ),
        },
    }

    (args.out / "audit.json").write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    pd.DataFrame(field_stats).to_csv(args.out / "field_inventory.csv", index=False)

    # A non-sensitive structural sample: no free text, exact dates, product names, or batch IDs.
    safe = pd.DataFrame(
        {
            "row_id": np.arange(len(df)),
            "year": df[date_col].dt.year,
            "phenomenon_characters": df[phenomenon_col].fillna("").astype(str).str.len(),
            "product_code": pd.factorize(df[product_col].fillna("<missing>"), sort=True)[0],
            "batch_present": df[batch_col].notna() & df[batch_col].astype(str).str.strip().ne(""),
            "fault_label": target_clean.replace("", "<missing>"),
        }
    )
    safe.iloc[:: max(1, len(safe) // 200)].head(200).to_csv(
        args.out / "structural_subset_200.csv", index=False
    )
    print(json.dumps(audit, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
