#!/usr/bin/env python3
"""Download the two fixed-revision representative cases and verify SHA-256."""

from pathlib import Path
import argparse
import csv
import hashlib
import urllib.request

REVISION = "9dc72537d3886f0afad68e2750ca88ab456cc518"
BASE = "https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset/resolve/" + REVISION + "/"

parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, default=Path("representative_download"))
parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("representative_manifest.csv"))
args = parser.parse_args()

with args.manifest.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))

for row in rows:
    rel = row["relative_path"].removeprefix("representative_original/")
    target = args.output / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    url = BASE + rel
    with urllib.request.urlopen(url) as response, target.open("wb") as output:
        while chunk := response.read(1024 * 1024):
            output.write(chunk)
    digest = hashlib.sha256(target.read_bytes()).hexdigest()
    if target.stat().st_size != int(row["bytes"]) or digest != row["sha256"]:
        raise SystemExit(f"verification failed: {rel}")
    print(f"OK {rel} {digest}")

