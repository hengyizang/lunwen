#!/usr/bin/env python3
"""Extract deterministic split-aware representative rows from the official v1.2.0 NPZ."""

from pathlib import Path
import argparse
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent
EXPECTED_SOURCE_SHA256 = "343c1c2e08a55d703a7eb616ad7f1bc8563aeb9b6423e3a756d6ef99aa228a28"

parser = argparse.ArgumentParser()
parser.add_argument("source", type=Path, help="official v1.2.0 sindh_dataset_diurnal.npz")
parser.add_argument("--output", type=Path, default=ROOT / "representative_seed0_20.npz")
parser.add_argument("--rows", type=Path, default=ROOT / "representative_seed0_20.csv")
args = parser.parse_args()

import hashlib
if hashlib.sha256(args.source.read_bytes()).hexdigest() != EXPECTED_SOURCE_SHA256:
    raise SystemExit("source SHA-256 does not match the official v1.2.0 NPZ")

data = np.load(args.source)
n = data["mu"].shape[0]
np.random.seed(0)
perm = np.random.permutation(n)
n_test = int(0.10 * n)
n_val = int(0.10 * n)
n_train = n - n_test - n_val
splits = {
    "train": perm[:n_train],
    "validation": perm[n_train:n_train + n_val],
    "test": perm[n_train + n_val:],
}
take = {"train": 10, "validation": 5, "test": 5}
rows = [(split, int(i)) for split, ids in splits.items() for i in ids[:take[split]]]
indices = np.array([i for _, i in rows], dtype=np.int64)

payload = {key: value[indices] for key, value in data.items() if value.ndim and value.shape[0] == n}
payload.update({key: value for key, value in data.items() if not (value.ndim and value.shape[0] == n)})
payload["source_row_index"] = indices
payload["split_code"] = np.array([{"train": 0, "validation": 1, "test": 2}[s] for s, _ in rows], dtype=np.int8)
np.savez_compressed(args.output, **payload)

with args.rows.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.writer(handle)
    writer.writerow(["subset_row", "source_row_index", "split"])
    writer.writerows((j, i, split) for j, (split, i) in enumerate(rows))

print(args.output)
print(args.rows)
