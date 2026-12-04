#!/usr/bin/env python3
"""Create a deterministic, license-compatible representative subset of PerSiVal data."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
SOURCE = Path("/tmp/sg_surf_coords_biceps_tr_data.npy")
OUT = HERE / "sg_surf_coords_biceps_tr_representative_64.npy"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


array = np.load(SOURCE, mmap_mode="r", allow_pickle=False)
if array.shape != (1743, 8432) or array.dtype != np.float64:
    raise RuntimeError(f"unexpected source array: shape={array.shape}, dtype={array.dtype}")
indices = np.linspace(0, array.shape[0] - 1, num=64, dtype=int)
subset = np.asarray(array[indices], dtype=np.float64)
np.save(OUT, subset, allow_pickle=False)

summary = {
    "source": "https://doi.org/10.18419/DARUS-3795",
    "source_version": "V1",
    "license": "MIT",
    "source_file": SOURCE.name,
    "source_bytes": SOURCE.stat().st_size,
    "source_md5": md5(SOURCE),
    "source_sha256": sha256(SOURCE),
    "source_shape": list(array.shape),
    "source_dtype": str(array.dtype),
    "layout": "5 muscle activations followed by xyz coordinates for 2,809 biceps surface nodes",
    "selection_rule": "64 evenly spaced row indices from 0 through 1742, endpoints included",
    "selected_indices": indices.tolist(),
    "subset_file": OUT.name,
    "subset_bytes": OUT.stat().st_size,
    "subset_sha256": sha256(OUT),
    "subset_shape": list(subset.shape),
    "subset_dtype": str(subset.dtype),
}
(HERE / "extraction_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
