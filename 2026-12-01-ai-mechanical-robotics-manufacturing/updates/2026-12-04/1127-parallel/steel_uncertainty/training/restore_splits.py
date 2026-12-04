"""Rebuild the exact train/valid/test subsets of the article from the mirror downloads and the released manifest.

    python training/restore_splits.py            (expects <root>/neu-det and <root>/gc10, see make_splits.py)

Every image and label listed in data/splits/split_manifest.csv is copied from the mirror export, wherever it sits
there, into <root>/neu-det-split or <root>/gc10-split under the subset named in the manifest.
"""
import csv
import os
import shutil
from pathlib import Path

import yaml

from make_splits import GC10_NAMES, NEU_NAMES, ROOT

MANIFEST = Path(__file__).resolve().parent.parent / "data" / "splits" / "split_manifest.csv"
SRC = {"neu-det-split": ("neu-det", NEU_NAMES), "gc10-split": ("gc10", GC10_NAMES)}

index = {}
for dst, (src, _) in SRC.items():
    for split in ("train", "valid", "test"):
        for p in (ROOT / src / split / "images").glob("*"):
            index[(dst, p.name)] = p
missing = 0
with open(MANIFEST, newline="") as f:
    for row in csv.DictReader(f):
        img = index.get((row["dataset"], row["file"]))
        if img is None:
            missing += 1
            continue
        out = ROOT / row["dataset"] / row["split"]
        os.makedirs(out / "images", exist_ok=True)
        os.makedirs(out / "labels", exist_ok=True)
        shutil.copy(img, out / "images" / img.name)
        shutil.copy(img.parent.parent / "labels" / f"{img.stem}.txt", out / "labels" / f"{img.stem}.txt")
for dst, (_, names) in SRC.items():
    d = ROOT / dst
    with open(d / "data.yaml", "w") as f:
        yaml.dump({"nc": len(names), "names": names, "train": str(d / "train/images"), "val": str(d / "valid/images"),
                   "test": str(d / "test/images")}, f)
    print(dst, {s: len(list((d / s / "images").glob("*"))) for s in ("train", "valid", "test")})
print("files in the manifest that were not found in the mirror export:", missing)
