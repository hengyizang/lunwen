#!/usr/bin/env python3
import argparse
import csv
import hashlib
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path


def even_indices(n, k=10):
    if k == 1:
        return [0]
    return [round(i * (n - 1) / (k - 1)) for i in range(k)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source_zip", type=Path)
    ap.add_argument("output_dir", type=Path)
    args = ap.parse_args()
    out = args.output_dir
    out.mkdir(parents=True, exist_ok=True)
    selected = []
    inventory = []
    with zipfile.ZipFile(args.source_zip) as zf:
        names = sorted(n for n in zf.namelist() if n.endswith(".csv"))
        for name in names:
            speed = int(Path(name).stem.replace("Dataset", ""))
            text = zf.read(name).decode("utf-8-sig").splitlines()
            rows = list(csv.DictReader(text))
            groups = defaultdict(list)
            for idx, row in enumerate(rows):
                groups[row["Operation"]].append((idx, row))
            counts = {label: len(items) for label, items in sorted(groups.items())}
            inventory.append({"file":Path(name).name,"speed_rpm":speed,"rows":len(rows),"columns":len(rows[0]),"class_counts":counts})
            for label, items in sorted(groups.items()):
                for pos in even_indices(len(items), 10):
                    source_idx, row = items[pos]
                    selected.append({"speed_rpm":speed,"source_file":Path(name).name,"source_row_zero_based":source_idx,**row})
    fields = ["speed_rpm","source_file","source_row_zero_based"] + list(selected[0].keys())[3:]
    target = out / "constant_speed_14x10x10_representative.csv"
    with target.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(selected)
    summary = {
        "source_zip": args.source_zip.name,
        "source_zip_size": args.source_zip.stat().st_size,
        "source_zip_md5": hashlib.md5(args.source_zip.read_bytes()).hexdigest(),
        "source_rows": sum(x["rows"] for x in inventory),
        "representative_rows": len(selected),
        "selection":"For each of 14 speeds and 10 operation labels, select 10 evenly spaced source rows including endpoints.",
        "representative_sha256": hashlib.sha256(target.read_bytes()).hexdigest(),
        "inventory": inventory,
    }
    (out / "extraction_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"rows":len(selected),"sha256":summary["representative_sha256"]}))


if __name__ == "__main__":
    main()
