#!/usr/bin/env python3
"""Extract the deterministic DS03 test representative from the official v1.1 ZIP.

Usage:
    python extract_representative.py /path/to/turbofan-sensor-fdi-bench.zip OUT.csv

The selection keeps one complete test engine (the lowest engine_id) per each
of the 28 single-sensor fault families. No numeric values or columns change.
"""

from __future__ import annotations

import hashlib
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd


SOURCE_MD5 = "596b0909774d4926bd609f67f8b320ab"
EXPECTED_SHA256 = "e3e41933a6ae55614c32e996a5043bce160ed334d6827a731f5f1c7fbaeb1ac0"


def digest(path: Path, name: str) -> str:
    h = hashlib.new(name)
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


source = Path(sys.argv[1])
target = Path(sys.argv[2])
if digest(source, "md5") != SOURCE_MD5:
    raise SystemExit("official source ZIP MD5 mismatch")

with zipfile.ZipFile(source) as z:
    test_name = next(n for n in z.namelist() if n.endswith("/DS03/test.parquet"))
    manifest_name = next(n for n in z.namelist() if n.endswith("/DS03/metadata/engine_manifest.csv"))
    test = pd.read_parquet(io.BytesIO(z.read(test_name)))
    manifest = pd.read_csv(io.BytesIO(z.read(manifest_name)))

test_manifest = manifest.loc[manifest["split"].eq("test")].copy()
chosen = (
    test_manifest.sort_values(["family_id", "engine_id"])
    .groupby("family_id", as_index=False)
    .first()[["family_id", "engine_id"]]
)
if len(chosen) != 28:
    raise SystemExit(f"expected 28 fault families, found {len(chosen)}")

out = test.loc[test["engine_id"].isin(chosen["engine_id"])].copy()
out = out.sort_values(["fault_id", "engine_id", "flight_cycle"], kind="stable")
if out.shape != (5600, 47):
    raise SystemExit(f"unexpected output shape {out.shape}")
if not (out.groupby("engine_id").size() == 200).all():
    raise SystemExit("incomplete engine trajectory")

target.parent.mkdir(parents=True, exist_ok=True)
out.to_csv(target, index=False)
actual = digest(target, "sha256")
if actual != EXPECTED_SHA256:
    raise SystemExit(f"representative SHA-256 mismatch: {actual}")
print(f"wrote {out.shape[0]}x{out.shape[1]} to {target}")
print(actual)
