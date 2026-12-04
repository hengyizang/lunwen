#!/usr/bin/env python3
import hashlib
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REV = "6dc8bc8368ab64e522767165dc67fe9234e26e68"
REL = "labmaze/bfs_val_v0/combined.h5"
EXPECTED = "fd9aaffc0ad4f7536c60788ffcec831e9275c6254683ccb72838200ae1f76523"
URL = f"https://huggingface.co/datasets/pci-lab/epic-world-model/resolve/{REV}/{REL}?download=true"

out = HERE / "labmaze_eval_combined.h5"
if not out.exists():
    with urllib.request.urlopen(URL, timeout=60) as response:
        out.write_bytes(response.read())
digest = hashlib.sha256(out.read_bytes()).hexdigest()
assert digest == EXPECTED and out.stat().st_size == 1103804
(HERE / "download_record.json").write_text(json.dumps({
    "source_url": URL, "revision": REV, "upstream_path": REL,
    "bytes": out.stat().st_size, "sha256": digest,
    "license": "Apache-2.0", "coverage": "LabMaze default-maze evaluation: 100 episodes / 775 steps",
}, indent=2) + "\n", encoding="utf-8")
